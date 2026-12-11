"""
Modelos SQLAlchemy — definen todas las tablas de PostgreSQL.
Refleja exactamente el modelo relacional del documento.
"""
from datetime import datetime, timezone
from sqlalchemy import (
    Column, Integer, String, Boolean, Text,
    DateTime, ForeignKey, UniqueConstraint,
)
from sqlalchemy.orm import relationship
from app.db.database import Base


def now_utc():
    return datetime.now(timezone.utc)


# ── TABLA: usuarios ────────────────────────────────────────
class Usuario(Base):
    __tablename__ = "usuarios"

    id            = Column(Integer, primary_key=True, index=True)
    nombre        = Column(String(150), nullable=False)
    email         = Column(String(200), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    rol           = Column(String(50),  nullable=False)
    activo        = Column(Boolean, default=True, nullable=False)
    creado_en     = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizaciones    = relationship("Organizacion",  back_populates="responsable")
    comunicaciones    = relationship("Comunicacion",  back_populates="responsable")
    seguimientos      = relationship("Seguimiento",   back_populates="responsable")
    historial_estados = relationship("HistorialEstado", back_populates="usuario")


# ── TABLA: mesas_sectoriales ───────────────────────────────
class MesaSectorial(Base):
    __tablename__ = "mesas_sectoriales"

    id          = Column(Integer, primary_key=True, index=True)
    nombre      = Column(String(150), nullable=False)
    descripcion = Column(Text)
    activa      = Column(Boolean, default=True, nullable=False)

    org_mesas   = relationship("OrganizacionMesa", back_populates="mesa")


# ── TABLA: organizaciones ──────────────────────────────────
class Organizacion(Base):
    __tablename__ = "organizaciones"

    id              = Column(Integer, primary_key=True, index=True)
    nombre          = Column(String(250), nullable=False, index=True)
    tipo            = Column(String(80))
    pais            = Column(String(100))
    ciudad          = Column(String(100))
    sector          = Column(String(150))
    descripcion     = Column(Text)
    email           = Column(String(200))
    telefono        = Column(String(50))
    sitio_web       = Column(String(200))
    # RN-06: estado inicial siempre "Identificada"
    estado          = Column(String(60), default="Identificada", nullable=False)
    pertinencia     = Column(String(100))
    responsable_id  = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
    creado_en       = Column(DateTime(timezone=True), default=now_utc)
    actualizado_en  = Column(DateTime(timezone=True), default=now_utc, onupdate=now_utc)

    # Relaciones
    responsable       = relationship("Usuario",         back_populates="organizaciones")
    contactos         = relationship("Contacto",        back_populates="organizacion", cascade="all, delete-orphan")
    comunicaciones    = relationship("Comunicacion",    back_populates="organizacion", cascade="all, delete-orphan")
    seguimientos      = relationship("Seguimiento",     back_populates="organizacion", cascade="all, delete-orphan")
    historial_estados = relationship("HistorialEstado", back_populates="organizacion", cascade="all, delete-orphan")
    org_mesas         = relationship("OrganizacionMesa",back_populates="organizacion", cascade="all, delete-orphan")


# ── TABLA: contactos ───────────────────────────────────────
class Contacto(Base):
    __tablename__ = "contactos"

    id              = Column(Integer, primary_key=True, index=True)
    organizacion_id = Column(Integer, ForeignKey("organizaciones.id", ondelete="CASCADE"), nullable=False)
    nombre          = Column(String(150), nullable=False)
    cargo           = Column(String(150))
    email           = Column(String(200))
    telefono        = Column(String(50))
    es_principal    = Column(Boolean, default=False)
    creado_en       = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizacion   = relationship("Organizacion", back_populates="contactos")
    comunicaciones = relationship("Comunicacion", back_populates="contacto")


# ── TABLA: comunicaciones ─────────────────────────────────
class Comunicacion(Base):
    __tablename__ = "comunicaciones"

    id               = Column(Integer, primary_key=True, index=True)
    organizacion_id  = Column(Integer, ForeignKey("organizaciones.id", ondelete="CASCADE"), nullable=False)
    contacto_id      = Column(Integer, ForeignKey("contactos.id",      ondelete="SET NULL"), nullable=True)
    responsable_id   = Column(Integer, ForeignKey("usuarios.id",       ondelete="SET NULL"), nullable=True)
    tipo             = Column(String(20), nullable=False)   # Llamada / Correo / Reunión / Borrador
    fecha            = Column(DateTime(timezone=True), nullable=False)
    asunto           = Column(String(300), nullable=False)
    descripcion      = Column(Text)
    resultado        = Column(String(200))
    # RN-11: los borradores son editables antes de enviarse
    es_borrador      = Column(Boolean, default=False, nullable=False)
    proximo_contacto = Column(DateTime(timezone=True))
    creado_en        = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizacion = relationship("Organizacion", back_populates="comunicaciones")
    contacto     = relationship("Contacto",     back_populates="comunicaciones")
    responsable  = relationship("Usuario",      back_populates="comunicaciones")


# ── TABLA: seguimientos ───────────────────────────────────
class Seguimiento(Base):
    __tablename__ = "seguimientos"

    id               = Column(Integer, primary_key=True, index=True)
    organizacion_id  = Column(Integer, ForeignKey("organizaciones.id", ondelete="CASCADE"), nullable=False)
    # RN-08: responsable obligatorio
    responsable_id   = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
    titulo           = Column(String(300), nullable=False)
    descripcion      = Column(Text)
    # RN-08: fecha obligatoria
    fecha_vencimiento= Column(DateTime(timezone=True), nullable=False)
    prioridad        = Column(String(20), default="Media")
    estado           = Column(String(30), default="Pendiente")   # Pendiente / Realizada
    creado_en        = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizacion = relationship("Organizacion", back_populates="seguimientos")
    responsable  = relationship("Usuario",      back_populates="seguimientos")


# ── TABLA: historial_estados ──────────────────────────────
class HistorialEstado(Base):
    __tablename__ = "historial_estados"

    id              = Column(Integer, primary_key=True, index=True)
    organizacion_id = Column(Integer, ForeignKey("organizaciones.id", ondelete="CASCADE"), nullable=False)
    usuario_id      = Column(Integer, ForeignKey("usuarios.id",       ondelete="SET NULL"), nullable=True)
    estado_anterior = Column(String(60))
    estado_nuevo    = Column(String(60), nullable=False)
    observacion     = Column(Text)
    # RN-10: fecha automática del cambio
    fecha           = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizacion = relationship("Organizacion", back_populates="historial_estados")
    usuario      = relationship("Usuario",      back_populates="historial_estados")


# ── TABLA: organizacion_mesa  (N:M) ───────────────────────
class OrganizacionMesa(Base):
    __tablename__ = "organizacion_mesa"
    __table_args__ = (
        UniqueConstraint("organizacion_id", "mesa_id", name="uq_org_mesa"),
    )

    id              = Column(Integer, primary_key=True, index=True)
    organizacion_id = Column(Integer, ForeignKey("organizaciones.id",      ondelete="CASCADE"), nullable=False)
    mesa_id         = Column(Integer, ForeignKey("mesas_sectoriales.id",   ondelete="CASCADE"), nullable=False)
    pertinencia     = Column(String(100))
    creado_en       = Column(DateTime(timezone=True), default=now_utc)

    # Relaciones
    organizacion = relationship("Organizacion",  back_populates="org_mesas")
    mesa         = relationship("MesaSectorial", back_populates="org_mesas")
