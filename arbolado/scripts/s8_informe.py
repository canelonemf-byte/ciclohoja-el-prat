"""Genera arbolado/informe.md e informe.json a partir de los resultados de s1–s7 (solo JSON/CSV; sin librerías geo)."""
import csv
import json
import sys
from pathlib import Path

A = Path(__file__).resolve().parents[1]
R = A.parent
D = A / "datos"
sys.path.insert(0, str(R))
import modelo as M  # noqa: E402

chm = json.load(open(D / "copa_chm_meta.json"))
wc = json.load(open(D / "copa_worldcover.json"))
val = json.load(open(D / "validacion_chm_osm.json"))
osm = json.load(open(D / "osm_resumen.json"))
hoj = json.load(open(D / "hojarasca.json"))
arc = json.load(open(D / "arc_residus_prat.json"))
lim = json.load(open(D / "limite_municipal.geojson"))["features"][0]["properties"]
plant = list(csv.DictReader(open(D / "plantaciones_por_ano.csv", encoding="utf-8")))
base = M.calcular(M.cargar())["escenario_base"]
AUTOR = "Lázaro López Paz, El Prat de Llobregat, Barcelona, España + asistencia de IA"
AVISO = ("Propuesta ciudadana independiente. No es un documento del Ajuntament del Prat ni de ninguna administración; "
         "los organismos citados solo aparecen como fuentes o como partes a las que se propone o consulta.")


def n(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


u3, u2, u5 = chm["umbrales_m"]["3"], chm["umbrales_m"]["2"], chm["umbrales_m"]["5"]
w21, w20 = wc["worldcover_2021_v200"]["zonas"], wc["worldcover_2020_v100"]["zonas"]
arc_rows = sorted(arc, key=lambda r: int(r["any"]))
poda = {int(r["any"]): float(r["poda_i_jardineria"]) for r in arc_rows}
pob = {int(r["any"]): int(r["poblaci"]) for r in arc_rows}
poda10 = sum(poda[y] for y in range(2015, 2025)) / 10

fuentes = [
    {"id": "A1", "titulo": "Ajuntament del Prat, «L'arbrat i el verd urbà»", "url": "https://www.elprat.cat/el-prat-ciutat-i-territori/emergencia-climatica/biodiversitat-i-verd-urba/larbrat-i-el-verd-urba", "dato": "más de 15.000 árboles urbanos"},
    {"id": "A2", "titulo": "Ajuntament del Prat, «El Prat planta més de mil arbres nous» (25-3-2025)", "url": "https://www.elprat.cat/actualitat/noticies/el-prat-planta-mes-de-mil-arbres-nous", "dato": "más de 7.000 árboles en el núcleo urbano; más de 1.000 plantados en 2025; de 56 a 80 especies; sin plantación en 2023–2024 por la sequía"},
    {"id": "A3", "titulo": "Ajuntament del Prat, campaña anual de plantación (15-1-2026)", "url": "https://www.elprat.cat/actualitat/noticies/arrenca-la-nova-campanya-anual-de-plantacio-darbrat-urba-la-ciutat", "dato": "340 árboles previstos en la campaña 2026; se retiran olmos, chopos y negundos"},
    {"id": "A4", "titulo": "Certificado JGL 8-6-2020, Directrius de Manteniment de l'Arbrat Viari (exp. 6353/2018)", "url": "https://seu-e.cat/documents/1389630/9117304/Directrius+de+Manteniment+de+l%E2%80%99Arbrat+Viari+del+municipi/b78e3da7-e91e-468e-9fe7-640b29a16ee1", "dato": "plátano ≈ 1/4 del arbolado viario inventariado; 9 habitantes/árbol"},
    {"id": "A5", "titulo": "Ajuntament del Prat, «Reunió veïnal … Avinguda del Canal» (29-10-2021)", "url": "https://www.elprat.cat/actualitat/noticies/reunio-veinal-explicar-la-nova-avinguda-del-canal", "dato": "48 árboles previstos en la Av. del Canal"},
    {"id": "G1", "titulo": "OpenStreetMap, consulta Overpass 22-11-2026 (relación 345761; natural=tree)", "url": "https://www.openstreetmap.org/relation/345761", "dato": "límite municipal y 19.575 puntos de árbol (ODbL)"},
    {"id": "G2", "titulo": "ESA WorldCover 10 m 2020 v100 y 2021 v200 (CC BY 4.0)", "url": "https://esa-worldcover.org", "dato": "clase 10 = cubierta arbórea"},
    {"id": "G3", "titulo": "Meta/WRI High Resolution Canopy Height Maps 1 m (Tolan et al. 2024, Remote Sens. Environ. 300:113888; CC BY 4.0)", "url": "https://registry.opendata.aws/dataforgood-fb-forests/", "dato": "altura de dosel ~1 m; imágenes 2009–2020 (≈80 % de 2018–2020)"},
    {"id": "C1", "titulo": "Hill et al. 2022, Urban Ecosystems 25:1097-1109 (Pocatello, EE. UU.), PMC8872876", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8872876/", "dato": "caída de hoja 120–400 g/m²/año entre especies (cestas de 0,21 m² bajo copa; muestras secadas al aire)"},
    {"id": "C2", "titulo": "Bernal et al. 2003, J. Environ. Qual. 32:191-197 (ribera mediterránea, Cataluña)", "url": "https://doi.org/10.2134/jeq2003.1910", "dato": "562,6 ± 10,1 g peso seco/m²/año; 68 % plátano, 32 % aliso"},
    {"id": "C3", "titulo": "Mudryk et al. 2021, Energies 14(4):818", "url": "https://doi.org/10.3390/en14040818", "dato": "humedad tras la recogida (base húmeda, ISO 18134-1) 23,2–32,8 %; plátano 23,4 %; tras una semana sin lluvia; ceniza de pellet de hoja de plátano 11,15 % base seca"},
    {"id": "C4", "titulo": "Pňakovič y Dzurenda 2015, BioResources 10(3):5563-5572", "url": "https://doi.org/10.15376/biores.10.3.5563-5572", "dato": "humedad al caer 36,1–46,9 % (base húmeda); ceniza de hoja seca 4,8–13,1 %"},
    {"id": "C5", "titulo": "Santa Regina 2001, Forestry 74(4):347-358 (Zamora)", "url": "https://doi.org/10.1093/forestry/74.4.347", "dato": "pinar de Pinus pinea: hojarasca 2.400 kg/ha/año, 89 % acícula (213 g/m²)"},
    {"id": "C6", "titulo": "Berg et al. 1999, Ann. For. Sci. 56:625-639", "url": "https://doi.org/10.1051/forest:19990801", "dato": "acícula de Pinus pinea en Doñana 1.210 kg/ha/año"},
    {"id": "N1", "titulo": "TFZ Bayern, Merkblatt 23BKu001 (2023), astilla según DIN EN ISO 17225-4", "url": "https://www.tfz.bayern.de/mam/cms08/biogenefestbrennstoffe/dateien/23bku001_mb_spezifikationen_holzhackschnitzel_a.pdf", "dato": "solo madera como origen; ceniza ≤ 1,5 % (A1/A2) y ≤ 3,0 % (B1/B2) base seca"},
    {"id": "V1", "titulo": "Ayuntamiento de Vitoria-Gasteiz, nota de prensa 13-2-2024", "url": "https://blogs.vitoria-gasteiz.org/medios/2024/02/13/el-ayuntamiento-termina-la-campana-de-recogida-de-hoja-con-mas-de-370-toneladas-recolectadas/", "dato": "más de 370 t de hoja recogida en 16 semanas; a compost en Júndiz"},
    {"id": "V2", "titulo": "Europa Press, 20-11-2026, recogida de hoja en Vitoria-Gasteiz", "url": "https://www.europapress.es/euskadi/noticia-servicio-limpieza-recogido-mas-640-toneladas-hoja-calles-vitoria-gasteiz-20261120183033.html", "dato": "750 t en 2025; 646,8 t a 18-11-2026; 120.000 árboles"},
    {"id": "V3", "titulo": "Europa Press, 23-10-2026, mantenimiento de alcorques en Vitoria-Gasteiz", "url": "https://www.europapress.es/euskadi/noticia-vitoria-gasteiz-adjudica-452000-euros-mantenimiento-mas-40000-alcorques-ciudad-20261023172034.html", "dato": "cerca de 41.000 alcorques individuales en zonas pavimentadas"},
    {"id": "M1", "titulo": "Madridiario, 7-11-2024, campaña de retirada de la hoja", "url": "https://www.madridiario.es/2-000-operarios-400-sopladoras-recoger-hoja-calles-madrid", "dato": "4.076 t en la campaña 2023-24"},
    {"id": "M2", "titulo": "Diario de Madrid (Ayuntamiento), 24-11-2022, «La segunda vida de la hoja caduca»", "url": "https://diario.madrid.es/blog/2022/11/24/la-segunda-vida-de-la-hoja-caduca/", "dato": "cerca de 300.000 árboles en las calles (aproximado)"},
    {"id": "P1", "titulo": "AVEBIOM, Índice de precios de biocombustibles (astilla)", "url": "https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/", "dato": "astilla 3T2026: 149,78 €/t; 2T2026: 149,42 €/t; media 2025: 146,41 €/t (con IVA y transporte 100 km; A1/A2, H<35 %) — leído en el buscador; PDF no descargable"},
    {"id": "P2", "titulo": "AMB, licitación 905451/26 tratamiento de fracción vegetal (PCAP)", "url": "https://contractaciopublica.cat/portal-api/descarrega-document/302601952/BAB2F1E0BDE82DCE3E975F7C2857BD1A", "dato": "precio máximo 32,74 €/t sin IVA"},
    {"id": "P3", "titulo": "ARC, Tipus gravamen impost cedit de residus 2026–2031 (Decret llei 3/2026)", "url": "https://residus.gencat.cat/web/.content/home/consultes_i_tramits_-_nou/impost_cedit_residus/tipus_impositius_impost_cedit_residus_2026_2031.pdf", "dato": "desde 26-3-2026: depósito residuos municipales 75 €/t, rebuig 56,25 €/t; incineración D10 75 / 56,25 €/t; R01 37,50 / 18,75 €/t"},
    {"id": "P4", "titulo": "Consorci del Bages, Ordenança fiscal núm. 2 (BOP Barcelona 30-1-2026)", "url": "https://bop.diba.cat/anuncio/descargar-pdf/3891554", "dato": "compost agricultura a granel 5 €/t; horticultura sobre vehículo 15 €/t"},
    {"id": "P5", "titulo": "BOE-B-2018-39527, formalización del contrato de limpieza y recogida de El Prat", "url": "https://www.boe.es/buscar/doc.php?id=BOE-B-2018-39527", "dato": "FCC; formalizado 1-7-2018; adjudicación 8.530.291,40 € netos (9.383.320,55 € con IVA); valor estimado 92.605.112,03 €"},
    {"id": "R1", "titulo": "Generalitat (ARC), Estadístiques de residus municipals (dataset 69zu-w48s)", "url": "https://analisi.transparenciacatalunya.cat/d/69zu-w48s", "dato": "poda i jardineria recogida en El Prat por año"},
]
precios = [
    {"concepto": "astilla de madera A1/A2 (consumidor, con IVA y transporte)", "valor": "149,78 €/t (3T2026)", "fuente": "P1", "estado": "verificación parcial"},
    {"concepto": "tratamiento fracción vegetal AMB (máximo licitación, sin IVA)", "valor": "32,74 €/t", "fuente": "P2", "estado": "verificado"},
    {"concepto": "impuesto cedido Cataluña: depósito residuos municipales / rebuig", "valor": "75,00 / 56,25 €/t (desde 26-3-2026)", "fuente": "P3", "estado": "verificado"},
    {"concepto": "impuesto cedido Cataluña: incineración D10 municipales / rebuig", "valor": "75,00 / 56,25 €/t", "fuente": "P3", "estado": "verificado"},
    {"concepto": "impuesto cedido Cataluña: incineración R01 municipales / rebuig", "valor": "37,50 / 18,75 €/t", "fuente": "P3", "estado": "verificado"},
    {"concepto": "compost (referencia de consorcio catalán, no AMB)", "valor": "5–15 €/t", "fuente": "P4", "estado": "verificado"},
    {"concepto": "contrato de limpieza viaria y recogida de El Prat (global)", "valor": "8.530.291,40 € netos (adjudicación 2018)", "fuente": "P5", "estado": "verificado; no desglosa la recogida de hoja"},
]
tareas = [
    "Pedir al Ajuntament el inventario de arbolado (especie, coordenadas, fecha de plantación, estado) en formato abierto (D10)",
    "Pedir al Ajuntament/FCC las toneladas de hoja recogidas por mes y su destino (separadas de la poda)",
    "Validar en campo una muestra de árboles OSM y de copas detectadas",
    "Medir en el piloto la fracción recogible (f), la humedad y los impropios de la hoja tal como se recoge",
    "Definir la unidad de masa_base_t (t frescas tal como se recogen) y documentar el coste evitado real (destino actual de la hoja)",
    "Medir aparte la poda leñosa (única fracción candidata a astilla)",
    "Afinar la copa viaria con el LiDAR del ICGC",
    "Actualizar inputs.yaml con la masa medida",
]
riesgos = [
    "La teledetección infravalora el arbolado viario: solo el 22,9 % de los puntos OSM urbanos tienen dosel ≥ 3 m en el CHM",
    "El CHM usa imágenes de 2009–2020: no recoge las plantaciones de 2025–2026",
    "OSM no es un inventario oficial: posiciones y completitud no verificadas; casi sin especie (55 de 19.575) ni fecha",
    "Los coeficientes de caída foliar no son de El Prat (EE. UU. y bosque ripario); proporción de caducifolios desconocida",
    "La fracción recogible es un supuesto y la franja viaria usa semianchuras supuestas",
    "La hoja no es astilla ISO 17225-4 (ceniza 4,8–13,1 % frente a ≤ 1,5–3,0 %): solo compost; sin astilla la línea hoja no alcanza el equilibrio en ningún escenario",
    "El coste evitado de 95 €/t no tiene fuente y decide la viabilidad; las 300 t no tienen unidad definida",
    "Hill et al. 2022 pesa hoja secada al aire (no en estufa): posible ligera sobrestimación de la masa fresca",
]
decisiones = [
    "D10: ¿solicitar formalmente el inventario municipal de arbolado?",
    "D11: ¿sustituir 300 t por un rango de referencia hasta medir (por ejemplo 20–135 t de hoja fresca recogible)?",
    "D12: ¿separar en el proyecto la línea hoja (compost) de la línea poda leñosa (astilla)?",
]
info = {
    "meta": {"titulo": "CicloHOJA El Prat · Arbolado, copa, hoja caída y precios", "autor": AUTOR, "orcid": "0000-0001-8601-1963",
             "fecha": "2026-11-22", "version": "1.2c-arbolado (revisada)", "naturaleza": AVISO,
             "licencias_datos": "OSM © colaboradores de OpenStreetMap (ODbL); ESA WorldCover y Meta/WRI CHM (CC BY 4.0)",
             "derechos": "Texto original; sin texto de terceros copiado. Los datos se citan con su licencia."},
    "objetivo": "Estimar con datos abiertos cuántos árboles y cuánta copa hay en El Prat, cuánta hoja cae y se puede recoger, con precios reales, y montar un registro local de árboles y plantaciones.",
    "datos_clave": {
        "termino_municipal_ha_osm": lim["area_ha"],
        "arboles_urbanos_oficial": "más de 15.000 (A1); más de 7.000 solo en el núcleo urbano (A2)",
        "inventario_oficial_abierto": "no publicado (39 conjuntos de El Prat en dadesobertes.seu-e.cat, ninguno de arbolado)",
        "arboles_osm": osm,
        "arbolado_viario_estimado_por_ratio": {"habitantes_2019": pob[2019], "ratio_hab_arbol": 9, "arboles_viarios": round(pob[2019] / 9)},
        "especies": "sin recuento por especie publicado; plátano ≈ 1/4 del viario (A4); 80 especies en 2025 (A2)",
        "copa_chm_1m_ha": {"2m": u2, "3m": u3, "5m": u5},
        "copa_worldcover_ha": {"2021": {k: v["arbolado_ha"] for k, v in w21.items()}, "2020": {k: v["arbolado_ha"] for k, v in w20.items()}},
        "validacion_chm_vs_osm": val,
        "copas_detectadas_experimental": chm["copas_detectadas_experimental"],
        "hoja_caida": hoj,
        "poda_i_jardineria_arc_t": poda,
        "poda_i_jardineria_media_2015_2024_t": round(poda10, 1),
        "precios": precios,
        "plantaciones_por_ano": plant,
        "lineas_separadas_base": base["lineas_separadas"],
        "revisiones_externas": json.load(open(D / "revisiones_externas.json", encoding="utf-8")),
    },
    "fuentes": fuentes,
    "tareas": tareas, "riesgos": riesgos, "decisiones": decisiones,
    "proximo_paso": "Lázaro decide D10, D11 y D12; la solicitud de inventario se redacta y pasa por el Jefe de gabinete antes de enviarse.",
}


def nonull(o):
    if o is None:
        return ""
    if isinstance(o, dict):
        return {k: nonull(x) for k, x in o.items()}
    if isinstance(o, list):
        return [nonull(x) for x in o]
    return o


(A / "informe.json").write_text(json.dumps(nonull(info), ensure_ascii=False, indent=2, default=str).replace("Infinity", "\"sin equilibrio\""), encoding="utf-8")

h = hoj
ER, EA, NR = h["escenarios_recogible"], h["escenarios_por_arbol_ciudades"], h["no_recogible_hoja_fresca_t"]
C3 = h["copa_3m_por_categoria_ha"]
LS = base["lineas_separadas"]
eqs = lambda x: "sin equilibrio" if x == float("inf") else f"{n(x)} t"  # noqa: E731
md = [
    "# CicloHOJA El Prat · Arbolado, copa, hoja caída y precios (v1.2c, revisada)\n",
    f"**Autor:** {AUTOR} · ORCID 0000-0001-8601-1963 · 22-11-2026\n", f"> {AVISO}\n",
    "## 1. Inventario de árboles\n",
    "- **Dato oficial:** más de 15.000 árboles urbanos [A1]; más de 7.000 solo en el núcleo urbano [A2]. "
    f"Con la ratio de 9 habitantes/árbol viario [A4] y 64.599 habitantes en 2019 [R1] salen ≈ {n(pob[2019]/9,0)} árboles viarios (cálculo propio).",
    "- **Inventario abierto:** el Ajuntament no publica su inventario. De los 39 conjuntos de El Prat en el portal de datos abiertos, ninguno es de arbolado. "
   ,
    f"- **OpenStreetMap:** {n(osm['nodos_arbol'],0)} puntos de árbol (urbano {n(osm['por_zona'].get('urbano',0),0)}, resto {n(osm['por_zona'].get('resto',0),0)}) y {osm['tree_row_ways']} alineaciones. "
    f"Solo {osm['con_especie']} tienen especie y {osm['con_fecha']} fecha: **no permite saber la mezcla de especies ni la proporción de caducifolios**.",
    "- **Especies (cualitativo):** plátano ≈ 1/4 del viario [A4]; 80 especies en 2025 frente a 56 en 2018 [A2]; especies citadas en las noticias de plantación: *Celtis australis*, *Tipuana tipu*, *Melia azedarach*, *Paulownia*, *Prunus*, *Albizia*, *Fraxinus*, *Styphnolobium*, *Acer campestre*, *Callistemon*, *Koelreuteria* [A2, A3]; se retiran olmos, chopos y negundos [A3]. Proporción caducifolio/perenne: **sin dato**.\n",
    "## 2. Copa arbórea por satélite\n",
    "| Fuente | Resolución | Municipio | Urbano | Aeropuerto | Resto (Delta, playas) |", "|---|---|---|---|---|---|",
    f"| Meta/WRI CHM, dosel ≥ 2 m | ~1 m | {n(u2['municipio'])} ha | {n(u2['urbano'])} | {n(u2['aeropuerto'])} | {n(u2['resto'])} |",
    f"| Meta/WRI CHM, dosel ≥ 3 m | ~1 m | {n(u3['municipio'])} ha | {n(u3['urbano'])} | {n(u3['aeropuerto'])} | {n(u3['resto'])} |",
    f"| Meta/WRI CHM, dosel ≥ 5 m | ~1 m | {n(u5['municipio'])} ha | {n(u5['urbano'])} | {n(u5['aeropuerto'])} | {n(u5['resto'])} |",
    f"| ESA WorldCover 2021 v200 | 10 m | {n(w21['municipio']['arbolado_ha'])} ha | {n(w21['urbano']['arbolado_ha'])} | {n(w21['aeropuerto']['arbolado_ha'])} | {n(w21['resto']['arbolado_ha'])} |",
    f"| ESA WorldCover 2020 v100 | 10 m | {n(w20['municipio']['arbolado_ha'])} ha | {n(w20['urbano']['arbolado_ha'])} | {n(w20['aeropuerto']['arbolado_ha'])} | {n(w20['resto']['arbolado_ha'])} |",
    f"\nTérmino municipal según OSM: {n(lim['area_ha'])} ha (la cifra oficial de superficie no se ha contrastado). Zonas: urbano = usos OSM residencial, comercial, industrial y parques; aeropuerto = aeroway=aerodrome.\n",
    f"- **Contar árboles uno a uno no es posible con 10 m** (WorldCover). Con el CHM de 1 m se probó una detección de copas por máximos locales (≥ 5 m): {n(chm['copas_detectadas_experimental']['total'],0)} copas, solo {chm['copas_detectadas_experimental']['por_zona'].get('urbano',0)} en zona urbana. **No es un recuento válido.**",
    f"- **Validación:** solo el {n(val['urbano']['pct_ge_3m'])} % de los puntos OSM urbanos tienen dosel ≥ 3 m en el CHM (el {n(val['resto']['pct_ge_3m'])} % fuera). El satélite infravalora el arbolado viario: copas estrechas, árboles jóvenes, imágenes de 2009–2020 y posiciones OSM no verificadas.",
    "- No se han usado el LiDAR del ICGC ni el Copernicus HRL Tree Cover Density (requieren descarga por hojas o registro); son el siguiente paso para afinar.",
    "- Mapa: `mapa_copa.png`.\n",
    "## 3. Hoja caída y hoja recogible (v1.2c, revisada)\n",
    "> Revisada el 22-11-2026 tras dos revisiones externas, comprobadas una a una (detalle en `verificacion.md` y `datos/revisiones_externas.json`). "
    "**Se retira el rango 17,4 / 167,9 / 660,2 t de la v1.2b**: mezclaba dos estimadores de copa (22,3 ha medida y 22,3/0,229 sin justificar), "
    "multiplicaba todos los extremos a la vez y aplicaba la fracción recogible a toda la copa urbana.\n",
    "Fórmula: hoja fresca recogible = copa (ha) × caída (t/ha/año) / (1 − H) × f. Caída 1,2–4,0 t/ha de copa [C1]; techo de sensibilidad 5,626 t/ha [C2]; "
    "H (base húmeda) 0,234–0,469 [C3, C4]; f = 0,5 / 0,7 / 0,9 (**supuesto**). Monte Carlo: n = 1.000.000, semilla 20261122, triangulares con moda en el punto medio "
    "(supuesto; con solo intervalos publicados). Sensibilidades: uniformes y techo de Bernal.\n",
    f"**Dónde está la copa** (CHM ≥ 3 m, ha; franja viaria = eje OSM de calles y aceras ± semianchura supuesta por tipo de vía): viario {n(C3['viario'])} · parque {n(C3['parque'])} · "
    f"otro urbano {n(C3['otro_urbano'])} · bosque OSM {n(C3['bosque_aciculifolio'] + C3['bosque_otro'])} (solo {n(C3['bosque_aciculifolio'])} etiquetado como pinar) · aeropuerto {n(C3['aeropuerto'])} · resto {n(C3['otro_resto'])}. "
    f"Árboles OSM en la franja viaria: {n(h['arboles_osm_por_categoria']['viario'],0)} de 19.575.\n",
    "**Escenarios de hoja recogible (solo viario; t frescas/año)**\n",
    "| Escenario | Copa (ha) | Media | P5 | P50 | P95 | Producto de extremos (mín–máx) | Media / P95 con techo Bernal |", "|---|---|---|---|---|---|---|---|",
]
for k, e in ER.items():
    t, b2 = e["mc_triangular"], e["mc_triangular_techo_bernal"]
    md.append(f"| {e['descripcion']} | {n(e['copa_ha'],2)} | {n(t['media'])} | {n(t['P5'])} | {n(t['P50'])} | {n(t['P95'])} | {n(e['extremos_combinados_t']['minimo'])}–{n(e['extremos_combinados_t']['maximo'])} | {n(b2['media'])} / {n(b2['P95'])} |")
md += ["\n**Escenario independiente por árbol** (recogida real de Vitoria-Gasteiz: 370–750 t / ~41.000 árboles de alcorque = 9,0–18,3 kg/árbol [V1–V3]; uniforme; E3 de otra ciudad, clima y especies distintos; supone que toda la hoja recogida viene de árboles de alcorque, lo que puede inflar los kg/árbol):\n",
       "| Árboles de calle en El Prat | Nº | Media | P5 | P95 | Con 13,6 kg/árbol (Madrid, aprox. [M1, M2]) |", "|---|---|---|---|---|---|"]
for k, e in EA.items():
    t = e["mc_uniforme"]
    nom = "ratio de las Directrius (9 hab./árbol)" if "ratio" in k else "puntos OSM en la franja viaria"
    md.append(f"| {nom} | {n(e['arboles'],0)} | {n(t['media'])} | {n(t['P5'])} | {n(t['P95'])} | {n(e['madrid_13_6_kg_t'])} |")
md += ["\nLa copa por satélite da 20–58 t de media y el método por árbol 98–135 t. La diferencia es coherente con que el CHM no ve buena parte del arbolado viario "
       f"(solo el {n(val['urbano']['pct_ge_3m'])} % de los puntos OSM urbanos tienen dosel ≥ 3 m). **En ningún escenario se llega a 300 t** (P < 0,1 %); 300 t piden 20 kg/árbol con 15.000 árboles "
       f"o {n(h['por_arbol_para_300t']['kg_fresco_por_arbol_osm_viario'])} kg con los {n(h['por_arbol_para_300t']['arboles_osm_viario'],0)} árboles OSM viarios. "
       f"Referencia real: poda y jardinería recogidas en El Prat {n(poda[2024],2)} t en 2024 (media 2015–2024: {n(poda10)} t) [R1], que incluye ramas y hoja de parques.\n",
       "**No recogible (informativo, sin f, hoja fresca t/año):** "
       f"parques {n(NR['parque']['bajo'])}–{n(NR['parque']['alto'])}; otro urbano {n(NR['otro_urbano']['bajo'])}–{n(NR['otro_urbano']['alto'])}; "
       f"bosques OSM con coeficiente de *Pinus pinea* 1,21–2,13 t/ha [C5, C6] {n(NR['bosque_osm_coef_pinea']['bajo'])}–{n(NR['bosque_osm_coef_pinea']['alto'])} "
       "(los bosques sin etiqueta pueden incluir riberas; no se pueden separar especies con OSM).\n",
       "### Economía con líneas separadas (escenario BASE, personal = 0)\n",
       "La hoja **no puede venderse como astilla**: la ISO 17225-4 solo admite madera y limita la ceniza a ≤ 1,5 % (A1/A2) o ≤ 3,0 % (B1/B2) base seca [N1]; "
       "la hoja tiene 4,8–13,1 % [C4] (pellet de hoja de plátano: 11,15 % [C3]). Línea HOJA: todo a compost (rendimiento 0,45 × 12,10 €/t), paga tratamiento y no usa astilladora "
       f"(fijo {n(LS['fijo_hoja'],0)} €). Línea PODA LEÑOSA: astilla, masa no documentada.\n",
       "| Coste evitado | Tratamiento | Margen €/t | Equilibrio hoja | Año 1 a 300 t | Año 1 viario CHM ≥ 3 m | Año 1 por árbol (OSM viario) |", "|---|---|---|---|---|---|---|"]
for x in LS["hoja"]:
    tn = "Ecoparc 51,40 €/t (E2, sin fuente)" if x["tarifa"].startswith("ecoparc") else "AMB vegetal 32,74 €/t"
    md.append(f"| {n(x['coste_evitado'],2)} €/t | {tn} | {n(x['margen_t'],2)} | {eqs(x['equilibrio_t'])} | {n(x['ano1_300_t_proyecto'],0)} € | {n(x['ano1_viario_chm3m'],0)} € | {n(x['ano1_por_arbol_osm_en_viario'],0)} € |")
md += ["\nP(masa recogible > equilibrio de la línea hoja) = 0 en todos los escenarios: el mejor equilibrio (198,5 t, con 95 €/t sin fuente) supera el P95 de todos ellos. "
       "Con 32,74 o 0 €/t de coste evitado la hoja no cubre ni el coste variable (40 €/t).\n",
       "Poda leñosa (astilla), toneladas que cubren la astilladora (2.500 €) si el seguro ya lo paga la línea hoja: "
       + "; ".join(f"{n(x['coste_evitado'],2)} €/t, {x['lectura']}: {eqs(x['equilibrio_t_p175_E2'])} (175 €/t, E2) / {eqs(x['equilibrio_t_p149_78_avebiom'])} (149,78 €/t AVEBIOM)" for x in LS["poda_marginal"])
       + ". El precio AVEBIOM es de astilla A1/A2 al consumidor con IVA y transporte; la poda urbana probablemente sería clase B y valdría menos (PENDIENTE). La masa de poda leñosa de El Prat no está documentada.\n",
       "Todos estos resultados suponen coste incremental de personal nulo (D1). Con personal valorado los equilibrios suben (ver `resultados.json`).\n"]
md += ["\n## 4. Precios\n", "| Concepto | Valor | Fuente | Estado |", "|---|---|---|---|"]
md += [f"| {p['concepto']} | {p['valor']} | {p['fuente']} | {p['estado']} |" for p in precios]
md += ["\nLa Llei 8/2008 (cànon) quedó sustituida por el impuesto cedido de la Ley 7/2022, regulado en Cataluña por el Decret legislatiu 1/2024 y actualizado por los Decrets llei 5/2025 y 3/2026 [P3]. El coste de la recogida de hoja en El Prat no es público: el contrato con FCC [P5] es global.\n",
       "## 5. Historial de plantaciones\n", "| Año | Árboles | Tipo de dato | Detalle |", "|---|---|---|---|"]
md += [f"| {p['ano']} | {p['arboles_plantados'] or 'sin dato'} | {p['tipo_dato']} | {p['detalle']} |" for p in plant]
md += ["\nNo hay registro público año a año antes de 2025. La tabla `arbol` de `schema.sql` guarda cada árbol (id, especie, coordenadas, fecha de plantación, hoja, zona, fuente, estado). "
       "`scripts/s7_cargar_bd.py` la carga con los 19.575 puntos OSM y la tabla `plantacion_anual` en `arbolado.sqlite`, a la espera del inventario oficial.\n",
       "## 6. Lo que no se ha podido hacer\n",
       "- Recuento oficial por especie, fecha de plantación ni proporción de caducifolios: el inventario no es público.",
       "- Contar árboles individuales por satélite con fiabilidad.",
       "- LiDAR ICGC y Copernicus HRL TCD (pendientes); Sentinel-2 NDVI no aporta copa individual a 10 m.",
       "- Descargar los PDF de AVEBIOM (bloqueados); las cifras se han leído a través del buscador.",
       "- Coste actual de la recogida de hoja en El Prat.",
       "- Historial completo de plantaciones (solo 2021, 2023–2026).",
       "- Separar pinares de otros bosques: solo 1,5 ha de bosque OSM tienen leaf_type; el resto no está etiquetado.",
       "- Verificar los 254.849 árboles de alineación de Madrid (PENDIENTE) y la cifra de Valladolid (no comprobada).",
       "- Humedad e impropios de la hoja barrida (las fuentes miden hoja limpia): PENDIENTE de medir en el piloto.\n",
       "## Fuentes\n"]
md += [f"- [{f['id']}] {f['titulo']}. {f['url']} — {f['dato']}" for f in fuentes]
md += ["\n## Tareas\n"] + [f"- {t}" for t in tareas] + ["\n## Riesgos\n"] + [f"- {t}" for t in riesgos] + ["\n## Decisiones\n"] + [f"- {t}" for t in decisiones]
md += ["\n## Próximo paso\n", info["proximo_paso"], "\n## Reproducir\n",
       "```\npython3 -m venv .venv_geo && .venv_geo/bin/pip install rasterio shapely pyproj scipy numpy matplotlib pyyaml\n"
       "# datos OSM ya incluidos en datos/ (consultas Overpass 22-11-2026); tiles CHM 120222232/120222233 a cache/\n"
       ".venv_geo/bin/python scripts/s1_limite.py && .venv_geo/bin/python scripts/s2_copa.py && .venv_geo/bin/python scripts/s3_chm.py\n"
       ".venv_geo/bin/python scripts/s4_osm_mapa.py && .venv_geo/bin/python scripts/s5_validacion.py\n"
       "python3 scripts/s0_overpass.py bosques && python3 scripts/s0_overpass.py viales   # opcional: refresca OSM\n"
       ".venv_geo/bin/python scripts/s9_copa_separada.py && python3 scripts/s6_hojas.py\n"
       "python3 scripts/s7_cargar_bd.py && python3 scripts/s8_informe.py\n```"]
(A / "informe.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("informe ok")

with open(D / "precios.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["concepto", "valor", "fuente", "estado", "url"])
    w.writeheader()
    urls = {f["id"]: f["url"] for f in fuentes}
    for p in precios:
        w.writerow({**p, "url": urls[p["fuente"]]})
print("precios.csv ok")
