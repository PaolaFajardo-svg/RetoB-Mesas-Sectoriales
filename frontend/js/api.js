// ============================================================
// CAPA DE COMUNICACIÓN CON EL BACKEND
// ============================================================

/**
 * Wrapper de fetch que:
 * - Agrega el token JWT al header Authorization
 * - Parsea la respuesta como JSON
 * - Lanza un error si el status no es 2xx
 */
async function apiFetch(endpoint, options = {}) {
  const token = lsGet('token');

  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
    ...(options.headers || {}),
  };

  const response = await fetch(`${API_BASE}${endpoint}`, {
    ...options,
    headers,
  });

  // Token expirado o inválido → redirigir al login
  if (response.status === 401) {
    lsDel('token');
    lsDel('usuario');
    window.location.href = 'index.html';
    return;
  }

  // Sin contenido (ej. DELETE exitoso)
  if (response.status === 204) return null;

  const data = await response.json();

  if (!response.ok) {
    const mensaje = data?.detail || 'Error desconocido del servidor';
    throw new Error(mensaje);
  }

  return data;
}

// ── Métodos HTTP convenientes ──────────────────────────────

const API = {
  get:    (url)         => apiFetch(url, { method: 'GET' }),
  post:   (url, body)   => apiFetch(url, { method: 'POST',   body: JSON.stringify(body) }),
  put:    (url, body)   => apiFetch(url, { method: 'PUT',    body: JSON.stringify(body) }),
  patch:  (url, body)   => apiFetch(url, { method: 'PATCH',  body: JSON.stringify(body) }),
  delete: (url)         => apiFetch(url, { method: 'DELETE' }),
};
