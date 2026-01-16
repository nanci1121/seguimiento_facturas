# Plan de Implementación: Sistema de Tema Claro/Oscuro

Implementar un sistema completo de temas que permita a los usuarios alternar entre modo claro y oscuro, manteniendo la estética premium del dashboard.

## Cambios Propuestos

### Frontend - Contexto y Estado

#### [NEW] [ThemeContext.tsx](file:///d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/contexts/ThemeContext.tsx)
Crear contexto de React para gestionar el estado del tema:
- Provider que envuelve la aplicación
- Hook `useTheme` para acceder al tema actual
- Función `toggleTheme` para cambiar entre modos
- Persistencia en `localStorage`

---

### Frontend - Estilos

#### [MODIFY] [main.css](file:///d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/styles/main.css)
Agregar variables CSS para ambos temas:
- **Modo Oscuro** (actual): Fondos oscuros, texto claro
- **Modo Claro**: Fondos claros con gradientes sutiles, texto oscuro
- Transiciones suaves entre temas
- Mantener efectos glassmórficos en ambos modos

---

### Frontend - Componentes

#### [MODIFY] [App.tsx](file:///d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/App.tsx)
Integrar el sistema de temas:
- Envolver aplicación con `ThemeProvider`
- Aplicar clase de tema al contenedor principal
- Agregar botón de alternancia en el header

#### [NEW] [ThemeToggle.tsx](file:///d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/components/ThemeToggle.tsx)
Componente de botón para alternar tema:
- Icono de sol/luna según el tema activo
- Animación suave al cambiar
- Tooltip descriptivo

---

## Paleta de Colores

### Modo Oscuro (Actual)
- **Fondo principal**: `#0f172a` (slate-900)
- **Fondo secundario**: `#1e293b` (slate-800)
- **Texto principal**: `#f1f5f9` (slate-100)
- **Acento**: `#8b5cf6` (violet-500)

### Modo Claro (Nuevo)
- **Fondo principal**: `#f8fafc` (slate-50)
- **Fondo secundario**: `#ffffff` (white)
- **Texto principal**: `#0f172a` (slate-900)
- **Acento**: `#7c3aed` (violet-600)
- **Bordes**: `#e2e8f0` (slate-200)

---

## Plan de Verificación

### Pruebas Funcionales
1. Verificar que el botón alterna correctamente entre temas
2. Confirmar que la preferencia se guarda en localStorage
3. Validar que al recargar la página se mantiene el tema seleccionado

### Pruebas Visuales
1. Verificar contraste y legibilidad en ambos modos
2. Comprobar que los gráficos (donut chart) se vean bien
3. Validar que las tarjetas glassmórficas funcionen en ambos temas
4. Revisar que los colores de proveedores (Vodafone, Telefónica) sean visibles

### Pruebas de Accesibilidad
1. Verificar ratio de contraste WCAG AA (mínimo 4.5:1)
2. Comprobar que los iconos tengan suficiente contraste
