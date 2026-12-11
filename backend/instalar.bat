@echo off
echo ============================================
echo  Instalacion del backend - Mesas Sectoriales
echo ============================================
echo.

REM Verificar Python
python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo [ERROR] Python no encontrado.
    echo         Descargalo desde https://www.python.org/downloads/
    echo         Asegurate de marcar "Add Python to PATH" al instalar.
    pause
    exit /b 1
)

echo [1/4] Python encontrado:
python --version
echo.

echo [2/4] Creando entorno virtual...
python -m venv venv
echo.

echo [3/4] Activando entorno virtual...
call venv\Scripts\activate.bat

echo [4/4] Instalando dependencias...
pip install -r requirements.txt
echo.

echo ============================================
echo  Instalacion completada.
echo.
echo  Para inicializar la base de datos:
echo    1. Copia .env.example a .env
echo    2. Edita .env con tus datos de PostgreSQL
echo    3. Ejecuta: python -m app.db.init_db
echo.
echo  Para arrancar el servidor:
echo    uvicorn main:app --reload
echo ============================================
pause
