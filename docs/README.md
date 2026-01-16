# Documentación del Proyecto

Esta carpeta contiene toda la documentación del proyecto de Dashboard de Facturación.

## 📚 Índice de Documentos

### [WALKTHROUGH.md](./WALKTHROUGH.md)
Documentación completa del sistema de temas claro/oscuro implementado:
- Archivos creados y modificados
- Variables CSS para ambos temas
- Capturas de pantalla de ambos modos
- Funcionalidades implementadas
- Guía de uso

### [THEME_IMPLEMENTATION_PLAN.md](./THEME_IMPLEMENTATION_PLAN.md)
Plan técnico de implementación del sistema de temas:
- Cambios propuestos
- Paleta de colores
- Plan de verificación

## 📸 Capturas de Pantalla

Las capturas de pantalla del dashboard se encuentran en la carpeta [`screenshots/`](./screenshots/):
- `dark_mode.png` - Dashboard en modo oscuro
- `light_mode.png` - Dashboard en modo claro

## 🎨 Características del Dashboard

- **Tema Claro/Oscuro**: Sistema completo de temas con alternancia mediante botón
- **Detalles por Proveedor**: Tarjeta dinámica que muestra el desglose de gastos por proveedor
- **Gráfico de Donut**: Visualización de la distribución de gastos
- **Persistencia**: Las preferencias se guardan automáticamente en el navegador

## 🔄 Historial de Commits

- `5b477da` - feat: Add provider details card and fix database path
- `29e8969` - feat: Add light/dark theme system with toggle button
- `96d087c` - docs: Add project documentation and screenshots
