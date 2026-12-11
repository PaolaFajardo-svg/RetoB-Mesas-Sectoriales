"""
Esquemas Pydantic — validación de entrada/salida de la API
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


# ── AUTH ──────────────────────────────────────────────────
class LoginRequest(BaseModel):
    email:    EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"
    usuario_id:   int
    nombre:       str
    rol:          str


# ── USUARIOS ──────────────────────────────────────────────
class UsuarioCreate(BaseModel):
    nombre:   str
    email:    EmailStr
    password: str
    rol:      str

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    rol:    Optional[str] = None
    activo: Optional[bool] = None

class UsuarioOut(BaseModel):
    id:        int
    nombre:    str
    email:     str
    rol:       str
    activo:    bool
    creado_en: datetime

    model_config = {"from_attributes": True}


# ── ORGANIZACIONES ────────────────────────────────────────
class OrganizacionCreate(BaseModel):
    nombre:      str
    tipo:        Optional[str] = None
    pais:        Optional[str] = None
    ciudad:      Optional[str] = None
    sector:      Optional[str] = None
    descripcion: Optional[str] = None
    email:       Optional[str] = None
    telefono:    Optional[str] = None
    sitio_web:   Optional[str] = None

class OrganizacionUpdate(BaseModel):
    nombre:      Optional[str] = None
    tipo:        Optional[str] = None
    pais:        Optional[str] = None
    ciudad:      Optional[str] = None
    sector:      Optional[str] = None
    descripcion: Optional[str] = None
    email:       Optional[str] = None
    telefono:    Optional[str] = None
    sitio_web:   Optional[str] = None
    pertinencia: Optional[str] = None

class EstadoUpdate(BaseModel):
    estado:      str
    observacion: Optional[str] = None

class OrganizacionOut(BaseModel):
    id:             int
    nombre:         str
    tipo:           Optional[str]
    pais:           Optional[str]
    ciudad:         Optional[str]
    sector:         Optional[str]
    descripcion:    Optional[str]
    email:          Optional[str]
    telefono:       Optional[str]
    sitio_web:      Optional[str]
    estado:         str
    pertinencia:    Optional[str]
    responsable_id: Optional[int]
    creado_en:      datetime
    actualizado_en: datetime

    model_config = {"from_attributes": True}


# ── CONTACTOS ─────────────────────────────────────────────
class ContactoCreate(BaseModel):
    organizacion_id: int
    nombre:          str
    cargo:           Optional[str] = None
    email:           Optional[str] = None
    telefono:        Optional[str] = None
    es_principal:    bool = False

class ContactoOut(BaseModel):
    id:              int
    organizacion_id: int
    nombre:          str
    cargo:           Optional[str]
    email:           Optional[str]
    telefono:        Optional[str]
    es_principal:    bool
    creado_en:       datetime

    model_config = {"from_attributes": True}


# ── COMUNICACIONES ────────────────────────────────────────
class ComunicacionCreate(BaseModel):
    organizacion_id:  int
    contacto_id:      Optional[int] = None
    tipo:             str
    fecha:            datetime
    asunto:           str
    descripcion:      Optional[str] = None
    resultado:        Optional[str] = None
    es_borrador:      bool = False
    proximo_contacto: Optional[datetime] = None

class ComunicacionUpdate(BaseModel):
    asunto:           Optional[str] = None
    descripcion:      Optional[str] = None
    resultado:        Optional[str] = None
    es_borrador:      Optional[bool] = None
    proximo_contacto: Optional[datetime] = None

class ComunicacionOut(BaseModel):
    id:               int
    organizacion_id:  int
    contacto_id:      Optional[int]
    responsable_id:   Optional[int]
    tipo:             str
    fecha:            datetime
    asunto:           str
    descripcion:      Optional[str]
    resultado:        Optional[str]
    es_borrador:      bool
    proximo_contacto: Optional[datetime]
    creado_en:        datetime

    model_config = {"from_attributes": True}


# ── SEGUIMIENTOS ──────────────────────────────────────────
class SeguimientoCreate(BaseModel):
    organizacion_id:   int
    titulo:            str
    descripcion:       Optional[str] = None
    fecha_vencimiento: datetime
    prioridad:         str = "Media"

class SeguimientoUpdate(BaseModel):
    titulo:            Optional[str] = None
    descripcion:       Optional[str] = None
    fecha_vencimiento: Optional[datetime] = None
    prioridad:         Optional[str] = None
    estado:            Optional[str] = None

class SeguimientoOut(BaseModel):
    id:                int
    organizacion_id:   int
    responsable_id:    Optional[int]
    titulo:            str
    descripcion:       Optional[str]
    fecha_vencimiento: datetime
    prioridad:         str
    estado:            str
    creado_en:         datetime

    model_config = {"from_attributes": True}


# ── HISTORIAL ─────────────────────────────────────────────
class HistorialOut(BaseModel):
    id:              int
    organizacion_id: int
    usuario_id:      Optional[int]
    estado_anterior: Optional[str]
    estado_nuevo:    str
    observacion:     Optional[str]
    fecha:           datetime

    model_config = {"from_attributes": True}


# ── MESAS SECTORIALES ─────────────────────────────────────
class MesaCreate(BaseModel):
    nombre:      str
    descripcion: Optional[str] = None

class MesaOut(BaseModel):
    id:          int
    nombre:      str
    descripcion: Optional[str]
    activa:      bool

    model_config = {"from_attributes": True}


# ── REPORTES ──────────────────────────────────────────────
class FiltrosReporte(BaseModel):
    mesa:   Optional[str] = None
    pais:   Optional[str] = None
    estado: Optional[str] = None
    tipo:   Optional[str] = None
