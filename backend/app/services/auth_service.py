"""
Servicio de autenticación
"""
from sqlalchemy.orm import Session
from app.models.models import Usuario
from app.core.security import verify_password


def autenticar_usuario(db: Session, email: str, password: str):
    """
    Busca el usuario por email, verifica contraseña y que esté activo.
    Retorna el objeto Usuario o None.
    """
    usuario = (
        db.query(Usuario)
        .filter(Usuario.email == email.lower().strip(), Usuario.activo == True)
        .first()
    )
    if not usuario:
        return None
    if not verify_password(password, usuario.password_hash):
        return None
    return usuario
