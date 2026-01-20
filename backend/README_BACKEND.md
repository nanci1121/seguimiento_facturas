# Cómo levantar el contenedor **backend** y ejecutar los tests

Este documento describe, paso a paso, cómo iniciar el servicio backend de **Facturación Dashboard** dentro de Docker y cómo ejecutar la suite de pruebas una vez que el contenedor está en funcionamiento.

---

## 📦 Requisitos previos

1. **Docker y Docker‑Compose** instalados y funcionando (versión 29.x o superior).
2. El proyecto debe estar clonado y con la siguiente estructura:
   ```
   facturacion-dashboard/
   ├─ backend/
   ├─ frontend/
   └─ docker-compose.yml
   ```
3. Un archivo `.env` (o `.env.example` copiado a `.env`) con las variables necesarias para el backend (p.ej. `DATABASE_URL`, `SECRET_KEY`, etc.).

---

## 🚀 Levantar el contenedor backend

1. **Abrir una terminal** en la raíz del proyecto (`d:\Nueva carpeta\facturacion-dashboard`).
2. Ejecutar el siguiente comando:
   ```bash
   docker compose up -d backend
   ```
   - `-d` ejecuta el contenedor en *detached mode* (en segundo plano).
   - El servicio `backend` está definido en `docker-compose.yml` y utiliza la imagen construida a partir de `backend/Dockerfile`.
3. **Comprobar que el contenedor está activo**:
   ```bash
   docker ps --filter "name=facturacion_backend" --format "{{.Names}} {{.Status}}"
   ```
   Deberías ver algo como:
   ```
   facturacion_backend Up X seconds
   ```
   Si el contenedor aparece con `Exited`, revisa los logs:
   ```bash
   docker logs facturacion_backend
   ```

---

## 🧪 Ejecutar la suite de pruebas

Una vez que el contenedor está **Up**, puedes lanzar los tests que están dentro del código fuente (`src/tests`).

1. **Ejecutar pytest dentro del contenedor**:
   ```bash
   docker exec facturacion_backend pytest -q
   ```
   - `-q` muestra sólo el resumen (p.ej. `69 passed, 7 failed`).
   - Si deseas ver el detalle completo, omite `-q` o usa `-vv`.
2. **Ejecutar un módulo de tests concreto** (por ejemplo, solo los validadores):
   ```bash
   docker exec facturacion_backend pytest src/tests/test_core/test_validators.py -vv
   ```
3. **Interpretar el resultado**:
   - `PASSED` → la funcionalidad funciona según lo esperado.
   - `FAILED` → revisa el traceback que aparece al final del output; normalmente indica qué función o validación necesita corrección.

---

## 🛠️ Consejos útiles

- **Re‑construir la imagen** si modificas dependencias (p.ej. `requirements.txt`):
  ```bash
  docker compose build backend
  docker compose up -d backend
  ```
- **Limpiar recursos** (volúmenes, redes) cuando ya no los necesites:
  ```bash
  docker compose down --volumes --remove-orphans
  ```
- **Acceder al shell del contenedor** para depuración interactiva:
  ```bash
  docker exec -it facturacion_backend /bin/bash
  ```

---

## 📄 Resumen rápido (one‑liner)
```bash
# Levantar backend → comprobar → ejecutar tests
docker compose up -d backend && \
  docker ps --filter "name=facturacion_backend" && \
  docker exec facturacion_backend pytest -q
```

Con estos pasos tendrás el backend corriendo y podrás validar que toda la lógica del proyecto funciona correctamente.
