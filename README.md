# Facturación Dashboard

Aplicación web local para la gestión y visualización de facturas (PDF, XML, Imágenes) con un dashboard interactivo moderno.

## Compartir y Ejecutar en otros PCs (Windows 11)

Esta aplicación está diseñada para ser compartida fácilmente sin necesidad de configurar manualmente el entorno. Sigue estos pasos en el orden indicado:

1. **Copia la carpeta** `facturacion-dashboard` completa al nuevo PC.
2. **Prepara el PC**: Ejecuta **`REQUISITOS.bat`** como administrador para instalar Python y Node.js automáticamente vía `winget`. (Reinicia la terminal tras hacerlo).
3. **Instala las dependencias**: Ejecuta **`INSTALAR.bat`** para crear el entorno virtual y descargar las librerías del proyecto.
4. **Inicia la aplicación**: Ejecuta **`LANZAR.bat`** para abrir el Dashboard y la API.

> [!NOTE]
> **¿Por qué no usar Podman/Docker?** Para esta aplicación local, el método nativo es más rápido y requiere menos espacio en disco. Sin embargo, si prefieres contenedores, el archivo `docker-compose.yml` sigue disponible y es compatible con Podman.

## Stack Tecnológico
...
- **Backend:** FastAPI, SQLite, SQLAlchemy.
- **Frontend:** React, TypeScript, Tailwind CSS, Recharts.
- **Contenerización:** Docker Compose.
