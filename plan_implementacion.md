# CicloHOJA El Prat · Plan de implementación (v1.2)

*Modelo de valorización de hoja caída*

**Autor:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España + asistencia de IA · ORCID 0000-0001-8601-1963 · 22-11-2026

> Propuesta ciudadana independiente. No es un documento del Ajuntament del Prat ni de ninguna administración; los organismos citados solo aparecen como partes a las que se propone o consulta.

## Objetivo

Comprobar con un piloto medido si valorizar la hoja caída de El Prat (astilla + compost) es viable y, solo si lo es, escalarlo.

## Resumen económico (recalculado, v1.2)

**Escenario BASE (D1 decidido por Lázaro el 22-11-2026: «Son empleados ya contratados»):** el personal no es caja incremental. Costes de caja a 300 t: 20.000 € (recogida 7.500, transporte 4.500, astilladora 2.500, seguro 5.500).

| Coste evitado | Año 1 A | Equilibrio A | p_ast mín. A | Año 1 B | Equilibrio B | p_ast mín. B | ¿Viable a 300 t? |
|---|---|---|---|---|---|---|---|
| 95,00 €/t | 30.089,05 € | 63,0 t | -29,69 €/t | 41.114,05 € | 48,9 t | -20,78 €/t | A sí / B sí |
| 32,74 €/t | 11.411,05 € | 123,6 t | 97,37 €/t | 22.436,05 € | 78,9 t | 68,16 €/t | A sí / B sí |
| 0,00 €/t | 1.589,05 € | 250,3 t | 164,19 €/t | 12.614,05 € | 116,4 t | 114,93 €/t | A sí / B sí |

Con coste evitado 0 la lectura A queda en el límite: necesita ≥ 164,19 €/t por la astilla, por encima de la referencia AVEBIOM de 146,41 €/t para astilla de madera de calidad.

**Coste de oportunidad (no es caja, pero existe):** esas horas dejan de dedicarse a otro trabajo municipal. Valorado, equivale a 33.385,25 € (6 meses reales) o 50.250,00 € (documento). Con esa vista, el equilibrio de la lectura A sería 326,0 t o 458,8 t. La dedicación aún debe acordarse con el Ajuntament (D9, C3b).


### Flujo de caja a 5 años (BASE y vistas de oportunidad; la trayectoria 300→375→450→525→600 t es un supuesto)

| Escenario | Neto anual (€) | Acumulado año 5 | Recuperación |
|---|---|---|---|
| BASE_plano_A | 30.089 / 30.089 / 30.089 / 30.089 / 30.089 | 150.445,25 € | 1 |
| BASE_plano_B | 41.114 / 41.114 / 41.114 / 41.114 / 41.114 | 205.570,25 € | 1 |
| BASE_crecimiento_A | 30.089 / 38.861 / 47.884 / 56.656 / 65.678 | 239.167,88 € | 1 |
| BASE_crecimiento_B | 41.114 / 52.643 / 64.421 / 75.950 / 87.728 | 321.855,38 € | 1 |
| vista_oportunidad_crecimiento_A_documento | -20.161 / -11.389 / -2.366 / 6.406 / 15.428 | -12.082,12 € | no alcanzado |
| vista_oportunidad_crecimiento_A_seis_meses_reales | -3.296 / 5.476 / 14.498 / 23.271 / 32.293 | 72.241,62 € | 2 |
| vista_oportunidad_crecimiento_B_documento | -9.136 / 2.393 / 14.171 / 25.700 / 37.478 | 70.605,38 € | 3 |
| vista_oportunidad_plano_A_documento | -20.161 / -20.161 / -20.161 / -20.161 / -20.161 | -100.804,75 € | no alcanzado |
| vista_oportunidad_plano_A_seis_meses_reales | -3.296 / -3.296 / -3.296 / -3.296 / -3.296 | -16.481,00 € | no alcanzado |
| vista_oportunidad_plano_B_seis_meses_reales | 7.729 / 7.729 / 7.729 / 7.729 / 7.729 | 38.644,00 € | 1 |
| vista_oportunidad_crecimiento_A_documento_compra | -18.661 / -9.139 / 384 / 9.906 / 19.428 | -6.582,12 € | no alcanzado |

## F0 · Preparación y propuestas a actores (diciembre 2026 – septiembre 2027)

Cerrar datos de partida, consultar la clasificación legal y presentar la propuesta a los actores.

| Id | Tarea | Responsable | Entregable |
|---|---|---|---|
| T0.1 | Resolver decisiones D2–D12 (D1 decidido el 22-11-2026) y fijar la versión de parámetros | Lázaro López Paz | inputs.yaml v1.2 firmado por Lázaro |
| T0.2 | Pedir al Ajuntament y al AMB toneladas reales de hoja por mes, vía de recogida (barrido o fracción vegetal) y destino/coste actual | Lázaro (como ciudadano) | Escrito de solicitud y respuesta archivada |
| T0.3 | Consulta escrita a la Agència de Residus de Catalunya: código LER/CER de la hoja (200201 fracción vegetal o residuos de limpieza viaria), si la astilla de hoja puede usarse como combustible fuera del régimen de incineración/coincineración, y qué autorización necesita el tratamiento | Lázaro | Respuesta de la ARC |
| T0.4 | Presentar la propuesta ciudadana al Ajuntament (servicio de limpieza viaria y arbolado) como idea, sin pedir financiación hasta tener datos | Lázaro | Registro de entrada de la propuesta |
| T0.5 | Preguntar a Damm si tiene o prevé caldera de biomasa y qué especificación de combustible aceptaría; pedir oferta indicativa por escrito | Lázaro | Respuesta escrita o constancia de no respuesta |
| T0.6 | Contactar con la EDAR y con gestores autorizados de compostaje sobre aceptación de la fracción húmeda y su precio | Lázaro | Respuestas escritas |
| T0.7 | Pedir presupuestos reales: alquiler de astilladora, seguro RC, análisis de laboratorio (humedad, cenizas, PCI, metales pesados del compost) | Lázaro | Al menos 2 presupuestos por partida |
| T0.8 | Actualizar modelo.py con los datos obtenidos y repetir las pruebas | Lázaro + asistencia IA | resultados.json v1.2 y pytest en verde |

## F1 · Ensayo piloto medido (una campaña) (octubre 2027 – enero 2028)

Medir con pesadas reales lo que hoy son supuestos: masa, s, rendimiento de astilla, humedad, impropios, cenizas y precios.

**Condición de inicio:** Solo si un actor con competencia (Ajuntament o AMB) acepta ejecutarlo y la ARC ha respondido a T0.3.

| Id | Tarea | Responsable | Entregable |
|---|---|---|---|
| T1.1 | Definir con el actor la zona o ruta piloto y el número de lotes (decisión D7) | Actor ejecutor + Lázaro | Protocolo de ensayo |
| T1.2 | Pesar cada lote en báscula homologada y registrarlo en la base de datos (schema.sql) | Actor ejecutor | Tickets de báscula + tabla lote |
| T1.3 | Muestrear cada lote: humedad, impropios y cenizas; separar fracción seca y húmeda y pesarlas | Laboratorio contratado | Informes de laboratorio por lote |
| T1.4 | Astillar la fracción seca y pesar la astilla obtenida (y_ast real) | Actor ejecutor | Pesadas de astilla |
| T1.5 | Compostar o entregar la fracción húmeda a gestor autorizado; analizar el compost frente a las clases A/B/C del RD 506/2013 | Gestor autorizado | Analítica del compost |
| T1.6 | Obtener precios reales de venta o entrega por escrito | Lázaro | Ofertas firmadas |
| T1.7 | Registrar horas reales de personal y máquina | Actor ejecutor | Partes de trabajo |

## F2 · Decisión go / no-go (febrero – marzo 2028)

Decidir con datos medidos si se escala, usando criterios numéricos fijados de antemano.

| Id | Tarea | Responsable | Entregable |
|---|---|---|---|
| T2.1 | Cargar los datos medidos en inputs.yaml y recalcular | Lázaro + asistencia IA | resultados.json del piloto |
| T2.2 | Aplicar los criterios go/no-go | Lázaro | Acta de decisión |
| T2.3 | Si es go, preparar la propuesta de escalado para el actor competente | Lázaro | Propuesta de escalado |

## F3 · Escalado (desde octubre 2028 (solo si F2 = go))

Ampliar por campañas hacia 600 t con seguimiento de KPIs y parada si se incumplen.

| Id | Tarea | Responsable | Entregable |
|---|---|---|---|
| T3.1 | Ampliar zonas por campaña siguiendo la trayectoria 300→375→450→525→600 t o la que permitan los datos | Actor ejecutor | Plan anual de campaña |
| T3.2 | Contratación conforme a la Ley 9/2017 (contratos menores solo por debajo de 15.000 € en servicios/suministros) | Actor ejecutor | Expedientes de contratación |
| T3.3 | Informe anual con KPIs y comparación con el modelo | Lázaro + actor | Informe anual |

## Criterios go / no-go (F2)

| Id | Criterio | Referencia del modelo hoy |
|---|---|---|
| C1 | Masa anual medida ≥ equilibrio recalculado (escenario BASE, caja de personal 0) con el coste evitado acreditado | BASE hoy, lectura A: 63,0 t (95 €/t) / 123,6 t (32,74 €/t) / 250,3 t (0 €/t) |
| C2 | Precio de astilla ofertado por escrito ≥ precio mínimo a la masa medida (escenario BASE) | A 300 t, lectura A: -29,69 €/t (95) / 97,37 €/t (32,74) / 164,19 €/t (0) |
| C3 | Coste evitado acreditado documentalmente por quien lo paga (municipio o AMB) | Año 1 BASE lectura A: 30.089,05 € (95) / 11.411,05 € (32,74) / 1.589,05 € (0) |
| C3b | Acuerdo escrito con el Ajuntament sobre la dedicación del personal ya contratado (horas y meses) y sobre qué tareas dejan de hacerse | Vista de oportunidad: el personal imputado equivale a 33.385,25 €–50.250,00 € al año |
| C4 | Impropios medios ≤ 3 % y ningún lote aceptado por encima de 5 % | Regla de lotes y admisión AMB ≤ 5 % |
| C5 | Cenizas, humedad y cloro dentro de la especificación escrita del receptor de astilla | Literatura: hoja barrida 21,6–40,1 % de cenizas en materia seca |
| C6 | Respuesta favorable de la ARC y autorizaciones necesarias identificadas | Ley 7/2022 arts. 4–5; Ley 20/2009 |
| C7 | Cero accidentes con baja en el piloto y plan de coordinación PRL aplicado | Ley 31/1995 art. 24 |

Se exige cumplir todos. Si falla C1, C2 o C3, no se escala (no-go) o se replantea como servicio solo de compost.

## Equipos

| Equipo | Coste | Nota |
|---|---|---|
| Flota de limpieza viaria existente | 0 € (E2) | a confirmar con el servicio |
| Astilladora | alquiler 250 €/día × 10 días = 2.500 € o compra de segunda mano 8.500 € (E2) | sin presupuestos; recomendable alquiler en piloto |
| Báscula homologada | sin dato | usar la de la planta receptora o municipal |
| Nave o explanada | 0 € si municipal; 1,8–2,8 €/m²/mes (E2) | superficie no definida |
| Laboratorio (humedad, cenizas, PCI, metales) | sin dato | pedir presupuesto (T0.7) |

## Logística

- Recogida con la flota de limpieza viaria existente durante la campaña octubre–enero
- Separación en origen: evitar mezclar la hoja con residuos de barrido para reducir impropios y cenizas
- Pesada de cada lote en báscula homologada y registro en schema.sql
- Clasificación por lote: impropios > 3 % → rechazo; H ≤ 35 % e impropios ≤ 2 % → astilla; H > 35 % → compost; resto → revisión manual
- Almacenamiento breve en pilas pequeñas con control de temperatura

## Calendario

| Periodo | Hito |
|---|---|
| dic 2026 | Decisiones D2–D9 (D1 decidido); acuerdo de dedicación del personal; solicitudes de datos (T0.2) y consulta ARC (T0.3) |
| dic 2026 – ene 2027 | Opcional: si un actor lo acepta, pesar algunos lotes reales de la campaña en curso |
| feb – jun 2027 | Propuestas a Ajuntament, AMB, Damm, EDAR; presupuestos (T0.4–T0.7) |
| jul – sep 2027 | Modelo v1.2 y protocolo de ensayo |
| oct 2027 – ene 2028 | Piloto medido (campaña de caída de hoja) |
| feb – mar 2028 | Decisión go / no-go |
| oct 2028 – ene 2029 | Primera campaña de escalado (si go) |

## KPIs

| KPI | Unidad | Objetivo |
|---|---|---|
| toneladas_recogidas_temporada | t | tickets de báscula homologada |
| impropios_medios | % | ≤ 3 % |
| humedad_media_lote | % | ≤ 35 % para astilla |
| fraccion_seca_medida_s | fracción | dato a medir |
| rendimiento_astilla_y_ast | fracción | dato a medir |
| cenizas_base_seca | % | según especificación del receptor |
| precio_medio_astilla | €/t | ≥ precio mínimo (C2) |
| clase_compost_rd_506_2013 | A/B/C | A o B |
| coste_total_por_tonelada | €/t | ≤ ingreso por tonelada |
| resultado_neto_vs_modelo | € | desviación explicada |
| lotes_rechazados | % | seguimiento |
| accidentes_con_baja | n | 0 |

## Normativa

| Norma | Referencia | Artículos | Estado |
|---|---|---|---|
| Ley 7/2022, de residuos y suelos contaminados para una economía circular | BOE-A-2022-5809 | 4 (subproductos), 5 (fin de la condición de residuo), 11.3 (tasa no deficitaria), 11.4.b (reducción por compostaje), 25 y 28 (biorresiduos), 93 (tipos del impuesto: 40 €/t vertedero municipal, 20 €/t incineración D10, 15 €/t R01) | verificado en BOE |
| Ley 9/2017, de Contratos del Sector Público | BOE-A-2017-12902 | 118 (contratos menores < 15.000 € servicios/suministros, < 40.000 € obras) | verificado en BOE |
| Ley 31/1995, de Prevención de Riesgos Laborales | BOE-A-1995-24292 | 24 (coordinación de actividades empresariales) | verificado en BOE |
| Real Decreto 1051/2022, nutrición sostenible en los suelos agrarios | BOE-A-2022-23052 | 3.d (definición de compost, redactada por RD 840/2024) | verificado en BOE |
| Real Decreto 840/2024, que modifica el RD 1051/2022 | BOE-A-2024-17371 | artículo único | verificado en BOE |
| Real Decreto 506/2013, sobre productos fertilizantes | BOE-A-2013-7540 | límites de metales pesados por clase A/B/C | verificado en BOE |
| Reglamento (UE) 2019/1009, productos fertilizantes UE | CELEX 32019R1009 | anexo II, CMC 3 (compost) | verificado en EUR-Lex |
| Ley catalana 20/2009, de prevención y control ambiental de las actividades | BOE-A-2010-563 | regímenes de autorización, licencia o comunicación según anexos | verificada su existencia y objeto; el anexo aplicable lo debe confirmar la administración |
| Decret 152/2017, sobre la classificació i les vies de gestió dels residus a Catalunya | citado en el plec AMB 905451/26 |  | citado por el AMB; texto no consultado |
| ISO 18125:2017, poder calorífico de biocombustibles sólidos | ISO 18125:2017 | PCI en base húmeda | fórmula verificada |

## Riesgos

| Id | Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|---|
| R1 | Coste evitado sobrevalorado: la hoja ya puede ir a la vía de fracción vegetal del AMB (≤ 32,74 €/t, pagado por el AMB) | alta | alto | T0.2 y criterio C3 |
| R2 | La hoja urbana es mal combustible: cenizas altas, cloro, escorias | alta | alto | Análisis en F1; priorizar compost si no cumple; criterio C5 |
| R3 | Clasificación legal: la astilla de hoja sigue siendo residuo y su combustión requeriría régimen de incineración/coincineración | media | alto | Consulta ARC (T0.3) antes de cualquier venta como combustible |
| R4 | Sin comprador de astilla: caldera de biomasa de Damm no verificada | alta | alto | T0.5; buscar otros receptores; escenario solo compost |
| R5 | Precio de astilla de 175 €/t por encima de referencias de mercado para astilla de madera de calidad | alta | alto | Ofertas firmadas (T1.6), criterio C2 |
| R6 | Vista de oportunidad infravalorada (bases sin cotizaciones; una por debajo del SMI 2025) | alta | bajo | Usar tabla salarial real si se valora el coste de oportunidad |
| R12 | Coste de oportunidad del personal ya contratado: esas horas dejan de dedicarse a otro trabajo municipal; la dedicación (horas, meses, tareas sustituidas) aún no está acordada | alta | medio | Criterio C3b; acuerdo escrito con el Ajuntament antes del piloto; registrar horas reales (T1.7) |
| R13 | Posible solapamiento: si la recogida la hace el mismo personal ya contratado, parte de los 25 €/t de recogida incremental podría no ser caja; o al revés, puede requerir horas extra pagadas | media | medio | Medir en el piloto qué parte es caja real |
| R7 | Lotes de ejemplo tomados como reales | media | medio | Campo es_ejemplo/verificado en la base de datos; decisión D5 |
| R8 | Sin presupuestos de proveedores (astilladora, seguro, nave, laboratorio) | alta | medio | T0.7 |
| R9 | Autocalentamiento e incendio de pilas almacenadas | media | alto | Pilas pequeñas, control de temperatura, almacenamiento breve |
| R10 | Estacionalidad: toda la masa entre octubre y enero | alta | medio | Personal y máquina solo en campaña; alquiler en lugar de compra |
| R11 | Confusión con documento institucional | media | medio | Sin logotipos ni sellos; aviso de propuesta ciudadana en cada documento |

## Decisiones de Lázaro

| Id | Pregunta | Estado | Efecto |
|---|---|---|---|
| D1 | ¿El personal reasignado cuenta como caja o como coste de oportunidad? | decidido: Coste de oportunidad; caja incremental de personal = 0 (Lázaro López Paz, 22-11-2026: «Son empleados ya contratados») | equilibrio BASE lectura A 63,0 t (antes, con personal como caja: 458,8 t) |
| D9 | ¿Qué dedicación (horas/meses) y qué tareas municipales se dejan de hacer? Debe acordarse con el Ajuntament | pendiente | valida que el personal es realmente caja 0 (C3b) |
| D10 | ¿Pedir al Ajuntament el inventario municipal de arbolado (especie, coordenadas, fecha de plantación, estado) en formato abierto? | pendiente | sustituye las estimaciones por satélite/OSM de arbolado/informe.md |
| D11 | ¿Sustituir 300 t (unidad sin definir) por el rango estimado de hoja fresca recogible (20–135 t de media según escenario; v1.2c) hasta medir en el piloto? | pendiente | ningún escenario estimado alcanza 300 t (ver arbolado/informe.md, sección 3) |
| D12 | ¿Separar la línea hoja (compost) de la línea poda leñosa (astilla)? La hoja no cumple la ISO 17225-4 | pendiente | sin astilla, la línea hoja solo tiene equilibrio con coste evitado de 95 €/t (sin fuente): 198,5–608,1 t |
| D2 | ¿Qué partición seco/húmedo y rendimiento de astilla usar hasta el ensayo? ¿Confirmas que A y B se definen como en la verificación? | pendiente | A vs B cambia el equilibrio en ~100 t |
| D3 | ¿Cuál es el destino y coste actual de la hoja (línea base)? | pendiente | 95 €/t → 458,8 t; 32,74 €/t → 900,3 t |
| D4 | ¿Gestor externo autorizado o instalación propia? | pendiente | autorizaciones, capex y riesgo |
| D5 | ¿LOT-2026-001..003 son pesadas reales con ticket o ejemplos? | pendiente | si son reales, aportar tickets |
| D6 | ¿Qué hacer con lotes de H ≤ 35 % e impropios entre 2 % y 3 %? | pendiente | regla de clasificación |
| D7 | ¿Tamaño del piloto (zona, número de lotes)? | pendiente | precisión de s, y_ast y costes |
| D8 | ¿De dónde sale la cifra de 300 t/temporada? | pendiente | base de todo el modelo |

## Próximo paso

Lázaro revisa verificacion.md y responde D2–D9 (D1 ya decidido); después, la propuesta pasa al Jefe de gabinete antes de publicar o enviar nada.
