# Sistema de Gestión de Vinculación de Organizaciones
## Mesas Sectoriales

### Stack tecnológico
| Capa | Tecnología |
|------|------------|
| Frontend | HTML5, CSS3, JavaScript (Vanilla) |
| Backend | Python 3.11+, FastAPI |
| Base de datos | PostgreSQL 15+ |
| Autenticación | JWT + bcrypt |

### Estructura del proyecto
```
Reto B/
├── frontend/               ← Interfaz de usuario
│   ├── index.html          ← Punto de entrada (login)
│   ├── app.html            ← Shell principal post-login
│   ├── css/
│   │   ├── styles.css      ← Estilos globales y sistema de diseño
│   │   └── login.css       ← Estilos pantalla de login
│   ├── js/
│   │   ├── api.js          ← Capa de comunicación con el backend
│   │   ├── auth.js         ← Lógica de autenticación y sesión
│   │   ├── router.js       ← Navegación SPA
│   │   ├── components.js   ← Componentes reutilizables (badges, modales, etc.)
│   │   ├── app.js          ← Arranque del app post-login
│   │   ├── utils/
│   │   │   ├── helpers.js  ← Funciones utilitarias (fechas, formato, etc.)
│   │   │   └── constants.js← Constantes del dominio (estados, roles, etc.)
│   │   └── pages/
│   │       ├── dashboard.js
│   │       ├── organizaciones.js
│   │       ├── nueva-org.js
│   │       ├── detalle-org.js
│   │       ├── comunicaciones.js
│   │       ├── seguimientos.js
│   │       ├── reportes.js
│   │       └── usuarios.js
│   └── assets/
│       └── icons/          ← SVGs de íconos
│
├── backend/                ← API REST
│   ├── main.py             ← Punto de entrada FastAPI
│   ├── requirements.txt    ← Dependencias Python
│   ├── .env.example        ← Variables de entorno (plantilla)
│   └── app/
│       ├── db/
│       │   ├── database.py ← Configuración de conexión PostgreSQL
│       │   └── init_db.py  ← Script de inicialización de tablas
│       ├── core/
│       │   ├── config.py   ← Configuración general (env vars)
│       │   ├── security.py ← Hash de contraseñas y JWT
│       │   └── dependencies.py ← Dependencias inyectables (get_current_user, etc.)
│       ├── models/
│       │   └── models.py   ← Modelos SQLAlchemy (tablas)
│       ├── schemas/
│       │   └── schemas.py  ← Esquemas Pydantic (validación)
│       ├── routers/
│       │   ├── auth.py     ← /auth/login, /auth/logout
│       │   ├── usuarios.py ← /usuarios
│       │   ├── organizaciones.py
│       │   ├── contactos.py
│       │   ├── comunicaciones.py
│       │   ├── seguimientos.py
│       │   ├── mesas.py
│       │   └── reportes.py
│       └── services/
│           ├── auth_service.py
│           ├── org_service.py
│           └── reporte_service.py
│
├── docs/
│   ├── modelo_relacional.md ← Descripción de tablas y relaciones
│   └── reglas_negocio.md   ← Las 12 reglas documentadas
│
└── README.md
```

### Cómo ejecutar (cuando esté listo)
1. Backend: `cd backend && uvicorn main:app --reload`
2. Frontend: abrir `frontend/index.html` en el navegador
3. Base de datos: PostgreSQL corriendo en localhost:5432

### Etapas de desarrollo
- [x] Etapa 1 — Estructura base del proyecto
- [ ] Etapa 2 — Base de datos (tablas y relaciones)
- [ ] Etapa 3 — Inicio de sesión y roles
- [ ] Etapa 4 — Módulo de organizaciones
- [ ] Etapa 5 — Contactos y comunicaciones
- [ ] Etapa 6 — Seguimientos
- [ ] Etapa 7 — Mesas Sectoriales
- [ ] Etapa 8 — Dashboard y reportes
- [ ] Etapa 9 — Pruebas y validación
