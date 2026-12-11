// ============================================================
// FUNCIONES UTILITARIAS
// ============================================================

/** Formatea una fecha ISO a "12 ene. 2024" */
function fmtDate(str) {
  if (!str) return '—';
  const d = new Date(str.includes('T') ? str : str + 'T12:00:00');
  return d.toLocaleDateString('es-CO', { day: '2-digit', month: 'short', year: 'numeric' });
}

/** Formatea una fecha a "12 ene." (sin año) */
function fmtDateShort(str) {
  if (!str) return '—';
  const d = new Date(str.includes('T') ? str : str + 'T12:00:00');
  return d.toLocaleDateString('es-CO', { day: '2-digit', month: 'short' });
}

/** Retorna true si la fecha ya pasó */
function estaVencida(str) {
  if (!str) return false;
  return new Date(str) < new Date();
}

/** Retorna true si la fecha vence en los próximos N días */
function venceProximamente(str, dias = 3) {
  if (!str) return false;
  const d = new Date(str);
  const limite = new Date(Date.now() + dias * 86400000);
  return d > new Date() && d <= limite;
}

/** Genera las iniciales de un nombre (máx. 2 letras) */
function iniciales(nombre) {
  if (!nombre) return '??';
  return nombre.trim().split(' ').map(n => n[0]).slice(0, 2).join('').toUpperCase();
}

/** Escapa HTML para evitar XSS al insertar strings en innerHTML */
function escHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/** Genera un CSV y lo descarga */
function descargarCSV(filas, nombre) {
  const csv = filas.map(r => r.map(v => `"${String(v ?? '').replace(/"/g, '""')}"`).join(',')).join('\n');
  const blob = new Blob(['\uFEFF' + csv], { type: 'text/csv;charset=utf-8;' });
  const url  = URL.createObjectURL(blob);
  const a    = document.createElement('a');
  a.href = url;
  a.download = `${nombre}_${new Date().toISOString().split('T')[0]}.csv`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

/** Guarda datos en localStorage */
function lsSet(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}

/** Lee datos de localStorage */
function lsGet(key) {
  try {
    return JSON.parse(localStorage.getItem(key));
  } catch {
    return null;
  }
}

/** Elimina una clave de localStorage */
function lsDel(key) {
  localStorage.removeItem(key);
}
