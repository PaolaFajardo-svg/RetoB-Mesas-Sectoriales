# Reglas de negocio — Mesas Sectoriales

| Código | Regla | Implementación |
|--------|-------|----------------|
| RN-01  | El sistema requiere inicio de sesión | Pantalla de login con JWT |
| RN-02  | Los usuarios tienen permisos según su rol | Guard en backend (FastAPI) y en frontend (router) |
| RN-03  | El nombre de la organización es obligatorio | Validación en frontend y esquema Pydantic |
| RN-04  | Cada organización debe tener al menos un medio de contacto | Validación antes de guardar |
| RN-05  | Advertir sobre posibles duplicados por nombre y país | Consulta al backend antes de guardar |
| RN-06  | El estado inicial de una organización es "Identificada" | DEFAULT en BD y en el formulario |
| RN-07  | Las comunicaciones anteriores se conservan en historial | No se eliminan, solo se agregan |
| RN-08  | Los seguimientos deben tener fecha y responsable | NOT NULL en BD, validación en frontend |
| RN-09  | Las tareas vencidas se identifican visualmente | Comparación de fecha en frontend (badge rojo) |
| RN-10  | Los cambios de estado quedan registrados | Tabla historial_estados, se inserta en cada cambio |
| RN-11  | Los borradores de comunicación son editables antes de usarse | Campo es_borrador=TRUE, editable hasta enviarse |
| RN-12  | Los reportes permiten filtros y descarga | Filtros en API, descarga CSV desde frontend |
