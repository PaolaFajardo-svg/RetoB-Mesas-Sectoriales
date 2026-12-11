"""
Script de inicialización de la base de datos.

Uso (desde la carpeta backend/):
    python -m app.db.init_db

Qué hace:
1. Crea todas las tablas si no existen.
2. Inserta las Mesas Sectoriales iniciales.
3. Crea un usuario Administrador inicial si no existe.
"""
import sys
from pathlib import Path

# Permite ejecutar como script suelto
sys.path.append(str(Path(__file__).resolve().parents[2]))

from app.db.database import engine, SessionLocal, verificar_conexion
from app.models import models   # noqa: importa todos los modelos para que Base los reconozca
from app.db.database import Base
from app.core.security import hash_password


MESAS_INICIALES = [
    ("Manufactura",              "Industria manufacturera y producción"),
    ("Tecnología e Informática", "TIC, software y servicios digitales"),
    ("Salud",                    "Sector salud y ciencias de la vida"),
    ("Educación",                "Educación formal y no formal"),
    ("Agropecuario",             "Agricultura, ganadería y pesca"),
    ("Construcción",             "Infraestructura y construcción"),
    ("Transporte y Logística",   "Movilidad y cadena de suministro"),
    ("Turismo y Hospitalidad",   "Turismo, hotelería y gastronomía"),
    ("Energía",                  "Energía y recursos naturales"),
    ("Minería",                  "Explotación y transformación minera"),
]

ADMIN_INICIAL = {
    "nombre":        "Administrador",
    "email":         "admin@mesas.gov.co",
    "password":      "Admin2024!",
    "rol":           "Administrador",
}


def crear_tablas():
    print("\n[1/3] Creando tablas en PostgreSQL...")
    Base.metadata.create_all(bind=engine)
    print("      ✓ Tablas creadas (o ya existían).")


def insertar_mesas(db):
    print("\n[2/3] Insertando Mesas Sectoriales iniciales...")
    existentes = db.query(models.MesaSectorial).count()
    if existentes > 0:
        print(f"      ⚠  Ya existen {existentes} mesas. Se omite la inserción.")
        return
    for nombre, desc in MESAS_INICIALES:
        db.add(models.MesaSectorial(nombre=nombre, descripcion=desc))
    db.commit()
    print(f"      ✓ {len(MESAS_INICIALES)} mesas insertadas.")


def crear_admin(db):
    print("\n[3/3] Creando usuario Administrador inicial...")
    existente = db.query(models.Usuario).filter(
        models.Usuario.email == ADMIN_INICIAL["email"]
    ).first()

    if existente:
        print(f"      ⚠  El usuario {ADMIN_INICIAL['email']} ya existe. Se omite.")
        return

    admin = models.Usuario(
        nombre        = ADMIN_INICIAL["nombre"],
        email         = ADMIN_INICIAL["email"],
        password_hash = hash_password(ADMIN_INICIAL["password"]),
        rol           = ADMIN_INICIAL["rol"],
        activo        = True,
    )
    db.add(admin)
    db.commit()
    print(f"      ✓ Administrador creado.")
    print(f"        Email:      {ADMIN_INICIAL['email']}")
    print(f"        Contraseña: {ADMIN_INICIAL['password']}")
    print(f"        ⚠  Cambia la contraseña después del primer inicio de sesión.")


def init():
    print("=" * 55)
    print("  Inicialización — Sistema de Mesas Sectoriales")
    print("=" * 55)

    print("\n[0/3] Verificando conexión a PostgreSQL...")
    if not verificar_conexion():
        print("      ✗ No se pudo conectar. Revisa el archivo .env y que PostgreSQL esté activo.")
        sys.exit(1)
    print("      ✓ Conexión exitosa.")

    db = SessionLocal()
    try:
        crear_tablas()
        insertar_mesas(db)
        crear_admin(db)
    finally:
        db.close()

    print("\n" + "=" * 55)
    print("  ✓ Base de datos lista.")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    init()
