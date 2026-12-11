// ============================================================
// AUTENTICACIÓN — login, sesión, logout
// ============================================================

/** Retorna el usuario activo desde localStorage, o null */
function getUsuarioActivo() {
  return lsGet('usuario');
}

/** Retorna true si hay una sesión activa */
function estaAutenticado() {
  return !!(lsGet('token') && lsGet('usuario'));
}

/** Cierra la sesión y redirige al login */
function cerrarSesion() {
  lsDel('token');
  lsDel('usuario');
  window.location.href = 'index.html';
}

// ── Lógica de la pantalla de login ────────────────────────

if (document.getElementById('loginForm')) {
  // Si ya tiene sesión activa, ir directo a la app
  if (estaAutenticado()) {
    window.location.href = 'app.html';
  }

  const form          = document.getElementById('loginForm');
  const emailInput    = document.getElementById('email');
  const passwordInput = document.getElementById('password');
  const btnLogin      = document.getElementById('btnLogin');
  const btnText       = document.getElementById('btnLoginText');
  const btnLoader     = document.getElementById('btnLoginLoader');
  const errorBanner   = document.getElementById('loginError');
  const togglePwd     = document.getElementById('togglePassword');

  // Mostrar / ocultar contraseña
  togglePwd.addEventListener('click', () => {
    const type = passwordInput.type === 'password' ? 'text' : 'password';
    passwordInput.type = type;
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    limpiarErroresLogin();

    const email    = emailInput.value.trim();
    const password = passwordInput.value;
    let valido = true;

    if (!email) {
      mostrarErrorCampo('emailError', 'El correo es obligatorio');
      valido = false;
    } else if (!/\S+@\S+\.\S+/.test(email)) {
      mostrarErrorCampo('emailError', 'Ingresa un correo válido');
      valido = false;
    }
    if (!password) {
      mostrarErrorCampo('passwordError', 'La contraseña es obligatoria');
      valido = false;
    }
    if (!valido) return;

    // Estado de carga
    btnLogin.disabled = true;
    btnText.style.display   = 'none';
    btnLoader.style.display = 'inline';

    try {
      const datos = await API.post('/auth/login', { email, password });

      // Guardar token y datos del usuario
      lsSet('token',   datos.access_token);
      lsSet('usuario', {
        id:     datos.usuario_id,
        nombre: datos.nombre,
        rol:    datos.rol,
        avatar: iniciales(datos.nombre),
      });

      window.location.href = 'app.html';

    } catch (err) {
      errorBanner.textContent = err.message || 'Credenciales incorrectas. Verifica e intenta de nuevo.';
      errorBanner.style.display = 'block';
    } finally {
      btnLogin.disabled = false;
      btnText.style.display   = 'inline';
      btnLoader.style.display = 'none';
    }
  });

  function mostrarErrorCampo(id, msg) {
    const el = document.getElementById(id);
    if (el) el.textContent = msg;
  }
  function limpiarErroresLogin() {
    ['emailError','passwordError'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.textContent = '';
    });
    errorBanner.style.display = 'none';
  }
}

// ── Guard para app.html ────────────────────────────────────
if (document.getElementById('pageContent')) {
  if (!estaAutenticado()) {
    window.location.href = 'index.html';
  }
}
