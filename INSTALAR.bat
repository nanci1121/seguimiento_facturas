@echo off
setlocal
echo ==========================================================
echo Instalador de FactuDash - Configuracion Automatizada
echo ==========================================================
echo.

:: 1. Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta instalado o no esta en el PATH.
    echo Por favor, instala Python 3.10 o superior desde python.org
    pause
    exit /b
)
echo [OK] Python detectado.

:: 2. Verificar Node/NPM
call npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js/NPM no esta instalado.
    echo Por favor, instala Node.js desde nodejs.org
    pause
    exit /b
)
echo [OK] Node.js detectado.

:: 3. Crear Entorno Virtual para el Backend
echo.
echo [1/4] Creando entorno virtual Python (venv)...
if not exist "venv" (
    python -m venv venv
)
echo [OK] Entorno virtual listo.

:: 4. Instalar dependencias del Backend
echo.
echo [2/4] Instalando dependencias del Backend...
call venv\Scripts\activate
call pip install --upgrade pip
call pip install -r requirements.txt
echo [OK] Dependencias del backend instaladas.

:: 5. Instalar dependencias del Frontend
echo.
echo [3/4] Instalando dependencias del Frontend...
cd frontend
call npm install
cd ..
echo [OK] Dependencias del frontend instaladas.

:: 6. Configurar Variables de Entorno
echo.
echo [4/4] Configurando variables de entorno (.env)...
if not exist ".env" (
    copy .env.example .env
    echo [INFO] Archivo .env creado desde la plantilla .env.example
) else (
    echo [INFO] Archivo .env ya existe, saltando.
)

echo.
echo ==========================================================
echo INSTALACION COMPLETADA
echo ==========================================================
echo.
echo Ya puedes iniciar la aplicacion usando: LANZAR.bat
echo.
pause
