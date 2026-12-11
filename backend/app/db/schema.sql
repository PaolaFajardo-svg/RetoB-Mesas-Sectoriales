-- ============================================================
-- SCHEMA PostgreSQL — Sistema de Mesas Sectoriales
-- Alternativa manual al script init_db.py
-- Ejecutar en psql o pgAdmin sobre la base de datos "mesas_sectoriales"
-- ============================================================

-- Crear la base de datos (ejecutar conectado a postgres):
-- CREATE DATABASE mesas_sectoriales ENCODING 'UTF8';

-- ── TABLA: usuarios ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS usuarios (
    id            SERIAL PRIMARY KEY,
    nombre        VARCHAR(150)  NOT NULL,
    email         VARCHAR(200)  NOT NULL UNIQUE,
    password_hash VARCHAR(255)  NOT NULL,
    rol           VARCHAR(50)   NOT NULL
        CHECK (rol IN ('Administrador','Facilitador','Gestor sectorial','Metodólogo','Coordinador')),
    activo        BOOLEAN       NOT NULL DEFAULT TRUE,
    creado_en     TIMESTAMPTZ   NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_usuarios_email ON usuarios(email);

-- ── TABLA: mesas_sectoriales ───────────────────────────────
CREATE TABLE IF NOT EXISTS mesas_sectoriales (
    id          SERIAL PRIMARY KEY,
    nombre      VARCHAR(150) NOT NULL,
    descripcion TEXT,
    activa      BOOLEAN NOT NULL DEFAULT TRUE
);

-- ── TABLA: organizaciones ─────────────────────────────────
CREATE TABLE IF NOT EXISTS organizaciones (
    id             SERIAL PRIMARY KEY,
    nombre         VARCHAR(250) NOT NULL,
    tipo           VARCHAR(80),
    pais           VARCHAR(100),
    ciudad         VARCHAR(100),
    sector         VARCHAR(150),
    descripcion    TEXT,
    email          VARCHAR(200),
    telefono       VARCHAR(50),
    sitio_web      VARCHAR(200),
    -- RN-06: estado inicial siempre "Identificada"
    estado         VARCHAR(60)  NOT NULL DEFAULT 'Identificada'
        CHECK (estado IN ('Identificada','Contactada','Pendiente respuesta',
                          'En seguimiento','Vinculada','Rechazada')),
    pertinencia    VARCHAR(100),
    responsable_id INTEGER REFERENCES usuarios(id) ON DELETE SET NULL,
    creado_en      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    actualizado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS ix_organizaciones_nombre ON organizaciones(nombre);

-- ── TABLA: contactos ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS contactos (
    id              SERIAL PRIMARY KEY,
    organizacion_id INTEGER NOT NULL REFERENCES organizaciones(id) ON DELETE CASCADE,
    nombre          VARCHAR(150) NOT NULL,
    cargo           VARCHAR(150),
    email           VARCHAR(200),
    telefono        VARCHAR(50),
    es_principal    BOOLEAN NOT NULL DEFAULT FALSE,
    creado_en       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ── TABLA: comunicaciones ─────────────────────────────────
CREATE TABLE IF NOT EXISTS comunicaciones (
    id               SERIAL PRIMARY KEY,
    organizacion_id  INTEGER NOT NULL REFERENCES organizaciones(id) ON DELETE CASCADE,
    contacto_id      INTEGER REFERENCES contactos(id)  ON DELETE SET NULL,
    responsable_id   INTEGER REFERENCES usuarios(id)   ON DELETE SET NULL,
    tipo             VARCHAR(20) NOT NULL
        CHECK (tipo IN ('Llamada','Correo','Reunión','Borrador')),
    fecha            TIMESTAMPTZ NOT NULL,
    asunto           VARCHAR(300) NOT NULL,
    descripcion      TEXT,
    resultado        VARCHAR(200),
    -- RN-11: borradores editables antes de enviarse
    es_borrador      BOOLEAN NOT NULL DEFAULT FALSE,
    proximo_contacto TIMESTAMPTZ,
    creado_en        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ── TABLA: seguimientos ───────────────────────────────────
CREATE TABLE IF NOT EXISTS seguimientos (
    id                SERIAL PRIMARY KEY,
    organizacion_id   INTEGER NOT NULL REFERENCES organizaciones(id) ON DELETE CASCADE,
    -- RN-08: responsable obligatorio
    responsable_id    INTEGER REFERENCES usuarios(id) ON DELETE SET NULL,
    titulo            VARCHAR(300) NOT NULL,
    descripcion       TEXT,
    -- RN-08: fecha obligatoria
    fecha_vencimiento TIMESTAMPTZ NOT NULL,
    prioridad         VARCHAR(20) NOT NULL DEFAULT 'Media'
        CHECK (prioridad IN ('Alta','Media','Baja')),
    estado            VARCHAR(30) NOT NULL DEFAULT 'Pendiente'
        CHECK (estado IN ('Pendiente','Realizada')),
    creado_en         TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ── TABLA: historial_estados ──────────────────────────────
-- RN-10: cada cambio de estado queda registrado
CREATE TABLE IF NOT EXISTS historial_estados (
    id              SERIAL PRIMARY KEY,
    organizacion_id INTEGER NOT NULL REFERENCES organizaciones(id) ON DELETE CASCADE,
    usuario_id      INTEGER REFERENCES usuarios(id) ON DELETE SET NULL,
    estado_anterior VARCHAR(60),
    estado_nuevo    VARCHAR(60) NOT NULL,
    observacion     TEXT,
    fecha           TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ── TABLA: organizacion_mesa  (N:M) ───────────────────────
CREATE TABLE IF NOT EXISTS organizacion_mesa (
    id              SERIAL PRIMARY KEY,
    organizacion_id INTEGER NOT NULL REFERENCES organizaciones(id)    ON DELETE CASCADE,
    mesa_id         INTEGER NOT NULL REFERENCES mesas_sectoriales(id) ON DELETE CASCADE,
    pertinencia     VARCHAR(100),
    creado_en       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_org_mesa UNIQUE (organizacion_id, mesa_id)
);

-- ── DATOS INICIALES ───────────────────────────────────────

-- Mesas Sectoriales
INSERT INTO mesas_sectoriales (nombre, descripcion) VALUES
    ('Manufactura',              'Industria manufacturera y producción'),
    ('Tecnología e Informática', 'TIC, software y servicios digitales'),
    ('Salud',                    'Sector salud y ciencias de la vida'),
    ('Educación',                'Educación formal y no formal'),
    ('Agropecuario',             'Agricultura, ganadería y pesca'),
    ('Construcción',             'Infraestructura y construcción'),
    ('Transporte y Logística',   'Movilidad y cadena de suministro'),
    ('Turismo y Hospitalidad',   'Turismo, hotelería y gastronomía'),
    ('Energía',                  'Energía y recursos naturales'),
    ('Minería',                  'Explotación y transformación minera')
ON CONFLICT DO NOTHING;

-- Usuario Administrador inicial
-- Contraseña: Admin2024!  (hash bcrypt generado con passlib)
-- IMPORTANTE: cambiar la contraseña después del primer inicio de sesión
INSERT INTO usuarios (nombre, email, password_hash, rol) VALUES (
    'Administrador',
    'admin@mesas.gov.co',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMqJqhN3uXkRJb1Q5eO6XT5T.2',
    'Administrador'
) ON CONFLICT (email) DO NOTHING;

-- ── FUNCIÓN: actualizar "actualizado_en" automáticamente ──
CREATE OR REPLACE FUNCTION actualizar_timestamp()
RETURNS TRIGGER AS $$
BEGIN
    NEW.actualizado_en = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_org_updated
    BEFORE UPDATE ON organizaciones
    FOR EACH ROW EXECUTE FUNCTION actualizar_timestamp();
