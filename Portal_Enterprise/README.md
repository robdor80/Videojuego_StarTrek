# Portal Enterprise — Starfleet Operations Portal

**Apertura: 11/12/2026. Estado: propuesta arquitectónica / desarrollo autorizado sin Codex.**
Proyecto auxiliar independiente del videojuego. No es una implementación UE ni un servicio desplegado.

## 0. Prioridad vinculante del propietario — 11/12/2026

**Producto A (inmediato): catálogo orgánico de diseño.** Web autónoma, de consulta completa por el propietario, sin nombres ni datos de partida. Debe estar lista para consultar toda la organización cuando S05 concluya, independientemente de UE5, Firebase, autenticación de juego o integración. Se permite construir y probar antes del cierre de S05; no declarar completo el catálogo hasta cotejar la revisión ratificada final. La autoridad diegética por personaje no limita este manual de diseño, que no debe confundirse con la futura aplicación de jugador.

**Producto B (posterior): companion operativo de partida.** UI nativa UE5 y web externa, con proyección autorizada y sincronización. No es requisito para entregar A. Las secciones siguientes que describen permisos de personaje, Firebase y persistencia se aplican a B. No activar servicios externos en A.

La planificación ejecutable se encuentra en [docs/PLAN_WEB_ORGANICA.md](docs/PLAN_WEB_ORGANICA.md) y el contrato de datos en [docs/CONTRATO_ORGANICO.md](docs/CONTRATO_ORGANICO.md). Estas dos especificaciones tienen precedencia sobre propuestas generales anteriores para la primera entrega. El trabajo se organiza en paquetes seriales, reproducibles en Instant sin Codex.

## 1. Objetivo
Una extensión diegética de la computadora de la Flota Estelar, tanto mediante UI nativa LCARS dentro de UE5 como mediante web externa responsive y eventualmente PWA. Consultar el estado de la partida en curso y la última versión sincronizada cuando está cerrada, sin que la web simule ni modifique el mundo. Evolución desde la carrera de alférez hasta capitán. El capitán tendrá acceso operativo integral dentro de su autoridad; las restricciones de conocimiento, confidencialidad o clasificación que establezca el juego seguirán vigentes.

## 2. Fuente y autoridad
- [S05 / PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) es la fuente de la organización de la Enterprise; incorporar exclusivamente decisiones ratificadas, con referencias a revisión y procedencia. PR todavía abierta al iniciar este documento.
- Las tres ramas son Mando, Operaciones y Ciencias; incluir departamentos, secciones, jefaturas, puestos, mínimos de rango y cualificación, plantilla, jerarquía, horarios, funciones, capitán y oficiales primero y segundo. No confundir segundo al mando de guardia con segundo oficial institucional.
- S05, otros sistemas del videojuego y CoreRPG conservan autoridad funcional. No duplicar reglas ni crear dependencias circulares.
- UE5/partida es fuente de verdad del estado dinámico. El portal es inicialmente solo lectura. Separar catálogo orgánico de registros NPC y asignaciones, con IDs estables, versión y referencias.
- El catálogo puede ser público; la proyección dinámica de una partida nunca se almacena en GitHub.

## 3. Permisos compartidos
La política se resuelve en la fuente autorizada por partida, identidad del personaje, destino, rango, puesto efectivo, subordinación, asignaciones y autorizaciones. Denegación por defecto; no confiar en ocultar elementos del navegador. La UI interna y externa consumen la misma proyección de información autorizada. No exportar datos desconocidos por el personaje (incluidas relaciones internas de NPC, secretos narrativos, informes aún no recibidos, información médica privada o clasificación superior cuando proceda). No inferir autoridad automáticamente por rango.
- Alférez: expediente propio, agenda, tareas y órdenes, horarios, datos autorizados de su sección, directorio básico.
- Oficial con personal a cargo: ampliación por subordinación y competencia, expedientes profesionales permitidos y tareas de su unidad.
- Jefatura: personal, planificación y estado de su departamento.
- Primer oficial: visión transversal de personal, operaciones y coordinación de nave según atribuciones.
- Capitán: visión operativa integral de nave y decisiones a su cargo.
- Cambios de destino, mando temporal, ascensos y revocaciones deben recalcular la proyección; retirar datos que ya no estén autorizados de almacenamiento externo y caché. Los datos ya vistos no pueden hacerse desconocidos retroactivamente. No considerar el acceso al catálogo de diseño equivalente al acceso diegético.
- Cada dato debe incluir alcance, procedencia, versión y momento en que se conoce. No exponer permisos como selector editable del usuario en producción.

## 4. Módulos previstos (propuesta extensible)
Personal y expedientes; agenda y obligaciones personales; jerarquía y guardias; ingeniería (trabajos activos, programados, estado y responsables); navegación; seguridad; ciencias e I+D; medicina autorizada; logística; misiones; comunicaciones y órdenes; diario; estado técnico; ubicación del personaje; fecha estelar y estado de guardado. Incorporar más módulos a medida que los sistemas fuente se aprueben. Registrar quién estaba de guardia en el puente al último guardado o sincronización, sin confundirlo con quién ocupa el puesto orgánico.

## 5. Contrato conceptual de datos
Entidades: shipId, positionId, npcId, assignmentId, departmentId, saveId, sessionId, characterId. Cada proyección incluye schemaVersion, sourceRevision, saveRevision, sequence, generatedAt, lastSyncedAt, gameTime, permissionsRevision, estado de sesión y alcance autorizado. Distinguir última observación en vivo y último guardado persistido. Guardar y restaurar partidas sin mezclar historias ni personajes. Descartar duplicados y eventos antiguos; reconciliar snapshots tras reconexión o carga de otra partida. Un heartbeat con caducidad indica presencia; sin señal no afirmar que sigue en juego ni que el cierre fue limpio.
- Sincronización incremental, con snapshot inicial y reconciliación; cola local de cambios y reintentos, sin bloquear el hilo de juego. El juego sigue funcionando offline.
- Si se cierra, mostrar el estado más reciente recibido, su fecha y si coincide con guardado persistido. No avanzar el mundo desde el portal.
- Capa de exportación desacoplada de transporte y almacenamiento; contrato genérico reutilizable en CoreRPG. Implementación específica de Star Trek en este repositorio.

## 6. Web e infraestructura
HTML/CSS/JS ligero, LCARS Galaxy Refit A2, colores de rama, accesibilidad y navegación por teclado/táctil. Adaptación con CSS Grid/Flexbox y media queries por viewport y orientación (no por resolución física rígida).
Dispositivos objetivo: MSI Raider GE78 2560×1600; Galaxy Tab S9+ vertical/horizontal; Realme GT Neo 2 vertical. Validar tamaños CSS efectivos, zoom, touch targets y navegación sin scroll horizontal. Aceptación física pendiente.
Firebase Authentication + Cloud Firestore + Hosting son candidatos, no contratación ni despliegue aprobados en esta entrega. Diseñar reglas de acceso por identidad y partida, API de escritura de confianza, mínimo privilegio y aislamiento; no incluir credenciales privadas ni service accounts en el repositorio/cliente. La autenticación de propietario no sustituye la autorización diegética. Evitar caché persistente de datos sensibles por defecto; revocación y separación por partida y sesión. PWA y acceso offline sujetos a política de caché segura; offline se muestra antigüedad y no se presume autorización vigente. Medir costes, cuota y seguridad antes de desplegar.

## 7. Hoja de ruta
| Fase | Entrega | Estado / responsable |
|---|---|---|
| WEB-00 | Alcance, arquitectura, reglas y planificación | Documento inicial, revisión pendiente |
| WEB-01 | UI LCARS responsive, componentes, navegación, prototipos locales y pruebas | Pendiente; ChatGPT sin Codex |
| WEB-02 | Catálogo orgánico verificable, búsqueda, filtros y organigrama | Pendiente; depende de decisiones ratificadas de S05; ChatGPT sin Codex |
| WEB-03 | Proyección de permisos, contrato versionado, simulación de datos ficticios y pruebas negativas | Pendiente; ChatGPT sin Codex |
| WEB-04 | PWA, acceso autenticado y backend candidato, configuración y pruebas de seguridad | Pendiente; ChatGPT sin Codex cuando sea viable, configuración externa autorizada por separado |
| WEB-05 | Integración nativa UE5, exportador, persistencia, sincronización y política común | Pendiente; coordinación con sistemas fuente, Codex/MSI cuando proceda |
| WEB-06 | Validación integral, rendimiento, reconexión, restauración de guardados, revocación y dispositivos reales | Pendiente |

## 8. Condiciones de trabajo
Autorización del propietario para avanzar en todo trabajo realizable desde ChatGPT sin Codex. Preferir tareas pequeñas y verificables que puedan ejecutarse en Instant si cambia el régimen de cuotas; no se presupone que Instant esté exento de toda cuota futura. Ninguna invocación Codex ni modificación de UE5/CoreRPG en WEB-00. No activar servicios externos, publicar datos de partidas, contratar recursos ni certificar integración hasta verificar requisitos y autorización. Mantener trabajo separado en Portal_Enterprise/ y PR propia. No alterar PR #274 para desarrollar el portal.

## 9. Criterios de aceptación
Catálogo trazable a S05, sin inventar puestos ni requisitos. Datos dinámicos de prueba explícitamente ficticios. Pruebas de ascenso, relevo, pérdida de autorización, cambio de partida, cierre inesperado, sin conexión, reintento y lectura no autorizada mediante API directa. UI funcional en cuatro configuraciones objetivo. Separación de catálogo público y estado privado. Ninguna evidencia de integración o despliegue hasta ejecutar pruebas reales.
