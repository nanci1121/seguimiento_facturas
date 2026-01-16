@echo off
setlocal
echo ==========================================================
echo Instalador de Requisitos - FactuDash
echo ==========================================================
echo.
echo Este script instalara Python y Node.js usando winget.
echo Por favor, ejecuta este script como ADMINISTRADOR.
echo.

:: 1. Verificar winget
winget --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] winget no esta disponible. 
    echo Asegurate de tener la aplicacion "App Installer" de la Microsoft Store.
    pause
    exit /b
)
echo [OK] winget detectado.

:: 2. Instalar Python 3.11
echo.
echo [1/2] Instalando Python 3.11...
winget install -e --id Python.Python.3.11 --scope machine --accept-package-agreements --accept-source-agreements
if %errorlevel% neq 0 (
    echo [ERROR] Fallo la instalacion de Python.
) else (
    echo [OK] Python instalado correctamente.
)

:: 3. Instalar Node.js (LTS)
echo.
echo [2/2] Instalando Node.js (Version Estable)...
winget install -e --id OpenJS.NodeJS.LTS --scope machine --accept-package-agreements --accept-source-agreements
if %errorlevel% neq 0 (
    echo [ERROR] Fallo la instalacion de Node.js.
) else (
    echo [OK] Node.js instalado correctamente.
)

echo.
echo ==========================================================
echo REQUISITOS COMPLETADOS
echo ==========================================================
echo.
echo IMPORTANTE: Es posible que necesites REINICIAR esta terminal
echo o el ordenador para que los cambios surtan efecto.
echo.
echo Despues de reiniciar, ejecuta: INSTALAR.bat
echo.
pause
