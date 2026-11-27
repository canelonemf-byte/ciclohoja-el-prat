"""Copa arbórea a 1 m con el mapa de altura de dosel de Meta/WRI (Tolan et al. 2024, RSE 300:113888; CC BY 4.0).

- Superficie de copa por umbral de altura (2, 3 y 5 m) y por zona (urbano / aeropuerto / resto).
- Detección EXPERIMENTAL de copas: máximos locales sobre el CHM suavizado (no validada con inventario).
Tiles quadkey 120222232 y 120222233 (EPSG:3857, ~1,19 m Mercator ≈ 0,90 m reales a 41,3° N).
"""
import csv
import json
import math
from pathlib import Path

import numpy as np
import rasterio
from rasterio.features import geometry_mask
from rasterio.merge import merge
from pyproj import Transformer
from scipy import ndimage
from shapely.geometry import shape, mapping
from shapely.ops import transform

B = Path(__file__).resolve().parents[1]
D, C = B / "datos", B / "cache"
to3857 = Transformer.from_crs(4326, 3857, always_xy=True).transform
to4326 = Transformer.from_crs(3857, 4326, always_xy=True).transform
lim = shape(json.load(open(D / "limite_municipal.geojson"))["features"][0]["geometry"])
zonas = {f["properties"]["zona"]: shape(f["geometry"]) for f in json.load(open(D / "zonas_osm.geojson"))["features"]}
lim_m = transform(to3857, lim)
srcs = [rasterio.open(C / f"{q}.tif") for q in ("120222232", "120222233")]
arr, tr = merge(srcs, bounds=lim_m.buffer(200).bounds)
chm = arr[0].astype(np.float32)
h, w = chm.shape
lat_c = math.degrees(math.atan(math.sinh(((tr.f + tr.e * h / 2)) / 6378137)))
px_m2 = abs(tr.a * tr.e) * math.cos(math.radians(lat_c)) ** 2  # área real por píxel
masks = {"municipio": ~geometry_mask([mapping(lim_m)], (h, w), tr)}
for z, g in zonas.items():
    masks[z] = ~geometry_mask([mapping(transform(to3857, g))], (h, w), tr) if not g.is_empty else np.zeros((h, w), bool)
res = {"pixel_m2_real": round(px_m2, 4), "latitud_central": round(lat_c, 4), "umbrales_m": {}}
for thr in (2, 3, 5):
    res["umbrales_m"][str(thr)] = {z: round(float((m & (chm >= thr)).sum()) * px_m2 / 1e4, 1) for z, m in masks.items()}
res["area_zona_ha"] = {z: round(float(m.sum()) * px_m2 / 1e4, 1) for z, m in masks.items()}

# --- detección experimental de copas (máximos locales)
sm = ndimage.gaussian_filter(chm, sigma=1.5)
mx = ndimage.maximum_filter(sm, size=7)  # ventana ~6 m
picos = (sm == mx) & (sm >= 5.0) & masks["municipio"]
lab, n = ndimage.label(picos)
cent = ndimage.center_of_mass(picos, lab, range(1, n + 1)) if n else []
filas = []
zgrid = {z: m for z, m in masks.items() if z != "municipio"}
for (r, c) in cent:
    ri, ci = int(round(r)), int(round(c))
    x, y = tr * (ci + 0.5, ri + 0.5)
    lon, lat = to4326(x, y)
    zona = next((z for z, m in zgrid.items() if m[ri, ci]), "")
    filas.append((round(lon, 6), round(lat, 6), int(chm[ri, ci]), zona))
with open(D / "copas_detectadas_chm.csv", "w", newline="", encoding="utf-8") as f:
    wtr = csv.writer(f)
    wtr.writerow(["lon", "lat", "altura_m", "zona"])
    wtr.writerows(filas)
cnt = {}
for *_, z in filas:
    cnt[z] = cnt.get(z, 0) + 1
res["copas_detectadas_experimental"] = {"total": len(filas), "por_zona": cnt, "metodo": "máximos locales, gauss σ=1,5 px, ventana 7 px, altura ≥ 5 m"}
(D / "copa_chm_meta.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
np.save(C / "chm_prat.npy", chm.astype(np.uint8))
json.dump({"transform": list(tr)[:6], "shape": [h, w]}, open(C / "chm_prat_meta.json", "w"))
print(json.dumps(res, ensure_ascii=False))
