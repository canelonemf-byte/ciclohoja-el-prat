"""Superficie de copa arbórea en El Prat con ESA WorldCover 10 m (v100 2020 y v200 2021; CC BY 4.0).

Clase 10 = 'Tree cover'. Zonas: aeropuerto (OSM aeroway=aerodrome), urbano (OSM landuse residential/commercial/
retail/industrial + leisure=park) y resto (Delta agrícola, playas, espacios naturales). Lee el COG por HTTP (ventana).
"""
import json
from pathlib import Path

import numpy as np
import rasterio
from rasterio.features import geometry_mask
from rasterio.windows import from_bounds
from pyproj import Geod
from shapely.geometry import shape, Polygon, LineString, mapping
from shapely.ops import unary_union, polygonize, linemerge

B = Path(__file__).resolve().parents[1]
D = B / "datos"
URLS = {
    "worldcover_2021_v200": "/vsicurl/https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N39E000_Map.tif",
    "worldcover_2020_v100": "/vsicurl/https://esa-worldcover.s3.eu-central-1.amazonaws.com/v100/2020/map/ESA_WorldCover_10m_2020_v100_N39E000_Map.tif",
}
CLASES = {10: "arbolado", 20: "matorral", 30: "pastizal", 40: "cultivos", 50: "construido", 60: "suelo_desnudo",
          70: "nieve_hielo", 80: "agua", 90: "humedal_herbaceo", 95: "manglar", 100: "musgo_liquen"}

limite = shape(json.load(open(D / "limite_municipal.geojson"))["features"][0]["geometry"])


def poligonos_osm(elems, pred):
    out = []
    for e in elems:
        t = e.get("tags", {})
        if not pred(t):
            continue
        if e["type"] == "way" and len(e.get("geometry", [])) >= 4:
            c = [(p["lon"], p["lat"]) for p in e["geometry"]]
            if c[0] == c[-1]:
                out.append(Polygon(c).buffer(0))
        elif e["type"] == "relation":
            ls = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e.get("members", [])
                  if m["type"] == "way" and m.get("role") == "outer" and m.get("geometry")]
            out += [p.buffer(0) for p in polygonize(linemerge(ls))]
    return unary_union(out).intersection(limite) if out else Polygon()


usos = json.load(open(D / "osm_usos.json"))["elements"]
aeropuerto = poligonos_osm(usos, lambda t: t.get("aeroway") == "aerodrome")
urbano = poligonos_osm(usos, lambda t: t.get("landuse") in ("residential", "commercial", "retail", "industrial")
                       or t.get("leisure") == "park").difference(aeropuerto)
resto = limite.difference(aeropuerto).difference(urbano)
zonas = {"aeropuerto": aeropuerto, "urbano": urbano, "resto": resto}
(D / "zonas_osm.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": [
    {"type": "Feature", "properties": {"zona": k}, "geometry": mapping(g)} for k, g in zonas.items()]}), encoding="utf-8")

geod = Geod(ellps="WGS84")
res = {}
for nombre, url in URLS.items():
    with rasterio.open(url) as src:
        win = from_bounds(*limite.buffer(0.002).bounds, transform=src.transform).round_offsets().round_lengths()
        arr = src.read(1, window=win)
        tr = src.window_transform(win)
    h, w = arr.shape
    # área por píxel (m2) por fila, geodésica
    lat_top = [tr.f + tr.e * i for i in range(h + 1)]
    lon0, lon1 = tr.c, tr.c + tr.a
    area_fila = np.array([abs(geod.polygon_area_perimeter([lon0, lon1, lon1, lon0], [lat_top[i], lat_top[i], lat_top[i + 1], lat_top[i + 1]])[0]) for i in range(h)])
    A = np.repeat(area_fila[:, None], w, axis=1)
    out = {"pixel_m2_medio": round(float(area_fila.mean()), 2), "zonas": {}}
    for zn, g in {"municipio": limite, **zonas}.items():
        m = ~geometry_mask([mapping(g)], (h, w), tr, all_touched=False)
        tot = float(A[m].sum()) / 1e4
        clases = {CLASES.get(int(c), str(c)): round(float(A[m & (arr == c)].sum()) / 1e4, 1) for c in np.unique(arr[m])}
        out["zonas"][zn] = {"area_ha": round(tot, 1), "arbolado_ha": clases.get("arbolado", 0.0),
                            "arbolado_pct": round(100 * clases.get("arbolado", 0.0) / tot, 2) if tot else 0.0, "clases_ha": clases}
    res[nombre] = out
    if nombre == "worldcover_2021_v200":
        np.save(D / "wc2021_ventana.npy", arr)
        json.dump({"transform": list(tr)[:6], "shape": [h, w]}, open(D / "wc2021_ventana_meta.json", "w"))
(D / "copa_worldcover.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
for k, v in res.items():
    print(k, {z: (x["area_ha"], x["arbolado_ha"], x["arbolado_pct"]) for z, x in v["zonas"].items()})
