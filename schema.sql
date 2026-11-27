-- CicloHOJA El Prat - esquema SQLite de seguimiento de lotes (v1.2)
-- Autor: Lazaro Lopez Paz, El Prat de Llobregat, Barcelona, Espana + asistencia de IA. ORCID 0000-0001-8601-1963
-- Propuesta ciudadana independiente. Generado por gen_schema.py desde inputs.yaml; no editar a mano.
-- NULL solo significa 'no medido todavia' (en las salidas JSON se exporta como "").
PRAGMA foreign_keys = ON;

CREATE TABLE parametro (
  clave TEXT PRIMARY KEY, valor REAL NOT NULL, unidad TEXT NOT NULL DEFAULT '',
  estado TEXT NOT NULL DEFAULT '', fuente TEXT NOT NULL DEFAULT ''
);

CREATE TABLE lote (
  id TEXT PRIMARY KEY,
  fecha TEXT NOT NULL CHECK (fecha GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
  toneladas REAL NOT NULL CHECK (toneladas > 0),
  pesada_bascula_homologada INTEGER NOT NULL DEFAULT 0 CHECK (pesada_bascula_homologada IN (0,1)),
  humedad REAL CHECK (humedad IS NULL OR (humedad >= 0 AND humedad < 1)),
  impropios REAL CHECK (impropios IS NULL OR (impropios >= 0 AND impropios <= 1)),
  cenizas_base_seca REAL CHECK (cenizas_base_seca IS NULL OR (cenizas_base_seca >= 0 AND cenizas_base_seca <= 1)),
  fraccion_seca_medida REAL CHECK (fraccion_seca_medida IS NULL OR (fraccion_seca_medida >= 0 AND fraccion_seca_medida <= 1)),
  origen TEXT NOT NULL DEFAULT '',
  es_ejemplo INTEGER NOT NULL DEFAULT 0 CHECK (es_ejemplo IN (0,1)),
  verificado INTEGER NOT NULL DEFAULT 0 CHECK (verificado IN (0,1)),
  nota TEXT NOT NULL DEFAULT ''
);

CREATE TABLE analisis_laboratorio (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  lote_id TEXT NOT NULL REFERENCES lote(id),
  fecha TEXT NOT NULL, laboratorio TEXT NOT NULL DEFAULT '', norma TEXT NOT NULL DEFAULT '',
  parametro TEXT NOT NULL, valor REAL NOT NULL, unidad TEXT NOT NULL DEFAULT ''
);

CREATE TABLE salida (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  lote_id TEXT NOT NULL REFERENCES lote(id),
  destino TEXT NOT NULL CHECK (destino IN ('astilla','compost','rechazo')),
  toneladas REAL NOT NULL CHECK (toneladas >= 0),
  receptor TEXT NOT NULL DEFAULT '',
  precio_eur_t REAL NOT NULL DEFAULT 0,
  documento_soporte TEXT NOT NULL DEFAULT ''
);

CREATE TABLE actor (
  id TEXT PRIMARY KEY, nombre TEXT NOT NULL, rol TEXT NOT NULL DEFAULT '',
  estado TEXT NOT NULL DEFAULT 'pendiente_contacto'
    CHECK (estado IN ('pendiente_contacto','contactado','en_conversacion','acuerdo_firmado','rechazado'))
);

CREATE TABLE decision (
  id TEXT PRIMARY KEY, pregunta TEXT NOT NULL, opciones TEXT NOT NULL DEFAULT '',
  responsable TEXT NOT NULL DEFAULT 'Lazaro Lopez Paz', estado TEXT NOT NULL DEFAULT 'pendiente', resolucion TEXT NOT NULL DEFAULT ''
);

-- Regla de clasificacion del documento de Lazaro. Hueco detectado: H <= 0.35 con
-- 0.02 < impropios <= 0.03 no esta definido -> 'revision_manual'.
CREATE VIEW v_lote_destino AS
SELECT id, fecha, toneladas, humedad, impropios, es_ejemplo, verificado,
  CASE
    WHEN humedad IS NULL OR impropios IS NULL THEN 'sin_medir'
    WHEN impropios > 0.03 THEN 'rechazo'
    WHEN humedad > 0.35 THEN 'compost'
    WHEN impropios <= 0.02 THEN 'astilla'
    ELSE 'revision_manual'
  END AS destino
FROM lote;

-- Registro local de arbolado (v1.2b). Fuente: OSM (ODbL) mientras no haya inventario municipal abierto.
CREATE TABLE arbol (
  id TEXT PRIMARY KEY,
  especie TEXT NOT NULL DEFAULT '',
  lon REAL NOT NULL CHECK (lon BETWEEN 2.0 AND 2.25),
  lat REAL NOT NULL CHECK (lat BETWEEN 41.25 AND 41.40),
  fecha_plantacion TEXT NOT NULL DEFAULT '',
  hoja TEXT NOT NULL DEFAULT '' CHECK (hoja IN ('', 'caduca', 'perenne', 'semiperenne')),
  zona TEXT NOT NULL DEFAULT '',
  fuente TEXT NOT NULL,
  estado TEXT NOT NULL DEFAULT 'existente' CHECK (estado IN ('existente','plantado','talado','muerto','sustituido','desconocido')),
  fecha_estado TEXT NOT NULL DEFAULT '',
  nota TEXT NOT NULL DEFAULT ''
);
CREATE INDEX ix_arbol_zona ON arbol(zona);

CREATE TABLE plantacion_anual (
  ano INTEGER PRIMARY KEY,
  arboles_plantados INTEGER,              -- NULL = sin dato publicado
  tipo_dato TEXT NOT NULL CHECK (tipo_dato IN ('sin_dato','previsto','previsto_proyecto','declarado','declarado_minimo','registro')),
  detalle TEXT NOT NULL DEFAULT '',
  fuente_url TEXT NOT NULL DEFAULT ''
);

CREATE VIEW v_arbol_resumen AS
SELECT zona, fuente, COUNT(*) AS n, SUM(CASE WHEN especie <> '' THEN 1 ELSE 0 END) AS con_especie,
       SUM(CASE WHEN fecha_plantacion <> '' THEN 1 ELSE 0 END) AS con_fecha
FROM arbol GROUP BY zona, fuente;

CREATE VIEW v_resumen_campana AS
SELECT substr(fecha,1,7) AS mes, COUNT(*) AS n_lotes, ROUND(SUM(toneladas),2) AS toneladas,
  SUM(CASE WHEN verificado = 1 THEN toneladas ELSE 0 END) AS toneladas_verificadas,
  SUM(es_ejemplo) AS lotes_ejemplo
FROM lote GROUP BY substr(fecha,1,7);

INSERT INTO parametro (clave, valor, unidad, estado, fuente) VALUES
  ('masa_base_t', 300.0, 't/temporada (SIN DEFINIR si es peso fresco, seco o mezcla con poda)', 'E2', 'SQL / memoria v2.1'),
  ('r_ast', 0.7, 'fraccion', 'E2 PENDIENTE_ENSAYO', 'SQL / memoria v2.1 (fraccion seca/lenosa)'),
  ('r_comp', 0.45, 'fraccion', 'E2 PENDIENTE_ENSAYO', 'SQL / memoria v2.1 (fraccion humeda / rendimiento compost)'),
  ('p_ast', 175.0, 'EUR/t', 'E2', 'memoria v2.1 (ref. mercado julio 2025, sin fuente publica)'),
  ('p_comp', 12.1, 'EUR/t', 'E2', 'memoria v2.1'),
  ('coste_evitado', 95.0, 'EUR/t', 'E2', 'SIN FUENTE: memoria v2.1 (vertedero/incineracion; linea base no documentada). Referencias verificadas: AMB fraccion vegetal <= 32,74 EUR/t; impuesto cedido 75 / 56,25 EUR/t (2026)'),
  ('tarifa_ecoparc', 51.4, 'EUR/t', 'E2', 'memoria v2.1 (Ecoparc Zona Franca AMB; no localizada en fuente publica)'),
  ('ahorro_neto_v2x', 43.6, 'EUR/t', 'CALC', '95,00 - 51,40'),
  ('recogida_incremental', 25.0, 'EUR/t', 'E2', 'memoria v2.1'),
  ('transporte', 15.0, 'EUR/t', 'E2', 'memoria v2.1'),
  ('astilladora_alquiler_dia', 250.0, 'EUR/dia', 'E2', 'memoria v2.1 (sin presupuesto)'),
  ('astilladora_dias_base', 10.0, 'dias/temporada a masa_base', 'E2', 'memoria v2.1'),
  ('astilladora_capex', 8500.0, 'EUR', 'E2', 'memoria v2.1 (segunda mano, sin presupuesto)'),
  ('astilladora_capex_anualizado', 1000.0, 'EUR/ano', 'E2', 'auditoria v1.1 (implica 8,5 anos de vida util; no justificado)'),
  ('seguro_rc', 5500.0, 'EUR/ano', 'E2', 'memoria v2.1 (rango 4500-7000)'),
  ('nave_eur_m2_mes', 0.0, 'EUR/m2/mes', 'E2', 'memoria v2.1 (0 si municipal; alternativa 1,8-2,8)'),
  ('nave_m2', 0.0, 'm2', 'PENDIENTE', 'no consta superficie en los documentos'),
  ('nave_meses', 0.0, 'meses', 'PENDIENTE', 'no consta'),
  ('flota_limpieza', 0.0, 'EUR', 'E2', 'memoria v2.1 (flota existente)'),
  ('clasif_impropios_rechazo', 0.03, 'fraccion', 'E2', 'regla de clasificacion del documento'),
  ('clasif_impropios_max_astilla', 0.02, 'fraccion', 'E2', 'regla de clasificacion del documento'),
  ('clasif_h_max_astilla', 0.35, 'fraccion', 'E2', 'regla de clasificacion del documento'),
  ('clasif_objetivo_impropios_recogida', 0.05, 'fraccion', 'E2', 'regla de clasificacion del documento');

-- Registros que figuran en el SQL de Lazaro. La auditoria v1.1 dice que NO hay pesadas reales:
-- se cargan como ejemplo no verificado hasta que Lazaro confirme su origen.
INSERT INTO lote (id, fecha, toneladas, origen, es_ejemplo, verificado, nota) VALUES
  ('LOT-2026-001', '2026-11-02', 42.5, 'SQL de Lazaro', 1, 0, 'ejemplo / no verificado'),
  ('LOT-2026-002', '2026-11-09', 38.0, 'SQL de Lazaro', 1, 0, 'ejemplo / no verificado'),
  ('LOT-2026-003', '2026-11-16', 45.0, 'SQL de Lazaro', 1, 0, 'ejemplo / no verificado');

INSERT INTO actor (id, nombre, rol) VALUES
  ('ajuntament', 'Ajuntament del Prat de Llobregat', 'titular del servicio de limpieza viaria y arbolado (a quien se propone)'),
  ('amb', 'Area Metropolitana de Barcelona', 'tratamiento metropolitano de residuos (fraccion vegetal CER 200201)'),
  ('arc', 'Agencia de Residus de Catalunya', 'autoridad autonomica en residuos (consulta de clasificacion y autorizaciones)'),
  ('damm', 'Damm (fabrica de El Prat)', 'posible receptor de astilla (sin acuerdo; caldera de biomasa no verificada)'),
  ('edar', 'EDAR del Prat', 'posible colaborador en compostaje (sin acuerdo)');

INSERT INTO decision (id, pregunta, opciones, estado, resolucion) VALUES
  ('D1', 'Personal reasignado: cuenta como caja o como coste de oportunidad?', 'caja | oportunidad', 'decidido',
   'Oportunidad (caja incremental de personal = 0). Fuente: Lazaro Lopez Paz, 22-11-2026: Son empleados ya contratados. La dedicacion debe acordarse con el Ajuntament.');
INSERT INTO decision (id, pregunta, opciones) VALUES
  ('D2', 'Particion seco/humedo (s) y rendimiento de astilla (y_ast) a usar hasta el ensayo', 'lectura A | lectura B | otra'),
  ('D3', 'Coste evitado real segun linea base actual de la hoja', '95 EUR/t | tarifa AMB fraccion vegetal | 0'),
  ('D4', 'Gestor externo autorizado o instalacion propia', 'gestor externo | instalacion propia'),
  ('D5', 'Origen de LOT-2026-001..003', 'pesadas reales con ticket | ejemplo'),
  ('D6', 'Tratamiento de lotes con H<=35 % e impropios entre 2 % y 3 %', 'astilla | compost | rechazo'),
  ('D10', 'Pedir al Ajuntament el inventario municipal de arbolado (especie, coordenadas, fecha de plantacion) en formato abierto', 'si | no'),
  ('D11', 'Masa de referencia hasta medir en el piloto: 300 t (unidad sin definir) o rango estimado de hoja fresca recogible 20-135 t (arbolado/informe.md v1.2c)', '300 t | 20-135 t | otra'),
  ('D12', 'Separar la linea hoja (compost) de la linea poda lenosa (astilla): la hoja no cumple ISO 17225-4', 'si | no');
