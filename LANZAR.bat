@echo off
echo ==========================================================
echo Iniciando FactuDash...
echo ==========================================================
echo.

:: Verificar si el entorno virtual existe
if not exist "venv\Scripts\activate" (
    echo [ERROR] No se detecto el entorno virtual.
    echo Por favor, ejecuta primero INSTALAR.bat
    pause
    exit /b
)

:: Iniciar Backend
echo [1/2] Iniciando API Backend (Puerto 8000)...
start "FactuDash Backend" cmd /k "call venv\Scripts\activate && cd backend && python -m uvicorn src.app:app --reload --port 8000"

:: Iniciar Frontend
echo [2/2] Iniciando App Frontend (Puerto 5173)...
start "FactuDash Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ==========================================================
echo Dashboard: http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo ==========================================================
echo.
echo Las ventanas de terminal deben permanecer abiertas.
echo Para detener, cierra las ventanas negras.
echo.
pause
