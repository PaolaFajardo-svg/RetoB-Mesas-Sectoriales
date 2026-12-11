// ============================================================
// CONSTANTES DEL DOMINIO
// ============================================================

const ROLES = {
  ADMINISTRADOR: 'Administrador',
  FACILITADOR:   'Facilitador',
  GESTOR:        'Gestor sectorial',
  METODOLOGO:    'Metodólogo',
  COORDINADOR:   'Coordinador',
};

// Estados válidos de vinculación (Regla RN-06: inicia en "Identificada")
const ESTADOS = {
  IDENTIFICADA:       'Identificada',
  CONTACTADA:         'Contactada',
  PENDIENTE_RESPUESTA:'Pendiente respuesta',
  EN_SEGUIMIENTO:     'En seguimiento',
  VINCULADA:          'Vinculada',
  RECHAZADA:          'Rechazada',
};

const TIPOS_ENTIDAD = [
  'Universidad',
  'Empresa privada',
  'Entidad pública',
  'Gremio',
  'ONG',
  'Centro de investigación',
  'Asociación',
  'Otro',
];

const TIPOS_COMUNICACION = ['Llamada', 'Correo', 'Reunión', 'Borrador'];

const MESAS_SECTORIALES = [
  'Manufactura',
  'Tecnología e Informática',
  'Salud',
  'Educación',
  'Agropecuario',
  'Construcción',
  'Transporte y Logística',
  'Turismo y Hospitalidad',
  'Energía',
  'Minería',
];

const PAISES = [
  'Colombia','México','Argentina','Chile','Perú','Ecuador',
  'Venezuela','Brasil','Uruguay','Paraguay','Bolivia',
  'España','Estados Unidos','Otro',
];

// Permisos por rol: qué páginas/módulos puede ver cada uno
const PERMISOS_ROL = {
  'Administrador':   ['dashboard','organizaciones','comunicaciones','seguimientos','reportes','usuarios','mesas'],
  'Facilitador':     ['dashboard','organizaciones','comunicaciones','seguimientos'],
  'Gestor sectorial':['dashboard','organizaciones','comunicaciones','seguimientos'],
  'Metodólogo':      ['dashboard','organizaciones'],
  'Coordinador':     ['dashboard','organizaciones','reportes'],
};

// URL base del backend
const API_BASE = 'http://localhost:8000/api';
