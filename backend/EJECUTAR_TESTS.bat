@echo off
echo ==========================================================
echo Ejecutando Tests Unitarios del Backend
echo ==========================================================
echo.

:: Verificar si el entorno virtual existe
if not exist "..\venv\Scripts\activate.bat" (
    echo [ERROR] No se detecto el entorno virtual.
    echo Por favor, ejecuta primero INSTALAR.bat desde la raiz del proyecto
    pause
    exit /b
)

:: Activar entorno virtual
echo [1/3] Activando entorno virtual...
call ..\venv\Scripts\activate.bat

:: Ejecutar tests
echo.
echo [2/3] Ejecutando tests unitarios...
echo.
python -m pytest src/tests/ -v --tb=short

:: Mostrar resultado
echo.
echo [3/3] Tests completados.
echo.

:: Generar reporte de cobertura (opcional)
echo ¿Deseas generar un reporte de cobertura HTML? (S/N)
set /p GENERAR_COBERTURA=

if /i "%GENERAR_COBERTURA%"=="S" (
    echo.
    echo Generando reporte de cobertura...
    python -m pytest src/tests/ --cov=src/app --cov-report=html
    echo.
    echo Reporte generado en: backend\htmlcov\index.html
    start htmlcov\index.html
)

echo.
pause
