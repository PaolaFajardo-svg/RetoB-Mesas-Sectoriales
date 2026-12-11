"""
Punto de entrada — Sistema de Mesas Sectoriales (Etapa 3)
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.database import verificar_conexion
from app.routers import auth, usuarios

app = FastAPI(
    title=settings.APP_NAME,
    description="API REST — Gestión de vinculación de organizaciones a Mesas Sectoriales.",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# ── CORS ──────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers activos en Etapa 3 ────────────────────────────
app.include_router(auth.router,     prefix="/api/auth",     tags=["Autenticación"])
app.include_router(usuarios.router, prefix="/api/usuarios", tags=["Usuarios"])

# Routers de etapas siguientes (se activarán después):
# from app.routers import organizaciones, contactos, comunicaciones, seguimientos, mesas, reportes
# app.include_router(organizaciones.router, prefix="/api/organizaciones", tags=["Organizaciones"])
# app.include_router(contactos.router,      prefix="/api/contactos",      tags=["Contactos"])
# app.include_router(comunicaciones.router, prefix="/api/comunicaciones", tags=["Comunicaciones"])
# app.include_router(seguimientos.router,   prefix="/api/seguimientos",   tags=["Seguimientos"])
# app.include_router(mesas.router,          prefix="/api/mesas",          tags=["Mesas Sectoriales"])
# app.include_router(reportes.router,       prefix="/api/reportes",       tags=["Reportes"])


# ── Eventos ───────────────────────────────────────────────
@app.on_event("startup")
async def startup_event():
    ok = verificar_conexion()
    estado = "✓ Conectado" if ok else "✗ Error de conexión"
    print(f"\n{'='*50}")
    print(f"  {settings.APP_NAME}")
    print(f"  PostgreSQL: {estado}")
    print(f"  Docs: http://localhost:8000/api/docs")
    print(f"{'='*50}\n")


# ── Endpoints base ────────────────────────────────────────
@app.get("/", tags=["Estado"])
def raiz():
    return {"sistema": settings.APP_NAME, "estado": "activo", "version": "1.0.0"}


@app.get("/api/health", tags=["Estado"])
def health_check():
    return {"api": "ok", "base_datos": "ok" if verificar_conexion() else "error"}
