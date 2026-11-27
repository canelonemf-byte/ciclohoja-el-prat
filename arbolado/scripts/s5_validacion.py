"""Valida el CHM contra los árboles de OSM: % de puntos OSM con altura de dosel ≥ umbral en un radio de 3 píxeles (~2,7 m)."""
import csv
import json
from pathlib import Path

import numpy as np
from pyproj import Transformer
from scipy import ndimage

B = Path(__file__).resolve().parents[1]
D, C = B / "datos", B / "cache"
meta = json.load(open(C / "chm_prat_meta.json"))
chm = np.load(C / "chm_prat.npy")
a, _, c, _, e, f = meta["transform"]
to3857 = Transformer.from_crs(4326, 3857, always_xy=True).transform
mx = ndimage.maximum_filter(chm, size=7)
out = {}
rows = list(csv.DictReader(open(D / "osm_arboles.csv", encoding="utf-8")))
for zona in ("urbano", "resto"):
    hs = []
    for r in rows:
        if r["zona"] != zona:
            continue
        x, y = to3857(float(r["lon"]), float(r["lat"]))
        col, fil = int((x - c) / a), int((y - f) / e)
        if 0 <= fil < chm.shape[0] and 0 <= col < chm.shape[1]:
            hs.append(int(mx[fil, col]))
    hs = np.array(hs)
    out[zona] = {"n": int(hs.size), **{f"pct_ge_{t}m": round(100 * float((hs >= t).mean()), 1) for t in (2, 3, 5)},
                 "altura_mediana_m": float(np.median(hs)) if hs.size else 0.0}
(D / "validacion_chm_osm.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(out)
