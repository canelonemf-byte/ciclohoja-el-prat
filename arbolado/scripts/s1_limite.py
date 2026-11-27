"""Construye el límite municipal de El Prat (OSM relación 345761, INE 08169) como GeoJSON y calcula su área."""
import json
from pathlib import Path
from shapely.geometry import LineString, Polygon, MultiPolygon, mapping
from shapely.ops import linemerge, polygonize, unary_union, transform
from pyproj import Transformer

D = Path(__file__).resolve().parents[1] / "datos"
rel = json.load(open(D / "osm_limite.json"))["elements"][0]
lines = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in rel["members"]
         if m["type"] == "way" and m.get("role") in ("outer", "")]
polys = list(polygonize(linemerge(lines)))
geom = unary_union(polys)
to_utm = Transformer.from_crs(4326, 25831, always_xy=True).transform
area_ha = transform(to_utm, geom).area / 1e4
fc = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {
    "nombre": "el Prat de Llobregat", "ine": "08169", "fuente": "OpenStreetMap relación 345761 (ODbL)", "area_ha": round(area_ha, 1)},
    "geometry": mapping(geom)}]}
(D / "limite_municipal.geojson").write_text(json.dumps(fc), encoding="utf-8")
print("poligonos", len(polys), "area_ha", round(area_ha, 1), "bounds", geom.bounds)
