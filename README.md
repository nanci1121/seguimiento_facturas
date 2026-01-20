# Facturación Dashboard

Aplicación web local para la gestión y visualización de facturas (PDF, XML, Imágenes) con un dashboard interactivo moderno.

## 🚀 Inicio Rápido (Windows 11)

Esta aplicación está diseñada para ser compartida fácilmente sin necesidad de configurar manualmente el entorno. Sigue estos pasos en el orden indicado:

1. **Copia la carpeta** `facturacion-dashboard` completa al nuevo PC.
2. **Prepara el PC**: Ejecuta **`REQUISITOS.bat`** como administrador para instalar Python y Node.js automáticamente vía `winget`. (Reinicia la terminal tras hacerlo).
3. **Instala las dependencias**: Ejecuta **`INSTALAR.bat`** para crear el entorno virtual y descargar las librerías del proyecto.
4. **Inicia la aplicación**: Ejecuta **`LANZAR.bat`** para abrir el Dashboard y la API.

> [!NOTE]
> **¿Por qué no usar Podman/Docker?** Para esta aplicación local, el método nativo es más rápido y requiere menos espacio en disco. Sin embargo, si prefieres contenedores, el archivo `docker-compose.yml` sigue disponible y es compatible con Podman.

## 🧪 Ejecutar Tests Unitarios

El proyecto incluye **72 tests unitarios** para el backend:

```bash
# Opción 1: Usar el script automatizado
EJECUTAR_TESTS.bat

# Opción 2: Manualmente
venv\Scripts\activate.bat
cd backend
python -m pytest src/tests/ -v
```

### Generar Reporte de Cobertura

```bash
cd backend
python -m pytest src/tests/ --cov=src/app --cov-report=html
# Abrir: backend\htmlcov\index.html
```

## 🐍 Entorno Virtual Python

El proyecto usa un **entorno virtual** (`venv/`) para aislar las dependencias. 

### ¿Qué es un entorno virtual?
Es una "burbuja" aislada que contiene Python y todos los paquetes del proyecto, sin afectar tu instalación global de Python.

### Activar manualmente
```powershell
# Desde la raíz del proyecto
.\venv\Scripts\Activate.ps1
# o
venv\Scripts\activate.bat
```

### Instalar nuevas dependencias
```powershell
# Activar venv primero
.\venv\Scripts\Activate.ps1

# Instalar paquete
pip install nombre-paquete

# Actualizar requirements.txt
pip freeze > backend\requirements.txt
```

📖 **Más información**: Ver [GUIA_ENTORNO_VIRTUAL.md](GUIA_ENTORNO_VIRTUAL.md)

## 📁 Estructura del Proyecto

```
facturacion-dashboard/
├── backend/
│   ├── .env                    # Configuración del backend
│   ├── requirements.txt        # Dependencias Python
│   └── src/
│       ├── app/                # Código de la aplicación
│       └── tests/              # Tests unitarios (72 tests)
├── frontend/
│   ├── .env                    # Configuración del frontend
│   └── src/                    # Código React
├── venv/                       # Entorno virtual Python
├── INSTALAR.bat                # Script de instalación
├── LANZAR.bat                  # Script para iniciar la app
└── EJECUTAR_TESTS.bat          # Script para ejecutar tests
```

## 🛠️ Stack Tecnológico

- **Backend:** FastAPI, SQLite, SQLAlchemy, Pytest
- **Frontend:** React, TypeScript, Tailwind CSS, Recharts
- **Testing:** Pytest, pytest-cov (72 tests unitarios)
- **Contenerización:** Docker Compose (opcional)
