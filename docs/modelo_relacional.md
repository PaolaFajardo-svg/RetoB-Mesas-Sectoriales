# Modelo Relacional — Mesas Sectoriales

## Tablas y campos

### usuarios
| Campo         | Tipo         | Notas                                      |
|---------------|--------------|--------------------------------------------|
| id            | SERIAL PK    |                                            |
| nombre        | VARCHAR(150) | NOT NULL                                   |
| email         | VARCHAR(200) | UNIQUE, NOT NULL                           |
| password_hash | VARCHAR(255) | bcrypt — nunca texto plano                 |
| rol           | VARCHAR(50)  | Administrador / Facilitador / Gestor / Metodólogo / Coordinador |
| activo        | BOOLEAN      | DEFAULT TRUE                               |
| creado_en     | TIMESTAMP    | DEFAULT NOW()                              |

### mesas_sectoriales
| Campo       | Tipo         | Notas     |
|-------------|--------------|-----------|
| id          | SERIAL PK    |           |
| nombre      | VARCHAR(150) | NOT NULL  |
| descripcion | TEXT         |           |
| activa      | BOOLEAN      | DEFAULT TRUE |

### organizaciones
| Campo           | Tipo         | Notas                                    |
|-----------------|--------------|------------------------------------------|
| id              | SERIAL PK    |                                          |
| nombre          | VARCHAR(250) | NOT NULL (Regla RN-03)                   |
| tipo            | VARCHAR(80)  | Universidad, Empresa, Entidad pública…   |
| pais            | VARCHAR(100) |                                          |
| ciudad          | VARCHAR(100) |                                          |
| sector          | VARCHAR(150) |                                          |
| descripcion     | TEXT         |                                          |
| email           | VARCHAR(200) | Al menos un medio de contacto (RN-04)    |
| telefono        | VARCHAR(50)  |                                          |
| sitio_web       | VARCHAR(200) |                                          |
| estado          | VARCHAR(60)  | DEFAULT 'Identificada' (RN-06)           |
| pertinencia     | VARCHAR(100) | Para el Metodólogo                       |
| responsable_id  | INT FK→usuarios |                                       |
| creado_en       | TIMESTAMP    | DEFAULT NOW()                            |
| actualizado_en  | TIMESTAMP    | DEFAULT NOW()                            |

### contactos
| Campo           | Tipo         | Notas                      |
|-----------------|--------------|----------------------------|
| id              | SERIAL PK    |                            |
| organizacion_id | INT FK→organizaciones | NOT NULL          |
| nombre          | VARCHAR(150) | NOT NULL                   |
| cargo           | VARCHAR(150) |                            |
| email           | VARCHAR(200) |                            |
| telefono        | VARCHAR(50)  |                            |
| es_principal    | BOOLEAN      | DEFAULT FALSE              |
| creado_en       | TIMESTAMP    | DEFAULT NOW()              |

### comunicaciones
| Campo            | Tipo         | Notas                                   |
|------------------|--------------|-----------------------------------------|
| id               | SERIAL PK    |                                         |
| organizacion_id  | INT FK→organizaciones | NOT NULL                     |
| contacto_id      | INT FK→contactos |                                    |
| responsable_id   | INT FK→usuarios |                                     |
| tipo             | VARCHAR(20)  | Llamada / Correo / Reunión / Borrador   |
| fecha            | TIMESTAMP    | NOT NULL                                |
| asunto           | VARCHAR(300) | NOT NULL                                |
| descripcion      | TEXT         |                                         |
| resultado        | VARCHAR(200) |                                         |
| es_borrador      | BOOLEAN      | DEFAULT FALSE (Regla RN-11)             |
| proximo_contacto | TIMESTAMP    |                                         |
| creado_en        | TIMESTAMP    | DEFAULT NOW()                           |

### seguimientos
| Campo             | Tipo         | Notas                               |
|-------------------|--------------|-------------------------------------|
| id                | SERIAL PK    |                                     |
| organizacion_id   | INT FK→organizaciones | NOT NULL                 |
| responsable_id    | INT FK→usuarios | NOT NULL (Regla RN-08)           |
| titulo            | VARCHAR(300) | NOT NULL                            |
| descripcion       | TEXT         |                                     |
| fecha_vencimiento | TIMESTAMP    | NOT NULL (Regla RN-08)              |
| prioridad         | VARCHAR(20)  | Alta / Media / Baja                 |
| estado            | VARCHAR(30)  | Pendiente / Vencida / Realizada     |
| creado_en         | TIMESTAMP    | DEFAULT NOW()                       |

### historial_estados
| Campo           | Tipo         | Notas                                   |
|-----------------|--------------|-----------------------------------------|
| id              | SERIAL PK    |                                         |
| organizacion_id | INT FK→organizaciones | NOT NULL                     |
| usuario_id      | INT FK→usuarios |                                     |
| estado_anterior | VARCHAR(60)  |                                         |
| estado_nuevo    | VARCHAR(60)  | NOT NULL                                |
| observacion     | TEXT         |                                         |
| fecha           | TIMESTAMP    | DEFAULT NOW() (Regla RN-10)             |

### organizacion_mesa  (relación N:M)
| Campo           | Tipo         | Notas          |
|-----------------|--------------|----------------|
| id              | SERIAL PK    |                |
| organizacion_id | INT FK→organizaciones | NOT NULL |
| mesa_id         | INT FK→mesas_sectoriales | NOT NULL |
| pertinencia     | VARCHAR(100) |                |
| creado_en       | TIMESTAMP    | DEFAULT NOW()  |

## Relaciones
- usuarios 1→N organizaciones (responsable)
- usuarios 1→N comunicaciones (responsable)
- usuarios 1→N seguimientos (responsable)
- organizaciones 1→N contactos
- organizaciones 1→N comunicaciones
- organizaciones 1→N seguimientos
- organizaciones 1→N historial_estados
- organizaciones N→M mesas_sectoriales (via organizacion_mesa)
