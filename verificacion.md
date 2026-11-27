# CicloHOJA El Prat · Verificación de cifras (v1.2)

**Autor:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España + asistencia de IA · ORCID 0000-0001-8601-1963 · 22-11-2026

> Propuesta ciudadana independiente. No es un documento del Ajuntament del Prat ni de ninguna administración; los organismos citados solo aparecen como partes a las que se propone o consulta.

Estados: *E2* = dato del documento de Lázaro pendiente de verificar. Todas las cifras recalculadas salen de `modelo.py` + `inputs.yaml`.

## Cifras clave

| Cifra | Documento | Fuente | Recálculo | Estado | Nota |
|---|---|---|---|---|---|
| Escenario BASE v1.2: personal ya contratado (caja incremental 0) | D1 decidido | Lázaro López Paz, 22-11-2026: «Son empleados ya contratados» | año 1 A 30.089,05 €; B 41.114,05 €; equilibrio A 63,0 t, B 48,9 t | base_vigente | Costes de caja a 300 t: recogida 7.500 + transporte 4.500 + astilladora 2.500 + seguro 5.500 = 20.000 €. Las vistas con personal del documento (50.250 €) y 6 meses (33.385,25 €) se mantienen como coste de oportunidad, no como caja. |
| Ingresos v2.x a 300 t | 51.463,50 € | Documento de Lázaro (E2, pendiente de verificar); infografía | 51.463,50 € | aritmética_correcta_concepto_erróneo | 36.750 + 1.633,50 + 13.080. Suma 70 % + 45 % = 115 % de la misma masa: no es válida. |
| Costes anuales a 300 t | 70.250 € (gráfico 70,2 k) | Documento de Lázaro (E2, pendiente de verificar); gráfico turnos | 70.250,00 € | confirmado | Personal 50.250 + recogida 7.500 + transporte 4.500 + astilladora 2.500 + seguro 5.500. |
| Resultado anual v2.x a 300 t | −18,8 k € | gráfico turnos extra | -18.786,50 € | confirmado | −18.786,50 €. |
| Punto de equilibrio infografía | 409,5 t | infografía | 409,5 t | erróneo | Se obtiene dividiendo costes totales entre ingreso/t, tratando recogida y transporte (40 €/t) como fijos. Con costes variables: 442,8 t (aun con el 115 %). |
| Ingresos lectura A (300 t) | 50.089,05 € | auditoría v1.1 | 50.089,05 € | reproducido | Reconstrucción: astilla 300×0,70×0,70×175 = 25.725; compost 90×0,45×12,10 = 490,05; ahorro 300×95 − 90×51,40 = 23.874. A confirmar por Lázaro que esta es su definición. |
| Ingresos lectura B (300 t) | 61.114,05 € | auditoría v1.1 | 61.114,05 € | reproducido | Igual que A pero astilla sin merma: 300×0,70×175 = 36.750. A confirmar. |
| Equilibrio lectura A + personal documento | 458,8 t | auditoría v1.1 | 458,8 t | confirmado | Fijos 58.250 €; margen 126,96 €/t. |
| Año 1 lectura A + personal documento | −20.160,95 € | auditoría v1.1 | -20.160,95 € | confirmado_con_matiz | La cifra NO incluye los 1.000 €/año de capex anualizado que cita la auditoría. Si se incluyen: -21.160,95 € y equilibrio 466,7 t. |
| Equilibrio por interpolación 500–600 t (gráfico) | 530,9 t | auditoría v1.1 | 530,9 t | confirmado | 500 + 100×3,0/9,7. |
| Gráfico turnos extra 420/500/600 t | −9,5 / −3,0 / +6,7 k € | gráfico | no reproducible | inconsistente | Con las fórmulas v2.x saldría −3,0 / +7,5 / +20,7 k €; el gráfico incluye costes de turnos extra no documentados (≈6,5 / 10,5 / 14,0 k € implícitos). Contradice el equilibrio de 409,5 t. |
| Retorno positivo en año 4 (+703,75 €) | +703,75 € | infografía | no reproducible | no_válido | No se reproduce con ninguna combinación de los parámetros facilitados. Con lectura A + personal documento no se recupera en 5 años (ni plano ni creciendo 300→600). |
| Personal total | 50.250 € | Documento de Lázaro (E2, pendiente de verificar) | 50.250,00 € | confirmado_suma | 17.900 + 15.850 + 5.500 + 11.000. |
| Personal con 6 meses reales | 33.385,25 € | auditoría v1.1 | 33.385,25 € | confirmado | 35.839×0,5×6/12 = 8.959,75; 31.702×0,5×6/12 = 7.925,50; + 5.500 + 11.000. Diferencia 16.864,75 €. |
| Redondeos de personal | 17.900 / 15.850 / 5.500 / 11.000 | Documento de Lázaro (E2, pendiente de verificar) | 17.919,50 / 15.851,00 / 5.484,33 / 11.050,67 | redondeo | Con bases exactas el total a 6 meses sería 33.420,25 €. |
| Bases anuales oficial 16.453 € y peón 16.576 € | 16.453 / 16.576 € | Documento de Lázaro (E2, pendiente de verificar) | SMI 2025 = 1.184 €×14 = 16.576 € | riesgo | La base del peón coincide con el SMI 2025 (RD 87/2025, BOE-A-2025-2576); la del oficial (16.453 €) es inferior al SMI 2025. No constan cotizaciones a cargo de la empresa: el coste de personal está infravalorado. |
| Presupuesto 78.750 € y techo 84.350 € | 78.750 / 84.350 € | auditoría v1.1 | 78.750 = 70.250 + 8.500 (capex); 84.350 − 78.750 = 5.600 | confirmado_sin_soporte | La reserva de 5.600 € no sale de ningún cálculo y no hay presupuestos de proveedores. |
| Ahorro neto 43,60 €/t | 43,60 €/t | Documento de Lázaro (E2, pendiente de verificar) | 95,00 − 51,40 = 43,60 | aritmética_correcta | El 95 €/t y el 51,40 €/t no están verificados en fuente pública. |
| Coste evitado 95 €/t (vertedero/incineración) | 95 €/t | Documento de Lázaro (E2, pendiente de verificar) | SIN FUENTE | riesgo_alto | El AMB ya contrata el tratamiento de la fracción vegetal municipal (CER 200201, incluye hojas) de los municipios metropolitanos, El Prat incluido, a un precio máximo de licitación de 32,74 €/t sin IVA (exp. 905451/26). Si la hoja ya va a esa vía, el coste evitado real sería ≤ 32,74 €/t (y lo paga el AMB), no 95 €/t. Con 32,74 €/t el equilibrio sube a 900,3 t (personal documento) o 639,6 t (6 meses); con 0 €/t, a 1.822,4 t. |
| Impuesto estatal 40 €/t vertedero, 20 €/t incineración | 40 / 20 €/t | auditoría v1.1 | Ley 7/2022 art. 93.1.a.1.º y 93.1.d.1.º | verificado_con_matiz | 40 €/t residuos municipales en vertedero no peligrosos; 20 €/t incineración D10; 15 €/t si es incineración R01 (art. 93.1.e). Son los tipos estatales; en Cataluña rige el impuesto cedido (fila siguiente). |
| Impuesto cedido de residuos en Cataluña 2026–2031 | no citado en el documento | ARC, tabla de tipos 2026–2031 | ARC, «Tipus gravamen impost cedit de residus 2026-2031»; Decret llei 3/2026, de 24 de març | verificado | Desde el 26-3-2026: depósito y incineración D10 de residuos municipales 75 €/t (rechazo 56,25 €/t); incineración R01 37,50 €/t (rechazo 18,75 €/t). Sube cada año hasta 100 €/t (rechazo 75 €/t) a partir de 2031; R01 hasta 50 / 25 €/t. Hasta el 25-3-2026: 70 / 52,50 €/t. Solo afecta al coste evitado si hoy la hoja acaba en vertedero o incineración, lo que no está documentado. |
| Más de 15.000 árboles | >15.000 | Documento de Lázaro (E2, pendiente de verificar) | elprat.cat: «més de 15.000 arbres urbans» | verificado | Las Directrius de Manteniment de l'Arbrat Viari (2019, aprobadas JGL 8-6-2020) indican que el plátano es casi una cuarta parte del arbolado viario inventariado. |
| 300 t/temporada de hoja | 300 t | Documento de Lázaro (E2, pendiente de verificar) | no verificado | pendiente | No hay pesadas reales (auditoría v1.1). Sin dato público localizado para El Prat. La unidad NO está definida: no consta si son t frescas (tal como se recogen), secas o mezcla con poda. Estimación v1.2c (arbolado/informe.md): hoja fresca recogible sobre viario 20–58 t de media según la copa por satélite (P5–P95 entre 12 y 84 t) y 98–135 t con kg/árbol de Vitoria-Gasteiz; 300 t no se alcanza en ningún escenario (P < 0,1 %). |
| LOT-2026-001..003 (42,5 / 38,0 / 45,0 t) | 125,5 t | SQL de Lázaro | no verificado | ejemplo | La auditoría dice que no hay pesadas reales: se tratan como ejemplo hasta que Lázaro lo confirme. |
| Precio astilla 175 €/t | 175 €/t | Documento de Lázaro (E2, pendiente de verificar) | no verificado | riesgo_alto | Según el índice AVEBIOM de astilla (leído a través del buscador; no pude descargar el PDF), el precio medio 2025 al consumidor fue 146,41 €/t con IVA y transporte, para astilla de madera A1/A2 ISO 17225-4 con H < 35 %. La hoja no puede venderse como esa astilla: la ISO 17225-4 solo admite madera (tronco, árbol entero, restos forestales, residuos de madera no tratada) y limita la ceniza a ≤ 1,5 % (A1/A2) o ≤ 3,0 % (B1/B2) en base seca (ficha TFZ Bayern 23BKu001, 2023), mientras que la hoja tiene 4,8–13,1 % (Pňakovič y Dzurenda 2015) y 11,15 % en pellet de plátano (Mudryk et al. 2021). En v1.2c la hoja va entera a compost y la astilla queda solo para poda leñosa medida aparte. |
| Precio compost 12,10 €/t | 12,10 €/t | Documento de Lázaro (E2, pendiente de verificar) | rango público 5–15 €/t | plausible | Referencia: preus públics del Consorci del Bages 2026 (BOP 30-1-2026): compost agricultura a granel 5 €/t; horticultura sobre vehículo 15 €/t. No es una tarifa del AMB. |
| PCI(H) = PCS(1−H) − 2,447·H | PCS 18,5 MJ/kg | Documento de Lázaro (E2, pendiente de verificar) | ISO 18125:2017 | corregir | La norma aplica q_net,ar = q_net,d·(1 − 0,01M) − 0,02443·M: parte del PCI en base seca, no del PCS, y usa 2,443. Con la fórmula del documento, la hoja de plátano a H = 12,2 % daría 15,94 MJ/kg; el valor medido en pellets de hoja de plátano (Mudryk et al., Energies 2021, 14, 818) es 14,99 MJ/kg (≈ 6 % menos). Ese estudio mide cenizas de 11,15 % en base seca. |
| Caldera Damm 9,91 MW | 9,91 MW | Documento de Lázaro (E2, pendiente de verificar) | no verificado | no_verificado | Las fuentes públicas de Damm describen una cogeneración con turbina de gas de 10,3 MW y trigeneración con biogás en El Prat; no se ha encontrado una caldera de biomasa. Sin acuerdo con Damm. |
| Tarifa Ecoparc Zona Franca 51,40 €/t | 51,40 €/t | Documento de Lázaro (E2, pendiente de verificar) | no localizada | no_verificado | No se ha localizado en fuente pública del AMB. |

## Inconsistencias y valor corregido

| Id | Descripción | Documento | Corregido |
|---|---|---|---|
| I1 | 70 % + 45 % sumados sobre la misma masa (115 %) | 51.463,50 € | lectura A 50.089,05 € / lectura B 61.114,05 € |
| I2 | Equilibrio con costes variables tratados como fijos | 409,5 t | 458,8 t (lectura A, personal documento) |
| I3 | Retorno en año 4 (+703,75 €) no reproducible | año 4 | no se recupera en 5 años con lectura A + personal documento |
| I4 | Gráfico de turnos extra incompatible con 409,5 t | −9,5 k € a 420 t | cruce por cero ≈ 530,9 t según el propio gráfico |
| I5 | Personal «50 % × 6 meses» calculado como año completo | 50.250 € | 33.385,25 € |
| I6 | Gráfico de sensibilidad: puntos de precio con el método «todo fijo» | 150 €/t → 456,0 t; 200 €/t → 371,6 t | 150 €/t → 507,8 t; 200 €/t → 418,4 t (lectura A) |
| I7 | Puntos de humedad del gráfico (453,4 / 507,7 / 558,2 t) no reproducibles: falta la humedad de cada punto | 453,4 / 507,7 / 558,2 t | ver tabla de sensibilidad a H (supuesto H_ref = 0,35) |
| I8 | −20.160,95 € no incluye el capex anualizado de 1.000 €/año que se menciona | −20.160,95 € | -21.160,95 € |
| I9 | Regla de lotes sin definir para H ≤ 35 % e impropios entre 2 % y 3 % |  | se marca «revision_manual» (decisión D6) |
| I10 | Objetivo de impropios < 5 % frente a rechazo > 3 % | 5 % / 3 % | el umbral operativo efectivo es 3 % (AMB admite ≤ 5 % para fracción vegetal) |
| I11 | Fórmula PCI con PCS en lugar de PCI seco | PCS 18,5; 2,447 | usar PCI seco medido y 2,443 (ISO 18125) |
| I12 | Bases salariales sin cotizaciones empresariales y una por debajo del SMI 2025 | 16.453 € | pendiente de convenio/tabla salarial real |

## Escenario BASE v1.2 (D1 decidido: personal ya contratado, caja incremental 0)

Fuente de la decisión: Lázaro López Paz, 22-11-2026, «Son empleados ya contratados». El coste de oportunidad sigue existiendo (esas horas dejan de dedicarse a otro trabajo municipal) y la dedicación debe acordarse con el Ajuntament.

| Coste evitado | Año 1 A | Equilibrio A | p_ast mínimo A | Año 1 B | Equilibrio B | p_ast mínimo B | ¿Viable a 300 t? |
|---|---|---|---|---|---|---|---|
| 95,00 €/t | 30.089,05 € | 63,0 t | -29,69 €/t | 41.114,05 € | 48,9 t | -20,78 €/t | A sí / B sí |
| 32,74 €/t | 11.411,05 € | 123,6 t | 97,37 €/t | 22.436,05 € | 78,9 t | 68,16 €/t | A sí / B sí |
| 0,00 €/t | 1.589,05 € | 250,3 t | 164,19 €/t | 12.614,05 € | 116,4 t | 114,93 €/t | A sí / B sí |

Un precio mínimo negativo significa que el resultado es positivo aunque la astilla se entregue gratis. Con coste evitado 0 el margen es muy estrecho en lectura A (precio mínimo 164,19 €/t, por encima de la referencia AVEBIOM de 146,41 €/t para astilla de madera de calidad).


## Vistas de coste de oportunidad: equilibrio (t/temporada) según el personal imputado

| Ingresos | Personal documento (oportunidad) | Personal 6 meses (oportunidad) | BASE: caja 0 |
|---|---|---|---|
| v2.x (115 %, erróneo) | 442,8 | 314,6 | 60,8 |
| Lectura A | 458,8 | 326,0 | 63,0 |
| Lectura B | 355,8 | 252,8 | 48,9 |

## Sensibilidad (vista de oportunidad: lectura A, personal documento, 300 t)

Precio astilla → equilibrio: 100 €/t → 645,7 t; 125 €/t → 568,5 t; 150 €/t → 507,8 t; 175 €/t → 458,8 t; 200 €/t → 418,4 t; 225 €/t → 384,6 t; 250 €/t → 355,8 t.

Partición seca *s* → equilibrio: s = 0,30 → 977,7 t; s = 0,40 → 762,2 t; s = 0,50 → 624,5 t; s = 0,60 → 529,0 t; s = 0,70 → 458,8 t; s = 0,80 → 405,1 t; s = 0,90 → 362,6 t.

Humedad H (precio ∝ PCI(H)/PCI(0,35); H_ref = 0,35 es un supuesto) → equilibrio: H = 0,15 → 366,1 t; H = 0,20 → 385,5 t; H = 0,25 → 407,2 t; H = 0,30 → 431,5 t; H = 0,35 → 458,8 t; H = 0,40 → 489,8 t; H = 0,45 → 525,3 t; H = 0,50 → 566,4 t.

Coste evitado → equilibrio (personal documento / 6 meses): 0,00 €/t → 1.822,4 / 1.294,8 t; 20,00 €/t → 1.121,0 / 796,4 t; 32,74 €/t → 900,3 / 639,6 t; 43,60 €/t → 770,9 / 547,7 t; 60,00 €/t → 633,4 / 450,0 t; 95,00 €/t → 458,8 / 326,0 t.


## Fuentes públicas consultadas

- [F20] ARC, Tipus gravamen impost cedit de residus 2026-2031 (Decret llei 3/2026) (residus.gencat.cat). https://residus.gencat.cat/web/.content/home/consultes_i_tramits_-_nou/impost_cedit_residus/tipus_impositius_impost_cedit_residus_2026_2031.pdf. Uso: tipos del impuesto cedido 2026–2031.
- [F21] TFZ Bayern, Merkblatt 23BKu001 «Qualitätshackschnitzel nach DIN EN ISO 17225-4» (2023) (TFZ). https://www.tfz.bayern.de/mam/cms08/biogenefestbrennstoffe/dateien/23bku001_mb_spezifikationen_holzhackschnitzel_a.pdf. Uso: origen y ceniza máxima de la astilla A1/A2/B1/B2.
- [F22] Pňakovič y Dzurenda 2015, BioResources 10(3):5563-5572 (doi 10.15376/biores.10.3.5563-5572). https://doi.org/10.15376/biores.10.3.5563-5572. Uso: ceniza de hoja 4,8–13,1 % base seca; humedad al caer 36,1–46,9 %.
- [F1] Ley 7/2022, de residuos y suelos contaminados para una economía circular (BOE-A-2022-5809). https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809. Uso: arts. 4, 5, 11.3, 11.4, 25, 28, 93.
- [F2] AMB, plec tècnic servei de tractament de la fracció vegetal (exp. 905451/26) (contractaciopublica.cat doc. 302601953). https://contractaciopublica.cat/portal-api/descarrega-document/302601953/FC93F5E7DFD68DA43B394AB9D5EF76BF. Uso: CER 200201, hojas incluidas, impropios ≤ 5 %, El Prat en el ámbito.
- [F3] AMB, plec administratiu del mismo expediente (contractaciopublica.cat doc. 302601952). https://contractaciopublica.cat/portal-api/descarrega-document/302601952/BAB2F1E0BDE82DCE3E975F7C2857BD1A. Uso: precio máximo 32,74 €/t sin IVA; presupuesto 949.509,10 €; 2 años + 2 prórrogas.
- [F4] Ajuntament del Prat, «L'arbrat i el verd urbà» (elprat.cat). https://www.elprat.cat/el-prat-ciutat-i-territori/emergencia-climatica/biodiversitat-i-verd-urba/larbrat-i-el-verd-urba. Uso: más de 15.000 árboles urbanos.
- [F5] Certificado JGL 8-6-2020, Directrius de Manteniment de l'Arbrat Viari (seu-e.cat exp. 6353/2018). https://seu-e.cat/documents/1389630/9117304/Directrius+de+Manteniment+de+l%E2%80%99Arbrat+Viari+del+municipi/b78e3da7-e91e-468e-9fe7-640b29a16ee1. Uso: plátano ≈ 1/4 del arbolado viario.
- [F6] ISO 18125:2017 Biocombustibles sólidos. Determinación del poder calorífico (ISO 18125:2017). https://webstore.ansi.org/preview-pages/ISO/preview_ISO+18125-2017.pdf. Uso: fórmula PCI en base húmeda.
- [F7] Mudryk et al. (2021) Evaluation of Urban Tree Leaf Biomass…, Energies 14(4) 818 (doi:10.3390/en14040818). https://doi.org/10.3390/en14040818. Uso: PCI y cenizas de hoja de plátano.
- [F8] Nurmatov et al. (2016) High-Quality Solid Fuel Production from Leaf Litter of Urban Street Trees, Sustainability 8(12) 1249 (doi:10.3390/su8121249). https://doi.org/10.3390/su8121249. Uso: cenizas 21,6–40,1 % MS en hoja barrida; 12,0–21,7 % aspirada.
- [F9] Real Decreto 87/2025, SMI 2025 (BOE-A-2025-2576). https://www.boe.es/buscar/act.php?id=BOE-A-2025-2576. Uso: 1.184 €/mes.
- [F10] Consorci del Bages, Ordenança fiscal núm. 2 (BOP Barcelona 30-1-2026) (CVE 202610018434). https://bop.diba.cat/anuncio/descargar-pdf/3891554. Uso: precios de compost 5–15 €/t (referencia, no AMB).
- [F11] Damm: información corporativa y nota de prensa 21-5-2025 (dammcorporate.com). https://www.dammcorporate.com/es/damm-evita-la-emision-de-5000-toneladas-de-co2-anuales-con-el-uso-del-biogas. Uso: cogeneración gas 10,3 MW y biogás; sin caldera de biomasa localizada.
- [F12] AVEBIOM, Índice de precios de astilla (avebiom.org). https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/. Uso: 146,41 €/t media 2025 (verificación parcial, PDF no descargable).

## Revisiones externas (22-11-2026)

Dos agentes revisores, en solo lectura, revisaron la estimación de hoja: «Oráculo Mesoscópico» (`/workspace/oraculo_tmp/ciclohoja_review/revision.md`) y «AGs-Core Supervisor» (`/workspace/agsgpt/supervision/revision_ciclohoja_2026-11-22.md`). Cada afirmación se comprobó con el código, los datos o la fuente original antes de aplicarla.

| Revisor | Hallazgo | Veredicto | Comprobación | Cambio aplicado |
|---|---|---|---|---|
| Oráculo Mesoscópico | (a) s6_hojas.py mezcla dos estimadores de copa (22,3 ha medida y 22,3/0,229 = 97,38 ha) en un único rango | CONFIRMADO | Código v1.2b L34-35: bajo = CHM ≥ 3 m urbano; alto = mismo valor / (22,9/100) = 97,38 ha; central = punto medio | Escenarios de copa separados, cada uno con su Monte Carlo |
| Oráculo Mesoscópico | (b) 17,4–660,2 t combina todos los extremos; no es un P5–P95 | CONFIRMADO | rango() multiplicaba copa, caída, H y f mínimos (o máximos) a la vez. Ejemplo v1.2c: copa viaria 10,14 ha → producto de máximos 68,7 t frente a P95 = 41,7 t | Media, P5, P50 y P95 por Monte Carlo (semilla 20261122, n = 1.000.000); los extremos combinados se dejan solo como referencia |
| Oráculo Mesoscópico | (c) Redondeo intermedio en L29 y L41 | CONFIRMADO | 34,9347 → 34,9; 34,9 × 0,5 = 17,45 → round() = 17,4. Sin redondeo intermedio: 17,467 → 17,5. Efecto 0,1 t | Se redondea solo al escribir (4 decimales en JSON) |
| Oráculo Mesoscópico | (d) El factor ÷0,229 no está justificado | CONFIRMADO | El 22,9 % es la fracción de puntos OSM urbanos con dosel ≥ 3 m (s5_validacion.py), no un déficit de área. No se ha encontrado fuente que convierta esa tasa en factor de área | Eliminado. Cota alta sustituida por copa CHM ≥ 2 m medida y por una franja viaria ×1,5 |
| Oráculo Mesoscópico | (e) Las 125,2 ha incluyen pinares cuya hoja no se recoge | CONFIRMADO, con matiz | 59,3 ha de las 125,2 ha (CHM ≥ 3 m) están dentro de bosques OSM (natural=wood). Solo 1,5 ha tienen leaf_type=needleleaved; el resto no está etiquetado (incluye la relación «Pineda de Can Camins»). Las 125,2 ha nunca entraron en la hoja recogible | Copa separada en bosque, viario, parque, otro urbano, aeropuerto y resto; los bosques se dan aparte con el coeficiente de Pinus pinea y no son recogibles |
| Oráculo Mesoscópico | (f) El equilibrio de 123,64 t solo vale con coste incremental de personal nulo | CONFIRMADO | 8.000 / (104,7035 − 40) = 123,64 t. Con personal documento: 900,3 t; con 6 meses: 639,6 t (resultados.json). Además ese equilibrio es del modelo con astilla, que no aplica a la hoja | Se indica junto a cada umbral; P(masa > equilibrio) se calcula con los umbrales del escenario BASE y se advierte |
| Oráculo Mesoscópico | Hill et al. 2022: hojarasca secada al aire, no en estufa | CONFIRMADO | Texto del artículo: «Samples were air-dried and weighed»; cesta de 0,21 m² cerca del tronco como proxy de copa | Anotado como riesgo (posible sesgo al alza de la masa fresca); sin corrección numérica por falta de dato |
| Oráculo Mesoscópico / AGs-Core Supervisor | La fórmula fresco = seco/(1 − H) es correcta (H en base húmeda) | CONFIRMADO | Mudryk 2021 usa PN-EN ISO 18134-1 (agua / masa húmeda); Pňakovič y Dzurenda 2015 definen W_r y secan a W_r = 0 | Sin cambios |
| AGs-Core Supervisor | (1) La hoja no puede venderse como astilla (ISO 17225-4: ceniza ≤ 1,5 %; hoja 4,8–13,1 %) | CONFIRMADO, con matiz | TFZ Bayern 2023: A1/A2 ≤ 1,5 % y B1/B2 ≤ 3,0 % de ceniza en base seca, y solo admite madera como origen. Hoja: 4,8–13,1 % (Pňakovič y Dzurenda 2015, abstract); pellet de hoja de plátano 11,15 % (Mudryk 2021). El −1.080 € del revisor se reproduce, pero mantiene s = 0,7 sin coste para ese 70 % y la astilladora | Línea HOJA → compost (s = 0, sin astilladora) y línea PODA LEÑOSA → astilla, separadas en modelo.py |
| AGs-Core Supervisor | (2) Aplicar f solo a la copa sobre vía pública | APLICADO | Copa CHM sobre una franja OSM de calles y aceras (semianchura por tipo de vía = SUPUESTO; sensibilidad ×0,67 y ×1,5) | f se aplica solo al viario; parques, patios y bosques se dan como no recogibles |
| AGs-Core Supervisor | (3a) Bernal et al. 2003: 562,6 g/m² (plátano 68 %) | CONFIRMADO | Resumen en Crossref: «562.6 ± 10.1 g dry wt m−2, 68 % planetree, 32 % alder». El DOI con resumen es 10.2134/jeq2003.1910; 10.2134/jeq2003.0191 resuelve al mismo título | Usado como techo de sensibilidad (5,626 t/ha), no como base (bosque de ribera cerrado) |
| AGs-Core Supervisor | (3b) Santa Regina 2001: Pinus pinea 213 g/m²/año de acícula | CONFIRMADO | Resumen: hojarasca total del pinar de P. pinea 2.400 kg/ha/año, 89 % acícula; la tabla del texto da 213 g/m² para hoja/acícula | Coeficiente superior de bosque 2,13 t/ha |
| AGs-Core Supervisor | (3c) Berg et al. 1999: P. pinea 121 g/m²/año (Doñana) | CONFIRMADO | Texto: «from 1 210 kg·ha−1·year−1 at site Donana with stone pine to above 6 600 … in Bretagne» | Coeficiente inferior de bosque 1,21 t/ha |
| AGs-Core Supervisor | (4a) Vitoria-Gasteiz 370 t y 750 t; ~41.000 árboles en alcorque | CONFIRMADO | Nota municipal 13-2-2024 (370 t, campaña 2023-24); Europa Press 20-11-2026 (750 t en 2025; 646,8 t a 18-11-2026; 120.000 árboles); Europa Press 23-10-2026 (~41.000 alcorques). Con 120.000 árboles salen 3,1–6,3 kg/árbol: el revisor omitió el 3,1 | Escenario por árbol: 9,0–18,3 kg por árbol de calle |
| AGs-Core Supervisor | (4b) Madrid 4.076 t y 254.849 árboles de alineación (≈16 kg/árbol) | PARCIAL | 4.076 t de la campaña 2023-24 confirmadas (Madridiario 7-11-2024). Los 254.849 árboles NO se han podido verificar: PENDIENTE. diario.madrid.es (24-11-2022) da «cerca de 300.000 árboles en sus calles», lo que sale a ≈13,6 kg/árbol (años distintos, aproximado) | Solo referencia; no entra en el Monte Carlo |
| AGs-Core Supervisor | (4c) Valladolid ≈1.400 t | PENDIENTE | No comprobado | Ninguno |
| AGs-Core Supervisor | (5) El coste evitado de 95 €/t no tiene fuente y las 300 t no tienen unidad | CONFIRMADO | inputs.yaml: fuente «memoria v2.1 … línea base no documentada»; masa_base_t «t/temporada» sin base fresca o seca | Marcado como SIN FUENTE y SIN DEFINIR en inputs.yaml y verificacion.md |
| AGs-Core Supervisor | E-9: sin astilla, con 95 €/t, equilibrio ≈ 194 t; con 32,74 €/t no hay | PARCIAL | Se reproduce con s = 0,7. Con la hoja entera a compost (s = 0): 608,1 t con tarifa Ecoparc 51,40 €/t (E2, sin fuente) o 198,5 t con 32,74 €/t (AMB). Con 32,74 o 0 €/t de coste evitado no hay equilibrio (confirmado) | Tabla de la línea hoja en informe.md |
| AGs-Core Supervisor | E-2: cota alta de 50 ha; E-3: Monte Carlo sorteando la copa | NO ADOPTADO | El revisor marca los 50 ha como supuesto ilustrativo; sortear la copa vuelve a mezclar estimadores | Se usan copas medidas (CHM ≥ 3 m y ≥ 2 m) por escenario |
| AGs-Core Supervisor | E-7: la hoja barrida puede tener más humedad que la de las fuentes | PLAUSIBLE, PENDIENTE | Las fuentes miden hoja limpia (lonas en Zvolen; rastrillado tras una semana seca en Cracovia). Pňakovič y Dzurenda indican además +1,3–1,9 % de ceniza por polvo con barredora | Medir en el piloto |

## Lo que no se ha podido verificar

- 300 t/temporada, r_ast 0,70 y r_comp 0,45 (requieren ensayo).
- 175 €/t (astilla), 95 €/t (coste evitado), 51,40 €/t (Ecoparc), costes de recogida/transporte, seguro y astilladora (sin presupuestos).
- Caldera de biomasa de Damm de 9,91 MW.
- Requisitos concretos de la ARC para este flujo (no localizados; hay que consultarlos).
- Reglamento (UE) 2019/1009, RD 506/2013 y Ley 20/2009: verificados su existencia y su objeto; su aplicación concreta al proyecto depende de la consulta a la ARC.
