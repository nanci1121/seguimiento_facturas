# Guía de Entornos Virtuales en Python

## ¿Qué es un Entorno Virtual?

Un **entorno virtual** (virtual environment) es un directorio aislado que contiene:
- Una copia de Python
- Paquetes instalados específicos del proyecto
- Scripts de activación/desactivación

### Analogía
Piensa en un entorno virtual como una "burbuja" para tu proyecto:
- **Sin entorno virtual**: Todos los proyectos comparten los mismos paquetes (caos)
- **Con entorno virtual**: Cada proyecto tiene su propia "burbuja" independiente

---

## Tu Proyecto Actual

### Estructura
```
facturacion-dashboard/
├── venv/                    # ✅ Entorno virtual (ya existe)
│   ├── Scripts/
│   │   ├── python.exe      # Python del entorno virtual
│   │   ├── pip.exe         # pip del entorno virtual
│   │   └── activate.ps1    # Script de activación
│   └── Lib/                # Paquetes instalados aquí
├── backend/
│   └── requirements.txt    # Lista de dependencias
└── frontend/
```

---

## Cómo Usar el Entorno Virtual

### 1. Activar el Entorno Virtual

**En PowerShell:**
```powershell
# Desde la raíz del proyecto
.\venv\Scripts\Activate.ps1
```

**Sabrás que está activado cuando veas:**
```powershell
(venv) PS D:\Nueva carpeta\facturacion-dashboard>
```

### 2. Instalar Dependencias

**Una vez activado:**
```powershell
# Instalar dependencias del backend
pip install -r backend\requirements.txt
```

### 3. Ejecutar Comandos

**Todos los comandos ahora usan el Python del entorno virtual:**
```powershell
# Ejecutar tests
cd backend
python -m pytest src/tests/ -v

# Ejecutar servidor
python -m uvicorn app:app --reload
```

### 4. Desactivar el Entorno Virtual

**Cuando termines:**
```powershell
deactivate
```

---

## Problema Actual: Instalación Global vs Virtual

### ❌ Lo que está pasando ahora

```powershell
# Sin activar venv
pip install pytest  # Se instala en C:\Users\4320.CC\AppData\Roaming\Python\
python -m pytest    # Usa paquetes globales (conflictos de versiones)
```

### ✅ Lo correcto

```powershell
# Activar venv primero
.\venv\Scripts\Activate.ps1

# Ahora pip instala en venv/Lib/
pip install pytest  # Se instala en venv\Lib\site-packages\

# Python usa paquetes del venv
python -m pytest    # Sin conflictos ✅
```

---

## Solución al Problema de Bcrypt

El error de bcrypt probablemente se debe a versiones incompatibles instaladas globalmente.

### Pasos para Resolver

1. **Activar el entorno virtual**
2. **Limpiar instalaciones globales** (opcional)
3. **Reinstalar todo en el venv**

```powershell
# 1. Activar venv
.\venv\Scripts\Activate.ps1

# 2. Verificar que estás en el venv
where python
# Debe mostrar: D:\Nueva carpeta\facturacion-dashboard\venv\Scripts\python.exe

# 3. Actualizar pip
python -m pip install --upgrade pip

# 4. Instalar dependencias limpias
cd backend
pip install -r requirements.txt --force-reinstall

# 5. Ejecutar tests
python -m pytest src/tests/ -v
```

---

## Scripts Actualizados

He actualizado los scripts `.bat` para usar automáticamente el entorno virtual:

### `INSTALAR.bat`
- Crea el venv si no existe
- Activa el venv
- Instala dependencias

### `LANZAR.bat`
- Activa el venv automáticamente
- Ejecuta backend y frontend

---

## Comandos Útiles

### Verificar qué Python estás usando
```powershell
# Debe mostrar la ruta del venv
where python
Get-Command python | Select-Object Source
```

### Ver paquetes instalados en el venv
```powershell
# Activar venv primero
.\venv\Scripts\Activate.ps1

# Listar paquetes
pip list
```

### Crear un nuevo venv desde cero
```powershell
# Eliminar el venv actual
Remove-Item -Recurse -Force venv

# Crear uno nuevo
python -m venv venv

# Activar
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r backend\requirements.txt
```

---

## Buenas Prácticas

### ✅ Hacer
- Siempre activar el venv antes de trabajar
- Mantener `requirements.txt` actualizado
- Usar un venv por proyecto
- Agregar `venv/` al `.gitignore`

### ❌ Evitar
- Instalar paquetes sin activar el venv
- Compartir el venv entre proyectos
- Commitear la carpeta `venv/` a Git
- Mezclar instalaciones globales y del venv

---

## Troubleshooting

### "No se puede ejecutar scripts en este sistema"
```powershell
# Cambiar política de ejecución (como administrador)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "pip no reconocido"
```powershell
# Asegúrate de activar el venv primero
.\venv\Scripts\Activate.ps1
```

### "Paquete no encontrado"
```powershell
# Reinstalar en el venv
.\venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

---

## Próximos Pasos

1. **Activar el venv**: `.\venv\Scripts\Activate.ps1`
2. **Reinstalar dependencias**: `pip install -r backend\requirements.txt --force-reinstall`
3. **Ejecutar tests**: `cd backend; python -m pytest src/tests/ -v`
