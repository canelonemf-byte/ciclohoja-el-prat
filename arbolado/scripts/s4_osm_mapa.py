"""Exporta los árboles de OSM (ODbL) a CSV con su zona y dibuja el mapa de copa (CHM ≥ 3 m) + límites."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape, Point
from shapely.prepared import prep

B = Path(__file__).resolve().parents[1]
D, C = B / "datos", B / "cache"
lim = shape(json.load(open(D / "limite_municipal.geojson"))["features"][0]["geometry"])
zonas = {f["properties"]["zona"]: shape(f["geometry"]) for f in json.load(open(D / "zonas_osm.geojson"))["features"]}
pz = {k: prep(g) for k, g in zonas.items()}
els = json.load(open(D / "osm_arboles.json"))["elements"]
filas, cnt = [], {}
for e in els:
    if e["type"] != "node":
        continue
    p = Point(e["lon"], e["lat"])
    z = next((k for k, g in pz.items() if g.contains(p)), "fuera_limite")
    t = e.get("tags", {})
    filas.append([f"osm_node_{e['id']}", t.get("species", "") or t.get("genus", ""), round(e["lon"], 7), round(e["lat"], 7),
                  t.get("start_date", ""), t.get("leaf_type", ""), t.get("leaf_cycle", ""), z])
    cnt[z] = cnt.get(z, 0) + 1
with open(D / "osm_arboles.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "especie", "lon", "lat", "fecha_plantacion", "leaf_type", "leaf_cycle", "zona"])
    w.writerows(filas)
filas_rows = sum(1 for e in els if e["type"] == "way")
json.dump({"nodos_arbol": len(filas), "por_zona": cnt, "tree_row_ways": filas_rows,
           "con_especie": sum(1 for r in filas if r[1]), "con_fecha": sum(1 for r in filas if r[4])},
          open(D / "osm_resumen.json", "w"), ensure_ascii=False, indent=2)
print(cnt, len(filas))

# mapa
meta = json.load(open(C / "chm_prat_meta.json"))
chm = np.load(C / "chm_prat.npy")
a, b, c, d, e_, f_ = meta["transform"]
h, w = meta["shape"]
step = 4
hh, ww = (h // step) * step, (w // step) * step
img = (chm[:hh, :ww] >= 3).reshape(hh // step, step, ww // step, step).any(axis=(1, 3))  # máximo por bloque: no se pierden copas pequeñas
to4326 = Transformer.from_crs(3857, 4326, always_xy=True).transform
x0, y0 = to4326(c, f_)
x1, y1 = to4326(c + a * ww, f_ + e_ * hh)
fig, ax = plt.subplots(figsize=(10, 9), dpi=150)
ax.imshow(np.where(img, 1.0, np.nan), extent=[x0, x1, y1, y0], cmap="Greens", vmin=0, vmax=1.2, interpolation="nearest")
for k, col in (("urbano", "tab:orange"), ("aeropuerto", "tab:gray")):
    g = zonas[k]
    for poly in getattr(g, "geoms", [g]):
        xs, ys = poly.exterior.xy
        ax.plot(xs, ys, color=col, lw=0.6)
for poly in getattr(lim, "geoms", [lim]):
    xs, ys = poly.exterior.xy
    ax.plot(xs, ys, color="black", lw=1.2)
ax.set_title("El Prat de Llobregat · copa arbórea (altura ≥ 3 m)\nMeta/WRI CHM 1 m (CC BY 4.0) · límites y usos © OpenStreetMap (ODbL)", fontsize=9)
ax.set_xlabel("longitud"); ax.set_ylabel("latitud")
ax.set_xlim(lim.bounds[0] - 0.003, lim.bounds[2] + 0.003); ax.set_ylim(lim.bounds[1] - 0.003, lim.bounds[3] + 0.003)
ax.text(0.01, 0.01, "Negro: término municipal · Naranja: zona urbana OSM · Gris: aeropuerto\nCicloHOJA · propuesta ciudadana de Lázaro López Paz (+IA). No es un documento municipal.",
        transform=ax.transAxes, fontsize=7, va="bottom")
fig.tight_layout()
fig.savefig(B / "mapa_copa.png")
print("mapa ok")
