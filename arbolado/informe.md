# CicloHOJA El Prat · Arbolado, copa, hoja caída y precios (v1.2c, revisada)

**Autor:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España + asistencia de IA · ORCID 0000-0001-8601-1963 · 22-11-2026

> Propuesta ciudadana independiente. No es un documento del Ajuntament del Prat ni de ninguna administración; los organismos citados solo aparecen como fuentes o como partes a las que se propone o consulta.

## 1. Inventario de árboles

- **Dato oficial:** más de 15.000 árboles urbanos [A1]; más de 7.000 solo en el núcleo urbano [A2]. Con la ratio de 9 habitantes/árbol viario [A4] y 64.599 habitantes en 2019 [R1] salen ≈ 7.178 árboles viarios (cálculo propio).
- **Inventario abierto:** el Ajuntament no publica su inventario. De los 39 conjuntos de El Prat en el portal de datos abiertos, ninguno es de arbolado. 
- **OpenStreetMap:** 19.575 puntos de árbol (urbano 17.939, resto 1.636) y 23 alineaciones. Solo 55 tienen especie y 0 fecha: **no permite saber la mezcla de especies ni la proporción de caducifolios**.
- **Especies (cualitativo):** plátano ≈ 1/4 del viario [A4]; 80 especies en 2025 frente a 56 en 2018 [A2]; especies citadas en las noticias de plantación: *Celtis australis*, *Tipuana tipu*, *Melia azedarach*, *Paulownia*, *Prunus*, *Albizia*, *Fraxinus*, *Styphnolobium*, *Acer campestre*, *Callistemon*, *Koelreuteria* [A2, A3]; se retiran olmos, chopos y negundos [A3]. Proporción caducifolio/perenne: **sin dato**.

## 2. Copa arbórea por satélite

| Fuente | Resolución | Municipio | Urbano | Aeropuerto | Resto (Delta, playas) |
|---|---|---|---|---|---|
| Meta/WRI CHM, dosel ≥ 2 m | ~1 m | 154,0 ha | 32,6 | 1,0 | 120,4 |
| Meta/WRI CHM, dosel ≥ 3 m | ~1 m | 125,2 ha | 22,3 | 0,7 | 102,2 |
| Meta/WRI CHM, dosel ≥ 5 m | ~1 m | 91,0 ha | 12,4 | 0,4 | 78,1 |
| ESA WorldCover 2021 v200 | 10 m | 243,7 ha | 28,2 | 1,9 | 213,7 |
| ESA WorldCover 2020 v100 | 10 m | 116,0 ha | 12,6 | 0,4 | 103,0 |

Término municipal según OSM: 3.371,1 ha (la cifra oficial de superficie no se ha contrastado). Zonas: urbano = usos OSM residencial, comercial, industrial y parques; aeropuerto = aeroway=aerodrome.

- **Contar árboles uno a uno no es posible con 10 m** (WorldCover). Con el CHM de 1 m se probó una detección de copas por máximos locales (≥ 5 m): 3.921 copas, solo 862 en zona urbana. **No es un recuento válido.**
- **Validación:** solo el 22,9 % de los puntos OSM urbanos tienen dosel ≥ 3 m en el CHM (el 31,6 % fuera). El satélite infravalora el arbolado viario: copas estrechas, árboles jóvenes, imágenes de 2009–2020 y posiciones OSM no verificadas.
- No se han usado el LiDAR del ICGC ni el Copernicus HRL Tree Cover Density (requieren descarga por hojas o registro); son el siguiente paso para afinar.
- Mapa: `mapa_copa.png`.

## 3. Hoja caída y hoja recogible (v1.2c, revisada)

> Revisada el 22-11-2026 tras dos revisiones externas, comprobadas una a una (detalle en `verificacion.md` y `datos/revisiones_externas.json`). **Se retira el rango 17,4 / 167,9 / 660,2 t de la v1.2b**: mezclaba dos estimadores de copa (22,3 ha medida y 22,3/0,229 sin justificar), multiplicaba todos los extremos a la vez y aplicaba la fracción recogible a toda la copa urbana.

Fórmula: hoja fresca recogible = copa (ha) × caída (t/ha/año) / (1 − H) × f. Caída 1,2–4,0 t/ha de copa [C1]; techo de sensibilidad 5,626 t/ha [C2]; H (base húmeda) 0,234–0,469 [C3, C4]; f = 0,5 / 0,7 / 0,9 (**supuesto**). Monte Carlo: n = 1.000.000, semilla 20261122, triangulares con moda en el punto medio (supuesto; con solo intervalos publicados). Sensibilidades: uniformes y techo de Bernal.

**Dónde está la copa** (CHM ≥ 3 m, ha; franja viaria = eje OSM de calles y aceras ± semianchura supuesta por tipo de vía): viario 10,1 · parque 6,7 · otro urbano 9,2 · bosque OSM 59,3 (solo 1,5 etiquetado como pinar) · aeropuerto 0,7 · resto 39,1. Árboles OSM en la franja viaria: 9.892 de 19.575.

**Escenarios de hoja recogible (solo viario; t frescas/año)**

| Escenario | Copa (ha) | Media | P5 | P50 | P95 | Producto de extremos (mín–máx) | Media / P95 con techo Bernal |
|---|---|---|---|---|---|---|---|
| copa CHM >= 3 m sobre viario (semianchura ×1) | 10,14 | 28,6 | 17,1 | 28,1 | 41,7 | 7,9–68,7 | 37,5 / 57,3 |
| idem, semianchura ×0,67 | 7,22 | 20,4 | 12,2 | 20,1 | 29,7 | 5,7–49,0 | 26,7 / 40,8 |
| idem, semianchura ×1,5 | 14,25 | 40,2 | 24,0 | 39,6 | 58,6 | 11,2–96,6 | 52,8 / 80,5 |
| copa CHM >= 2 m sobre viario (incluye árboles jóvenes y arbustos altos) | 14,61 | 41,2 | 24,6 | 40,6 | 60,1 | 11,4–99,1 | 54,1 / 82,6 |
| CHM >= 2 m, semianchura ×1,5 (cota alta de copa) | 20,50 | 57,8 | 34,5 | 56,9 | 84,3 | 16,1–139,0 | 75,9 / 115,8 |

**Escenario independiente por árbol** (recogida real de Vitoria-Gasteiz: 370–750 t / ~41.000 árboles de alcorque = 9,0–18,3 kg/árbol [V1–V3]; uniforme; E3 de otra ciudad, clima y especies distintos; supone que toda la hoja recogida viene de árboles de alcorque, lo que puede inflar los kg/árbol):

| Árboles de calle en El Prat | Nº | Media | P5 | P95 | Con 13,6 kg/árbol (Madrid, aprox. [M1, M2]) |
|---|---|---|---|---|---|
| ratio de las Directrius (9 hab./árbol) | 7.178 | 98,0 | 68,1 | 128,0 | 97,5 |
| puntos OSM en la franja viaria | 9.892 | 135,1 | 93,9 | 176,3 | 134,4 |

La copa por satélite da 20–58 t de media y el método por árbol 98–135 t. La diferencia es coherente con que el CHM no ve buena parte del arbolado viario (solo el 22,9 % de los puntos OSM urbanos tienen dosel ≥ 3 m). **En ningún escenario se llega a 300 t** (P < 0,1 %); 300 t piden 20 kg/árbol con 15.000 árboles o 30,3 kg con los 9.892 árboles OSM viarios. Referencia real: poda y jardinería recogidas en El Prat 562,18 t en 2024 (media 2015–2024: 694,2 t) [R1], que incluye ramas y hoja de parques.

**No recogible (informativo, sin f, hoja fresca t/año):** parques 10,5–50,7; otro urbano 14,3–69,0; bosques OSM con coeficiente de *Pinus pinea* 1,21–2,13 t/ha [C5, C6] 93,7–238,0 (los bosques sin etiqueta pueden incluir riberas; no se pueden separar especies con OSM).

### Economía con líneas separadas (escenario BASE, personal = 0)

La hoja **no puede venderse como astilla**: la ISO 17225-4 solo admite madera y limita la ceniza a ≤ 1,5 % (A1/A2) o ≤ 3,0 % (B1/B2) base seca [N1]; la hoja tiene 4,8–13,1 % [C4] (pellet de hoja de plátano: 11,15 % [C3]). Línea HOJA: todo a compost (rendimiento 0,45 × 12,10 €/t), paga tratamiento y no usa astilladora (fijo 5.500 €). Línea PODA LEÑOSA: astilla, masa no documentada.

| Coste evitado | Tratamiento | Margen €/t | Equilibrio hoja | Año 1 a 300 t | Año 1 viario CHM ≥ 3 m | Año 1 por árbol (OSM viario) |
|---|---|---|---|---|---|---|
| 95,00 €/t | Ecoparc 51,40 €/t (E2, sin fuente) | 9,04 | 608,1 t | -2.786 € | -5.241 € | -4.278 € |
| 95,00 €/t | AMB vegetal 32,74 €/t | 27,70 | 198,5 t | 2.812 € | -4.708 € | -1.757 € |
| 32,74 €/t | Ecoparc 51,40 €/t (E2, sin fuente) | -53,22 | sin equilibrio | -21.464 € | -7.022 € | -12.689 € |
| 32,74 €/t | AMB vegetal 32,74 €/t | -34,55 | sin equilibrio | -15.866 € | -6.488 € | -10.168 € |
| 0,00 €/t | Ecoparc 51,40 €/t (E2, sin fuente) | -85,95 | sin equilibrio | -31.286 € | -7.958 € | -17.113 € |
| 0,00 €/t | AMB vegetal 32,74 €/t | -67,30 | sin equilibrio | -25.688 € | -7.425 € | -14.592 € |

P(masa recogible > equilibrio de la línea hoja) = 0 en todos los escenarios: el mejor equilibrio (198,5 t, con 95 €/t sin fuente) supera el P95 de todos ellos. Con 32,74 o 0 €/t de coste evitado la hoja no cubre ni el coste variable (40 €/t).

Poda leñosa (astilla), toneladas que cubren la astilladora (2.500 €) si el seguro ya lo paga la línea hoja: 95,00 €/t, A: 14,1 t (175 €/t, E2) / 15,6 t (149,78 €/t AVEBIOM); 95,00 €/t, B: 10,9 t (175 €/t, E2) / 12,2 t (149,78 €/t AVEBIOM); 32,74 €/t, A: 21,7 t (175 €/t, E2) / 25,6 t (149,78 €/t AVEBIOM); 32,74 €/t, B: 14,9 t (175 €/t, E2) / 17,5 t (149,78 €/t AVEBIOM); 0,00 €/t, A: 30,3 t (175 €/t, E2) / 38,6 t (149,78 €/t AVEBIOM); 0,00 €/t, B: 18,5 t (175 €/t, E2) / 22,8 t (149,78 €/t AVEBIOM). El precio AVEBIOM es de astilla A1/A2 al consumidor con IVA y transporte; la poda urbana probablemente sería clase B y valdría menos (PENDIENTE). La masa de poda leñosa de El Prat no está documentada.

Todos estos resultados suponen coste incremental de personal nulo (D1). Con personal valorado los equilibrios suben (ver `resultados.json`).


## 4. Precios

| Concepto | Valor | Fuente | Estado |
|---|---|---|---|
| astilla de madera A1/A2 (consumidor, con IVA y transporte) | 149,78 €/t (3T2026) | P1 | verificación parcial |
| tratamiento fracción vegetal AMB (máximo licitación, sin IVA) | 32,74 €/t | P2 | verificado |
| impuesto cedido Cataluña: depósito residuos municipales / rebuig | 75,00 / 56,25 €/t (desde 26-3-2026) | P3 | verificado |
| impuesto cedido Cataluña: incineración D10 municipales / rebuig | 75,00 / 56,25 €/t | P3 | verificado |
| impuesto cedido Cataluña: incineración R01 municipales / rebuig | 37,50 / 18,75 €/t | P3 | verificado |
| compost (referencia de consorcio catalán, no AMB) | 5–15 €/t | P4 | verificado |
| contrato de limpieza viaria y recogida de El Prat (global) | 8.530.291,40 € netos (adjudicación 2018) | P5 | verificado; no desglosa la recogida de hoja |

La Llei 8/2008 (cànon) quedó sustituida por el impuesto cedido de la Ley 7/2022, regulado en Cataluña por el Decret legislatiu 1/2024 y actualizado por los Decrets llei 5/2025 y 3/2026 [P3]. El coste de la recogida de hoja en El Prat no es público: el contrato con FCC [P5] es global.

## 5. Historial de plantaciones

| Año | Árboles | Tipo de dato | Detalle |
|---|---|---|---|
| 2018 | sin dato | sin_dato | Solo consta que había 56 especies (no el número de árboles plantados) |
| 2019 | sin dato | sin_dato | Directrius de l'arbrat viari entregadas en octubre de 2019 (inventario no publicado en abierto) |
| 2020 | sin dato | sin_dato |  |
| 2021 | 48 | previsto_proyecto | Avinguda del Canal: se plantarán 48 árboles (proyecto presentado el 29-10-2021; no es el total municipal) |
| 2022 | sin dato | sin_dato |  |
| 2023 | 0 | declarado | Sin plantaciones por la sequía (la noticia de 25-3-2025 dice que en los dos años anteriores no fue posible plantar) |
| 2024 | 0 | declarado | Ídem |
| 2025 | 1000 | declarado_minimo | Más de 1.000: unas 500 en el núcleo urbano y más de 600 en el Eixample Sud (campaña en curso a 25-3-2025) |
| 2026 | 340 | previsto | Campaña anual: 340 árboles de 43 especies en unos 375 puntos (anuncio de 15-1-2026) |

No hay registro público año a año antes de 2025. La tabla `arbol` de `schema.sql` guarda cada árbol (id, especie, coordenadas, fecha de plantación, hoja, zona, fuente, estado). `scripts/s7_cargar_bd.py` la carga con los 19.575 puntos OSM y la tabla `plantacion_anual` en `arbolado.sqlite`, a la espera del inventario oficial.

## 6. Lo que no se ha podido hacer

- Recuento oficial por especie, fecha de plantación ni proporción de caducifolios: el inventario no es público.
- Contar árboles individuales por satélite con fiabilidad.
- LiDAR ICGC y Copernicus HRL TCD (pendientes); Sentinel-2 NDVI no aporta copa individual a 10 m.
- Descargar los PDF de AVEBIOM (bloqueados); las cifras se han leído a través del buscador.
- Coste actual de la recogida de hoja en El Prat.
- Historial completo de plantaciones (solo 2021, 2023–2026).
- Separar pinares de otros bosques: solo 1,5 ha de bosque OSM tienen leaf_type; el resto no está etiquetado.
- Verificar los 254.849 árboles de alineación de Madrid (PENDIENTE) y la cifra de Valladolid (no comprobada).
- Humedad e impropios de la hoja barrida (las fuentes miden hoja limpia): PENDIENTE de medir en el piloto.

## Fuentes

- [A1] Ajuntament del Prat, «L'arbrat i el verd urbà». https://www.elprat.cat/el-prat-ciutat-i-territori/emergencia-climatica/biodiversitat-i-verd-urba/larbrat-i-el-verd-urba — más de 15.000 árboles urbanos
- [A2] Ajuntament del Prat, «El Prat planta més de mil arbres nous» (25-3-2025). https://www.elprat.cat/actualitat/noticies/el-prat-planta-mes-de-mil-arbres-nous — más de 7.000 árboles en el núcleo urbano; más de 1.000 plantados en 2025; de 56 a 80 especies; sin plantación en 2023–2024 por la sequía
- [A3] Ajuntament del Prat, campaña anual de plantación (15-1-2026). https://www.elprat.cat/actualitat/noticies/arrenca-la-nova-campanya-anual-de-plantacio-darbrat-urba-la-ciutat — 340 árboles previstos en la campaña 2026; se retiran olmos, chopos y negundos
- [A4] Certificado JGL 8-6-2020, Directrius de Manteniment de l'Arbrat Viari (exp. 6353/2018). https://seu-e.cat/documents/1389630/9117304/Directrius+de+Manteniment+de+l%E2%80%99Arbrat+Viari+del+municipi/b78e3da7-e91e-468e-9fe7-640b29a16ee1 — plátano ≈ 1/4 del arbolado viario inventariado; 9 habitantes/árbol
- [A5] Ajuntament del Prat, «Reunió veïnal … Avinguda del Canal» (29-10-2021). https://www.elprat.cat/actualitat/noticies/reunio-veinal-explicar-la-nova-avinguda-del-canal — 48 árboles previstos en la Av. del Canal
- [G1] OpenStreetMap, consulta Overpass 22-11-2026 (relación 345761; natural=tree). https://www.openstreetmap.org/relation/345761 — límite municipal y 19.575 puntos de árbol (ODbL)
- [G2] ESA WorldCover 10 m 2020 v100 y 2021 v200 (CC BY 4.0). https://esa-worldcover.org — clase 10 = cubierta arbórea
- [G3] Meta/WRI High Resolution Canopy Height Maps 1 m (Tolan et al. 2024, Remote Sens. Environ. 300:113888; CC BY 4.0). https://registry.opendata.aws/dataforgood-fb-forests/ — altura de dosel ~1 m; imágenes 2009–2020 (≈80 % de 2018–2020)
- [C1] Hill et al. 2022, Urban Ecosystems 25:1097-1109 (Pocatello, EE. UU.), PMC8872876. https://pmc.ncbi.nlm.nih.gov/articles/PMC8872876/ — caída de hoja 120–400 g/m²/año entre especies (cestas de 0,21 m² bajo copa; muestras secadas al aire)
- [C2] Bernal et al. 2003, J. Environ. Qual. 32:191-197 (ribera mediterránea, Cataluña). https://doi.org/10.2134/jeq2003.1910 — 562,6 ± 10,1 g peso seco/m²/año; 68 % plátano, 32 % aliso
- [C3] Mudryk et al. 2021, Energies 14(4):818. https://doi.org/10.3390/en14040818 — humedad tras la recogida (base húmeda, ISO 18134-1) 23,2–32,8 %; plátano 23,4 %; tras una semana sin lluvia; ceniza de pellet de hoja de plátano 11,15 % base seca
- [C4] Pňakovič y Dzurenda 2015, BioResources 10(3):5563-5572. https://doi.org/10.15376/biores.10.3.5563-5572 — humedad al caer 36,1–46,9 % (base húmeda); ceniza de hoja seca 4,8–13,1 %
- [C5] Santa Regina 2001, Forestry 74(4):347-358 (Zamora). https://doi.org/10.1093/forestry/74.4.347 — pinar de Pinus pinea: hojarasca 2.400 kg/ha/año, 89 % acícula (213 g/m²)
- [C6] Berg et al. 1999, Ann. For. Sci. 56:625-639. https://doi.org/10.1051/forest:19990801 — acícula de Pinus pinea en Doñana 1.210 kg/ha/año
- [N1] TFZ Bayern, Merkblatt 23BKu001 (2023), astilla según DIN EN ISO 17225-4. https://www.tfz.bayern.de/mam/cms08/biogenefestbrennstoffe/dateien/23bku001_mb_spezifikationen_holzhackschnitzel_a.pdf — solo madera como origen; ceniza ≤ 1,5 % (A1/A2) y ≤ 3,0 % (B1/B2) base seca
- [V1] Ayuntamiento de Vitoria-Gasteiz, nota de prensa 13-2-2024. https://blogs.vitoria-gasteiz.org/medios/2024/02/13/el-ayuntamiento-termina-la-campana-de-recogida-de-hoja-con-mas-de-370-toneladas-recolectadas/ — más de 370 t de hoja recogida en 16 semanas; a compost en Júndiz
- [V2] Europa Press, 20-11-2026, recogida de hoja en Vitoria-Gasteiz. https://www.europapress.es/euskadi/noticia-servicio-limpieza-recogido-mas-640-toneladas-hoja-calles-vitoria-gasteiz-20261120183033.html — 750 t en 2025; 646,8 t a 18-11-2026; 120.000 árboles
- [V3] Europa Press, 23-10-2026, mantenimiento de alcorques en Vitoria-Gasteiz. https://www.europapress.es/euskadi/noticia-vitoria-gasteiz-adjudica-452000-euros-mantenimiento-mas-40000-alcorques-ciudad-20261023172034.html — cerca de 41.000 alcorques individuales en zonas pavimentadas
- [M1] Madridiario, 7-11-2024, campaña de retirada de la hoja. https://www.madridiario.es/2-000-operarios-400-sopladoras-recoger-hoja-calles-madrid — 4.076 t en la campaña 2023-24
- [M2] Diario de Madrid (Ayuntamiento), 24-11-2022, «La segunda vida de la hoja caduca». https://diario.madrid.es/blog/2022/11/24/la-segunda-vida-de-la-hoja-caduca/ — cerca de 300.000 árboles en las calles (aproximado)
- [P1] AVEBIOM, Índice de precios de biocombustibles (astilla). https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/ — astilla 3T2026: 149,78 €/t; 2T2026: 149,42 €/t; media 2025: 146,41 €/t (con IVA y transporte 100 km; A1/A2, H<35 %) — leído en el buscador; PDF no descargable
- [P2] AMB, licitación 905451/26 tratamiento de fracción vegetal (PCAP). https://contractaciopublica.cat/portal-api/descarrega-document/302601952/BAB2F1E0BDE82DCE3E975F7C2857BD1A — precio máximo 32,74 €/t sin IVA
- [P3] ARC, Tipus gravamen impost cedit de residus 2026–2031 (Decret llei 3/2026). https://residus.gencat.cat/web/.content/home/consultes_i_tramits_-_nou/impost_cedit_residus/tipus_impositius_impost_cedit_residus_2026_2031.pdf — desde 26-3-2026: depósito residuos municipales 75 €/t, rebuig 56,25 €/t; incineración D10 75 / 56,25 €/t; R01 37,50 / 18,75 €/t
- [P4] Consorci del Bages, Ordenança fiscal núm. 2 (BOP Barcelona 30-1-2026). https://bop.diba.cat/anuncio/descargar-pdf/3891554 — compost agricultura a granel 5 €/t; horticultura sobre vehículo 15 €/t
- [P5] BOE-B-2018-39527, formalización del contrato de limpieza y recogida de El Prat. https://www.boe.es/buscar/doc.php?id=BOE-B-2018-39527 — FCC; formalizado 1-7-2018; adjudicación 8.530.291,40 € netos (9.383.320,55 € con IVA); valor estimado 92.605.112,03 €
- [R1] Generalitat (ARC), Estadístiques de residus municipals (dataset 69zu-w48s). https://analisi.transparenciacatalunya.cat/d/69zu-w48s — poda i jardineria recogida en El Prat por año

## Tareas

- Pedir al Ajuntament el inventario de arbolado (especie, coordenadas, fecha de plantación, estado) en formato abierto (D10)
- Pedir al Ajuntament/FCC las toneladas de hoja recogidas por mes y su destino (separadas de la poda)
- Validar en campo una muestra de árboles OSM y de copas detectadas
- Medir en el piloto la fracción recogible (f), la humedad y los impropios de la hoja tal como se recoge
- Definir la unidad de masa_base_t (t frescas tal como se recogen) y documentar el coste evitado real (destino actual de la hoja)
- Medir aparte la poda leñosa (única fracción candidata a astilla)
- Afinar la copa viaria con el LiDAR del ICGC
- Actualizar inputs.yaml con la masa medida

## Riesgos

- La teledetección infravalora el arbolado viario: solo el 22,9 % de los puntos OSM urbanos tienen dosel ≥ 3 m en el CHM
- El CHM usa imágenes de 2009–2020: no recoge las plantaciones de 2025–2026
- OSM no es un inventario oficial: posiciones y completitud no verificadas; casi sin especie (55 de 19.575) ni fecha
- Los coeficientes de caída foliar no son de El Prat (EE. UU. y bosque ripario); proporción de caducifolios desconocida
- La fracción recogible es un supuesto y la franja viaria usa semianchuras supuestas
- La hoja no es astilla ISO 17225-4 (ceniza 4,8–13,1 % frente a ≤ 1,5–3,0 %): solo compost; sin astilla la línea hoja no alcanza el equilibrio en ningún escenario
- El coste evitado de 95 €/t no tiene fuente y decide la viabilidad; las 300 t no tienen unidad definida
- Hill et al. 2022 pesa hoja secada al aire (no en estufa): posible ligera sobrestimación de la masa fresca

## Decisiones

- D10: ¿solicitar formalmente el inventario municipal de arbolado?
- D11: ¿sustituir 300 t por un rango de referencia hasta medir (por ejemplo 20–135 t de hoja fresca recogible)?
- D12: ¿separar en el proyecto la línea hoja (compost) de la línea poda leñosa (astilla)?

## Próximo paso

Lázaro decide D10, D11 y D12; la solicitud de inventario se redacta y pasa por el Jefe de gabinete antes de enviarse.

## Reproducir

```
python3 -m venv .venv_geo && .venv_geo/bin/pip install rasterio shapely pyproj scipy numpy matplotlib pyyaml
# datos OSM ya incluidos en datos/ (consultas Overpass 22-11-2026); tiles CHM 120222232/120222233 a cache/
.venv_geo/bin/python scripts/s1_limite.py && .venv_geo/bin/python scripts/s2_copa.py && .venv_geo/bin/python scripts/s3_chm.py
.venv_geo/bin/python scripts/s4_osm_mapa.py && .venv_geo/bin/python scripts/s5_validacion.py
python3 scripts/s0_overpass.py bosques && python3 scripts/s0_overpass.py viales   # opcional: refresca OSM
.venv_geo/bin/python scripts/s9_copa_separada.py && python3 scripts/s6_hojas.py
python3 scripts/s7_cargar_bd.py && python3 scripts/s8_informe.py
```
