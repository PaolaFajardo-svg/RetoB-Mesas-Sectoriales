"""
Router de autenticación — Etapa 3
POST /api/auth/login  → retorna JWT
GET  /api/auth/me     → retorna usuario activo
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.schemas import LoginRequest, TokenResponse, UsuarioOut
from app.services.auth_service import autenticar_usuario
from app.core.security import create_access_token
from app.core.dependencies import get_current_user
from app.models.models import Usuario

router = APIRouter()


@router.post("/login", response_model=TokenResponse)
def login(datos: LoginRequest, db: Session = Depends(get_db)):
    """
    Autentica al usuario con email y contraseña.
    Retorna un JWT y los datos básicos del usuario.
    """
    usuario = autenticar_usuario(db, datos.email, datos.password)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos.",
        )
    token = create_access_token({"sub": str(usuario.id), "rol": usuario.rol})
    return TokenResponse(
        access_token=token,
        usuario_id=usuario.id,
        nombre=usuario.nombre,
        rol=usuario.rol,
    )


@router.get("/me", response_model=UsuarioOut)
def me(current_user: Usuario = Depends(get_current_user)):
    """Retorna los datos del usuario autenticado."""
    return current_user
