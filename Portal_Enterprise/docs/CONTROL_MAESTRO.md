# Control Maestro Portal Enterprise
11/12/2026 — autorización absoluta del propietario para dirigir, desarrollar y fusionar entregas justificadas sin Codex. PR inicial #275; rama portal/companion-arquitectura-20261211. 
- A00: arquitectura inicial y contrato registrados.
- A01: shell HTML/CSS/JS responsive creado; verificación de sintaxis y ejecución con DOM simulado; UX real pendiente.
- A02: validación inicial de catálogo y pruebas de cuadrante; pendiente ampliar fixtures negativos y validación de esquemas.
- A03: portada, mando superior, ramas, puente y fichas de puesto navegables; faltan departamentos, equipos y jerarquía completos.
- A04: búsqueda con filtros de rama/rango, tabla de dotación y módulo de guardias operativos en código; organigrama completo y cómputos multidimensionales pendientes.
- A05: importación parcial de ocho puestos del puente, 48 rotatorios documentados, revisión S05 a307dc752e57b3c75b1f2c0275da09e0563dc9e9; no es plantilla total. Mando superior resumido sin computar plazas. ING-02 excepción de Servicio General reconocida; dotación pendiente de importar.
- A06: depende de cierre/ratificación final S05.
- A07: configuración de publicación manual por GitHub Actions preparada; despliegue no realizado. Prueba visual real y accesibilidad pendientes.
- A08: pendiente. Producto B (companion): diferido.
Pruebas efectuadas desde ChatGPT sin Codex: 17 comprobaciones del algoritmo 3×3; 10 comprobaciones del contenido recuperado de GitHub, análisis de sintaxis de los módulos; ejecución de ocho rutas y comprobación de guardia con DOM simulado. No confundir con navegador real ni CI. Se añadieron tests reproducibles Node. 
La guardia se calcula con D1 relativo, hora civil de a bordo seleccionada y comienzo de día operativo a las 08:00. No es telemetría ni reloj de partida. Fuente S05 fija. No se modificó #274 ni Unreal/CoreRPG.
Siguiente: revisión de catálogo y ampliación progresiva de departamentos ratificados, QA real, organización jerárquica completa; al finalizar S05, cotejo exhaustivo. GitHub Pages: véase PUBLICACION.md. Nunca publicar datos de partida. 

## 11/12/2026 — Portada v0.2 (orden UX propietario)
- Header: texto literal ORGANIGRAMA USS ENTERPRISE NCC-1701-D, clicable para volver a portada. Línea azul con márgenes y menú de seis enlaces de texto: Mando superior, Ramas, Departamentos, Puestos, Guardias, Tripulación. Móvil <600 CSS px: hamburguesa superior izquierda; tablet ambas orientaciones y MSI conservan menú horizontal, adaptable. Sin barra lateral, footer ni estadísticas en portada.
- Portada: fondo negro estrellado CSS y modelo GLB de PR #277, visor Google model-viewer 4.1.0 por CDN, carga solo en portada, controles de cámara y giro lento salvo preferencia de movimiento reducido. Error visible solo si falla. La orientación y escala definitivas necesitan prueba visual. No se verificó independientemente licencia del modelo.
- Departamentos: vista inicial de unidades y enlace a dotación. Tripulación: marcador Próximamente. Se mantienen consultas existentes, se retiran referencias de fuentes de la interfaz y se conserva la trazabilidad en JSON. No se añaden datos S05.
- Pruebas: 17 comprobaciones del código recuperado en DOM simulado (cabecera, navegación, rutas, turno, hamburguesa, portada); módulo 3D simulado, sin navegador real ni validación WebGL. El despliegue v0.1 fue confirmado por el propietario mediante captura del MSI; v0.2 pendiente de aceptación visual. Workflow dedicado ahora también dispara publicación por push de archivos web/tests/workflow a main, sin afectar a cambios ordinarios del videojuego. Mantiene ejecución manual.
