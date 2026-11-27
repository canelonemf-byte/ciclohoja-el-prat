"""Hoja caída y recogible en El Prat — v1.2c (revisión 22-11-2026).

Cambios frente a v1.2b (revisiones externas «Oráculo Mesoscópico» y «AGs-Core Supervisor», verificadas una a una):
  * Escenarios de copa SEPARADOS (no se mezclan estimadores en un único rango).
  * Se elimina la corrección «copa / 0,229»: la tasa de puntos OSM con dosel >= 3 m no es un factor de área y no hay
    fuente que lo justifique.
  * La fracción recogible f se aplica SOLO a la copa sobre viario (calles y aceras), no a parques, patios ni bosques.
  * Bosques OSM (incluye los pinares litorales) separados: no recogibles.
  * Sin redondeo intermedio: se redondea solo al escribir.
  * Monte Carlo con semilla fija: media, P5, P50, P95 y P(masa > equilibrio) por escenario.

Fórmula: hoja_seca = copa (ha) × caída (t/ha/año); hoja_fresca = seca / (1 − H) (H en base húmeda); recogible = fresca × f.
Coeficientes (citados en informe.md):
  caída hoja urbana 1,2–4,0 t/ha de copa (120–400 g/m², Hill et al. 2022, Urban Ecosyst. 25:1097, PMC8872876;
      cestas bajo copa, muestras secadas al aire). Sensibilidad: techo 5,626 t/ha (Bernal et al. 2003, J. Environ. Qual.
      32:191, ribera mediterránea, 68 % plátano).
  pinar Pinus pinea 1,21–2,13 t/ha de acícula (Berg et al. 1999, Ann. For. Sci. 56:625; Santa Regina 2001, Forestry 74:347).
  H 0,234 (plátano tras recogida, Mudryk et al. 2021, Energies 14:818) – 0,469 (máximo al caer, Pňakovič y Dzurenda 2015).
  f 0,5 / 0,7 / 0,9: SUPUESTO (a medir en el piloto).
Distribuciones (SUPUESTO; solo hay intervalos): triangular con moda en el punto medio; sensibilidad uniforme.
"""
import json
import sys
from pathlib import Path

import numpy as np

B = Path(__file__).resolve().parents[1]
D = B / "datos"
ROOT = B.parent
sys.path.insert(0, str(ROOT))
import modelo as M  # noqa: E402

SEMILLA, N = 20261122, 1_000_000
CAIDA = (1.20, 2.60, 4.00)          # t/ha copa/año (mín, moda, máx)
CAIDA_BERNAL = 5.626
PINEA = (1.21, 2.13)
H = (0.234, (0.234 + 0.469) / 2, 0.469)
F = (0.5, 0.7, 0.9)

sep = json.load(open(D / "copa_separada.json"))
osm = json.load(open(D / "osm_resumen.json"))
pf = sep["por_factor"]
ESCENARIOS = {
    "viario_chm3m": {"copa_ha": pf["1.0"]["copa_3m_ha"]["viario"], "desc": "copa CHM >= 3 m sobre viario (semianchura ×1)"},
    "viario_chm3m_franja_estrecha": {"copa_ha": pf["0.67"]["copa_3m_ha"]["viario"], "desc": "idem, semianchura ×0,67"},
    "viario_chm3m_franja_ancha": {"copa_ha": pf["1.5"]["copa_3m_ha"]["viario"], "desc": "idem, semianchura ×1,5"},
    "viario_chm2m": {"copa_ha": pf["1.0"]["copa_2m_ha"]["viario"], "desc": "copa CHM >= 2 m sobre viario (incluye árboles jóvenes y arbustos altos)"},
    "viario_chm2m_franja_ancha": {"copa_ha": pf["1.5"]["copa_2m_ha"]["viario"], "desc": "CHM >= 2 m, semianchura ×1,5 (cota alta de copa)"},
}

cfg = M.cargar(ROOT / "inputs.yaml")
fijo = M.costes(cfg, M.v(cfg, "masa_base_t"), modo_personal="oportunidad")["fijo"]
UMBRALES = {}
for ce in (95.0, 32.74, 0.0):
    for lect in ("A", "B"):
        ing_t = M.ingresos_lectura(cfg, 1.0, lect, coste_evitado=ce)["total"]
        UMBRALES[f"modelo_original_{lect}_ce{ce:g}"] = M.equilibrio(cfg, ing_t, fijo)
    for tar, et in ((None, "ecoparc51.4"), (32.74, "amb32.74")):
        UMBRALES[f"hoja_compost_{et}_ce{ce:g}"] = M.equilibrio_hoja(cfg, coste_evitado=ce, tarifa=tar)


def masa(copa, lit, h, f):
    return copa * lit / (1 - h) * f


def mc(copa, dist, techo_caida=CAIDA[2]):
    rng = np.random.default_rng(SEMILLA)
    if dist == "triangular":
        lit = rng.triangular(CAIDA[0], (CAIDA[0] + techo_caida) / 2, techo_caida, N)
        h = rng.triangular(H[0], H[1], H[2], N)
    else:
        lit = rng.uniform(CAIDA[0], techo_caida, N)
        h = rng.uniform(H[0], H[2], N)
    f = rng.triangular(F[0], F[1], F[2], N)
    x = masa(copa, lit, h, f)
    out = {"n": N, "semilla": SEMILLA, "media": float(x.mean()), "P5": float(np.percentile(x, 5)),
           "P50": float(np.percentile(x, 50)), "P95": float(np.percentile(x, 95))}
    out["P_mayor_que_equilibrio"] = {k: (float((x > u).mean()) if np.isfinite(u) else 0.0) for k, u in UMBRALES.items()}
    out["P_mayor_300t"] = float((x > 300).mean())
    return out


res = {"version": "1.2c", "coeficientes": {"caida_t_ha": CAIDA, "caida_techo_bernal_t_ha": CAIDA_BERNAL, "pinea_t_ha": PINEA,
                                           "humedad_base_humeda": H, "f_recogible_supuesto": F},
       "umbrales_equilibrio_t": {k: (u if np.isfinite(u) else "sin equilibrio") for k, u in UMBRALES.items()},
       "nota_umbrales": "Escenario BASE: coste incremental de personal = 0 (D1). Con personal valorado el equilibrio sube (ver resultados.json).",
       "escenarios_recogible": {}}
for nombre, e in ESCENARIOS.items():
    c = e["copa_ha"]
    res["escenarios_recogible"][nombre] = {
        "descripcion": e["desc"], "copa_ha": c,
        "extremos_combinados_t": {"minimo": masa(c, CAIDA[0], H[0], F[0]), "puntos_medios": masa(c, CAIDA[1], H[1], F[1]),
                                  "maximo": masa(c, CAIDA[2], H[2], F[2])},
        "mc_triangular": mc(c, "triangular"), "mc_uniforme": mc(c, "uniforme"),
        "mc_triangular_techo_bernal": mc(c, "triangular", CAIDA_BERNAL)}

# Escenario independiente por árbol con recogidas reales de otras ciudades (E3 de otro lugar; NO es El Prat):
#   Vitoria-Gasteiz: 370 t (campaña 2023-24, nota municipal 13-2-2024) y 750 t (2025, Europa Press 20-11-2026);
#   ~41.000 árboles en alcorque sobre pavimento (Europa Press 23-10-2026) -> 9,0–18,3 kg/árbol de alcorque.
#   Madrid: 4.076 t (campaña 2023-24, Madridiario 7-11-2024) / «cerca de 300.000 árboles en sus calles»
#   (diario.madrid.es 24-11-2022; otro año, aproximado) -> ~13,6 kg/árbol (cifra exacta de árboles PENDIENTE).
KG_ARBOL = (370000 / 41000, 750000 / 41000)
N_VIARIO = {"ratio_directrius_9_hab": 64599 / 9, "osm_en_viario": pf["1.0"]["arboles_osm_por_categoria"]["viario"]}


def mc_arbol(n):
    rng = np.random.default_rng(SEMILLA)
    x = n * rng.uniform(KG_ARBOL[0], KG_ARBOL[1], N) / 1000
    out = {"n": N, "semilla": SEMILLA, "media": float(x.mean()), "P5": float(np.percentile(x, 5)),
           "P50": float(np.percentile(x, 50)), "P95": float(np.percentile(x, 95))}
    out["P_mayor_que_equilibrio"] = {k: (float((x > u).mean()) if np.isfinite(u) else 0.0) for k, u in UMBRALES.items()}
    out["P_mayor_300t"] = float((x > 300).mean())
    return out


res["escenarios_por_arbol_ciudades"] = {}
for nombre, n in N_VIARIO.items():
    res["escenarios_por_arbol_ciudades"][nombre] = {
        "arboles": n, "kg_por_arbol_rango": KG_ARBOL,
        "extremos_t": {"minimo": n * KG_ARBOL[0] / 1000, "maximo": n * KG_ARBOL[1] / 1000},
        "madrid_13_6_kg_t": n * 4076000 / 300000 / 1000,
        "mc_uniforme": mc_arbol(n)}

# Copa no recogible (informativa, sin f): parques, otro urbano, bosques (incl. pinares), resto.
c3 = pf["1.0"]["copa_3m_ha"]
fresco = lambda copa, lo, hi: {"bajo": copa * lo / (1 - H[0]), "alto": copa * hi / (1 - H[2])}  # noqa: E731
res["no_recogible_hoja_fresca_t"] = {
    "parque": {"copa_ha": c3["parque"], **fresco(c3["parque"], CAIDA[0], CAIDA[2])},
    "otro_urbano": {"copa_ha": c3["otro_urbano"], **fresco(c3["otro_urbano"], CAIDA[0], CAIDA[2])},
    "bosque_osm_coef_pinea": {"copa_ha": c3["bosque_aciculifolio"] + c3["bosque_otro"],
                              **fresco(c3["bosque_aciculifolio"] + c3["bosque_otro"], PINEA[0], PINEA[1])},
    "otro_resto": {"copa_ha": c3["otro_resto"], **fresco(c3["otro_resto"], CAIDA[0], CAIDA[2])},
    "nota": "Los bosques OSM (59,3 ha de copa >= 3 m) solo tienen leaf_type=needleleaved en 1,5 ha; el resto no está etiquetado (incluye pinares litorales y posibles riberas). Se usa el coeficiente de Pinus pinea como referencia, sin poder separar especies."}
res["copa_3m_por_categoria_ha"] = c3
res["arboles_osm_por_categoria"] = pf["1.0"]["arboles_osm_por_categoria"]
res["por_arbol_para_300t"] = {"arboles_urbanos_elprat_cat": 15000, "kg_fresco_por_arbol": 300000 / 15000,
                               "arboles_osm_viario": pf["1.0"]["arboles_osm_por_categoria"]["viario"],
                               "kg_fresco_por_arbol_osm_viario": 300000 / pf["1.0"]["arboles_osm_por_categoria"]["viario"]}


def redondear(o):
    if isinstance(o, float):
        return round(o, 4)
    if isinstance(o, dict):
        return {k: redondear(x) for k, x in o.items()}
    if isinstance(o, (list, tuple)):
        return [redondear(x) for x in o]
    return o


(D / "hojarasca.json").write_text(json.dumps(redondear(res), ensure_ascii=False, indent=1), encoding="utf-8")
for k, e in res["escenarios_recogible"].items():
    t = e["mc_triangular"]
    print(k, round(e["copa_ha"], 2), {x: round(t[x], 1) for x in ("media", "P5", "P50", "P95")}, "P>300", round(t["P_mayor_300t"], 4))
