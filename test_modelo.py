"""Pruebas: reproducen las cifras de la memoria v2.x y de la auditoria v1.1 de Lazaro."""
import math
import sqlite3
from pathlib import Path

import pytest

import modelo as M

CFG = M.cargar()
AQUI = Path(__file__).parent


def approx(x, y, tol=0.006):
    return abs(x - y) <= tol


def test_v2x_ingresos_51463_50():
    r = M.ingresos_v2x(CFG, 300)
    assert approx(r["astilla"], 36750.00) and approx(r["compost"], 1633.50) and approx(r["ahorro"], 13080.00)
    assert approx(r["total"], 51463.50)


def test_v2x_usa_115_por_ciento_de_masa():
    assert approx(M.v(CFG, "r_ast") + M.v(CFG, "r_comp"), 1.15)


def test_v2x_costes_y_neto_menos_18786_50():
    c = M.costes(CFG, 300)
    assert approx(c["total"], 70250.00)
    assert approx(M.ingresos_v2x(CFG, 300)["total"] - c["total"], -18786.50)


def test_ahorro_neto_43_60():
    assert approx(M.v(CFG, "coste_evitado") - M.v(CFG, "tarifa_ecoparc"), 43.60)


def test_equilibrio_v2x_todo_fijo_409_5():
    assert round(M.equilibrio_todo_fijo(CFG), 1) == 409.5


def test_equilibrio_v2x_con_variables_442_8():
    assert round(M.equilibrio_escenario(CFG, None, "documento"), 1) == 442.8


def test_lecturas_A_y_B():
    assert approx(M.ingresos_lectura(CFG, 300, "A")["total"], 50089.05)
    assert approx(M.ingresos_lectura(CFG, 300, "B")["total"], 61114.05)


def test_equilibrio_A_documento_458_8_y_ano1():
    assert round(M.equilibrio_escenario(CFG, "A", "documento"), 1) == 458.8
    a = M.ingresos_lectura(CFG, 300, "A")["total"] - M.costes(CFG, 300)["total"]
    assert approx(a, -20160.95)


def test_capex_1000_no_esta_en_menos_20160_95():
    a = M.ingresos_lectura(CFG, 300, "A")["total"] - M.costes(CFG, 300, incluir_capex_anual=True)["total"]
    assert approx(a, -21160.95)


def test_personal_documento_50250_y_seis_meses_33385_25():
    assert approx(M.personal(CFG, "documento"), 50250.00)
    assert approx(M.personal(CFG, "seis_meses_reales"), 33385.25)
    assert approx(M.personal(CFG, "documento") - M.personal(CFG, "seis_meses_reales"), 16864.75)


def test_personal_redondeos_documento():
    p = CFG["personal"]
    assert approx(0.5 * p["coordinacion"]["base_anual"], 17919.50)   # documento: 17.900
    assert approx(0.5 * p["tecnico_planta"]["base_anual"], 15851.00)  # documento: 15.850
    assert approx(M.personal(CFG, "exacto_base_anual"), 33420.25)


def test_interpolacion_grafico_530_9():
    assert round(M.interpolar_cero(CFG["grafico_turnos_extra"]["puntos"]), 1) == 530.9


def test_grafico_turnos_contradice_409_5():
    # a 420 t (> 409,5) el grafico sigue negativo (-9,5 k)
    pts = dict(CFG["grafico_turnos_extra"]["puntos"])
    assert pts[420] < 0 and 420 > M.equilibrio_todo_fijo(CFG)


def test_presupuesto_78750_y_reserva_5600():
    assert approx(M.costes(CFG, 300)["total"] + M.v(CFG, "astilladora_capex"), 78750.00)
    assert approx(84350 - 78750, 5600)


def test_sensibilidad_precio_grafico_original():
    # el grafico original de sensibilidad usa el metodo todo-fijo: 150 -> 456,0 ; 200 -> 371,6
    for p, esperado in ((150, 456.0), (200, 371.6)):
        ing = (0.7 * p + 0.45 * 12.10 + 43.6)
        assert round(70250 / ing, 1) == esperado


def test_payback_ano4_no_valido_con_documento():
    f = M.flujo(CFG, CFG["escenarios"]["crecimiento_t"], "A", "documento")
    assert f["ano_recuperacion"] == "no alcanzado"


def test_pci_formula():
    assert approx(M.pci(0.0), 18.5) and approx(M.pci(0.35), 18.5 * 0.65 - 2.447 * 0.35)
    assert approx(M.factor_humedad(CFG, 0.35), 1.0)


def test_precio_minimo_consistente():
    p = M.precio_astilla_minimo(CFG, 300, "A", "documento")
    r = M.ingresos_lectura(CFG, 300, "A", p_ast=p)["total"] - M.costes(CFG, 300)["total"]
    assert abs(r) < 1e-6


def test_equilibrio_infinito_si_margen_negativo():
    assert M.equilibrio(CFG, 10.0, 1000.0) == math.inf


def test_schema_sql_carga_y_clasifica():
    con = sqlite3.connect(":memory:")
    con.executescript((AQUI / "schema.sql").read_text(encoding="utf-8"))
    n = con.execute("SELECT COUNT(*) FROM lote WHERE es_ejemplo = 1 AND verificado = 0").fetchone()[0]
    assert n == 3
    con.execute("INSERT INTO lote (id, fecha, toneladas, humedad, impropios, es_ejemplo, verificado, origen) "
                "VALUES ('T1','2027-10-15',1.0,0.30,0.01,0,0,'prueba'),('T2','2027-10-15',1.0,0.40,0.01,0,0,'prueba'),"
                "('T3','2027-10-15',1.0,0.30,0.04,0,0,'prueba'),('T4','2027-10-15',1.0,0.30,0.025,0,0,'prueba')")
    assert con.execute("SELECT estado FROM decision WHERE id='D1'").fetchone()[0] == "decidido"
    d = dict(con.execute("SELECT id, destino FROM v_lote_destino WHERE id LIKE 'T%'").fetchall())
    assert d == {"T1": "astilla", "T2": "compost", "T3": "rechazo", "T4": "revision_manual"}
    with pytest.raises(sqlite3.IntegrityError):
        con.execute("INSERT INTO lote (id, fecha, toneladas, humedad, impropios, es_ejemplo, verificado, origen) "
                    "VALUES ('X','2027-10-15',-1,0.3,0.01,0,0,'p')")


# ---------------- escenario base v1.2 (D1: personal = coste de oportunidad, caja 0)
BASE = M.calcular(CFG)["escenario_base"]


def test_base_es_oportunidad():
    assert CFG["escenario_base"]["modo_personal"] == "oportunidad" and BASE["modo_personal"] == "oportunidad"
    assert M.costes(CFG, 300, modo_personal="oportunidad")["fijo"] == 8000.0  # seguro 5.500 + astilladora 2.500


def test_base_ano1_y_equilibrio():
    assert approx(BASE["ano1_A"], 30089.05) and approx(BASE["ano1_B"], 41114.05)
    assert BASE["equilibrio_A_t"] == 63.0 and BASE["equilibrio_B_t"] == 48.9


def test_base_casos_coste_evitado():
    c = {x["caso"]: x for x in BASE["coste_evitado_casos"]}
    assert approx(c["documento_95"]["ano1_A"], 30089.05)
    assert approx(c["contrato_amb_32_74"]["ano1_A"], 11411.05) and c["contrato_amb_32_74"]["equilibrio_A_t"] == 123.6
    assert approx(c["cero"]["ano1_A"], 1589.05) and c["cero"]["equilibrio_A_t"] == 250.3
    assert approx(c["cero"]["precio_astilla_minimo_A"], 164.19)
    assert all(x[f"viable_300t_{l}"] == "sí" for x in c.values() for l in "AB")


def test_base_flujos_recuperan_ano1():
    for k in ("flujo_plano_A", "flujo_crecimiento_A", "flujo_plano_B", "flujo_crecimiento_B"):
        assert BASE[k]["ano_recuperacion"] == 1
    assert approx(BASE["flujo_plano_A"]["filas"][-1]["acumulado"], 150445.25)


def test_vistas_oportunidad_siguen_disponibles():
    assert approx(M.personal(CFG, "documento"), 50250.0) and approx(M.personal(CFG, "seis_meses_reales"), 33385.25)


# ---------------- v1.2c: masa estimada (escenarios separados) y líneas hoja/poda
def test_masa_estimada_resultados():
    tab = {x["nivel"]: x for x in BASE["masa_estimada_recogible"]}
    assert set(tab) == set(CFG["estimacion_masa_hoja"]["escenarios_recogible_t"])
    m = CFG["estimacion_masa_hoja"]["escenarios_recogible_t"]["viario_chm3m"]["media"]
    esperado = M.ingresos_lectura(CFG, m, "A", coste_evitado=32.74)["total"] - M.costes(CFG, m, modo_personal="oportunidad")["total"]
    assert approx(tab["viario_chm3m"]["ano1_A_ce32_74"], round(esperado, 2))


def test_linea_hoja_compost_sin_astilla():
    ing = M.ingresos_hoja(CFG, 100.0, coste_evitado=95.0)
    assert ing["astilla"] == 0.0
    assert approx(ing["total"], 100 * (0.45 * 12.10 + 95.0 - 51.40))
    assert approx(M.fijo_hoja(CFG), 5500.0)            # sin astilladora; personal = 0 (D1)
    assert approx(M.equilibrio_hoja(CFG, coste_evitado=95.0), 5500 / (0.45 * 12.10 + 95 - 51.40 - 40))
    assert approx(M.equilibrio_hoja(CFG, coste_evitado=95.0, tarifa=32.74), 5500 / (0.45 * 12.10 + 95 - 32.74 - 40))
    for ce in (32.74, 0.0):
        for tar in (None, 32.74):
            assert M.equilibrio_hoja(CFG, coste_evitado=ce, tarifa=tar) == math.inf
    assert approx(M.resultado_hoja(CFG, 300.0, coste_evitado=95.0), 300 * 9.045 - 5500)


def test_poda_marginal():
    e = M.equilibrio_poda_marginal(CFG, coste_evitado=0.0, y_ast=0.7)
    assert approx(e, 2500 / (0.7 * 175 - 40))


# ---------------- arbolado/ (inventario, copa, hoja caída, plantaciones)
import csv
import importlib.util
import json as _json

ARB = AQUI / "arbolado"


def _cargar_bd():
    spec = importlib.util.spec_from_file_location("s7", ARB / "scripts" / "s7_cargar_bd.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.cargar(":memory:")


def test_bd_arbolado_carga_osm_y_plantaciones():
    con = _cargar_bd()
    n = con.execute("SELECT COUNT(*) FROM arbol").fetchone()[0]
    assert n == sum(1 for _ in open(ARB / "datos" / "osm_arboles.csv", encoding="utf-8")) - 1
    assert con.execute("SELECT arboles_plantados FROM plantacion_anual WHERE ano = 2026").fetchone()[0] == 340
    assert con.execute("SELECT arboles_plantados FROM plantacion_anual WHERE ano = 2020").fetchone()[0] is None


def _h():
    return _json.load(open(ARB / "datos" / "hojarasca.json", encoding="utf-8"))


def test_hojarasca_escenarios_separados_y_sin_factor_0229():
    h = _h()
    sep = _json.load(open(ARB / "datos" / "copa_separada.json", encoding="utf-8"))["por_factor"]
    e = h["escenarios_recogible"]
    assert abs(e["viario_chm3m"]["copa_ha"] - sep["1.0"]["copa_3m_ha"]["viario"]) < 1e-3
    assert abs(e["viario_chm2m_franja_ancha"]["copa_ha"] - sep["1.5"]["copa_2m_ha"]["viario"]) < 1e-3
    copa = _json.load(open(ARB / "datos" / "copa_chm_meta.json", encoding="utf-8"))["umbrales_m"]["3"]["urbano"]
    for d in e.values():   # ninguna copa es la corrección 22,3/0,229
        assert abs(d["copa_ha"] - copa / 0.229) > 1.0
    assert "0.229" not in (ARB / "scripts" / "s6_hojas.py").read_text(encoding="utf-8").split('"""')[2]


def test_hojarasca_sin_redondeo_intermedio_y_mc_coherente():
    h = _h()
    co = h["coeficientes"]
    for d in h["escenarios_recogible"].values():
        c = d["copa_ha"]
        ex = d["extremos_combinados_t"]
        assert abs(ex["minimo"] - c * co["caida_t_ha"][0] / (1 - co["humedad_base_humeda"][0]) * co["f_recogible_supuesto"][0]) < 1e-3
        for k in ("mc_triangular", "mc_uniforme", "mc_triangular_techo_bernal"):
            mc = d[k]
            assert mc["semilla"] == 20261122 and mc["n"] == 1_000_000
            assert ex["minimo"] <= mc["P5"] < mc["P50"] < mc["P95"]
            assert all(0.0 <= p <= 1.0 for p in mc["P_mayor_que_equilibrio"].values())
        assert d["mc_triangular"]["P95"] < ex["maximo"]          # el producto de extremos no es un P95


def test_mc_reproducible_con_semilla():
    import numpy as np
    h = _h()
    d = h["escenarios_recogible"]["viario_chm3m"]
    co = h["coeficientes"]
    rng = np.random.default_rng(20261122)
    lit = rng.triangular(1.2, 2.6, 4.0, 1_000_000)
    hh = rng.triangular(0.234, 0.3515, 0.469, 1_000_000)
    f = rng.triangular(0.5, 0.7, 0.9, 1_000_000)
    x = d["copa_ha"] * lit / (1 - hh) * f
    assert abs(float(x.mean()) - d["mc_triangular"]["media"]) < 0.01
    assert co["caida_t_ha"][2] == 4.0


def test_categorias_copa_suman_municipio():
    sep = _json.load(open(ARB / "datos" / "copa_separada.json", encoding="utf-8"))["por_factor"]["1.0"]
    tot = _json.load(open(ARB / "datos" / "copa_chm_meta.json", encoding="utf-8"))["umbrales_m"]["3"]["municipio"]
    assert abs(sum(sep["copa_3m_ha"].values()) - tot) < 0.5
    assert sum(sep["arboles_osm_por_categoria"].values()) == 19575


def test_inputs_coinciden_con_hojarasca():
    h = _h()
    ein = CFG["estimacion_masa_hoja"]["escenarios_recogible_t"]
    for k, d in h["escenarios_recogible"].items():
        assert ein[k]["media"] == round(d["mc_triangular"]["media"], 1)
        assert ein[k]["p95"] == round(d["mc_triangular"]["P95"], 1)


def test_build_docs_cita_impuesto_catalan_2026():
    txt = (AQUI / "build_docs.py").read_text(encoding="utf-8")
    assert "3/2026" in txt and "75" in txt and "100" in txt


def test_copa_chm_coherente():
    c = _json.load(open(ARB / "datos" / "copa_chm_meta.json", encoding="utf-8"))
    u = c["umbrales_m"]
    assert u["2"]["municipio"] >= u["3"]["municipio"] >= u["5"]["municipio"] > 0
    z = u["3"]
    assert abs(z["urbano"] + z["aeropuerto"] + z["resto"] - z["municipio"]) < 1.0


def test_informe_arbolado_esquema_sin_nulos():
    import json as _j
    from pathlib import Path as _P
    d = _j.loads((_P(__file__).parent / "arbolado" / "informe.json").read_text(encoding="utf-8"))
    for k in ["meta", "objetivo", "datos_clave", "tareas", "riesgos", "decisiones", "proximo_paso"]:
        assert k in d

    def chk(o):
        assert o is not None
        for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else []):
            chk(v)
    chk(d)
    assert "Lázaro López Paz" in d["meta"]["autor"] and d["meta"]["orcid"] == "0000-0001-8601-1963"
    txt = _j.dumps(d, ensure_ascii=False)
    for prohibido in ["Documento Oficial", "iniciativa municipal"]:
        assert prohibido not in txt
    ids = {f["id"] for f in d["fuentes"]}
    assert all(p["fuente"] in ids for p in d["datos_clave"]["precios"])
    assert d["datos_clave"]["arboles_osm"]["nodos_arbol"] == 19575
