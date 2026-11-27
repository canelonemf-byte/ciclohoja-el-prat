"""Genera plan_implementacion.{md,json} desde modelo.py + inputs.yaml."""
import json
from pathlib import Path

import modelo as M
from build_docs import AUTOR, ORCID, AVISO, eur, num, nonull

cfg = M.cargar()
r = M.calcular(cfg)
eq, pm = r["equilibrio_t"], r["precio_astilla_minimo_300t"]
ce = {x["coste_evitado"]: x for x in r["sensibilidad"]["coste_evitado"]}
fl = r["flujos_5_anos"]
b = r["escenario_base"]
bc = {x["caso"]: x for x in b["coste_evitado_casos"]}

fases = [
    {"id": "F0", "nombre": "Preparación y propuestas a actores", "periodo": "diciembre 2026 – septiembre 2027",
     "objetivo": "Cerrar datos de partida, consultar la clasificación legal y presentar la propuesta a los actores.",
     "tareas": [
         {"id": "T0.1", "tarea": "Resolver decisiones D2–D12 (D1 decidido el 22-11-2026) y fijar la versión de parámetros", "responsable": "Lázaro López Paz", "entregable": "inputs.yaml v1.2 firmado por Lázaro"},
         {"id": "T0.2", "tarea": "Pedir al Ajuntament y al AMB toneladas reales de hoja por mes, vía de recogida (barrido o fracción vegetal) y destino/coste actual", "responsable": "Lázaro (como ciudadano)", "entregable": "Escrito de solicitud y respuesta archivada"},
         {"id": "T0.3", "tarea": "Consulta escrita a la Agència de Residus de Catalunya: código LER/CER de la hoja (200201 fracción vegetal o residuos de limpieza viaria), si la astilla de hoja puede usarse como combustible fuera del régimen de incineración/coincineración, y qué autorización necesita el tratamiento", "responsable": "Lázaro", "entregable": "Respuesta de la ARC"},
         {"id": "T0.4", "tarea": "Presentar la propuesta ciudadana al Ajuntament (servicio de limpieza viaria y arbolado) como idea, sin pedir financiación hasta tener datos", "responsable": "Lázaro", "entregable": "Registro de entrada de la propuesta"},
         {"id": "T0.5", "tarea": "Preguntar a Damm si tiene o prevé caldera de biomasa y qué especificación de combustible aceptaría; pedir oferta indicativa por escrito", "responsable": "Lázaro", "entregable": "Respuesta escrita o constancia de no respuesta"},
         {"id": "T0.6", "tarea": "Contactar con la EDAR y con gestores autorizados de compostaje sobre aceptación de la fracción húmeda y su precio", "responsable": "Lázaro", "entregable": "Respuestas escritas"},
         {"id": "T0.7", "tarea": "Pedir presupuestos reales: alquiler de astilladora, seguro RC, análisis de laboratorio (humedad, cenizas, PCI, metales pesados del compost)", "responsable": "Lázaro", "entregable": "Al menos 2 presupuestos por partida"},
         {"id": "T0.8", "tarea": "Actualizar modelo.py con los datos obtenidos y repetir las pruebas", "responsable": "Lázaro + asistencia IA", "entregable": "resultados.json v1.2 y pytest en verde"},
     ]},
    {"id": "F1", "nombre": "Ensayo piloto medido (una campaña)", "periodo": "octubre 2027 – enero 2028",
     "objetivo": "Medir con pesadas reales lo que hoy son supuestos: masa, s, rendimiento de astilla, humedad, impropios, cenizas y precios.",
     "condicion_inicio": "Solo si un actor con competencia (Ajuntament o AMB) acepta ejecutarlo y la ARC ha respondido a T0.3.",
     "tareas": [
         {"id": "T1.1", "tarea": "Definir con el actor la zona o ruta piloto y el número de lotes (decisión D7)", "responsable": "Actor ejecutor + Lázaro", "entregable": "Protocolo de ensayo"},
         {"id": "T1.2", "tarea": "Pesar cada lote en báscula homologada y registrarlo en la base de datos (schema.sql)", "responsable": "Actor ejecutor", "entregable": "Tickets de báscula + tabla lote"},
         {"id": "T1.3", "tarea": "Muestrear cada lote: humedad, impropios y cenizas; separar fracción seca y húmeda y pesarlas", "responsable": "Laboratorio contratado", "entregable": "Informes de laboratorio por lote"},
         {"id": "T1.4", "tarea": "Astillar la fracción seca y pesar la astilla obtenida (y_ast real)", "responsable": "Actor ejecutor", "entregable": "Pesadas de astilla"},
         {"id": "T1.5", "tarea": "Compostar o entregar la fracción húmeda a gestor autorizado; analizar el compost frente a las clases A/B/C del RD 506/2013", "responsable": "Gestor autorizado", "entregable": "Analítica del compost"},
         {"id": "T1.6", "tarea": "Obtener precios reales de venta o entrega por escrito", "responsable": "Lázaro", "entregable": "Ofertas firmadas"},
         {"id": "T1.7", "tarea": "Registrar horas reales de personal y máquina", "responsable": "Actor ejecutor", "entregable": "Partes de trabajo"},
     ]},
    {"id": "F2", "nombre": "Decisión go / no-go", "periodo": "febrero – marzo 2028",
     "objetivo": "Decidir con datos medidos si se escala, usando criterios numéricos fijados de antemano.",
     "tareas": [
         {"id": "T2.1", "tarea": "Cargar los datos medidos en inputs.yaml y recalcular", "responsable": "Lázaro + asistencia IA", "entregable": "resultados.json del piloto"},
         {"id": "T2.2", "tarea": "Aplicar los criterios go/no-go", "responsable": "Lázaro", "entregable": "Acta de decisión"},
         {"id": "T2.3", "tarea": "Si es go, preparar la propuesta de escalado para el actor competente", "responsable": "Lázaro", "entregable": "Propuesta de escalado"},
     ]},
    {"id": "F3", "nombre": "Escalado", "periodo": "desde octubre 2028 (solo si F2 = go)",
     "objetivo": "Ampliar por campañas hacia 600 t con seguimiento de KPIs y parada si se incumplen.",
     "tareas": [
         {"id": "T3.1", "tarea": "Ampliar zonas por campaña siguiendo la trayectoria 300→375→450→525→600 t o la que permitan los datos", "responsable": "Actor ejecutor", "entregable": "Plan anual de campaña"},
         {"id": "T3.2", "tarea": "Contratación conforme a la Ley 9/2017 (contratos menores solo por debajo de 15.000 € en servicios/suministros)", "responsable": "Actor ejecutor", "entregable": "Expedientes de contratación"},
         {"id": "T3.3", "tarea": "Informe anual con KPIs y comparación con el modelo", "responsable": "Lázaro + actor", "entregable": "Informe anual"},
     ]},
]
criterios = [
    {"id": "C1", "criterio": "Masa anual medida ≥ equilibrio recalculado (escenario BASE, caja de personal 0) con el coste evitado acreditado",
     "referencia_modelo": f"BASE hoy, lectura A: {num(bc['documento_95']['equilibrio_A_t'])} t (95 €/t) / {num(bc['contrato_amb_32_74']['equilibrio_A_t'])} t (32,74 €/t) / {num(bc['cero']['equilibrio_A_t'])} t (0 €/t)"},
    {"id": "C2", "criterio": "Precio de astilla ofertado por escrito ≥ precio mínimo a la masa medida (escenario BASE)",
     "referencia_modelo": f"A 300 t, lectura A: {eur(bc['documento_95']['precio_astilla_minimo_A'])}/t (95) / {eur(bc['contrato_amb_32_74']['precio_astilla_minimo_A'])}/t (32,74) / {eur(bc['cero']['precio_astilla_minimo_A'])}/t (0)"},
    {"id": "C3", "criterio": "Coste evitado acreditado documentalmente por quien lo paga (municipio o AMB)",
     "referencia_modelo": f"Año 1 BASE lectura A: {eur(bc['documento_95']['ano1_A'])} (95) / {eur(bc['contrato_amb_32_74']['ano1_A'])} (32,74) / {eur(bc['cero']['ano1_A'])} (0)"},
    {"id": "C3b", "criterio": "Acuerdo escrito con el Ajuntament sobre la dedicación del personal ya contratado (horas y meses) y sobre qué tareas dejan de hacerse",
     "referencia_modelo": f"Vista de oportunidad: el personal imputado equivale a {eur(r['personal']['seis_meses_reales'])}–{eur(r['personal']['documento'])} al año"},
    {"id": "C4", "criterio": "Impropios medios ≤ 3 % y ningún lote aceptado por encima de 5 %", "referencia_modelo": "Regla de lotes y admisión AMB ≤ 5 %"},
    {"id": "C5", "criterio": "Cenizas, humedad y cloro dentro de la especificación escrita del receptor de astilla", "referencia_modelo": "Literatura: hoja barrida 21,6–40,1 % de cenizas en materia seca"},
    {"id": "C6", "criterio": "Respuesta favorable de la ARC y autorizaciones necesarias identificadas", "referencia_modelo": "Ley 7/2022 arts. 4–5; Ley 20/2009"},
    {"id": "C7", "criterio": "Cero accidentes con baja en el piloto y plan de coordinación PRL aplicado", "referencia_modelo": "Ley 31/1995 art. 24"},
]
kpis = [
    {"kpi": "toneladas_recogidas_temporada", "unidad": "t", "fuente_dato": "tickets de báscula homologada"},
    {"kpi": "impropios_medios", "unidad": "%", "objetivo": "≤ 3 %"},
    {"kpi": "humedad_media_lote", "unidad": "%", "objetivo": "≤ 35 % para astilla"},
    {"kpi": "fraccion_seca_medida_s", "unidad": "fracción", "objetivo": "dato a medir"},
    {"kpi": "rendimiento_astilla_y_ast", "unidad": "fracción", "objetivo": "dato a medir"},
    {"kpi": "cenizas_base_seca", "unidad": "%", "objetivo": "según especificación del receptor"},
    {"kpi": "precio_medio_astilla", "unidad": "€/t", "objetivo": "≥ precio mínimo (C2)"},
    {"kpi": "clase_compost_rd_506_2013", "unidad": "A/B/C", "objetivo": "A o B"},
    {"kpi": "coste_total_por_tonelada", "unidad": "€/t", "objetivo": "≤ ingreso por tonelada"},
    {"kpi": "resultado_neto_vs_modelo", "unidad": "€", "objetivo": "desviación explicada"},
    {"kpi": "lotes_rechazados", "unidad": "%", "objetivo": "seguimiento"},
    {"kpi": "accidentes_con_baja", "unidad": "n", "objetivo": "0"},
]
riesgos = [
    {"id": "R1", "riesgo": "Coste evitado sobrevalorado: la hoja ya puede ir a la vía de fracción vegetal del AMB (≤ 32,74 €/t, pagado por el AMB)", "probabilidad": "alta", "impacto": "alto", "mitigacion": "T0.2 y criterio C3"},
    {"id": "R2", "riesgo": "La hoja urbana es mal combustible: cenizas altas, cloro, escorias", "probabilidad": "alta", "impacto": "alto", "mitigacion": "Análisis en F1; priorizar compost si no cumple; criterio C5"},
    {"id": "R3", "riesgo": "Clasificación legal: la astilla de hoja sigue siendo residuo y su combustión requeriría régimen de incineración/coincineración", "probabilidad": "media", "impacto": "alto", "mitigacion": "Consulta ARC (T0.3) antes de cualquier venta como combustible"},
    {"id": "R4", "riesgo": "Sin comprador de astilla: caldera de biomasa de Damm no verificada", "probabilidad": "alta", "impacto": "alto", "mitigacion": "T0.5; buscar otros receptores; escenario solo compost"},
    {"id": "R5", "riesgo": "Precio de astilla de 175 €/t por encima de referencias de mercado para astilla de madera de calidad", "probabilidad": "alta", "impacto": "alto", "mitigacion": "Ofertas firmadas (T1.6), criterio C2"},
    {"id": "R6", "riesgo": "Vista de oportunidad infravalorada (bases sin cotizaciones; una por debajo del SMI 2025)", "probabilidad": "alta", "impacto": "bajo", "mitigacion": "Usar tabla salarial real si se valora el coste de oportunidad"},
    {"id": "R12", "riesgo": "Coste de oportunidad del personal ya contratado: esas horas dejan de dedicarse a otro trabajo municipal; la dedicación (horas, meses, tareas sustituidas) aún no está acordada", "probabilidad": "alta", "impacto": "medio", "mitigacion": "Criterio C3b; acuerdo escrito con el Ajuntament antes del piloto; registrar horas reales (T1.7)"},
    {"id": "R13", "riesgo": "Posible solapamiento: si la recogida la hace el mismo personal ya contratado, parte de los 25 €/t de recogida incremental podría no ser caja; o al revés, puede requerir horas extra pagadas", "probabilidad": "media", "impacto": "medio", "mitigacion": "Medir en el piloto qué parte es caja real"},
    {"id": "R7", "riesgo": "Lotes de ejemplo tomados como reales", "probabilidad": "media", "impacto": "medio", "mitigacion": "Campo es_ejemplo/verificado en la base de datos; decisión D5"},
    {"id": "R8", "riesgo": "Sin presupuestos de proveedores (astilladora, seguro, nave, laboratorio)", "probabilidad": "alta", "impacto": "medio", "mitigacion": "T0.7"},
    {"id": "R9", "riesgo": "Autocalentamiento e incendio de pilas almacenadas", "probabilidad": "media", "impacto": "alto", "mitigacion": "Pilas pequeñas, control de temperatura, almacenamiento breve"},
    {"id": "R10", "riesgo": "Estacionalidad: toda la masa entre octubre y enero", "probabilidad": "alta", "impacto": "medio", "mitigacion": "Personal y máquina solo en campaña; alquiler en lugar de compra"},
    {"id": "R11", "riesgo": "Confusión con documento institucional", "probabilidad": "media", "impacto": "medio", "mitigacion": "Sin logotipos ni sellos; aviso de propuesta ciudadana en cada documento"},
]
normativa = [
    {"norma": "Ley 7/2022, de residuos y suelos contaminados para una economía circular", "ref": "BOE-A-2022-5809", "articulos": "4 (subproductos), 5 (fin de la condición de residuo), 11.3 (tasa no deficitaria), 11.4.b (reducción por compostaje), 25 y 28 (biorresiduos), 93 (tipos del impuesto: 40 €/t vertedero municipal, 20 €/t incineración D10, 15 €/t R01)", "estado": "verificado en BOE"},
    {"norma": "Ley 9/2017, de Contratos del Sector Público", "ref": "BOE-A-2017-12902", "articulos": "118 (contratos menores < 15.000 € servicios/suministros, < 40.000 € obras)", "estado": "verificado en BOE"},
    {"norma": "Ley 31/1995, de Prevención de Riesgos Laborales", "ref": "BOE-A-1995-24292", "articulos": "24 (coordinación de actividades empresariales)", "estado": "verificado en BOE"},
    {"norma": "Real Decreto 1051/2022, nutrición sostenible en los suelos agrarios", "ref": "BOE-A-2022-23052", "articulos": "3.d (definición de compost, redactada por RD 840/2024)", "estado": "verificado en BOE"},
    {"norma": "Real Decreto 840/2024, que modifica el RD 1051/2022", "ref": "BOE-A-2024-17371", "articulos": "artículo único", "estado": "verificado en BOE"},
    {"norma": "Real Decreto 506/2013, sobre productos fertilizantes", "ref": "BOE-A-2013-7540", "articulos": "límites de metales pesados por clase A/B/C", "estado": "verificado en BOE"},
    {"norma": "Reglamento (UE) 2019/1009, productos fertilizantes UE", "ref": "CELEX 32019R1009", "articulos": "anexo II, CMC 3 (compost)", "estado": "verificado en EUR-Lex"},
    {"norma": "Ley catalana 20/2009, de prevención y control ambiental de las actividades", "ref": "BOE-A-2010-563", "articulos": "regímenes de autorización, licencia o comunicación según anexos", "estado": "verificada su existencia y objeto; el anexo aplicable lo debe confirmar la administración"},
    {"norma": "Decret 152/2017, sobre la classificació i les vies de gestió dels residus a Catalunya", "ref": "citado en el plec AMB 905451/26", "articulos": "", "estado": "citado por el AMB; texto no consultado"},
    {"norma": "ISO 18125:2017, poder calorífico de biocombustibles sólidos", "ref": "ISO 18125:2017", "articulos": "PCI en base húmeda", "estado": "fórmula verificada"},
]
calendario = [
    {"periodo": "dic 2026", "hito": "Decisiones D2–D9 (D1 decidido); acuerdo de dedicación del personal; solicitudes de datos (T0.2) y consulta ARC (T0.3)"},
    {"periodo": "dic 2026 – ene 2027", "hito": "Opcional: si un actor lo acepta, pesar algunos lotes reales de la campaña en curso"},
    {"periodo": "feb – jun 2027", "hito": "Propuestas a Ajuntament, AMB, Damm, EDAR; presupuestos (T0.4–T0.7)"},
    {"periodo": "jul – sep 2027", "hito": "Modelo v1.2 y protocolo de ensayo"},
    {"periodo": "oct 2027 – ene 2028", "hito": "Piloto medido (campaña de caída de hoja)"},
    {"periodo": "feb – mar 2028", "hito": "Decisión go / no-go"},
    {"periodo": "oct 2028 – ene 2029", "hito": "Primera campaña de escalado (si go)"},
]
equipos = [
    {"equipo": "Flota de limpieza viaria existente", "coste": "0 € (E2)", "nota": "a confirmar con el servicio"},
    {"equipo": "Astilladora", "coste": "alquiler 250 €/día × 10 días = 2.500 € o compra de segunda mano 8.500 € (E2)", "nota": "sin presupuestos; recomendable alquiler en piloto"},
    {"equipo": "Báscula homologada", "coste": "", "nota": "usar la de la planta receptora o municipal"},
    {"equipo": "Nave o explanada", "coste": "0 € si municipal; 1,8–2,8 €/m²/mes (E2)", "nota": "superficie no definida"},
    {"equipo": "Laboratorio (humedad, cenizas, PCI, metales)", "coste": "", "nota": "pedir presupuesto (T0.7)"},
]
flujos_resumen = []
for k, f in (("BASE_plano_A", b["flujo_plano_A"]), ("BASE_plano_B", b["flujo_plano_B"]), ("BASE_crecimiento_A", b["flujo_crecimiento_A"]), ("BASE_crecimiento_B", b["flujo_crecimiento_B"])):
    flujos_resumen.append({"escenario": k, "neto_anual": [x["neto"] for x in f["filas"]], "acumulado_ano5": f["filas"][-1]["acumulado"], "ano_recuperacion": f["ano_recuperacion"]})
for k in ("crecimiento_A_documento", "crecimiento_A_seis_meses_reales", "crecimiento_B_documento", "plano_A_documento",
          "plano_A_seis_meses_reales", "plano_B_seis_meses_reales", "crecimiento_A_documento_compra"):
    f = fl[k]
    flujos_resumen.append({"escenario": "vista_oportunidad_" + k, "neto_anual": [x["neto"] for x in f["filas"]], "acumulado_ano5": f["filas"][-1]["acumulado"], "ano_recuperacion": f["ano_recuperacion"]})
decisiones = [
    {"id": "D1", "pregunta": "¿El personal reasignado cuenta como caja o como coste de oportunidad?", "estado": "decidido", "resolucion": "Coste de oportunidad; caja incremental de personal = 0", "fuente": "Lázaro López Paz, 22-11-2026: «Son empleados ya contratados»", "efecto": f"equilibrio BASE lectura A {num(b['equilibrio_A_t'])} t (antes, con personal como caja: {num(eq['A_documento'])} t)"},
    {"id": "D9", "pregunta": "¿Qué dedicación (horas/meses) y qué tareas municipales se dejan de hacer? Debe acordarse con el Ajuntament", "efecto": "valida que el personal es realmente caja 0 (C3b)"},
    {"id": "D10", "pregunta": "¿Pedir al Ajuntament el inventario municipal de arbolado (especie, coordenadas, fecha de plantación, estado) en formato abierto?", "efecto": "sustituye las estimaciones por satélite/OSM de arbolado/informe.md"},
    {"id": "D11", "pregunta": "¿Sustituir 300 t (unidad sin definir) por el rango estimado de hoja fresca recogible (20–135 t de media según escenario; v1.2c) hasta medir en el piloto?", "efecto": "ningún escenario estimado alcanza 300 t (ver arbolado/informe.md, sección 3)"},
    {"id": "D12", "pregunta": "¿Separar la línea hoja (compost) de la línea poda leñosa (astilla)? La hoja no cumple la ISO 17225-4", "efecto": "sin astilla, la línea hoja solo tiene equilibrio con coste evitado de 95 €/t (sin fuente): 198,5–608,1 t"},
    {"id": "D2", "pregunta": "¿Qué partición seco/húmedo y rendimiento de astilla usar hasta el ensayo? ¿Confirmas que A y B se definen como en la verificación?", "efecto": "A vs B cambia el equilibrio en ~100 t"},
    {"id": "D3", "pregunta": "¿Cuál es el destino y coste actual de la hoja (línea base)?", "efecto": f"95 €/t → {num(ce[95.0]['equilibrio_t_doc'])} t; 32,74 €/t → {num(ce[32.74]['equilibrio_t_doc'])} t"},
    {"id": "D4", "pregunta": "¿Gestor externo autorizado o instalación propia?", "efecto": "autorizaciones, capex y riesgo"},
    {"id": "D5", "pregunta": "¿LOT-2026-001..003 son pesadas reales con ticket o ejemplos?", "efecto": "si son reales, aportar tickets"},
    {"id": "D6", "pregunta": "¿Qué hacer con lotes de H ≤ 35 % e impropios entre 2 % y 3 %?", "efecto": "regla de clasificación"},
    {"id": "D7", "pregunta": "¿Tamaño del piloto (zona, número de lotes)?", "efecto": "precisión de s, y_ast y costes"},
    {"id": "D8", "pregunta": "¿De dónde sale la cifra de 300 t/temporada?", "efecto": "base de todo el modelo"},
]
plan = {
    "meta": {"titulo": "CicloHOJA El Prat · Plan de implementación (v1.2)", "subtitulo": "Modelo de valorización de hoja caída",
             "autor": AUTOR, "orcid": ORCID, "fecha": "2026-11-22", "naturaleza": AVISO, "version": "1.2-plan",
             "derechos": "Texto original; sin material de terceros copiado."},
    "objetivo": "Comprobar con un piloto medido si valorizar la hoja caída de El Prat (astilla + compost) es viable y, solo si lo es, escalarlo.",
    "datos_clave": {
        "escenario_base": {k: x for k, x in b.items() if not k.startswith("flujo")},
        "masa_base_t": 300, "ingresos_lectura_A_300t": r["lectura_A"]["total"], "ingresos_lectura_B_300t": r["lectura_B"]["total"],
        "costes_300t_personal_documento": r["v2x"]["costes"], "personal_documento": r["personal"]["documento"],
        "personal_seis_meses_reales": r["personal"]["seis_meses_reales"], "equilibrio_t": eq,
        "precio_astilla_minimo_300t": pm, "ano1_lectura_A_documento": r["ano1_A_documento"],
        "flujos_5_anos": flujos_resumen, "estado_datos": "E2 salvo lo marcado como verificado en verificacion.json"},
    "fases": fases, "criterios_go_no_go": criterios, "equipos": equipos,
    "logistica": ["Recogida con la flota de limpieza viaria existente durante la campaña octubre–enero",
                  "Separación en origen: evitar mezclar la hoja con residuos de barrido para reducir impropios y cenizas",
                  "Pesada de cada lote en báscula homologada y registro en schema.sql",
                  "Clasificación por lote: impropios > 3 % → rechazo; H ≤ 35 % e impropios ≤ 2 % → astilla; H > 35 % → compost; resto → revisión manual",
                  "Almacenamiento breve en pilas pequeñas con control de temperatura"],
    "kpis": kpis, "normativa": normativa, "calendario": calendario,
    "tareas": [t for f in fases for t in f["tareas"]], "riesgos": riesgos, "decisiones": decisiones,
    "proximo_paso": "Lázaro revisa verificacion.md y responde D2–D9 (D1 ya decidido); después, la propuesta pasa al Jefe de gabinete antes de publicar o enviar nada.",
}
Path("plan_implementacion.json").write_text(json.dumps(nonull(plan), ensure_ascii=False, indent=2), encoding="utf-8")

md = [f"# CicloHOJA El Prat · Plan de implementación (v1.2)\n", "*Modelo de valorización de hoja caída*\n",
      f"**Autor:** {AUTOR} · ORCID {ORCID} · 22-11-2026\n", f"> {AVISO}\n",
      "## Objetivo\n", plan["objetivo"] + "\n",
      "## Resumen económico (recalculado, v1.2)\n",
      "**Escenario BASE (D1 decidido por Lázaro el 22-11-2026: «Son empleados ya contratados»):** el personal no es caja incremental. "
      "Costes de caja a 300 t: 20.000 € (recogida 7.500, transporte 4.500, astilladora 2.500, seguro 5.500).\n",
      "| Coste evitado | Año 1 A | Equilibrio A | p_ast mín. A | Año 1 B | Equilibrio B | p_ast mín. B | ¿Viable a 300 t? |",
      "|---|---|---|---|---|---|---|---|",
      *[f"| {num(x['coste_evitado'],2)} €/t | {eur(x['ano1_A'])} | {num(x['equilibrio_A_t'])} t | {eur(x['precio_astilla_minimo_A'])}/t | {eur(x['ano1_B'])} | {num(x['equilibrio_B_t'])} t | {eur(x['precio_astilla_minimo_B'])}/t | A {x['viable_300t_A']} / B {x['viable_300t_B']} |" for x in b["coste_evitado_casos"]],
      "\nCon coste evitado 0 la lectura A queda en el límite: necesita ≥ 164,19 €/t por la astilla, por encima de la referencia AVEBIOM de 146,41 €/t para astilla de madera de calidad.\n",
      "**Coste de oportunidad (no es caja, pero existe):** esas horas dejan de dedicarse a otro trabajo municipal. "
      f"Valorado, equivale a {eur(r['personal']['seis_meses_reales'])} (6 meses reales) o {eur(r['personal']['documento'])} (documento). "
      f"Con esa vista, el equilibrio de la lectura A sería {num(eq['A_seis_meses_reales'])} t o {num(eq['A_documento'])} t. La dedicación aún debe acordarse con el Ajuntament (D9, C3b).\n",
      "\n### Flujo de caja a 5 años (BASE y vistas de oportunidad; la trayectoria 300→375→450→525→600 t es un supuesto)\n", "| Escenario | Neto anual (€) | Acumulado año 5 | Recuperación |", "|---|---|---|---|"]
md += [f"| {x['escenario']} | {' / '.join(num(v,0) for v in x['neto_anual'])} | {eur(x['acumulado_ano5'])} | {x['ano_recuperacion']} |" for x in flujos_resumen]
for f in fases:
    md += [f"\n## {f['id']} · {f['nombre']} ({f['periodo']})\n", f["objetivo"] + "\n"]
    if f.get("condicion_inicio"):
        md.append(f"**Condición de inicio:** {f['condicion_inicio']}\n")
    md += ["| Id | Tarea | Responsable | Entregable |", "|---|---|---|---|"]
    md += [f"| {t['id']} | {t['tarea']} | {t['responsable']} | {t['entregable']} |" for t in f["tareas"]]
md += ["\n## Criterios go / no-go (F2)\n", "| Id | Criterio | Referencia del modelo hoy |", "|---|---|---|"]
md += [f"| {c['id']} | {c['criterio']} | {c['referencia_modelo']} |" for c in criterios]
md.append("\nSe exige cumplir todos. Si falla C1, C2 o C3, no se escala (no-go) o se replantea como servicio solo de compost.\n")
md += ["## Equipos\n", "| Equipo | Coste | Nota |", "|---|---|---|"] + [f"| {e['equipo']} | {e['coste'] or 'sin dato'} | {e['nota']} |" for e in equipos]
md += ["\n## Logística\n"] + [f"- {x}" for x in plan["logistica"]]
md += ["\n## Calendario\n", "| Periodo | Hito |", "|---|---|"] + [f"| {c['periodo']} | {c['hito']} |" for c in calendario]
md += ["\n## KPIs\n", "| KPI | Unidad | Objetivo |", "|---|---|---|"] + [f"| {k['kpi']} | {k['unidad']} | {k.get('objetivo', k.get('fuente_dato', ''))} |" for k in kpis]
md += ["\n## Normativa\n", "| Norma | Referencia | Artículos | Estado |", "|---|---|---|---|"] + [f"| {n['norma']} | {n['ref']} | {n['articulos']} | {n['estado']} |" for n in normativa]
md += ["\n## Riesgos\n", "| Id | Riesgo | Prob. | Impacto | Mitigación |", "|---|---|---|---|---|"] + [f"| {x['id']} | {x['riesgo']} | {x['probabilidad']} | {x['impacto']} | {x['mitigacion']} |" for x in riesgos]
md += ["\n## Decisiones de Lázaro\n", "| Id | Pregunta | Estado | Efecto |", "|---|---|---|---|"] + [f"| {d['id']} | {d['pregunta']} | {(d.get('estado','pendiente') + (': ' + d['resolucion'] + ' (' + d['fuente'] + ')' if d.get('resolucion') else ''))} | {d['efecto']} |" for d in decisiones]
md += ["\n## Próximo paso\n", plan["proximo_paso"]]
Path("plan_implementacion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("plan ok")
