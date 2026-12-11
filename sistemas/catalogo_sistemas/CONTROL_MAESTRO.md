# CONTROL MAESTRO — Sistemas S01–S21

**Proyecto:** Star Trek RPG / Star Trek Legends · **Inicio del control:** 10-12-2026  
**Repositorio:** `robdor80/Videojuego_StarTrek` · **Rama inicial:** `sistemas/control-maestro-s01-s21-20261210` · **PR inicial:** [#268](https://github.com/robdor80/Videojuego_StarTrek/pull/268) (fusionada)

## Autoridades y propósito

- **Control Maestro absoluto del videojuego (conversación de CoreRPG):** coordinación general del juego, prioridades y decisiones transversales. Este archivo sirve de informe consultable; no sustituye ese control general.
- **Control Maestro de SISTEMAS (conversación SISTEMAS):** inventario y seguimiento de los 21 sistemas, creación independiente, evidencias, integración y avisos al control general.
- **Conversación de cada Sxx:** elaboración y ejecución de su sistema, con historial en su propio `CONTROL.md`.
- **CoreRPG:** núcleo genérico reutilizable y autoridad sobre los datos/estado que le correspondan. **Star Trek:** reglas, contenidos y presentación propios. HOST y UE5 no se convierten en fuentes alternativas del estado autorizado.

## Estado del control (actualizado 10-12-2026)

| Indicador | Estado actualizado 10-12-2026 |
|---|---|
| Sistemas del catálogo conceptual | **21** (S01–S21) |
| Carpetas independientes con `CONTROL.md` | **21** creadas en PR #268 y fusionadas |
| Sistemas cerrados en su **alcance SISTEMAS** | **1: S21 (datos JSON terminados, no generador funcional)**; los otros 20 siguen por verificar. |
| Sistemas en creación **asignados a una conversación activa** | **1: S05**, exclusivamente análisis y propuesta de apertura; sin iniciar desarrollo funcional. |
| Integraciones CoreRPG **acreditadas por este control** | **0** (pendiente de conciliación) |
| Integraciones Star Trek **acreditadas por este control** | **0** (pendiente de conciliación) |

**Importante:** «Por verificar»/«Por acreditar» no significa «no existe». Hay diseños, contratos, PR e implementaciones parciales anteriores. Se comprobarán antes de afirmar que un sistema está completo o integrado. La fusión de este control documental no certifica ningún sistema funcional.

## Matriz de los 21 sistemas

| Sistema | Nombre aprobado | Creación / cierre | CoreRPG | Star Trek |
|---|---|---|---|---|
| [S01](./S01_IA_Central/CONTROL.md) | IA central | Por verificar | Por acreditar | Por acreditar |
| [S02](./S02_Interaccion_LCARS/CONTROL.md) | Interacción e interfaces LCARS | Por verificar | Por acreditar | Por acreditar |
| [S03](./S03_Universo_Vivo/CONTROL.md) | Universo Vivo | Por verificar | Por acreditar | Por acreditar |
| [S04](./S04_Personaje_Carrera/CONTROL.md) | Protagonista y carrera | Por verificar | Por acreditar | Por acreditar |
| [S05](./S05_NPC_Tripulacion/CONTROL.md) | NPC y tripulación | Organización y dotación del puente aprobadas en diseño; funciones en estudio | Por acreditar | Por acreditar |
| [S06](./S06_Relaciones/CONTROL.md) | Relaciones sociales | Por verificar | Por acreditar | Por acreditar |
| [S07](./S07_Misiones_Narrativa/CONTROL.md) | Misiones y narrativa | Por verificar | Por acreditar | Por acreditar |
| [S08](./S08_Vuelo_Navegacion/CONTROL.md) | Vuelo y navegación | Por verificar | Por acreditar | Por acreditar |
| [S09](./S09_Combate_Espacial/CONTROL.md) | Combate espacial | Por verificar | Por acreditar | Por acreditar |
| [S10](./S10_Sensores_Exploracion/CONTROL.md) | Sensores y exploración | Por verificar | Por acreditar | Por acreditar |
| [S11](./S11_Astrometria/CONTROL.md) | Astrometría 360° | Por verificar | Por acreditar | Por acreditar |
| [S12](./S12_Interiores/CONTROL.md) | Interiores, desplazamiento y geolocalización | Por verificar | Por acreditar | Por acreditar |
| [S13](./S13_Exploracion_Planetaria/CONTROL.md) | Exploración de escenarios planetarios | Por verificar | Por acreditar | Por acreditar |
| [S14](./S14_Holocubierta/CONTROL.md) | Holocubierta | Por verificar | Por acreditar | Por acreditar |
| [S15](./S15_Objetos_Equipamiento/CONTROL.md) | Objetos, equipamiento, capacidades y custodia | Por verificar | Por acreditar | Por acreditar |
| [S16](./S16_Vida_Bordo/CONTROL.md) | Vida a bordo | Por verificar | Por acreditar | Por acreditar |
| [S17](./S17_Minijuegos/CONTROL.md) | Minijuegos | Por verificar | Por acreditar | Por acreditar |
| [S18](./S18_Identidad_Accesos/CONTROL.md) | Identidad, autenticación y control de accesos | Por verificar | Por acreditar | Por acreditar |
| [S19](./S19_Audio_Musica/CONTROL.md) | Audio, música y ambientación dinámica | Por verificar | Por acreditar | Por acreditar |
| [S20](./S20_Voces_NPC/CONTROL.md) | Voz de NPC y gestión dinámica de recursos | Por verificar | Por acreditar | Por acreditar |
| [S21](./S21_Generacion_Nombres/CONTROL.md) | Generación procedural de nombres de NPC | **CERRADO EN SISTEMAS (datos S21.01–S21.03)** | Pendiente, [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) | Pendiente, [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) |

## Fuentes históricas obligatorias

- [Catálogo conceptual oficial S01–S21](../../proyecto/docs/sistemas/README.md).
- [Fichas S01–S10](../../proyecto/docs/sistemas/FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md).
- [Fichas S11–S19](../../proyecto/docs/sistemas/FICHAS_S11_S19_FORMALIZADAS_2026-11-19.md).
- [Gobierno y dependencias transversales](../../proyecto/docs/sistemas/MATRIZ_TRANSVERSAL_Y_PENDIENTES_S01_S19_2026-11-19.md).
- [S20](../../proyecto/docs/sistemas/S20_SISTEMA_VOZ_NPC_Y_GESTION_DINAMICA_RECURSOS_2026-11-20.md) y [S21](../../proyecto/docs/sistemas/S21_GENERACION_PROCEDURAL_NOMBRES_NPC_2026-12-09.md).

La documentación histórica **no se duplica ni sustituye**. Los archivos nuevos son el registro operativo de creación, pruebas, decisiones y traspaso.

## Normas de trabajo y actualización

1. **Una conversación por sistema.** Antes de modificarlo, leer su `CONTROL.md` y la ficha oficial; recuperar trabajo previo relevante.
2. **Cada entrega registra su actividad en la misma PR:** fecha, objetivo, acción efectuada, archivos definitivos, decisiones aprobadas, pruebas (PASS/FAIL/SKIP), commit/PR, pendientes y siguiente paso. No registrar como ejecutadas tareas solo propuestas.
3. **Actualizar simultáneamente este índice maestro** al cambiar estado, asignar un sistema en trabajo, cerrar entregas o acreditar una integración. Conservar enlaces y evidencia; evitar resúmenes inflados.
4. **Ramas necesarias, no 21 ramas vacías.** Esta rama inicial crea el catálogo. Cada desarrollo podrá tener rama corta por sistema o entrega y PR propia. No fusionar hasta revisión y comprobaciones aplicables; el propietario puede decidir la fusión.
5. **Estados separados:** concepto aprobado, creación en curso/terminada, integración en CoreRPG e integración en Star Trek son hitos diferentes. Ninguna PR documental equivale a integración funcional. Una integración solo pasa a «Acreditada» con referencia exacta de código, prueba y aceptación.
6. **Registro de conflictos y dependencias:** lo que afecte CoreRPG, HOST, Fxx, Lore u otros Sxx se comunica al Control Maestro absoluto; no se modifican autoridades ajenas por inferencia.
7. **Sin megaburocracia:** mínimo un `CONTROL.md` por sistema; código, datos, contratos y resultados permanentes solo cuando sean necesarios. Laboratorios temporales siempre según `AGENTS.md`.
8. **GitHub es la fuente compartida:** las conversaciones no se sincronizan entre sí automáticamente. La coordinación debe quedar publicada y enlazada en el repositorio.

## Bitácora del Control Maestro

| Fecha | Actuación | Evidencia | Resultado |
|---|---|---|---|
| 09-12-2026 | Registro conceptual S21 previo a esta estructura. | [PR #267](https://github.com/robdor80/Videojuego_StarTrek/pull/267) | Ficha S21 fusionada; no implementación acreditada. |
| 10-12-2026 | Preparar 21 carpetas operativas y sus controles, sin alterar los diseños previos. | [PR #268](https://github.com/robdor80/Videojuego_StarTrek/pull/268) · rama `sistemas/control-maestro-s01-s21-20261210` | Estructura documental fusionada; sin certificación funcional. |
| 10-12-2026 | Activar S21 y consolidar las distribuciones aprobadas: 42 estilos nominales humanos y dos especies (humanos y vulcanos). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [datos](./S21_Generacion_Nombres/poblaciones.v1.json) · rama `sistemas/s21-poblaciones-20261210` | S21.01 definido; S21.02 pendiente; integración no acreditada. |
| 10-12-2026 | Aclaración autoral S21: los perfiles humanos son tradiciones de nombres y apellidos, no nacionalidades políticas; Tierra unificada. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) | Pesos intactos; comunicar criterio a CoreRPG y Lore; sin cambio runtime. |
| 10-12-2026 | S21.02 autorizado; dimensiones aprobadas y primer lote A de seis estilos nominales humanos (1.200 entradas). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | 6/42 estilos; 36 pendientes, sin integración runtime. |
| 10-12-2026 | S21.02: completar lote B (10 estilos y 1.200 entradas base adicionales). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | A+B: 16/42 estilos, 2.400/4.200 entradas; C/D y revisión editorial pendientes. Sin integración runtime. |
| 10-12-2026 | S21.02: completar lote C (12 estilos y 960 entradas base adicionales). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | A+B+C: 28/42 estilos, 3.360/4.200 entradas; D y revisión editorial pendientes. Sin integración runtime. |
| 10-12-2026 | S21.02: completar nivel D (14 estilos, 840 entradas) con subperfiles NG/KE y cautelas de nombre paterno ET. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) · [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) | A+B+C+D: **42/42 estilos, 4.200/4.200 entradas base** (validación estructural PASS). Datos fusionados PR #270; revisión editorial declarada opcional por decisión autoral posterior. Contrato CoreRPG pendiente; sin integración runtime. |
| 10-12-2026 | Decisión autoral posterior de S21: retirar los bloqueos editoriales/culturales de la PR #270. Alcance SISTEMAS limitado a suministrar datos JSON utilizables; generador runtime será responsabilidad de CoreRPG. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) (fusionada) | S21.02 aceptado para datos; integración CoreRPG y Star Trek todavía por acreditar. |

| 10-12-2026 | S21.03: 200 bases vulcanas y reglas de formato/prefijos aprobadas; 1.800 combinaciones estáticas únicas. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas vulcanas](./S21_Generacion_Nombres/bibliotecas_vulcanas.v1.json) | PASS de estructura y reservas iniciales; revisión superior y traspaso a CoreRPG pendientes. Sin integración runtime. |

| 10-12-2026 | Control Maestro General acepta el traspaso de S21 y cierra sus datos (S21.01–S21.03) en SISTEMAS; transfiere generador S21.04 y pruebas S21.05 a CoreRPG. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) · PR #269/#270/#272 fusionadas | **1 sistema terminado en alcance de datos**, 0 integraciones acreditadas por este control; siguiente apertura preliminar autorizada: S05. |

| 10-12-2026 | Conversación S05: informe de apertura, inventario reutilizable y propuesta de seis etapas; publicación documental solicitada por el propietario. | [S05 CONTROL](./S05_NPC_Tripulacion/CONTROL.md) · [Informe](./S05_NPC_Tripulacion/INFORME_APERTURA_2026-12-10.md) · rama `sistemas/s05-informe-apertura-20261210` | Pendiente de aprobación del Control Maestro General; sin implementación ni nuevas pruebas; integraciones no acreditadas. |

| 10-12-2026 | S05: acuerdo del propietario sobre tres guardias, seis turnos transversales sincronizados y Servicio General de mañana, tarde, noche y agenda propia. | [Organización de turnos](./S05_NPC_Tripulacion/ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente de visto bueno general; ciclo exacto y dotaciones por dependencia pendientes. No implementación. |

| 10-12-2026 | Orden del Control Maestro General: organización de seis departamentos críticos aprobada; propietario revisa el puente a ocho puestos por turno, 48 de base, CONN con comunicaciones y criticidad dinámica bajo mando autorizado. | [S05 — Puente](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente de visto bueno específico del puente; Ingeniería y demás departamentos pendientes. Sin implementación. |

| 10-12-2026 | Decisión expresa del propietario S05: el puente de la Enterprise-D modernizada tiene definitivamente ocho puestos, sin contabilizar capitán, primer oficial ni consejero/a (si existe); no se reemplaza por plantilla Galaxy histórica de nueve estaciones. | [S05 — Puente](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Registrada preferencia definitiva del propietario (8 puestos × 6 turnos = 48 rotatorios); evaluación de idoneidad/aceptación superior pendiente; no integración. |

| 10-12-2026 | Propietario y Control Maestro General **formalizan el 3×3** de Valhalla: M→T→N→Saliente→Libre→Libre, ciclo de seis días y seis turnos estables, tres guardias diarias 24/7. | [S05 — Cuadrante aprobado](./S05_NPC_Tripulacion/ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Patrón laboral aprobado **como diseño** y tabla de seis días comprobada; vacaciones, sustituciones detalladas, implementación CoreRPG y otros departamentos pendientes. |

| 10-12-2026 | Propietario y Control Maestro General aprueban definitivamente ocho puestos del puente: MANDO, OPS, CONN, TÁCTICA, COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA; OPS segundo al mando, comunicaciones independientes, formación cruzada y criticidad contextual. | [Dotación definitiva](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) · [contrato](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Diseño 8/48 aprobado, 3×3 intacto; siguiente: funciones MANDO. Sin certificación runtime. |

| 10-12-2026 | S05 — MANDO: ficha funcional y mínimos de rango acordados con el propietario (titular teniente comandante; sustituto temporal teniente habilitado). | [Ficha MANDO](./S05_NPC_Tripulacion/PUESTO_01_MANDO.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente de dictamen general; OPS no iniciado. Sin implementación. |

| 10-12-2026 | Control Maestro General y propietario aprueban **MANDO (S05 01/08)**: rango mínimo teniente comandante (comandante habilitado sin ser primer oficial), OPS segundo de guardia con doble cualificación, autoridad efectiva verificable, relevo autenticado y sucesión en contingencia. Criterio transversal para departamentos, sin duplicar CoreRPG. | [MANDO](./S05_NPC_Tripulacion/PUESTO_01_MANDO.md) · [Protocolo de verificación](../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **MANDO aceptado en diseño**; OPS autorizado como siguiente puesto. Runtime/CoreRPG/LCARS pendientes, PR sigue Draft. |

| 10-12-2026 | S05 — OPS 02/08: definición funcional remitida; titular mínimo teniente, cualificación OPS y mando temporal ya aprobados. Coordinación de recursos/energía, frontera Ingeniería, autonomía y sustituciones. | [Ficha OPS](./S05_NPC_Tripulacion/PUESTO_02_OPS.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente de dictamen general y aclaración de cobertura temporal de OPS; CONN no iniciado. Sin implementación. |

| 10-12-2026 | Control Maestro General aprueba **OPS 02/08**: mínimo teniente con cualificación profesional OPS y mando temporal para titulares; coordinación de recursos/energía, respetando competencia técnica Ingeniería. Cobertura técnica eventual de consola OPS no equivale a titularidad ni a sucesión de mando. | [OPS aprobado](./S05_NPC_Tripulacion/PUESTO_02_OPS.md) · [política Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **CONN siguiente autorizado**; diseño, no runtime. |

| 10-12-2026 | **S05 — Cobertura de ausencias aprobada por el propietario:** minutos/aseo mediante relevo interno cualificado; baja larga mediante refuerzo cualificado desde Servicios Generales u otra dotación disponible, para el resto de la guardia y cada guardia futura programada mientras dure la baja. Puede rotar el sustituto, respetando descansos; sin suplencias en días libres ni traslados definitivos de turno. | [S05 dotación y ausencias](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) · [Contrato Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | MANDO/OPS cerrados en diseño; CONN 03/08 autorizado. Sin implementación funcional. |

| 10-12-2026 | **S05 — CONN 03/08:** el propietario fija alférez y rama Mando como mínimos para titulares ordinarios, con habilitación real de pilotaje/navegación; destino formativo de oficiales jóvenes. Cambios de rama futuros formales. Una suplencia de minutos por COMUNICACIONES habilitada no convierte al sustituto en titular de CONN ni requiere cambiar de rama. | [Dotación S05](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) · [Contrato Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Solo requisitos aprobados; ficha funcional CONN pendiente, no runtime. |

| 10-12-2026 | S05 — CONN 03/08: ficha funcional remitida; titular mínimo alférez de Mando y cualificación real de pilotaje/navegación ya aprobados. Modalidades de vuelo propuestas, autonomía, órdenes, emergencias, coordinación S11 y relevo técnico. | [Ficha CONN](./S05_NPC_Tripulacion/PUESTO_03_CONN.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente validación general de funciones; TÁCTICA no iniciado. Sin implementación. |

| 10-12-2026 | Control Maestro General aprueba **CONN 03/08**: pilotaje/navegación unidos, mínimo alférez de Mando con cualificación, funciones, autonomía de seguridad, modos de pilotaje conceptuales, coordinación S11, suplencias y ausencia prolongada. Se mantiene la nave y su navegación bajo los contratos existentes. | [Ficha CONN](./S05_NPC_Tripulacion/PUESTO_03_CONN.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **3/8 puestos aprobados en diseño**. **TÁCTICA 04/08 autorizado**; sin runtime ni CI funcional acreditada. |

| 10-12-2026 | S05 — TÁCTICA 04/08: ficha remitida, mínimo teniente de Operaciones con cualificación Táctica y Seguridad; jefe de Seguridad elegible con requisitos y agenda compatible. El propietario aprueba SENSORES como primera opción de relevo técnico breve con formación cruzada específica. | [Ficha TÁCTICA](./S05_NPC_Tripulacion/PUESTO_04_TACTICA.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente visto bueno general, incluida formación cruzada; sin modificación de S09/S18 ni runtime. COMUNICACIONES no iniciada. |

| 10-12-2026 | Control Maestro General aprueba **TÁCTICA 04/08**: mínimo teniente de Operaciones con cualificación Táctica/Seguridad; jefe de Seguridad puede cubrir plaza sin doble nombramiento. SENSORES primera opción de suplencia de minutos solo con cualificación táctica suficiente y puesto de origen liberable. Ninguna suplencia implica mando ni autorización automática de fuego. S09/S18 conservan competencias. | [TÁCTICA](./S05_NPC_Tripulacion/PUESTO_04_TACTICA.md) · [Política Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **4/8 aprobados en diseño. COMUNICACIONES siguiente.** Runtime y CI pendientes. |

| 10-12-2026 | S05 — COMUNICACIONES 05/08: ficha remitida; mínimo alférez de Operaciones con cualificación profesional. Reutilización de comunicaciones, traducción, primer contacto y permisos; relevo técnico y propuesta de CONN obligatorio para titulares. | [Ficha COMUNICACIONES](./S05_NPC_Tripulacion/PUESTO_05_COMUNICACIONES.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente visto bueno general, incluida obligatoriedad de habilitación CONN. SENSORES no iniciado. Sin implementación. |

| 10-12-2026 | Control Maestro General aprueba **COMUNICACIONES 05/08**: mínimo alférez de Operaciones, habilitación de Comunicaciones, gestión de comunicaciones, lingüística, privacidad, cifrado y primer contacto bajo autoridad válida. **CONN sigue como formación complementaria, no requisito universal del titular**; su cobertura técnica efectiva exige piloto realmente habilitado, o buscar relevo cualificado alternativo. | [COMUNICACIONES](./S05_NPC_Tripulacion/PUESTO_05_COMUNICACIONES.md) · [Política Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **5/8 aprobados en diseño. SENSORES 06/08 autorizado.** Integración y CI pendientes. |

| 10-12-2026 | S05 — SENSORES 06/08: ficha remitida, mínimo alférez de Ciencias con cualificación profesional; reutiliza F06, DEC-0021 y contratos interconsola, respeta formación cruzada condicionada y límites de mando. | [Ficha SENSORES](./S05_NPC_Tripulacion/PUESTO_06_SENSORES.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente análisis general; CIENCIA no iniciada. Sin runtime ni cambios F06. |

| 10-12-2026 | Control Maestro General aprueba **SENSORES 06/08**: mínimo alférez de Ciencias cualificado; reutilización F06 y DEC-0021 (datos ordinarios fiables e inmediatos), límites entre observación/ciencia/táctica, informes a MANDO, energía por OPS. CIENCIA puede cubrirlo en ausencia breve **solo si realmente habilitada, disponible y liberable**; sin permisos automáticos ni doble cualificación universal de los titulares. | [SENSORES](./S05_NPC_Tripulacion/PUESTO_06_SENSORES.md) · [Política Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **6/8 aprobados en diseño. CIENCIA 07/08 autorizado.** Integración, permisos y CI pendientes. |

| 10-12-2026 | S05 — CIENCIA 07/08: ficha remitida; propietario aprueba mínimo teniente de Ciencias por madurez profesional y experiencia, además de cualificación real. Reutiliza análisis, F06, S11, F11 y relevos condicionados. | [Ficha CIENCIA](./S05_NPC_Tripulacion/PUESTO_07_CIENCIA.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente visto bueno general, criterio técnico de experiencia y cualificaciones. INGENIERÍA no iniciada. Sin runtime. |

| 10-12-2026 | Control Maestro General, con aprobación expresa del propietario, cierra en diseño **CIENCIA 07/08**: mínimo teniente de Ciencias cualificado y experiencia científica operativa pertinente **acreditada por hechos e historial F11**, más evaluación profesional favorable. No por criticidad, ni por mera antigüedad/rango/título; sin años, misiones o XP arbitrarios. Se preserva la separación CIENCIA/SENSORES y la formación cruzada condicionada. | [CIENCIA](./S05_NPC_Tripulacion/PUESTO_07_CIENCIA.md) · [Contrato Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **7/8 puestos cerrados documentalmente. INGENIERÍA 08/08 autorizado.** F11/CoreRPG/Unreal e integración pendientes. |

| 10-12-2026 | S05 — INGENIERÍA 08/08: ficha remitida; propietario propone mínimo teniente con experiencia por madurez profesional. Propuestas de cualificación de Ingeniería, acreditación F11, competencias técnicas, frontera OPS/Ingeniería principal y relevos. | [Ficha Ingeniería](./S05_NPC_Tripulacion/PUESTO_08_INGENIERIA.md) · [Contrato Valhalla](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **8/8 definidos, 7/8 aprobados en diseño**; pendiente dictamen general. Sin integración ni autorización para dimensionar Ingeniería principal. |

| 10-12-2026 | Control Maestro General aprueba **INGENIERÍA 08/08**, cerrando funcionalmente los ocho puestos del puente de Valhalla en diseño. Titular desde teniente de Operaciones especializado en Ingeniería, acreditación y evaluación favorable con F11, criticidad contextual. OPS mantiene prioridades/energía; el puesto técnico de puente no sustituye a la jefatura ni personal de Ingeniería principal y no transmite autoridad MANDO. | [Ficha INGENIERÍA](./S05_NPC_Tripulacion/PUESTO_08_INGENIERIA.md) · [Valhalla 8 puestos](./S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **8/8 aprobados en diseño**. S05 autorizado a estudiar y dimensionar Ingeniería principal, sin Codex ni integración runtime. |

| 10-12-2026 | Orden de prioridad S05: tras cerrar **8/8 estaciones del puente en diseño**, desarrollar **tres cargos institucionales separados** y fuera de la dotación 48: **Consejero/a** (opcional), **Primer Oficial** y **Capitán**. Creados borradores completos para revisión, sin rangos nuevos aprobados ni modificación de la política 3×3/8 estaciones. Ingeniería principal queda después de su revisión. | [Consejero/a](./S05_NPC_Tripulacion/CARGO_ESPECIAL_CONSEJERO.md) · [Primer Oficial](./S05_NPC_Tripulacion/CARGO_ESPECIAL_PRIMER_OFICIAL.md) · [Capitán](./S05_NPC_Tripulacion/CARGO_ESPECIAL_CAPITAN.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **Tres propuestas creadas; pendientes revisión/decisiones de rango y alcance.** CoreRPG/Unreal no integrados. |

| 11-12-2026 | S05 — redefinición del CONSEJERO DEL CAPITÁN: asesor personal opcional, mínimo comandante, cualquier división, libre designación y cese; independencia de criterio, autoridad consultiva y delegada delimitada, sin mando automático ni funciones clínicas. | [Ficha Consejero](./S05_NPC_Tripulacion/CARGO_ESPECIAL_CONSEJERO.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido a dictamen general; pendiente conciliación de `counselor`, plaza única y transición. 8/8 rotatorios aprobados, 0/3 institucionales validados; Ingeniería principal aplazada. Sin runtime. |

## Próxima coordinación

- Estructura inicial #268 ya fusionada. Revisar cada entrega nueva por su alcance, evidencias y dependencias con CoreRPG antes de autorizar su fusión.
- **S21 CERRADO EN SISTEMAS**: las tres bibliotecas/configuraciones JSON están fusionadas y aceptadas. CoreRPG [#56](https://github.com/robdor80/CoreRPG/issues/56) recibe S21.04–S21.05 como backlog diferido; no certificar integración runtime hasta evidencias reales.
- **S05 (NPC y tripulación):** análisis de apertura realizado y [propuesta publicada](./S05_NPC_Tripulacion/INFORME_APERTURA_2026-12-10.md). [Organización de turnos y Servicio General](./S05_NPC_Tripulacion/ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) aprobada en su criterio organizativo según orden transmitida el 10/12/2026; [dimensionamiento del puente](./S05_NPC_Tripulacion/DOTACION_PUENTE_Y_CRITICIDAD.md) aprobado definitivamente por propietario y Control Maestro General; cuadrante 3×3 intacto para Valhalla. [MANDO](./S05_NPC_Tripulacion/PUESTO_01_MANDO.md) aprobado en diseño; [OPS](./S05_NPC_Tripulacion/PUESTO_02_OPS.md) aprobado en diseño (cobertura técnica sin sucesión automática); [CONN](./S05_NPC_Tripulacion/PUESTO_03_CONN.md) aprobado en diseño; [TÁCTICA 04/08](./S05_NPC_Tripulacion/PUESTO_04_TACTICA.md) **aprobada en diseño**, incluyendo relevo técnico SENSORES → TÁCTICA condicionado; [COMUNICACIONES 05/08](./S05_NPC_Tripulacion/PUESTO_05_COMUNICACIONES.md) **aprobada en diseño**, sin exigir la habilitación de CONN a todos los titulares; [SENSORES 06/08](./S05_NPC_Tripulacion/PUESTO_06_SENSORES.md) **aprobado en diseño**, con CIENCIA como relevo técnico condicionado; [CIENCIA 07/08](./S05_NPC_Tripulacion/PUESTO_07_CIENCIA.md) **aprobada en diseño** (teniente de Ciencias, experiencia F11 y evaluación favorable); [INGENIERÍA 08/08](./S05_NPC_Tripulacion/PUESTO_08_INGENIERIA.md) **aprobada en diseño**, con experiencia F11; **8/8 puestos funcionalmente definidos y aprobados en diseño**. **Prioridad siguiente por orden del propietario: fichas institucionales Consejero/a, Primer Oficial y Capitán**, fuera de los 48. Tras su revisión, retomar estudio/dimensionamiento documental de Ingeniería principal; no implementación funcional. El informe de apertura conserva su alcance documental. No comenzar implementación ni duplicar competencias.
- **Prioridad actual S05:** [Consejero del Capitán](./S05_NPC_Tripulacion/CARGO_ESPECIAL_CONSEJERO.md) redefinido y remitido a Control General. Tras aprobación, revisar Primer Oficial y Capitán; después Ingeniería principal. Se conserva 8/48 y cuadrante 3×3.
- Conciliar progresivamente evidencias anteriores sin repetir auditorías generales.
