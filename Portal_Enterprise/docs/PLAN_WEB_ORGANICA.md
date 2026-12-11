# Plan ejecutable — Web orgánica de la Enterprise
Revisión 2026-12-11. Prioridad A. Control Maestro: PR #275; origen de datos: PR #274 / S05. Trabajar en serie, sin Codex ni Unreal. 
## Resultado exigido
Web navegable, completa al cierre ratificado de S05, que permita inspeccionar la plantilla de toda la nave desde mando superior hasta equipos y puestos individuales anónimos. No esperar a la simulación. No contratar ni activar servicios externos en esta fase.
## Arquitectura decidida
HTML semántico, CSS responsive, JavaScript nativo, JSON versionado; sin framework, CDN, compilación ni dependencias UE. Servir por HTTP estático; para pruebas locales usar python -m http.server 8000 desde Portal_Enterprise/web y acceder a localhost:8000. Hosting posterior por GitHub Pages u otro estático; comprobar configuración y autorización antes de activar. No publicar el juego ni otros directorios. Los datos viven en web/data para despliegue autocontenido. El contrato de organización no contiene NPC ni partidas. La futura aplicación de partida tendrá origen y autorización separados. 
## Navegación y pantallas
1. Portada: nave, versión de catálogo, cobertura de S05, total de dotación conocida y estado de revisión. Tres ramas y mando superior. No sumar cifras desconocidas como cero; marcar subtotal parcial.
2. Mando superior: capitán, primer y segundo oficial; jerarquía institucional y relaciones funcionales separadas; consejero si procede. Distinguir segundo al mando de guardia.
3. Ramas: Mando, Operaciones, Ciencias; departamentos y dotaciones. Rama y departamento no implican grado ni autoridad automáticamente.
4. Departamento: jefatura, árbol de secciones/unidades, equipos, funciones, responsables, dependencias, plantilla, servicio/rotación, ubicación si consta.
5. Equipo/sección: número de equipos, personas por equipo, puestos y requisitos, cobertura por franja y plantilla total, supervisión y relevos.
6. Ficha de puesto: rango mínimo ordinario y excepcional si aprobado, cualificaciones obligatorias/deseables separadas, responsabilidades, reporta a, subordinados, horario, dotación, referencias S05. Sin nombres.
7. Organigrama: navegación jerárquica por niveles; árbol plegable, no gráfica gigante; mostrar dependencias operativas alternativas sin doble conteo.
8. Buscador global: texto, rama, departamento, rango, cualificación, horario; coincidencias acentuadas normalizadas, filtros combinables, estado vacío y enlaces directos.
9. Dotación: resumen y desglose por rama/departamento/equipo, efectivos orgánicos y por turno separados, advertencias de incongruencia; no duplicar jefaturas compartidas.
10. Fuentes/estado: revisión exacta de S05, enlaces por registro, fecha de actualización, pendientes y discrepancias. Exportación CSV opcional tras la primera entrega.
## Diseño y adaptación
LCARS Galaxy Refit A2: fondo oscuro, azul/cian, granate mando, mostaza #BF952F operaciones, azul #297C9A ciencias. Contraste legible, no depender del color, foco visible, teclado y etiquetas ARIA cuando necesarias, áreas táctiles >=44 CSS px. Layout por ancho CSS, no píxeles físicos: <600 móvil una columna, 600–1023 tablet vertical/compacto con navegación colapsable, >=1024 tablet horizontal/escritorio con menú lateral y detalle; adaptar si viewport real difiere. Probar 360x800, 390x844, 800x1100, 1100x800, 1280x800 y 2560x1600; zoom 200%, no overflow horizontal global. Fichas y árbol accesibles. No iconos externos obligatorios. Idioma castellano.
## Paquetes seriales (una entrega verificable cada uno)
| ID | Entrega concreta | Criterio de aceptación |
|---|---|---|
| A00 | Plan, contrato, estructura y reglas | Documentos presentes, prioridades claras |
| A01 | Shell index.html + assets/css/base.css + assets/js/app.js, navegación y vistas vacías | Arranca por HTTP estático; sin errores de consola; responsive inicial |
| A02 | Modelo y validación de datos | Validador reproducible; IDs, referencias, jerarquía, unidades de cómputo, procedencia; pruebas negativas |
| A03 | Portada y mando superior, vistas rama/departamento/equipo/puesto | Navegación desde portada al detalle y regreso; faltantes explícitos; sin cifras inventadas |
| A04 | Organigrama, filtros, búsqueda y dotación | Coincidencias verificadas; no dobles conteos; puestos vs cobertura/plantilla diferenciados |
| A05 | Ingesta inicial S05 ratificado | Leer PR #274 y archivos de rama a revisión fija; importar solo evidencia ratificada, revisar individualmente, etiquetar parcial |
| A06 | Cotejo final tras cierre S05 | Inventario exhaustivo de todas las ramas, jefaturas y equipos; cotejar cada cifra y requisito; discrepancias resueltas o explícitas; revisión fuente fija |
| A07 | QA y entrega orgánica | Pruebas automatizadas y manuales, cuatro orientaciones/dispositivos, accesibilidad básica; decidir publicación con propietario |
| A08 | Mantenimiento del catálogo | Revisiones posteriores con diff y trazabilidad |
A01–A04 pueden ejecutarse antes de cerrar S05, con fixtures aislados explícitamente ficticios. A05 opcional incremental. A06 depende de ratificación final; no bloquea construir el resto. A07 no exige Firebase/UE5.
## Modo de trabajo Instant
Leer README, este plan, contrato y estado de control antes de cada paquete. Actualizar solo archivos del paquete y registrar resultado, commit, comandos/pruebas realmente ejecutadas, bloqueos y próximo paso. No inventar aprobaciones, datos o resultados. Si una decisión de diseño ya está fijada, aplicarla; si hay discrepancia documental, conservar evidencia y elevar a Control Maestro. No reabrir diseño de S05. PR #275 central; no fusionar sin revisión y no tocar #274. Si el régimen de cuotas cambia, ejecutar bloques pequeños en Instant; no afirmar exención de cuota.
## Futuro
Producto B permanece diferido: permisos por personaje, estado real, sincronización, backend y PWA privada; interfaz UE5 nativa. El esquema orgánico será reutilizable, sin convertir el catálogo de diseño en filtrado de datos privados del juego.

## 11. Módulo de guardias y turnos (obligatorio, orden 11/12/2026)
Mostrar Alpha 08–16, Beta 16–00, Gamma 00–08, seis grupos transversales Turno 1–6, ciclo M/T/N/S/L/L, cuadrante de seis días y consulta de día/hora civil de a bordo. El día operativo empieza a las 08:00; Gamma corresponde a la fecha civil siguiente. D1 relativo mientras no exista ancla real de partida; etiquetar simulación de diseño y no equiparar guardia planificada a presencia efectiva. Servicio General fijo Alpha/Beta/Gamma y agenda propia, excepción ING-02 fija 24/7 sin rotación 3×3. En ampliaciones, mostrar efectivos y puestos de cada grupo por dependencia sin duplicar plazas, descansos y sustituciones según fuente. El futuro portal de partida consumirá tiempo y estados autorizados de CoreRPG; no usar hora del dispositivo como estado real. Pruebas mínimas: seis días, repetición y límites 00:00/08:00/16:00. La autorización del propietario permite fusionar entregas parciales verificadas, no certificar trabajo no probado ni activar publicación sin comprobar que no sustituye otra web.
