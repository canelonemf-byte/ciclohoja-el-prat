"""Crea arbolado/arbolado.sqlite a partir de schema.sql y carga árboles OSM y plantaciones anuales."""
import csv
import sqlite3
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]
A = R / "arbolado"


def cargar(destino=A / "arbolado.sqlite"):
    destino = Path(destino)
    if str(destino) != ":memory:" and destino.exists():
        destino.unlink()
    con = sqlite3.connect(str(destino))
    con.executescript((R / "schema.sql").read_text(encoding="utf-8"))
    hoja = {"deciduous": "caduca", "evergreen": "perenne", "semi_deciduous": "semiperenne"}
    with open(A / "datos" / "osm_arboles.csv", encoding="utf-8") as f:
        filas = [(r["id"], r["especie"], float(r["lon"]), float(r["lat"]), r["fecha_plantacion"],
                  hoja.get(r["leaf_cycle"], ""), r["zona"], "OpenStreetMap (ODbL), consulta Overpass 22-11-2026")
                 for r in csv.DictReader(f)]
    con.executemany("INSERT INTO arbol (id, especie, lon, lat, fecha_plantacion, hoja, zona, fuente) VALUES (?,?,?,?,?,?,?,?)", filas)
    with open(A / "datos" / "plantaciones_por_ano.csv", encoding="utf-8") as f:
        pl = [(int(r["ano"]), int(r["arboles_plantados"]) if r["arboles_plantados"] else None, r["tipo_dato"], r["detalle"], r["fuente_url"])
              for r in csv.DictReader(f)]
    con.executemany("INSERT INTO plantacion_anual VALUES (?,?,?,?,?)", pl)
    con.commit()
    return con


if __name__ == "__main__":
    c = cargar(sys.argv[1] if len(sys.argv) > 1 else A / "arbolado.sqlite")
    print(c.execute("SELECT * FROM v_arbol_resumen").fetchall())
    print(c.execute("SELECT ano, arboles_plantados, tipo_dato FROM plantacion_anual ORDER BY ano").fetchall())
