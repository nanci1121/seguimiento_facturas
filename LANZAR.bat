@echo off
setlocal

:: =========================================================
:: Lanzador de FactuDash - Ejecutar con Docker Compose (incluye PostgreSQL)
:: =========================================================

:: 1. Verificar Docker
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker no está instalado o no está en el PATH.
    echo Instala Docker Desktop desde https://www.docker.com/products/docker-desktop
    pause
    exit /b
)
echo [OK] Docker detectado.

:: 2. Levantar contenedores (backend, frontend, postgres)
echo [1/2] Levantando contenedores con Docker Compose...
docker compose up -d

:: 3. Esperar unos segundos a que los servicios arranquen
timeout /t 5 >nul

:: 4. Mostrar URLs de acceso
echo.
echo =========================================================
echo Dashboard: http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo =========================================================
echo.

:: 5. Abrir navegadores opcionalmente (descomenta si lo deseas)
:: start http://localhost:5173
:: start http://localhost:8000/docs


:: 6. Mantener la ventana abierta para que los contenedores sigan corriendo
echo Las ventanas de terminal deben permanecer abiertas mientras la aplicación esté en uso.
echo Para detener los contenedores ejecuta: docker compose down
echo.
pause
