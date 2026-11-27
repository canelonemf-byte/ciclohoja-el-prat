"""Genera verificacion.{md,json} y plan_implementacion.{md,json} desde modelo.py + inputs.yaml."""
import json
from pathlib import Path

import modelo as M

cfg = M.cargar()
r = M.calcular(cfg)
BASE = r["escenario_base"]
bc = {x["caso"]: x for x in BASE["coste_evitado_casos"]}
eq = r["equilibrio_t"]
pm = r["precio_astilla_minimo_300t"]
ce = {x["coste_evitado"]: x for x in r["sensibilidad"]["coste_evitado"]}
fl = r["flujos_5_anos"]
AUTOR = "Lázaro López Paz, El Prat de Llobregat, Barcelona, España + asistencia de IA"
ORCID = "0000-0001-8601-1963"
AVISO = ("Propuesta ciudadana independiente. No es un documento del Ajuntament del Prat ni de ninguna "
         "administración; los organismos citados solo aparecen como partes a las que se propone o consulta.")
DOC = "Documento de Lázaro (E2, pendiente de verificar)"


def eur(x):
    s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s + " €"


def num(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def nonull(o):
    if o is None:
        return ""
    if isinstance(o, dict):
        return {k: nonull(x) for k, x in o.items()}
    if isinstance(o, list):
        return [nonull(x) for x in o]
    return o


# =============================================================== VERIFICACION
cifras = [
    # (id, cifra, valor_documento, fuente, recalculo, estado, nota)
    ("ingresos_v2x", "Ingresos v2.x a 300 t", "51.463,50 €", DOC + "; infografía",
     eur(r["v2x"]["ingresos"]["total"]), "aritmética_correcta_concepto_erróneo",
     "36.750 + 1.633,50 + 13.080. Suma 70 % + 45 % = 115 % de la misma masa: no es válida."),
    ("costes_v2x", "Costes anuales a 300 t", "70.250 € (gráfico 70,2 k)", DOC + "; gráfico turnos",
     eur(r["v2x"]["costes"]), "confirmado",
     "Personal 50.250 + recogida 7.500 + transporte 4.500 + astilladora 2.500 + seguro 5.500."),
    ("neto_v2x", "Resultado anual v2.x a 300 t", "−18,8 k €", "gráfico turnos extra",
     eur(r["v2x"]["neto"]), "confirmado", "−18.786,50 €."),
    ("equilibrio_409_5", "Punto de equilibrio infografía", "409,5 t", "infografía",
     num(r["v2x"]["equilibrio_todo_fijo_t"]) + " t", "erróneo",
     "Se obtiene dividiendo costes totales entre ingreso/t, tratando recogida y transporte (40 €/t) como fijos. "
     f"Con costes variables: {num(eq['v2x_documento'])} t (aun con el 115 %)."),
    ("lectura_A", "Ingresos lectura A (300 t)", "50.089,05 €", "auditoría v1.1",
     eur(r["lectura_A"]["total"]), "reproducido",
     "Reconstrucción: astilla 300×0,70×0,70×175 = 25.725; compost 90×0,45×12,10 = 490,05; "
     "ahorro 300×95 − 90×51,40 = 23.874. A confirmar por Lázaro que esta es su definición."),
    ("lectura_B", "Ingresos lectura B (300 t)", "61.114,05 €", "auditoría v1.1",
     eur(r["lectura_B"]["total"]), "reproducido",
     "Igual que A pero astilla sin merma: 300×0,70×175 = 36.750. A confirmar."),
    ("equilibrio_A", "Equilibrio lectura A + personal documento", "458,8 t", "auditoría v1.1",
     num(eq["A_documento"]) + " t", "confirmado", "Fijos 58.250 €; margen 126,96 €/t."),
    ("ano1_A", "Año 1 lectura A + personal documento", "−20.160,95 €", "auditoría v1.1",
     eur(r["ano1_A_documento"]), "confirmado_con_matiz",
     "La cifra NO incluye los 1.000 €/año de capex anualizado que cita la auditoría. Si se incluyen: "
     f"{eur(r['ano1_A_documento_con_capex_1000'])} y equilibrio {num(r['equilibrio_A_doc_con_capex_1000_t'])} t."),
    ("interpolacion", "Equilibrio por interpolación 500–600 t (gráfico)", "530,9 t", "auditoría v1.1",
     num(r["interpolacion_grafico_turnos_t"]) + " t", "confirmado", "500 + 100×3,0/9,7."),
    ("grafico_turnos", "Gráfico turnos extra 420/500/600 t", "−9,5 / −3,0 / +6,7 k €", "gráfico",
     "no reproducible", "inconsistente",
     "Con las fórmulas v2.x saldría −3,0 / +7,5 / +20,7 k €; el gráfico incluye costes de turnos extra no documentados "
     "(≈6,5 / 10,5 / 14,0 k € implícitos). Contradice el equilibrio de 409,5 t."),
    ("payback_ano4", "Retorno positivo en año 4 (+703,75 €)", "+703,75 €", "infografía",
     "no reproducible", "no_válido",
     "No se reproduce con ninguna combinación de los parámetros facilitados. Con lectura A + personal documento "
     "no se recupera en 5 años (ni plano ni creciendo 300→600)."),
    ("personal_documento", "Personal total", "50.250 €", DOC,
     eur(r["personal"]["documento"]), "confirmado_suma", "17.900 + 15.850 + 5.500 + 11.000."),
    ("personal_6m", "Personal con 6 meses reales", "33.385,25 €", "auditoría v1.1",
     eur(r["personal"]["seis_meses_reales"]), "confirmado",
     "35.839×0,5×6/12 = 8.959,75; 31.702×0,5×6/12 = 7.925,50; + 5.500 + 11.000. Diferencia 16.864,75 €."),
    ("personal_redondeos", "Redondeos de personal", "17.900 / 15.850 / 5.500 / 11.000", DOC,
     "17.919,50 / 15.851,00 / 5.484,33 / 11.050,67", "redondeo",
     f"Con bases exactas el total a 6 meses sería {eur(r['personal']['exacto_base_anual'])}."),
    ("bases_salariales", "Bases anuales oficial 16.453 € y peón 16.576 €", "16.453 / 16.576 €", DOC,
     "SMI 2025 = 1.184 €×14 = 16.576 €", "riesgo",
     "La base del peón coincide con el SMI 2025 (RD 87/2025, BOE-A-2025-2576); la del oficial (16.453 €) es inferior al SMI 2025. "
     "No constan cotizaciones a cargo de la empresa: el coste de personal está infravalorado."),
    ("presupuesto", "Presupuesto 78.750 € y techo 84.350 €", "78.750 / 84.350 €", "auditoría v1.1",
     "78.750 = 70.250 + 8.500 (capex); 84.350 − 78.750 = 5.600", "confirmado_sin_soporte",
     "La reserva de 5.600 € no sale de ningún cálculo y no hay presupuestos de proveedores."),
    ("ahorro_neto", "Ahorro neto 43,60 €/t", "43,60 €/t", DOC, "95,00 − 51,40 = 43,60", "aritmética_correcta",
     "El 95 €/t y el 51,40 €/t no están verificados en fuente pública."),
    ("coste_evitado_linea_base", "Coste evitado 95 €/t (vertedero/incineración)", "95 €/t", DOC,
     "SIN FUENTE", "riesgo_alto",
     "El AMB ya contrata el tratamiento de la fracción vegetal municipal (CER 200201, incluye hojas) de los municipios "
     "metropolitanos, El Prat incluido, a un precio máximo de licitación de 32,74 €/t sin IVA (exp. 905451/26). "
     "Si la hoja ya va a esa vía, el coste evitado real sería ≤ 32,74 €/t (y lo paga el AMB), no 95 €/t. "
     f"Con 32,74 €/t el equilibrio sube a {num(ce[32.74]['equilibrio_t_doc'])} t (personal documento) o "
     f"{num(ce[32.74]['equilibrio_t_6m'])} t (6 meses); con 0 €/t, a {num(ce[0.0]['equilibrio_t_doc'])} t."),
    ("impuesto_vertido", "Impuesto estatal 40 €/t vertedero, 20 €/t incineración", "40 / 20 €/t", "auditoría v1.1",
     "Ley 7/2022 art. 93.1.a.1.º y 93.1.d.1.º", "verificado_con_matiz",
     "40 €/t residuos municipales en vertedero no peligrosos; 20 €/t incineración D10; 15 €/t si es incineración R01 (art. 93.1.e). "
     "Son los tipos estatales; en Cataluña rige el impuesto cedido (fila siguiente)."),
    ("impuesto_cedit_cat_2026", "Impuesto cedido de residuos en Cataluña 2026–2031", "no citado en el documento", "ARC, tabla de tipos 2026–2031",
     "ARC, «Tipus gravamen impost cedit de residus 2026-2031»; Decret llei 3/2026, de 24 de març", "verificado",
     "Desde el 26-3-2026: depósito y incineración D10 de residuos municipales 75 €/t (rechazo 56,25 €/t); incineración R01 37,50 €/t "
     "(rechazo 18,75 €/t). Sube cada año hasta 100 €/t (rechazo 75 €/t) a partir de 2031; R01 hasta 50 / 25 €/t. "
     "Hasta el 25-3-2026: 70 / 52,50 €/t. Solo afecta al coste evitado si hoy la hoja acaba en vertedero o incineración, lo que no está documentado."),
    ("arbolado", "Más de 15.000 árboles", ">15.000", DOC, "elprat.cat: «més de 15.000 arbres urbans»",
     "verificado", "Las Directrius de Manteniment de l'Arbrat Viari (2019, aprobadas JGL 8-6-2020) indican que el plátano es casi una cuarta parte del arbolado viario inventariado."),
    ("masa_300t", "300 t/temporada de hoja", "300 t", DOC, "no verificado", "pendiente",
     "No hay pesadas reales (auditoría v1.1). Sin dato público localizado para El Prat. La unidad NO está definida: no consta si son t frescas "
     "(tal como se recogen), secas o mezcla con poda. Estimación v1.2c (arbolado/informe.md): hoja fresca recogible sobre viario 20–58 t de media según la copa "
     "por satélite (P5–P95 entre 12 y 84 t) y 98–135 t con kg/árbol de Vitoria-Gasteiz; 300 t no se alcanza en ningún escenario (P < 0,1 %)."),
    ("lotes_sql", "LOT-2026-001..003 (42,5 / 38,0 / 45,0 t)", "125,5 t", "SQL de Lázaro", "no verificado",
     "ejemplo", "La auditoría dice que no hay pesadas reales: se tratan como ejemplo hasta que Lázaro lo confirme."),
    ("p_ast", "Precio astilla 175 €/t", "175 €/t", DOC, "no verificado", "riesgo_alto",
     "Según el índice AVEBIOM de astilla (leído a través del buscador; no pude descargar el PDF), el precio medio 2025 al "
     "consumidor fue 146,41 €/t con IVA y transporte, para astilla de madera A1/A2 ISO 17225-4 con H < 35 %. "
     "La hoja no puede venderse como esa astilla: la ISO 17225-4 solo admite madera (tronco, árbol entero, restos forestales, residuos de madera no tratada) "
     "y limita la ceniza a ≤ 1,5 % (A1/A2) o ≤ 3,0 % (B1/B2) en base seca (ficha TFZ Bayern 23BKu001, 2023), mientras que la hoja tiene 4,8–13,1 % "
     "(Pňakovič y Dzurenda 2015) y 11,15 % en pellet de plátano (Mudryk et al. 2021). En v1.2c la hoja va entera a compost y la astilla queda solo para poda leñosa medida aparte."),
    ("p_comp", "Precio compost 12,10 €/t", "12,10 €/t", DOC, "rango público 5–15 €/t", "plausible",
     "Referencia: preus públics del Consorci del Bages 2026 (BOP 30-1-2026): compost agricultura a granel 5 €/t; "
     "horticultura sobre vehículo 15 €/t. No es una tarifa del AMB."),
    ("pci_formula", "PCI(H) = PCS(1−H) − 2,447·H", "PCS 18,5 MJ/kg", DOC, "ISO 18125:2017", "corregir",
     "La norma aplica q_net,ar = q_net,d·(1 − 0,01M) − 0,02443·M: parte del PCI en base seca, no del PCS, y usa 2,443. "
     "Con la fórmula del documento, la hoja de plátano a H = 12,2 % daría 15,94 MJ/kg; el valor medido en pellets de hoja de "
     "plátano (Mudryk et al., Energies 2021, 14, 818) es 14,99 MJ/kg (≈ 6 % menos). Ese estudio mide cenizas de 11,15 % en base seca."),
    ("damm_caldera", "Caldera Damm 9,91 MW", "9,91 MW", DOC, "no verificado", "no_verificado",
     "Las fuentes públicas de Damm describen una cogeneración con turbina de gas de 10,3 MW y trigeneración con biogás en "
     "El Prat; no se ha encontrado una caldera de biomasa. Sin acuerdo con Damm."),
    ("tarifa_ecoparc", "Tarifa Ecoparc Zona Franca 51,40 €/t", "51,40 €/t", DOC, "no localizada", "no_verificado",
     "No se ha localizado en fuente pública del AMB."),
]
cifras.insert(0, ("escenario_base_v1_2", "Escenario BASE v1.2: personal ya contratado (caja incremental 0)",
     "D1 decidido", "Lázaro López Paz, 22-11-2026: «Son empleados ya contratados»",
     f"año 1 A {eur(BASE['ano1_A'])}; B {eur(BASE['ano1_B'])}; equilibrio A {num(BASE['equilibrio_A_t'])} t, B {num(BASE['equilibrio_B_t'])} t",
     "base_vigente",
     "Costes de caja a 300 t: recogida 7.500 + transporte 4.500 + astilladora 2.500 + seguro 5.500 = 20.000 €. "
     "Las vistas con personal del documento (50.250 €) y 6 meses (33.385,25 €) se mantienen como coste de oportunidad, no como caja."))
inconsistencias = [
    {"id": "I1", "descripcion": "70 % + 45 % sumados sobre la misma masa (115 %)", "valor_documento": "51.463,50 €",
     "valor_corregido": f"lectura A {eur(r['lectura_A']['total'])} / lectura B {eur(r['lectura_B']['total'])}"},
    {"id": "I2", "descripcion": "Equilibrio con costes variables tratados como fijos", "valor_documento": "409,5 t",
     "valor_corregido": f"{num(eq['A_documento'])} t (lectura A, personal documento)"},
    {"id": "I3", "descripcion": "Retorno en año 4 (+703,75 €) no reproducible", "valor_documento": "año 4",
     "valor_corregido": "no se recupera en 5 años con lectura A + personal documento"},
    {"id": "I4", "descripcion": "Gráfico de turnos extra incompatible con 409,5 t", "valor_documento": "−9,5 k € a 420 t",
     "valor_corregido": f"cruce por cero ≈ {num(r['interpolacion_grafico_turnos_t'])} t según el propio gráfico"},
    {"id": "I5", "descripcion": "Personal «50 % × 6 meses» calculado como año completo", "valor_documento": "50.250 €",
     "valor_corregido": eur(r["personal"]["seis_meses_reales"])},
    {"id": "I6", "descripcion": "Gráfico de sensibilidad: puntos de precio con el método «todo fijo»",
     "valor_documento": "150 €/t → 456,0 t; 200 €/t → 371,6 t",
     "valor_corregido": "150 €/t → " + num([x for x in r['sensibilidad']['p_ast'] if x['p_ast'] == 150][0]['equilibrio_t']) +
     " t; 200 €/t → " + num([x for x in r['sensibilidad']['p_ast'] if x['p_ast'] == 200][0]['equilibrio_t']) + " t (lectura A)"},
    {"id": "I7", "descripcion": "Puntos de humedad del gráfico (453,4 / 507,7 / 558,2 t) no reproducibles: falta la humedad de cada punto",
     "valor_documento": "453,4 / 507,7 / 558,2 t", "valor_corregido": "ver tabla de sensibilidad a H (supuesto H_ref = 0,35)"},
    {"id": "I8", "descripcion": "−20.160,95 € no incluye el capex anualizado de 1.000 €/año que se menciona",
     "valor_documento": "−20.160,95 €", "valor_corregido": eur(r["ano1_A_documento_con_capex_1000"])},
    {"id": "I9", "descripcion": "Regla de lotes sin definir para H ≤ 35 % e impropios entre 2 % y 3 %",
     "valor_documento": "", "valor_corregido": "se marca «revision_manual» (decisión D6)"},
    {"id": "I10", "descripcion": "Objetivo de impropios < 5 % frente a rechazo > 3 %", "valor_documento": "5 % / 3 %",
     "valor_corregido": "el umbral operativo efectivo es 3 % (AMB admite ≤ 5 % para fracción vegetal)"},
    {"id": "I11", "descripcion": "Fórmula PCI con PCS en lugar de PCI seco", "valor_documento": "PCS 18,5; 2,447",
     "valor_corregido": "usar PCI seco medido y 2,443 (ISO 18125)"},
    {"id": "I12", "descripcion": "Bases salariales sin cotizaciones empresariales y una por debajo del SMI 2025",
     "valor_documento": "16.453 €", "valor_corregido": "pendiente de convenio/tabla salarial real"},
]
fuentes = [
    {"id": "F20", "titulo": "ARC, Tipus gravamen impost cedit de residus 2026-2031 (Decret llei 3/2026)", "ref": "residus.gencat.cat",
     "url": "https://residus.gencat.cat/web/.content/home/consultes_i_tramits_-_nou/impost_cedit_residus/tipus_impositius_impost_cedit_residus_2026_2031.pdf",
     "uso": "tipos del impuesto cedido 2026–2031"},
    {"id": "F21", "titulo": "TFZ Bayern, Merkblatt 23BKu001 «Qualitätshackschnitzel nach DIN EN ISO 17225-4» (2023)", "ref": "TFZ",
     "url": "https://www.tfz.bayern.de/mam/cms08/biogenefestbrennstoffe/dateien/23bku001_mb_spezifikationen_holzhackschnitzel_a.pdf",
     "uso": "origen y ceniza máxima de la astilla A1/A2/B1/B2"},
    {"id": "F22", "titulo": "Pňakovič y Dzurenda 2015, BioResources 10(3):5563-5572", "ref": "doi 10.15376/biores.10.3.5563-5572",
     "url": "https://doi.org/10.15376/biores.10.3.5563-5572", "uso": "ceniza de hoja 4,8–13,1 % base seca; humedad al caer 36,1–46,9 %"},
    {"id": "F1", "titulo": "Ley 7/2022, de residuos y suelos contaminados para una economía circular", "ref": "BOE-A-2022-5809",
     "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809", "uso": "arts. 4, 5, 11.3, 11.4, 25, 28, 93"},
    {"id": "F2", "titulo": "AMB, plec tècnic servei de tractament de la fracció vegetal (exp. 905451/26)", "ref": "contractaciopublica.cat doc. 302601953",
     "url": "https://contractaciopublica.cat/portal-api/descarrega-document/302601953/FC93F5E7DFD68DA43B394AB9D5EF76BF", "uso": "CER 200201, hojas incluidas, impropios ≤ 5 %, El Prat en el ámbito"},
    {"id": "F3", "titulo": "AMB, plec administratiu del mismo expediente", "ref": "contractaciopublica.cat doc. 302601952",
     "url": "https://contractaciopublica.cat/portal-api/descarrega-document/302601952/BAB2F1E0BDE82DCE3E975F7C2857BD1A", "uso": "precio máximo 32,74 €/t sin IVA; presupuesto 949.509,10 €; 2 años + 2 prórrogas"},
    {"id": "F4", "titulo": "Ajuntament del Prat, «L'arbrat i el verd urbà»", "ref": "elprat.cat",
     "url": "https://www.elprat.cat/el-prat-ciutat-i-territori/emergencia-climatica/biodiversitat-i-verd-urba/larbrat-i-el-verd-urba", "uso": "más de 15.000 árboles urbanos"},
    {"id": "F5", "titulo": "Certificado JGL 8-6-2020, Directrius de Manteniment de l'Arbrat Viari", "ref": "seu-e.cat exp. 6353/2018",
     "url": "https://seu-e.cat/documents/1389630/9117304/Directrius+de+Manteniment+de+l%E2%80%99Arbrat+Viari+del+municipi/b78e3da7-e91e-468e-9fe7-640b29a16ee1", "uso": "plátano ≈ 1/4 del arbolado viario"},
    {"id": "F6", "titulo": "ISO 18125:2017 Biocombustibles sólidos. Determinación del poder calorífico", "ref": "ISO 18125:2017",
     "url": "https://webstore.ansi.org/preview-pages/ISO/preview_ISO+18125-2017.pdf", "uso": "fórmula PCI en base húmeda"},
    {"id": "F7", "titulo": "Mudryk et al. (2021) Evaluation of Urban Tree Leaf Biomass…, Energies 14(4) 818", "ref": "doi:10.3390/en14040818",
     "url": "https://doi.org/10.3390/en14040818", "uso": "PCI y cenizas de hoja de plátano"},
    {"id": "F8", "titulo": "Nurmatov et al. (2016) High-Quality Solid Fuel Production from Leaf Litter of Urban Street Trees, Sustainability 8(12) 1249", "ref": "doi:10.3390/su8121249",
     "url": "https://doi.org/10.3390/su8121249", "uso": "cenizas 21,6–40,1 % MS en hoja barrida; 12,0–21,7 % aspirada"},
    {"id": "F9", "titulo": "Real Decreto 87/2025, SMI 2025", "ref": "BOE-A-2025-2576", "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2025-2576", "uso": "1.184 €/mes"},
    {"id": "F10", "titulo": "Consorci del Bages, Ordenança fiscal núm. 2 (BOP Barcelona 30-1-2026)", "ref": "CVE 202610018434",
     "url": "https://bop.diba.cat/anuncio/descargar-pdf/3891554", "uso": "precios de compost 5–15 €/t (referencia, no AMB)"},
    {"id": "F11", "titulo": "Damm: información corporativa y nota de prensa 21-5-2025", "ref": "dammcorporate.com",
     "url": "https://www.dammcorporate.com/es/damm-evita-la-emision-de-5000-toneladas-de-co2-anuales-con-el-uso-del-biogas", "uso": "cogeneración gas 10,3 MW y biogás; sin caldera de biomasa localizada"},
    {"id": "F12", "titulo": "AVEBIOM, Índice de precios de astilla", "ref": "avebiom.org", "url": "https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/",
     "uso": "146,41 €/t media 2025 (verificación parcial, PDF no descargable)"},
]
ver = {
    "meta": {"titulo": "CicloHOJA El Prat · Verificación de cifras (v1.2)", "autor": AUTOR, "orcid": ORCID,
             "fecha": "2026-11-22", "naturaleza": AVISO, "version": "1.2-verificacion", "derechos": "Texto original; sin material de terceros copiado. Las fuentes se citan, no se reproducen."},
    "objetivo": "Comprobar cada cifra clave de CicloHOJA, indicar su fuente y si el recálculo la confirma, y corregir las erróneas.",
    "datos_clave": [{"id": a, "cifra": b, "valor_documento": c, "fuente": d, "recalculo": e, "estado": f, "nota": g}
                    for a, b, c, d, e, f, g in cifras],
    "inconsistencias": inconsistencias,
    "fuentes": fuentes,
    "tareas": ["Lázaro confirma las definiciones de las lecturas A y B", "Lázaro confirma el origen de LOT-2026-001..003",
               "Obtener la línea base real de la hoja (destino y coste actuales)"],
    "riesgos": ["coste evitado sobrevalorado", "precio de astilla optimista", "calidad de la hoja como combustible"],
    "escenario_base": BASE,
    "decisiones": ["D1 DECIDIDO (Lázaro, 22-11-2026): personal = coste de oportunidad, caja 0", "D2 partición", "D3 coste evitado", "D4 gestor externo/instalación propia", "D5 lotes", "D6 regla 2–3 %"],
    "proximo_paso": "Revisión por Lázaro de este informe antes de cualquier publicación (vía Jefe de gabinete).",
}
Path("verificacion.json").write_text(json.dumps(nonull(ver), ensure_ascii=False, indent=2), encoding="utf-8")

md = [f"# CicloHOJA El Prat · Verificación de cifras (v1.2)\n",
      f"**Autor:** {AUTOR} · ORCID {ORCID} · 22-11-2026\n", f"> {AVISO}\n",
      "Estados: *E2* = dato del documento de Lázaro pendiente de verificar. Todas las cifras recalculadas salen de `modelo.py` + `inputs.yaml`.\n",
      "## Cifras clave\n", "| Cifra | Documento | Fuente | Recálculo | Estado | Nota |", "|---|---|---|---|---|---|"]
for a, b, c, d, e, f, g in cifras:
    md.append(f"| {b} | {c} | {d} | {e} | {f} | {g} |")
md += ["\n## Inconsistencias y valor corregido\n", "| Id | Descripción | Documento | Corregido |", "|---|---|---|---|"]
md += [f"| {i['id']} | {i['descripcion']} | {i['valor_documento']} | {i['valor_corregido']} |" for i in inconsistencias]
md += ["\n## Escenario BASE v1.2 (D1 decidido: personal ya contratado, caja incremental 0)\n",
       "Fuente de la decisión: Lázaro López Paz, 22-11-2026, «Son empleados ya contratados». El coste de oportunidad sigue existiendo "
       "(esas horas dejan de dedicarse a otro trabajo municipal) y la dedicación debe acordarse con el Ajuntament.\n",
       "| Coste evitado | Año 1 A | Equilibrio A | p_ast mínimo A | Año 1 B | Equilibrio B | p_ast mínimo B | ¿Viable a 300 t? |",
       "|---|---|---|---|---|---|---|---|"]
md += [f"| {num(x['coste_evitado'],2)} €/t | {eur(x['ano1_A'])} | {num(x['equilibrio_A_t'])} t | {eur(x['precio_astilla_minimo_A'])}/t | "
       f"{eur(x['ano1_B'])} | {num(x['equilibrio_B_t'])} t | {eur(x['precio_astilla_minimo_B'])}/t | A {x['viable_300t_A']} / B {x['viable_300t_B']} |"
       for x in BASE["coste_evitado_casos"]]
md += ["\nUn precio mínimo negativo significa que el resultado es positivo aunque la astilla se entregue gratis. "
       "Con coste evitado 0 el margen es muy estrecho en lectura A (precio mínimo 164,19 €/t, por encima de la referencia AVEBIOM de 146,41 €/t para astilla de madera de calidad).\n"]
md += ["\n## Vistas de coste de oportunidad: equilibrio (t/temporada) según el personal imputado\n", "| Ingresos | Personal documento (oportunidad) | Personal 6 meses (oportunidad) | BASE: caja 0 |", "|---|---|---|---|"]
for lect, nom in (("v2x", "v2.x (115 %, erróneo)"), ("A", "Lectura A"), ("B", "Lectura B")):
    md.append(f"| {nom} | {num(eq[lect+'_documento'])} | {num(eq[lect+'_seis_meses_reales'])} | {num(eq[lect+'_oportunidad'])} |")
md += ["\n## Sensibilidad (vista de oportunidad: lectura A, personal documento, 300 t)\n",
       "Precio astilla → equilibrio: " + "; ".join(f"{x['p_ast']} €/t → {num(x['equilibrio_t'])} t" for x in r["sensibilidad"]["p_ast"]) + ".\n",
       "Partición seca *s* → equilibrio: " + "; ".join(f"s = {num(x['s'],2)} → {num(x['equilibrio_t'])} t" for x in r["sensibilidad"]["particion_s"]) + ".\n",
       "Humedad H (precio ∝ PCI(H)/PCI(0,35); H_ref = 0,35 es un supuesto) → equilibrio: " + "; ".join(f"H = {num(x['h'],2)} → {num(x['equilibrio_t'])} t" for x in r["sensibilidad"]["humedad"]) + ".\n",
       "Coste evitado → equilibrio (personal documento / 6 meses): " + "; ".join(f"{num(x['coste_evitado'],2)} €/t → {num(x['equilibrio_t_doc'])} / {num(x['equilibrio_t_6m'])} t" for x in r["sensibilidad"]["coste_evitado"]) + ".\n",
       "\n## Fuentes públicas consultadas\n"]
md += [f"- [{f['id']}] {f['titulo']} ({f['ref']}). {f['url']}. Uso: {f['uso']}." for f in fuentes]
import json as _jr
_rev = _jr.loads(Path("arbolado/datos/revisiones_externas.json").read_text(encoding="utf-8"))
ver["revisiones_externas"] = _rev
Path("verificacion.json").write_text(json.dumps(nonull(ver), ensure_ascii=False, indent=2), encoding="utf-8")
md += ["\n## Revisiones externas (22-11-2026)\n",
       "Dos agentes revisores, en solo lectura, revisaron la estimación de hoja: «Oráculo Mesoscópico» (`/workspace/oraculo_tmp/ciclohoja_review/revision.md`) y "
       "«AGs-Core Supervisor» (`/workspace/agsgpt/supervision/revision_ciclohoja_2026-11-22.md`). Cada afirmación se comprobó con el código, los datos o la fuente original antes de aplicarla.\n",
       "| Revisor | Hallazgo | Veredicto | Comprobación | Cambio aplicado |", "|---|---|---|---|---|"]
md += [f"| {x['revisor']} | {x['hallazgo']} | {x['veredicto']} | {x['comprobacion']} | {x['cambio']} |" for x in _rev["hallazgos"]]
md += ["\n## Lo que no se ha podido verificar\n",
       "- 300 t/temporada, r_ast 0,70 y r_comp 0,45 (requieren ensayo).",
       "- 175 €/t (astilla), 95 €/t (coste evitado), 51,40 €/t (Ecoparc), costes de recogida/transporte, seguro y astilladora (sin presupuestos).",
       "- Caldera de biomasa de Damm de 9,91 MW.", "- Requisitos concretos de la ARC para este flujo (no localizados; hay que consultarlos).",
       "- Reglamento (UE) 2019/1009, RD 506/2013 y Ley 20/2009: verificados su existencia y su objeto; su aplicación concreta al proyecto depende de la consulta a la ARC."]
Path("verificacion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("verificacion ok")
