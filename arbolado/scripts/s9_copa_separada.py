"""Separa la copa CHM (Meta/WRI, CC BY 4.0) por tipo de suelo con polígonos y líneas de OpenStreetMap (ODbL).

Categorías (excluyentes, en este orden de prioridad):
  bosque_aciculifolio: natural=wood con leaf_type=needleleaved (pinares etiquetados)
  bosque_otro:         resto de natural=wood / landuse=forest (sin etiqueta de hoja, frondosas o mixto)
  viario:              franja alrededor del eje de calles y aceras (semianchura por tipo de vía = SUPUESTO)
  parque:              leisure=park (sin viario)
  otro_urbano:         resto de zona urbana (patios, interiores de manzana, polígonos)
  otro_resto:          resto del término (Delta agrícola, playas)
El aeropuerto se excluye del viario. Autopistas, autovías y caminos rurales no se cuentan como viario barrible.
Sensibilidad: semianchuras ×0,67, ×1 y ×1,5.
"""
import json
import math
from pathlib import Path

import numpy as np
from affine import Affine
from pyproj import Transformer
from rasterio.features import geometry_mask
from shapely.geometry import LineString, Polygon, MultiPolygon, shape, mapping
from shapely.ops import transform, unary_union

B = Path(__file__).resolve().parents[1]
D, C = B / "datos", B / "cache"
to3857 = Transformer.from_crs(4326, 3857, always_xy=True).transform
meta = json.load(open(C / "chm_prat_meta.json"))
tr = Affine(*meta["transform"])
chm = np.load(C / "chm_prat.npy")
h, w = chm.shape
lat_c = math.degrees(math.atan(math.sinh((tr.f + tr.e * h / 2) / 6378137)))
k = math.cos(math.radians(lat_c))           # escala Mercator: 1 m real = 1/k m Mercator
px_m2 = abs(tr.a * tr.e) * k ** 2

lim = transform(to3857, shape(json.load(open(D / "limite_municipal.geojson"))["features"][0]["geometry"]))
zonas = {f["properties"]["zona"]: transform(to3857, shape(f["geometry"])) for f in json.load(open(D / "zonas_osm.geojson"))["features"]}


def mask(geom):
    if geom.is_empty:
        return np.zeros((h, w), bool)
    return ~geometry_mask([mapping(geom)], (h, w), tr)


def ring(coords):
    return [to3857(p["lon"], p["lat"]) for p in coords]


def bosques():
    agujas, otros = [], []
    for e in json.load(open(D / "osm_bosques.json"))["elements"]:
        t = e.get("tags", {})
        polys = []
        if e["type"] == "way" and len(e.get("geometry", [])) >= 4:
            polys.append(Polygon(ring(e["geometry"])))
        elif e["type"] == "relation":
            outers = [Polygon(ring(m["geometry"])) for m in e.get("members", []) if m.get("role") == "outer" and len(m.get("geometry", [])) >= 4]
            inners = [Polygon(ring(m["geometry"])) for m in e.get("members", []) if m.get("role") == "inner" and len(m.get("geometry", [])) >= 4]
            if outers:
                polys.append(unary_union([p.buffer(0) for p in outers]).difference(unary_union([p.buffer(0) for p in inners]) if inners else Polygon()))
        for p in polys:
            (agujas if t.get("leaf_type") == "needleleaved" else otros).append(p.buffer(0))
    return unary_union(agujas) if agujas else Polygon(), unary_union(otros) if otros else Polygon()


# Semianchura (m reales) desde el eje: SUPUESTO de calle con aceras; no hay anchuras medidas en OSM para la mayoría de vías.
SEMI = {"primary": 10, "primary_link": 6, "secondary": 9, "secondary_link": 6, "tertiary": 8, "tertiary_link": 5,
        "unclassified": 6, "residential": 6, "living_street": 5, "pedestrian": 5, "service": 3.5,
        "footway": 2.5, "cycleway": 2.5, "steps": 2}


def viario(factor):
    geoms = []
    for e in json.load(open(D / "osm_viales.json"))["elements"]:
        hw = e.get("tags", {}).get("highway")
        if hw in SEMI and len(e.get("geometry", [])) >= 2:
            ln = LineString(ring(e["geometry"]))
            geoms.append(ln.buffer(SEMI[hw] * factor / k, cap_style=2))
    return unary_union(geoms).intersection(lim).difference(zonas["aeropuerto"])


agujas, otros_b = bosques()
agujas, otros_b = agujas.intersection(lim), otros_b.intersection(lim).difference(agujas)
m_lim, m_urb, m_aer = mask(lim), mask(zonas["urbano"]), mask(zonas["aeropuerto"])
m_agu, m_bos = mask(agujas), mask(otros_b)
parques = []
for f in ("osm_usos.json", "osm_usos_rel.json"):
    for e in json.load(open(D / f))["elements"]:
        if e.get("tags", {}).get("leisure") == "park" and e["type"] == "way" and len(e.get("geometry", [])) >= 4:
            parques.append(Polygon(ring(e["geometry"])).buffer(0))
m_par = mask(unary_union(parques).intersection(lim)) if parques else np.zeros((h, w), bool)

res = {"fuente": "CHM Meta/WRI 1 m (CC BY 4.0) + OpenStreetMap (ODbL), consulta Overpass 22-11-2026",
       "pixel_m2_real": round(px_m2, 4), "semianchura_m_supuesto": SEMI,
       "bosques_osm": {"aciculifolio_ha_poligono": round(agujas.area * k * k / 1e4, 2), "otro_ha_poligono": round(otros_b.area * k * k / 1e4, 2)},
       "por_factor": {}}
pts = []
for e in json.load(open(D / "osm_arboles.json"))["elements"]:
    if e["type"] == "node":
        x, y = to3857(e["lon"], e["lat"])
        c, r = ~tr * (x, y)
        if 0 <= int(r) < h and 0 <= int(c) < w:
            pts.append((int(r), int(c)))
pr, pc = np.array([p[0] for p in pts]), np.array([p[1] for p in pts])
for factor in (0.67, 1.0, 1.5):
    m_via = mask(viario(factor)) & ~m_agu & ~m_bos
    cats = {"bosque_aciculifolio": m_agu & m_lim, "bosque_otro": m_bos & m_lim, "viario": m_via,
            "parque": m_par & m_lim & ~m_via & ~m_agu & ~m_bos,
            "otro_urbano": m_urb & ~m_via & ~m_par & ~m_agu & ~m_bos,
            "aeropuerto": m_aer & ~m_agu & ~m_bos}
    usado = np.zeros((h, w), bool)
    for v in cats.values():
        usado |= v
    cats["otro_resto"] = m_lim & ~usado
    out = {}
    for thr in (2, 3, 5):
        out[f"copa_{thr}m_ha"] = {c: float((m & (chm >= thr)).sum()) * px_m2 / 1e4 for c, m in cats.items()}
    out["arboles_osm_por_categoria"] = {c: int(m[pr, pc].sum()) for c, m in cats.items()}
    out["area_categoria_ha"] = {c: float(m.sum()) * px_m2 / 1e4 for c, m in cats.items()}
    res["por_factor"][str(factor)] = out
    print(factor, {c: round(v, 1) for c, v in out["copa_3m_ha"].items()}, out["arboles_osm_por_categoria"])
(D / "copa_separada.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
