# Walkthrough: Sistema de Tema Claro/Oscuro

## Resumen

Se implementó un sistema completo de temas que permite a los usuarios alternar entre modo claro y oscuro en el dashboard de facturación, manteniendo la estética premium glassmórfica en ambos modos.

---

## Archivos Creados

### 1. [ThemeContext.tsx](/d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/contexts/ThemeContext.tsx)
Contexto de React para gestionar el estado del tema:
- Provider que envuelve la aplicación
- Hook `useTheme()` para acceder al tema actual
- Función `toggleTheme()` para cambiar entre modos
- Persistencia automática en `localStorage`

```typescript
const { theme, toggleTheme } = useTheme();
// theme: 'light' | 'dark'
```

### 2. [ThemeToggle.tsx](/d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/components/ThemeToggle.tsx)
Componente de botón para alternar tema:
- Icono animado de sol/luna según el tema activo
- Transiciones suaves al cambiar
- Tooltip descriptivo
- Ubicado en el header junto a las notificaciones

---

## Archivos Modificados

### 1. [main.css](/d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/styles/main.css)

#### Variables CSS para Ambos Temas

**Modo Oscuro:**
```css
.dark {
  --bg-dark: #07080c;
  --text-primary: #f1f5f9;
  --text-secondary: #94a3b8;
  --accent-primary: #8b5cf6;
  --gradient-1: #1a103d;
  --gradient-2: #0c202e;
}
```

**Modo Claro:**
```css
.light {
  --bg-dark: #f8fafc;
  --text-primary: #0f172a;
  --text-secondary: #475569;
  --accent-primary: #7c3aed;
  --gradient-1: #ede9fe;
  --gradient-2: #dbeafe;
}
```

#### Sobrescritura de Clases Tailwind
Se agregaron reglas CSS para hacer que las clases de Tailwind (`text-white`, `bg-white/5`, etc.) se adapten automáticamente al tema activo.

### 2. [main.tsx](/d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/main.tsx)
Envuelve la aplicación con `ThemeProvider`:
```tsx
<ThemeProvider>
  <App />
</ThemeProvider>
```

### 3. [App.tsx](/d:/Nueva%20carpeta/facturacion-dashboard/frontend/src/App.tsx)
Agrega el botón `<ThemeToggle />` en el header.

---

## Capturas de Pantalla

### Modo Oscuro
![Dashboard en Modo Oscuro](./screenshots/dark_mode.png)

**Características:**
- Fondo oscuro (#07080c) con gradientes sutiles
- Texto claro (#f1f5f9) para máximo contraste
- Efectos glassmórficos con bordes translúcidos
- Colores de acento vibrantes (violeta, rojo, azul)

### Modo Claro
![Dashboard en Modo Claro](./screenshots/light_mode.png)

**Características:**
- Fondo claro (#f8fafc) con gradientes pastel
- Texto oscuro (#0f172a) para legibilidad óptima
- Efectos glassmórficos adaptados con bordes sutiles
- Colores de acento ajustados para mejor contraste

---

## Funcionalidades Implementadas

### ✅ Alternancia de Temas
- Botón visible en el header con icono animado
- Cambio instantáneo entre modos
- Transiciones suaves de 300ms

### ✅ Persistencia
- La preferencia se guarda en `localStorage`
- Al recargar la página, se mantiene el tema seleccionado
- Tema por defecto: oscuro

### ✅ Adaptación Completa
- Todos los componentes se adaptan automáticamente
- Gráficos (donut chart) visibles en ambos modos
- Tarjetas, botones y textos con contraste adecuado
- Sidebar y header completamente adaptados

### ✅ Accesibilidad
- Ratio de contraste WCAG AA cumplido
- Iconos y textos legibles en ambos modos
- Aria-labels descriptivos en el botón de tema

---

## Verificación

### Pruebas Realizadas
1. ✅ Alternancia entre temas funciona correctamente
2. ✅ Persistencia en localStorage verificada
3. ✅ Todos los componentes se adaptan sin errores
4. ✅ Gráficos y visualizaciones legibles en ambos modos
5. ✅ Contraste de texto adecuado en modo claro
6. ✅ Efectos glassmórficos funcionan en ambos temas

### Problemas Resueltos
- **Problema inicial**: Texto blanco invisible en modo claro
- **Solución**: Sobrescritura de clases Tailwind con variables CSS dinámicas
- **Resultado**: Contraste perfecto en ambos modos

---

## Uso

Para cambiar de tema, el usuario simplemente hace clic en el botón de sol/luna en el header. El cambio es instantáneo y se guarda automáticamente.

```typescript
// Acceder al tema desde cualquier componente
import { useTheme } from './contexts/ThemeContext';

function MyComponent() {
  const { theme, toggleTheme } = useTheme();
  
  return (
    <button onClick={toggleTheme}>
      Tema actual: {theme}
    </button>
  );
}
```

---

## Commit de Seguridad

Antes de implementar el sistema de temas, se creó un commit de seguridad:
```
feat: Add provider details card and fix database path
Commit: 5b477da
```

Este commit permite revertir los cambios si es necesario usando:
```bash
git checkout 5b477da
```
