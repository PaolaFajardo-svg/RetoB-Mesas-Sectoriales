"""
Router de usuarios — solo Administrador
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.schemas import UsuarioCreate, UsuarioUpdate, UsuarioOut
from app.core.dependencies import require_roles
from app.core.security import hash_password
from app.models.models import Usuario

router = APIRouter()
solo_admin = Depends(require_roles("Administrador"))


@router.get("/", response_model=List[UsuarioOut])
def listar_usuarios(db: Session = Depends(get_db), _=solo_admin):
    return db.query(Usuario).order_by(Usuario.nombre).all()


@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario(datos: UsuarioCreate, db: Session = Depends(get_db), _=solo_admin):
    existente = db.query(Usuario).filter(Usuario.email == datos.email.lower()).first()
    if existente:
        raise HTTPException(status_code=400, detail="Ya existe un usuario con ese correo.")
    nuevo = Usuario(
        nombre        = datos.nombre,
        email         = datos.email.lower(),
        password_hash = hash_password(datos.password),
        rol           = datos.rol,
        activo        = True,
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


@router.get("/{usuario_id}", response_model=UsuarioOut)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db), _=solo_admin):
    u = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    return u


@router.put("/{usuario_id}", response_model=UsuarioOut)
def actualizar_usuario(
    usuario_id: int,
    datos: UsuarioUpdate,
    db: Session = Depends(get_db),
    _=solo_admin,
):
    u = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    if datos.nombre is not None: u.nombre = datos.nombre
    if datos.rol    is not None: u.rol    = datos.rol
    if datos.activo is not None: u.activo = datos.activo
    db.commit()
    db.refresh(u)
    return u


@router.patch("/{usuario_id}/toggle", response_model=UsuarioOut)
def toggle_usuario(usuario_id: int, db: Session = Depends(get_db), _=solo_admin):
    """Activa o desactiva una cuenta."""
    u = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Usuario no encontrado.")
    u.activo = not u.activo
    db.commit()
    db.refresh(u)
    return u
