"""
Conexión a PostgreSQL con SQLAlchemy
"""
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,       # verifica la conexión antes de usarla
    pool_size=5,
    max_overflow=10,
    echo=(settings.APP_ENV == "development"),
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """Dependencia FastAPI: abre y cierra la sesión de BD por request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def verificar_conexion():
    """Comprueba que la BD responde. Útil al arrancar la app."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception as e:
        print(f"[BD] Error de conexión: {e}")
        return False
