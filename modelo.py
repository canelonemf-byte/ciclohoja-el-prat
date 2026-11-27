"""CicloHOJA El Prat - modelo financiero reproducible (v1.2).

Autor: Lazaro Lopez Paz, El Prat de Llobregat, Barcelona, Espana + asistencia de IA.
ORCID 0000-0001-8601-1963. Propuesta ciudadana independiente; no es un documento municipal.

Uso:  python3 modelo.py [inputs.yaml] [--json resultados.json]
Todas las cifras salen de inputs.yaml; aqui solo hay formulas.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import yaml

R = lambda x, n=2: round(x + 0.0, n)  # noqa: E731


def cargar(ruta: str | Path = Path(__file__).with_name("inputs.yaml")) -> dict:
    with open(ruta, encoding="utf-8") as f:
        return yaml.safe_load(f)


def v(cfg: dict, clave: str) -> float:
    return float(cfg["parametros"][clave]["valor"])


# ---------------------------------------------------------------- energia
def pci(h: float, pcs: float = 18.5, latente: float = 2.447) -> float:
    """PCI en base humeda (MJ/kg) segun la formula del documento: PCS(1-H) - L*H."""
    return pcs * (1 - h) - latente * h


def factor_humedad(cfg: dict, h: float) -> float:
    e = cfg["energia"]
    pcs, lat, href = (float(e[k]["valor"]) for k in ("pcs_mj_kg", "calor_latente_mj_kg", "h_ref"))
    return pci(h, pcs, lat) / pci(href, pcs, lat)


# ---------------------------------------------------------------- personal
def personal(cfg: dict, modo: str = "documento") -> float:
    """modo: documento | seis_meses_reales | exacto_base_anual | oportunidad (caja 0)."""
    p = cfg["personal"]
    if modo == "documento":
        return sum(x["importe_documento"] for x in p.values())
    if modo == "oportunidad":
        return 0.0
    if modo == "seis_meses_reales":
        # coordinacion y tecnico: 50 % x 6/12 ; oficial y peones: importes del documento
        tot = 0.0
        for k in ("coordinacion", "tecnico_planta"):
            x = p[k]
            tot += x["base_anual"] * x["dedicacion"] * x["meses"] / 12
        tot += p["oficial_jardineria"]["importe_documento"] + p["peones"]["importe_documento"]
        return tot
    if modo == "exacto_base_anual":
        return sum(x["base_anual"] * x["dedicacion"] * x["meses"] / 12 * x.get("n", 1) for x in p.values())
    raise ValueError(modo)


# ---------------------------------------------------------------- ingresos
def ingresos_v2x(cfg: dict, m: float) -> dict:
    """Formula de la memoria v2.x (ERRONEA: 70 % + 45 % sobre la misma masa = 115 %)."""
    ast = m * v(cfg, "r_ast") * v(cfg, "p_ast")
    comp = m * v(cfg, "r_comp") * v(cfg, "p_comp")
    ahorro = m * v(cfg, "ahorro_neto_v2x")
    return {"astilla": ast, "compost": comp, "ahorro": ahorro, "total": ast + comp + ahorro}


def ingresos_particion(cfg: dict, m: float, s: float, y_ast: float, *, p_ast: float | None = None,
                       coste_evitado: float | None = None, h: float | None = None) -> dict:
    """Particion explicita: s = fraccion seca (a astilla), 1-s = humeda (a compost).

    astilla = m*s*y_ast*p_ast ; compost = m*(1-s)*r_comp*p_comp
    ahorro  = m*coste_evitado - m*(1-s)*tarifa_ecoparc
    """
    pa = v(cfg, "p_ast") if p_ast is None else p_ast
    if h is not None:
        pa *= factor_humedad(cfg, h)
    ce = v(cfg, "coste_evitado") if coste_evitado is None else coste_evitado
    ast = m * s * y_ast * pa
    comp = m * (1 - s) * v(cfg, "r_comp") * v(cfg, "p_comp")
    ahorro = m * ce - m * (1 - s) * v(cfg, "tarifa_ecoparc")
    return {"astilla": ast, "compost": comp, "ahorro": ahorro, "total": ast + comp + ahorro}


def ingresos_lectura(cfg: dict, m: float, lectura: str = "A", **kw) -> dict:
    L = cfg["lecturas"][lectura]
    return ingresos_particion(cfg, m, L["s"], L["y_ast"], **kw)


# ---------------------------------------------------------------- líneas separadas (revisión 22-11-2026)
# La hoja no cumple la ISO 17225-4 para astilla (ceniza A1/A2 <= 1,5 %, B1/B2 <= 3,0 % base seca; hoja 4,8-13,1 %,
# Pnakovic y Dzurenda 2015) y no es madera: la línea HOJA va entera a compost (s = 0). La astilla solo se plantea
# para PODA LEÑOSA, medida aparte (masa no documentada).
def ingresos_hoja(cfg: dict, m: float, *, coste_evitado: float, tarifa: float | None = None) -> dict:
    """Hoja -> compost: m*r_comp*p_comp + m*coste_evitado - m*tarifa (tarifa por defecto = tarifa_ecoparc)."""
    t = v(cfg, "tarifa_ecoparc") if tarifa is None else tarifa
    comp = m * v(cfg, "r_comp") * v(cfg, "p_comp")
    ahorro = m * coste_evitado - m * t
    return {"astilla": 0.0, "compost": comp, "ahorro": ahorro, "total": comp + ahorro}


def fijo_hoja(cfg: dict, modo_personal: str = "oportunidad") -> float:
    """Fijo de la línea hoja: sin astilladora."""
    return personal(cfg, modo_personal) + v(cfg, "seguro_rc") + v(cfg, "nave_eur_m2_mes") * v(cfg, "nave_m2") * v(cfg, "nave_meses") + v(cfg, "flota_limpieza")


def resultado_hoja(cfg: dict, m: float, *, coste_evitado: float, tarifa: float | None = None, modo_personal: str = "oportunidad") -> float:
    return ingresos_hoja(cfg, m, coste_evitado=coste_evitado, tarifa=tarifa)["total"] - m * coste_variable_t(cfg) - fijo_hoja(cfg, modo_personal)


def equilibrio_hoja(cfg: dict, *, coste_evitado: float, tarifa: float | None = None, modo_personal: str = "oportunidad") -> float:
    return equilibrio(cfg, ingresos_hoja(cfg, 1.0, coste_evitado=coste_evitado, tarifa=tarifa)["total"], fijo_hoja(cfg, modo_personal))


def equilibrio_poda_marginal(cfg: dict, *, coste_evitado: float, y_ast: float, p_ast: float | None = None) -> float:
    """t de poda leñosa que cubren la astilladora si el seguro ya lo paga la línea hoja."""
    pa = v(cfg, "p_ast") if p_ast is None else p_ast
    ast = v(cfg, "astilladora_alquiler_dia") * v(cfg, "astilladora_dias_base")
    return equilibrio(cfg, y_ast * pa + coste_evitado, ast)


# ---------------------------------------------------------------- costes
def costes(cfg: dict, m: float, *, modo_personal: str = "documento", astilladora: str = "alquiler",
           escalar_dias: bool = False, incluir_capex_anual: bool = False) -> dict:
    var = m * (v(cfg, "recogida_incremental") + v(cfg, "transporte"))
    dias = v(cfg, "astilladora_dias_base")
    if escalar_dias:
        dias = math.ceil(dias * m / v(cfg, "masa_base_t"))
    ast = v(cfg, "astilladora_alquiler_dia") * dias if astilladora == "alquiler" else 0.0
    capex_anual = v(cfg, "astilladora_capex_anualizado") if (astilladora == "compra" or incluir_capex_anual) else 0.0
    nave = v(cfg, "nave_eur_m2_mes") * v(cfg, "nave_m2") * v(cfg, "nave_meses")
    fijo = personal(cfg, modo_personal) + v(cfg, "seguro_rc") + ast + capex_anual + nave + v(cfg, "flota_limpieza")
    return {"variable": var, "fijo": fijo, "astilladora": ast, "capex_anual": capex_anual,
            "personal": personal(cfg, modo_personal), "total": var + fijo}


def coste_variable_t(cfg: dict) -> float:
    return v(cfg, "recogida_incremental") + v(cfg, "transporte")


# ---------------------------------------------------------------- equilibrio
def equilibrio_todo_fijo(cfg: dict) -> float:
    """Metodo de la memoria v2.x (todo coste como fijo) -> 409,5 t."""
    m0 = v(cfg, "masa_base_t")
    return costes(cfg, m0)["total"] / (ingresos_v2x(cfg, m0)["total"] / m0)


def equilibrio(cfg: dict, ingreso_t: float, fijo: float) -> float:
    margen = ingreso_t - coste_variable_t(cfg)
    return math.inf if margen <= 0 else fijo / margen


def equilibrio_escenario(cfg: dict, lectura: str | None = "A", modo_personal: str = "documento", **kw) -> float:
    m0 = v(cfg, "masa_base_t")
    ing = ingresos_v2x(cfg, m0) if lectura is None else ingresos_lectura(cfg, m0, lectura, **kw)
    fijo = costes(cfg, m0, modo_personal=modo_personal)["fijo"]
    return equilibrio(cfg, ing["total"] / m0, fijo)


def precio_astilla_minimo(cfg: dict, m: float, lectura: str = "A", modo_personal: str = "documento",
                          coste_evitado: float | None = None) -> float:
    """p_ast que anula el resultado anual a masa m."""
    L = cfg["lecturas"][lectura]
    sin_ast = ingresos_particion(cfg, m, L["s"], L["y_ast"], p_ast=0.0, coste_evitado=coste_evitado)["total"]
    c = costes(cfg, m, modo_personal=modo_personal)["total"]
    return (c - sin_ast) / (m * L["s"] * L["y_ast"])


def interpolar_cero(puntos: list) -> float:
    for (x0, y0), (x1, y1) in zip(puntos, puntos[1:]):
        if y0 < 0 <= y1:
            return x0 + (0 - y0) * (x1 - x0) / (y1 - y0)
    return math.nan


# ---------------------------------------------------------------- flujo de caja
def flujo(cfg: dict, trayectoria: list, lectura: str = "A", modo_personal: str = "documento",
          astilladora: str = "alquiler", escalar_dias: bool = True, inversion_inicial: float = 0.0, **kw) -> dict:
    acum, filas, payback = -inversion_inicial, [], ""
    for i, m in enumerate(trayectoria, 1):
        ing = ingresos_lectura(cfg, m, lectura, **kw)["total"]
        c = costes(cfg, m, modo_personal=modo_personal, astilladora=astilladora, escalar_dias=escalar_dias)["total"]
        neto = ing - c
        acum += neto
        filas.append({"ano": i, "t": m, "ingresos": R(ing), "costes": R(c), "neto": R(neto), "acumulado": R(acum)})
        if payback == "" and acum >= 0:
            payback = i
    return {"filas": filas, "ano_recuperacion": payback if payback != "" else "no alcanzado"}


# ---------------------------------------------------------------- informe
def calcular(cfg: dict) -> dict:
    m0 = v(cfg, "masa_base_t")
    v2 = ingresos_v2x(cfg, m0)
    c0 = costes(cfg, m0)
    A, B = ingresos_lectura(cfg, m0, "A"), ingresos_lectura(cfg, m0, "B")
    pers = {k: R(personal(cfg, k)) for k in ("documento", "seis_meses_reales", "exacto_base_anual", "oportunidad")}
    eq = {}
    for lect in ("v2x", "A", "B"):
        for mp in ("documento", "seis_meses_reales", "oportunidad"):
            eq[f"{lect}_{mp}"] = R(equilibrio_escenario(cfg, None if lect == "v2x" else lect, mp), 1)
    sens = {
        "p_ast": [{"p_ast": p, "equilibrio_t": R(equilibrio(cfg, ingresos_lectura(cfg, m0, "A", p_ast=p)["total"] / m0, c0["fijo"]), 1)}
                  for p in (100, 125, 150, 175, 200, 225, 250)],
        "humedad": [{"h": h, "factor_precio": R(factor_humedad(cfg, h), 4),
                     "equilibrio_t": R(equilibrio(cfg, ingresos_lectura(cfg, m0, "A", h=h)["total"] / m0, c0["fijo"]), 1)}
                    for h in (0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50)],
        "particion_s": [{"s": s, "equilibrio_t": R(equilibrio(cfg, ingresos_particion(cfg, m0, s, 0.70)["total"] / m0, c0["fijo"]), 1)}
                        for s in (0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90)],
        "coste_evitado": [{"coste_evitado": ce, "equilibrio_t_doc": R(equilibrio(cfg, ingresos_lectura(cfg, m0, "A", coste_evitado=ce)["total"] / m0, c0["fijo"]), 1),
                           "equilibrio_t_6m": R(equilibrio(cfg, ingresos_lectura(cfg, m0, "A", coste_evitado=ce)["total"] / m0,
                                                           costes(cfg, m0, modo_personal="seis_meses_reales")["fijo"]), 1)}
                          for ce in (0.0, 20.0, 32.74, 43.60, 60.0, 95.0)],
        "personal": {k: R(equilibrio_escenario(cfg, "A", k), 1) for k in ("documento", "seis_meses_reales", "oportunidad")},
    }
    crec, plano = cfg["escenarios"]["crecimiento_t"], cfg["escenarios"]["plano_t"]
    flujos = {}
    for nombre, tr in (("crecimiento", crec), ("plano", plano)):
        for lect in ("A", "B"):
            for mp in ("documento", "seis_meses_reales", "oportunidad"):
                flujos[f"{nombre}_{lect}_{mp}"] = flujo(cfg, tr, lect, mp)
        flujos[f"{nombre}_A_documento_compra"] = flujo(cfg, tr, "A", "documento", astilladora="compra",
                                                       inversion_inicial=v(cfg, "astilladora_capex"))
    pmin = {f"{lect}_{mp}": R(precio_astilla_minimo(cfg, m0, lect, mp))
            for lect in ("A", "B") for mp in ("documento", "seis_meses_reales", "oportunidad")}
    base = cfg.get("escenario_base", {}).get("modo_personal", "documento")
    base_res = {"modo_personal": base, "fuente_decision": cfg.get("escenario_base", {}).get("fuente", "")}
    for lect in ("A", "B"):
        ing = ingresos_lectura(cfg, m0, lect)["total"]
        base_res[f"ano1_{lect}"] = R(ing - costes(cfg, m0, modo_personal=base)["total"])
        base_res[f"equilibrio_{lect}_t"] = R(equilibrio_escenario(cfg, lect, base), 1)
        base_res[f"precio_astilla_minimo_{lect}"] = R(precio_astilla_minimo(cfg, m0, lect, base))
        for nombre in ("plano", "crecimiento"):
            base_res[f"flujo_{nombre}_{lect}"] = flujo(cfg, cfg["escenarios"][f"{nombre}_t" if nombre == "plano" else "crecimiento_t"], lect, base)
    casos = []
    for ce_val, etiqueta in ((v(cfg, "coste_evitado"), "documento_95"), (32.74, "contrato_amb_32_74"), (0.0, "cero")):
        fila = {"caso": etiqueta, "coste_evitado": ce_val}
        for lect in ("A", "B"):
            ing = ingresos_lectura(cfg, m0, lect, coste_evitado=ce_val)["total"]
            fila[f"ano1_{lect}"] = R(ing - costes(cfg, m0, modo_personal=base)["total"])
            fila[f"equilibrio_{lect}_t"] = R(equilibrio(cfg, ing / m0, costes(cfg, m0, modo_personal=base)["fijo"]), 1)
            fila[f"precio_astilla_minimo_{lect}"] = R(precio_astilla_minimo(cfg, m0, lect, base, coste_evitado=ce_val))
            fila[f"viable_300t_{lect}"] = "sí" if fila[f"ano1_{lect}"] >= 0 else "no"
        casos.append(fila)
    base_res["coste_evitado_casos"] = casos
    em = cfg.get("estimacion_masa_hoja", {})
    tabla = []
    for nivel, d in em.get("escenarios_recogible_t", {}).items():
        m = d["media"]
        fila = {"nivel": nivel, "t": m}
        for ce_val, etiqueta in ((v(cfg, "coste_evitado"), "ce95"), (32.74, "ce32_74"), (0.0, "ce0")):
            for lect in ("A", "B"):
                ing = ingresos_lectura(cfg, m, lect, coste_evitado=ce_val)["total"]
                fila[f"ano1_{lect}_{etiqueta}"] = R(ing - costes(cfg, m, modo_personal=base)["total"])
        tabla.append(fila)
    base_res["masa_estimada_recogible"] = tabla
    sep = {"hoja": [], "poda_marginal": []}
    masas = {"300_t_proyecto": m0}
    for esc, d in em.get("escenarios_recogible_t", {}).items():
        masas[esc] = d["media"]
    for ce_val in (v(cfg, "coste_evitado"), 32.74, 0.0):
        for tar, et in ((None, "ecoparc_51_40_E2"), (32.74, "amb_vegetal_32_74")):
            fila = {"coste_evitado": ce_val, "tarifa": et,
                    "equilibrio_t": R(equilibrio_hoja(cfg, coste_evitado=ce_val, tarifa=tar), 1),
                    "margen_t": R(ingresos_hoja(cfg, 1.0, coste_evitado=ce_val, tarifa=tar)["total"] - coste_variable_t(cfg), 3)}
            for nm, m in masas.items():
                fila[f"ano1_{nm}"] = R(resultado_hoja(cfg, m, coste_evitado=ce_val, tarifa=tar))
            sep["hoja"].append(fila)
        for lect in ("A", "B"):
            y = cfg["lecturas"][lect]["y_ast"]
            sep["poda_marginal"].append({"coste_evitado": ce_val, "lectura": lect, "y_ast": y,
                                         "equilibrio_t_p175_E2": R(equilibrio_poda_marginal(cfg, coste_evitado=ce_val, y_ast=y), 1),
                                         "equilibrio_t_p149_78_avebiom": R(equilibrio_poda_marginal(cfg, coste_evitado=ce_val, y_ast=y, p_ast=149.78), 1)})
    sep["fijo_hoja"] = R(fijo_hoja(cfg, base))
    base_res["lineas_separadas"] = sep
    return {
        "escenario_base": base_res,
        "masa_base_t": m0,
        "v2x": {"ingresos": {k: R(x) for k, x in v2.items()}, "costes": R(c0["total"]), "neto": R(v2["total"] - c0["total"]),
                "masa_asignada_fraccion": R(v(cfg, "r_ast") + v(cfg, "r_comp"), 2),
                "equilibrio_todo_fijo_t": R(equilibrio_todo_fijo(cfg), 1)},
        "lectura_A": {k: R(x) for k, x in A.items()},
        "lectura_B": {k: R(x) for k, x in B.items()},
        "ano1_A_documento": R(A["total"] - c0["total"]),
        "ano1_A_documento_con_capex_1000": R(A["total"] - costes(cfg, m0, incluir_capex_anual=True)["total"]),
        "personal": pers,
        "diferencia_personal_doc_vs_6m": R(pers["documento"] - pers["seis_meses_reales"]),
        "equilibrio_t": eq,
        "equilibrio_A_doc_con_capex_1000_t": R(equilibrio(cfg, A["total"] / m0, costes(cfg, m0, incluir_capex_anual=True)["fijo"]), 1),
        "interpolacion_grafico_turnos_t": R(interpolar_cero(cfg["grafico_turnos_extra"]["puntos"]), 1),
        "presupuesto": {"costes_v2x_mas_capex": R(c0["total"] + v(cfg, "astilladora_capex")),
                        "techo_menos_presupuesto": R(84350 - (c0["total"] + v(cfg, "astilladora_capex")))},
        "precio_astilla_minimo_300t": pmin,
        "sensibilidad": sens,
        "flujos_5_anos": flujos,
    }


def main(argv: list) -> None:
    ruta = argv[1] if len(argv) > 1 and not argv[1].startswith("--") else Path(__file__).with_name("inputs.yaml")
    res = calcular(cargar(ruta))
    txt = json.dumps(res, ensure_ascii=False, indent=2, default=lambda o: "inf" if o == math.inf else str(o))
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main(sys.argv)
