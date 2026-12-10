# S05 — NPC y tripulación
## Informe de análisis y propuesta de desarrollo

**Fecha:** 10/12/2026 · **Proyecto:** Star Trek Legends · **Destinatario:** Control Maestro General de CoreRPG.
**Estado:** análisis inicial realizado, pendiente de aprobación. Apertura documental autorizada por [PR #273](https://github.com/robdor80/Videojuego_StarTrek/pull/273). No autoriza implementación.

**Conclusión principal:** no partimos de cero. Existe una base considerable de identidades persistentes, dotaciones, guardias, cadena de mando, órdenes e iniciativa profesional de NPC. S05 debe aprovechar esas capacidades y coordinar su aplicación al videojuego, no desarrollar un segundo motor de inteligencia y simulación independiente de CoreRPG. El objetivo es que la nave tenga una tripulación que realmente viva y trabaje incluso sin presencia del jugador.

**Actualización posterior 10/12/2026:** este informe conserva su valor histórico de apertura. La decisión definitiva posterior sobre guardias 3×3 y las ocho estaciones de Valhalla prevalece sobre cualquier ejemplo preliminar: [organización](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) y [puente aprobado](./DOTACION_PUENTE_Y_CRITICIDAD.md).

## 1. Objetivo oficial de S05

La [ficha oficial de S05](../../../proyecto/docs/sistemas/FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md) confirma el alcance:
- Identidades y localizaciones estables.
- Guardias, descansos y tareas profesionales.
- Iniciativa propia de oficiales y tripulantes.
- Cumplimiento de órdenes y delegación.
- Desplazamientos por la nave.
- Actividad independiente del jugador.
- Niveles de simulación según presencia y relevancia.
- Persistencia sin consultas continuas a IA generativa.

No debe duplicar S06 (relaciones), S03 (universo distante) ni F11 (rangos). El planteamiento original sigue siendo válido; no es necesario rediseñarlo desde sus cimientos.

## 2. Qué tenemos desarrollado

La revisión de ambos repositorios, documentos principales, contratos y PR permite distinguir:

| Capacidad | Situación |
|---|---|
| Identidad y persistencia de NPC | Base desarrollada |
| Dotaciones y guardias | Referencia probada |
| Órdenes e iniciativa profesional | Código existente |
| Generación de nombres | Datos S21 terminados; generador runtime pendiente |
| Agenda universal persistente | En desarrollo |
| Personalidad e inteligencia | Investigación aprobada |
| Vida cotidiana autónoma | Diseño y referencias |
| Desplazamientos físicos UE5 | Pendiente de integración funcional |

### 2.1. SISTEMAS

Contratos existentes identificados para reutilización y conciliación:

| Componente | Material |
|---|---|
| Identidad | character_definition_contract.json |
| Estado individual | character_runtime_model.json |
| Agenda | activity_schedule_model.json |
| Dotación | crew_manifest_model.json |
| Guardias | duty_watch_state.json |
| Relevos | watch_handoff_model.json |
| Personalidad | Biblioteca de perfiles y generación procedural |
| Localización | interior_location_model.json |
| Navegación interior | interior_navigation_graph_v0.1.schema.json |
| Ocio | off_duty_activity_catalog_v0.1.json |
| Vida a bordo | shipboard_life_state_contract.json |

El [contrato de agenda existente](https://github.com/robdor80/Videojuego_StarTrek/blob/main/sistemas/gameplay/characters/activity_schedule_model.json) contempla trabajo, desplazamientos, entrenamiento, descanso, comidas, ocio, compromisos sociales, permisos y emergencias. Un NPC no puede realizar actividades incompatibles simultáneamente ni aparecer junto al jugador simplemente porque este quiera hablar con él.

### 2.2. CoreRPG

| Capacidad | Evidencia |
|---|---|
| Identidad persistente de entidades | [PR #3](https://github.com/robdor80/CoreRPG/pull/3) |
| Guardado y recuperación | [PR #5](https://github.com/robdor80/CoreRPG/pull/5) |
| Acciones y simulación | [PR #8](https://github.com/robdor80/CoreRPG/pull/8) |
| Conocimiento autorizado | [PR #10](https://github.com/robdor80/CoreRPG/pull/10) |
| Acciones compuestas entre entidades | [PR #25](https://github.com/robdor80/CoreRPG/pull/25) |
| Agenda persistente avanzada | [PR #53](https://github.com/robdor80/CoreRPG/pull/53), Draft |
| Investigación de inteligencia y personalidad | [PR #55](https://github.com/robdor80/CoreRPG/pull/55), fusionada |
| Generador de nombres S21 | [Issue #56](https://github.com/robdor80/CoreRPG/issues/56), pendiente |

La [hoja de ruta de Universo Dinámico](https://github.com/robdor80/CoreRPG/blob/main/docs/control/ud-roadmap-id-transfer.md) ya reserva UD-03.04 (agenda, tiempo y causalidad), UD-03.05 (personalidad, aptitudes, necesidades y preferencias), UD-03.06 (decisiones, objetivos, iniciativa y aprendizaje), UD-03.07 (ciclo vital), UD-03.08 (integración y escalabilidad) y UD-04 (migración e integración de producto).

No debemos anticiparnos construyendo soluciones temporales que luego haya que eliminar.

### 2.3. Planificación 1

| Fase | Trabajo aprovechable |
|---|---|
| F03 | Mundo persistente y actividad fuera de escena |
| F04 | Dotaciones, puestos, guardias y autoridad |
| F05 | Órdenes, delegaciones e iniciativa NPC |
| F11 | Ascensos, carreras, destinos y sucesiones |
| F12 | Vida a bordo, NPC y relaciones |

**F04:** cinco perfiles organizativos, campañas históricas de 365 días y una de 730 días. Dotaciones de referencia: Miranda/Sutherland 130; Sovereign 700; Odyssey 1.600; Valhalla histórico 1.800, más 400 civiles residentes. Las cifras históricas de Valhalla no aprueban automáticamente la dotación definitiva de la Enterprise-D modernizada. [Fuente F04](../../../proyecto/docs/roadmap/master/fases/F04/README.md).

**F05:** la [PR #84](https://github.com/robdor80/Videojuego_StarTrek/pull/84), fusionada, demuestra un caso de iniciativa: un capitán NPC detecta una necesidad de escaneo y ordena a otro NPC realizarlo sin intervención del jugador, con conocimiento individual, autoridad, órdenes y delegaciones reales. La [PR #89](https://github.com/robdor80/Videojuego_StarTrek/pull/89) aporta pruebas nativas y de laboratorio; los pendientes de aceptación deben respetarse. No es certificación general del NPC jugable.

**F12:** la [planificación](../../../proyecto/docs/roadmap/master/fases/F12/README.md) contiene referencias offline sobre agendas, actividad social, privacidad, simulación fuera de escena, niveles de detalle y continuidad durante meses. Incluye la [investigación Living World](../../../proyecto/docs/roadmap/master/fases/F12/INVESTIGACION_LIVING_WORLD_2026-11-24.md). Coordinar S05 y F12 sin desarrollar dos proyectos para el mismo objetivo.

### 2.4. Planificación 2

Los diez bloques y sus 177 paquetes históricos están cerrados en alcance de referencia, no como simulación galáctica ejecutable. B01 (demografía), B04 (economía y actividad profesional), B08 (crisis), B09 (misiones emergentes) y B10 (actividad fuera de escena) son especialmente relevantes. Los NPC deben responder a necesidades reales del universo, pero S05 no inventará esas necesidades ni simulará por separado el universo galáctico. [Traspaso PR #181](https://github.com/robdor80/Videojuego_StarTrek/pull/181).

### 2.5. HOST

| Componente | Aprovechamiento |
|---|---|
| H03 | Identidad y vinculación de personajes |
| H04 | Guardado y recuperación |
| H06 | Integración Unreal Engine |
| H07 | Consultas institucionales y rangos |
| H08 | Distribución de eventos y notificaciones |

PR relevantes: [#142](https://github.com/robdor80/Videojuego_StarTrek/pull/142), [#204](https://github.com/robdor80/Videojuego_StarTrek/pull/204), [#208](https://github.com/robdor80/Videojuego_StarTrek/pull/208), [#210](https://github.com/robdor80/Videojuego_StarTrek/pull/210). No necesitamos otro HOST para NPC ni un nuevo sistema de comunicaciones con CoreRPG.

### 2.6. INV-10

La investigación está fusionada en CoreRPG mediante [PR #55](https://github.com/robdor80/CoreRPG/pull/55). Aporta el futuro fundamento de personalidades individuales persistentes, inteligencia y aptitudes diferenciadas, motivaciones, objetivos, preferencias, conocimientos, habilidades, experiencia, aprendizaje, resolución autónoma de problemas, aficiones, intereses y comunidades sociales espontáneas.

La propuesta combina decisión por utilidad, objetivos, procedimientos y experiencia acumulada sin LLM obligatorio para cada decisión. S05 será consumidor cuando CoreRPG materialice sus capacidades; no desarrollará una segunda versión de INV-10.

### 2.7. Creación de NPC y recursos gráficos

Se reutilizará el proyecto de creación de NPC: 32 cuerpos MetaHuman (16 masculinos y 16 femeninos), vestuario modular, uniformes, insignias y variantes. Evidencias de cuerpos: [PR #256](https://github.com/robdor80/Videojuego_StarTrek/pull/256) y [PR #258](https://github.com/robdor80/Videojuego_StarTrek/pull/258). La fabricación y adaptación de rostros, cuerpos, pieles, ojos, peinados, vestuario y animaciones seguirá en su proyecto correspondiente. S05 los utilizará para representar personas, sin duplicar esa biblioteca ni afirmar que todos los recursos están acabados.

## 3. Competencias y fronteras

S05 debe coordinar la actividad individual y profesional de los NPC con las reglas específicas de Star Trek Legends, sin adquirir autoridad propia sobre el universo.

| Función | Responsable |
|---|---|
| Identidad persistente | CoreRPG |
| Nombres culturales | S21 (datos); CoreRPG (generación) |
| Personalidad e inteligencia | CoreRPG / INV-10 |
| Puestos y rangos | F04 / F11, sobre CoreRPG |
| Actividades profesionales Star Trek | S05 |
| Coordinación de trabajo y disponibilidad | S05 / CoreRPG |
| Validación y ejecución de órdenes | F05 / CoreRPG |
| Agenda individual | CoreRPG |
| Amistades y romances | S06 |
| Destinos y rutas interiores | S12 |
| Actividades recreativas | S16 |
| Accesos | S18 |
| Diálogo y voces | S01 / S20 |
| Representación física | Unreal Engine |
| Conexión entre componentes | HOST |

Esquema funcional (no nueva arquitectura de comunicaciones): CoreRPG aporta identidad, inteligencia, agenda, decisiones y persistencia; S05 aporta reglas de Flota, actividad profesional y coordinación de rutinas, en colaboración con S06, S12 y S16; HOST comunica y adapta; Unreal presenta personajes 3D, movimiento, animaciones e interacciones. Ningún sistema ni actor de Unreal sustituye el estado autoritativo.

## 4. Ejemplo de funcionamiento

**Teniente Laura Bennett, Ciencias, guardia Alpha** (nombre y horario ficticios, no NPC ni dotación aprobada).

| Hora | Actividad |
|---|---|
| 07:00 | Camarote: se levanta, se prepara y desayuna |
| 07:45 | Desplazamiento al laboratorio por pasillos y turbolift |
| 08:00 | Inicio de guardia: relevo y consulta de tareas |
| 11:20 | Investigación de anomalía y comunicación de resultados |
| 16:00 | Fin de guardia y entrega del servicio |
| 17:00 | Tiempo libre: decide practicar una afición |
| 20:00 | Ten Forward: cena y conversación |
| 23:00 | Regreso al camarote y descanso |

No es una secuencia fija repetida diariamente. Una emergencia, orden, amistad, relación, enfermedad, nueva afición o ascenso puede modificar la agenda de forma causal. La actividad continúa cuando el jugador está en otra cubierta o incluso en otra nave.

## 5. Optimización: no necesitamos miles de NPC físicos

Propuesta de tres niveles operativos de representación, compatibles con los niveles de simulación que establezca CoreRPG:
1. **Presencia física:** NPC visibles o próximos al jugador.
2. **Actividad lógica:** NPC en otras dependencias.
3. **Simulación diferida:** NPC alejados o de menor relevancia inmediata.

Todos mantienen identidad y continuidad. El nivel modifica el coste de evaluación y representación, no la existencia real de la persona ni sus hechos. Al entrar en Ingeniería, Unreal representará a los NPC que realmente deban encontrarse allí; al salir, podrán descargarse sus modelos cuando proceda, mientras siguen trabajando. No mantener miles de MetaHumans renderizados, animados y calculando rutas continuamente. Las rutinas y decisiones ordinarias deben funcionar localmente, sin miles de consultas a OpenAI. La cantidad de actores físicos y los presupuestos se medirán en el MSI, no se fijan aquí.

## 6. Plan propuesto (seis etapas)

| Etapa | Alcance | Medio / propietario |
|---|---|---|
| S05.01 — Consolidación y competencias | Recuperar contratos, determinar vigencia y fijar responsabilidades; no reescribir lo ya válido | ChatGPT, documental |
| S05.02 — Identidad, dotaciones y puestos | Reutilizar F04, F11, S21 y biblioteca NPC; datos específicos para identificar, destinar y representar | ChatGPT, datos y reglas |
| S05.03 — Trabajo, guardias y órdenes | Consolidar actividades por departamento, responsabilidades, relevos, tareas ordinarias e iniciativa; reutilizar F04/F05 | ChatGPT, catálogos y reglas |
| S05.04 — Autonomía y vida individual | Definir consumo de CoreRPG e INV-10; coordinar necesidades, ocio, compromisos y aficiones con S06/S16 | ChatGPT, diseño conceptual |
| S05.05 — Presencia, desplazamiento y representación | Integrar ubicaciones, rutas, puertas, turbolifts, MetaHumans y animaciones; niveles de representación | Diseño ChatGPT; implementación futura HOST/UE5 |
| S05.06 — Integración y aceptación | Integrar capacidades autorizadas CoreRPG/HOST/UE y comprobar funcionamiento conjunto de una tripulación | CoreRPG; Codex y MSI cuando corresponda |

Sin decenas de subfases ni otro megaproyecto. Reservar Codex para programación necesaria. Las capacidades genéricas pendientes se trasladarán a sus propietarios correspondientes.

## 7. Validación final propuesta

Reutilizar pruebas existentes y efectuar una comprobación funcional representativa:
- [ ] Cada NPC conserva identidad, puesto y apariencia.
- [ ] La tripulación realiza guardias y relevos.
- [ ] Los NPC reciben y cumplen órdenes válidas.
- [ ] Los oficiales toman iniciativas sin el jugador.
- [ ] Los NPC se desplazan a sus destinos reales.
- [ ] Los personajes realizan actividades durante su tiempo libre.
- [ ] La actividad continúa fuera de escena.
- [ ] Guardar y cargar conserva continuidad.
- [ ] No existen posiciones duplicadas ni actividades incompatibles.
- [ ] Rendimiento aceptable en MSI.

Son criterios futuros, no pruebas ejecutadas ni resultados actuales. No sustituyen las pruebas de CoreRPG.

## 8. Bloqueos y limitaciones

| Dependencia | Situación |
|---|---|
| Agenda avanzada CoreRPG | UD-03.04 en desarrollo |
| Inteligencia y personalidad | INV-10 aprobada documentalmente; implementación pendiente |
| F05 | Código y pruebas existentes; registro oficial consultado conserva aceptación pendiente |
| Dotación Enterprise-D | Adaptar perfiles históricos |
| Navegación interior | Contratos existentes; integración física pendiente |
| Creación NPC | Biblioteca gráfica en desarrollo |
| S21 | Datos terminados; generador runtime pendiente |

Revisión documental y técnica de contratos, registros y PR principales; no auditoría exhaustiva de cada archivo fuente ni compilaciones nuevas. Los seis pasos, tres niveles operativos y diez criterios son propuestas propias pendientes de aprobación, no decisiones definitivas del propietario.

## 9. Dictamen para Control Maestro General

Realizado el análisis inicial de SISTEMAS, CoreRPG, HOST, Planificación 1, Planificación 2, INV-10 y creación de NPC. Se confirma una base considerable, especialmente F03/F04/F05/F11/F12.

No desarrollar un motor independiente de NPC. CoreRPG conservará autoridad sobre identidades, agendas, personalidad, inteligencia, decisiones, consecuencias y persistencia. S05 definirá y coordinará reglas específicas de actividad individual y profesional reutilizando las capacidades existentes y respetando las competencias de los restantes sistemas.

Se solicita aprobación de las seis etapas propuestas y autorización expresa para iniciar **S05.01**. Priorizar ChatGPT en preparación documental; no consumir cuota Codex innecesariamente.

No se ha iniciado implementación, utilizado Codex ni ejecutado nuevas pruebas. El informe original de conversación no modificó GitHub; su publicación posterior, solicitada por el propietario, se limita al informe y los controles documentales del catálogo.

**S05: ANÁLISIS INICIAL REALIZADO — PENDIENTE DE APROBACIÓN DEL CONTROL MAESTRO GENERAL.**
