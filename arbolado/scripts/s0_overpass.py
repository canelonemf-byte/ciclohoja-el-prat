"""Descarga de OpenStreetMap (ODbL) vía Overpass para El Prat (relación 345761).
Uso: python3 scripts/s0_overpass.py bosques|viales
"""
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "datos"
AREA = "area(3600345761)->.a;"
Q = {
    "bosques": AREA + '(way["natural"="wood"](area.a);relation["natural"="wood"](area.a);'
               'way["landuse"="forest"](area.a);relation["landuse"="forest"](area.a););out geom;',
    "viales": AREA + 'way["highway"~"^(motorway|trunk|primary|secondary|tertiary|unclassified|residential|living_street|'
              'pedestrian|service|footway|cycleway|path|steps|track|motorway_link|trunk_link|primary_link|secondary_link|tertiary_link)$"](area.a);out geom tags;',
}
EP = ["https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter",
      "https://maps.mail.ru/osm/tools/overpass/api/interpreter"]
nombre = sys.argv[1]
data = urllib.parse.urlencode({"data": "[out:json][timeout:180];" + Q[nombre]}).encode()
for ep in EP:
    try:
        req = urllib.request.Request(ep, data=data, headers={"User-Agent": "CicloHOJA-propuesta-ciudadana/1.2 (investigacion local)",
                                                             "Accept": "application/json"})
        body = urllib.request.urlopen(req, timeout=240).read()
        if body.lstrip().startswith(b"{"):
            (D / f"osm_{nombre}.json").write_bytes(body)
            print(nombre, "ok", ep, len(body))
            break
        print("no json", ep, body[:80])
    except Exception as e:
        print("fallo", ep, e)
    time.sleep(5)
