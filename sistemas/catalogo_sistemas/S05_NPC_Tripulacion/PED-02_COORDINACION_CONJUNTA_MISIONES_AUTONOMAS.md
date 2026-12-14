# S05 — PED-02: coordinación conjunta de Defiant e Infantería Estelar

**14/12/2026 | Profundidad MUY ALTA | Ratificada y cerrada en diseño por Control Maestro.** Autorización expresa del propietario «PED-02 ... desarrolla, adelante». Base `9bd4573153e55576c6ef28859c47a0e5f4b8112c`; [INF-03 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7696529099); [hoja de ruta](./HOJA_RUTA_PROYECTO_ESPECIAL_DEFIANT_MARINES.md). [Anexo A — concurrencia, presencia y recursos](./PED-02_ANEXO_CONCURRENCIA_PRESENCIA_Y_RECURSOS.md); [anexo B — experiencia de voz y QA](./PED-02_ANEXO_VOZ_DECISIONES_Y_QA.md).

**Propuesta A: +0 plazas, reutilización de mandos, planificación y sala existentes.** 48 navales (43 embarcables +5 sala), 42 INF, 90 especiales; 1056 ordinarias intactas; subtotal parcial de diseño 1146. No manifiesto definitivo, alta CSV, suficiencia efectiva ni ratificación propia. PED-03 no iniciado.

## 1. Propósito y fuentes

El jugador vive el mando de Enterprise, no juega como tripulante de Defiant o miembro de Infantería. Dos componentes autónomos con vida cotidiana y profesional, misiones conjuntas o independientes, preparación y regreso observables dentro de Enterprise, salida/regreso eventualmente representados mediante cinemática; exterior fuera de cámara, voz e informes autorizados. No vídeo, mapa exterior omnisciente, control táctico directo ni juego de acción separado. Infantería Estelar es denominación oficial, Hijos de Odín apodo informal. No nuevo escalón de mando.

| Base reutilizada | Aplicación |
|---|---|
| [PED-01](./PED-01_MARCO_INSTITUCIONAL_AUTORIDAD_JUGABILIDAD.md) y [anexo](./PED-01_ANEXO_AUTORIDAD_INTERFACES_Y_CASOS.md) | Autoridad institucional, dos comandantes hermanos, límites de jugabilidad, precedencia autoral. |
| [DEF-01](./DEF-01_MANDO_ORGANIZACION_PLANTILLA_NAVAL.md), [DEF-02](./DEF-02_SALA_CONTROL_MISIONES_SEGUIMIENTO_REMOTO.md), [voz](./DEF-02_ANEXO_SEGUIMIENTO_VOZ_AUTORIDAD_Y_QA.md), [DEF-03](./DEF-03_DISPONIBILIDAD_INSTALACIONES_TURNOS_VIDA_COTIDIANA.md), [cuadrante](./DEF-03_ANEXO_CUADRANTE_Y_COBERTURA.md) | 48 plazas, sala naval 5, dos PM-E embarcables, COM3, cuatro funciones de testigo, cobertura y límites. |
| [Directriz de élite](./DEF_DIRECTRIZ_SELECCION_PERSONAL_ELITE.md), [INF-01](./INF-01_MANDO_ORGANIZACION_AUTORIDAD_CARRERA.md), [INF-02](./INF-02_UNIDADES_PERFILES_Y_DISPONIBILIDAD.md), [INF-03](./INF-03_PREPARACION_EQUIPAMIENTO_INSTALACIONES_VIDA_COTIDIANA.md), [agenda](./INF-03_ANEXO_PLANTILLA_AGENDA_Y_FORMACION.md) | 42 INF, cuatro unidades lógicas de seis; especialistas TJ elegibles por experiencia, sin extensión mínimo naval; apoyos y clínica independientes. |
| [COM-07](./COM-07_CONSOLIDACION_CIERRE_COMUNICACIONES.md), [norma suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md) | COM automático, carga residual humana, protección de servicio de origen y auditoría transversal. |
| [Autoridad](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), [delegación](../../gameplay/chain_of_command/command_decision_delegation_state_v0.1.json), [órdenes](../../gameplay/orders/starship_order_contract.json), [misión](../../gameplay/missions/emergent_mission_from_world_state_contract.json), F04/F05/S09 | Referencias existentes identificadas en PED-01/DEF-02; reutilización conceptual, no definir contrato paralelo. |
| [Manifiesto](../../gameplay/ship_operations/crew_manifest_model.json), [requisitos](../../gameplay/ship_operations/crew_requirement_model.json), [agenda](../../gameplay/duty_system/duty_assignment_model.json), [relevo](../../gameplay/duty_system/watch_handoff_model.json) | Asignación, presencia, capacidad y descanso, no duplicación. |
| [Conocimiento](../../gameplay/knowledge/character_knowledge_state.json), [comunicaciones](../../gameplay/communications/communications_model.json), [subespacio](../../gameplay/communications/subspace_communication_contract.json), [registro](../../gameplay/ship_operations/operational_event_log/operational_event_contract.json), [visibilidad](../../gameplay/ship_operations/operational_event_log/visibility_projection_rules.json), S02/S19/S18 | Reutilizar la semántica y proyección DEF-02; no emitir hechos por TTS o texto generado. |
| Medicina, S12/S14/S15/S18, F11, LEG/S22, UD-03.06 I2/I3 | Salud/aptitud, instalaciones, formación, inventario, accesos, garantías y futura conducta autónoma; referencias de integración, no implementación acreditada. |

Contraste directo de expedientes S05 y actas, contratos transversales referenciados por expedientes; no auditoría de código CoreRPG, ni integración ya realizada. Diseño ficticio abstracto, sin doctrina, técnicas de ataque/intervención ni procedimientos clínicos reales.

## 2. Censo y alternativa organizativa

| Componente | Diseño ratificado | Delta |
|---|---:|---:|
| Naval embarcable (incluye 2 PM-E, 3 COM, 2 médicos+1 asistencia) |43|0|
| Sala de Control de Misiones (1 TC +4 T) |5|0|
| INF Mando5, Planificación2, Intervención25, Reconocimiento5, Equipamiento3, Formación2 |42|0|
| Especiales |90|0|
| Ordinarias (seis CSV 1080 filas menos24 duplicidades conocidas) |1056|0|
| Subtotal de diseño, no total Enterprise |1146|0|

Naval: 1 C/3 TC/44 T mínimos en total, no TJ/A; INF: 1 C/2 TC/10 T/29 TJ; suma especial 2 C/5 TC/54 T/29 TJ. No ascensos, identidades, grados reales ni plantilla de campaña. Sala incluida una sola vez. No exigir embarcar a todos; no convertir rango en competencia.

A (+0) recomendada: sala naval sirve de nodo de seguimiento de misiones PED autorizadas, incluidos informes INF compatibles con mandato, sin cambiar dependencia orgánica. Los dos planificadores INF conservan preparación, continuidad y enlace de su componente. PM-E sigue naval embarcable. COM automático ya aprobado. B (+1 enlace permanente INF en sala) añadiría duplicación si sólo reenvía información; si se requiere tratamiento exclusivo concurrente real, contrastar carga antes de propuesta. C (+6 rotatorios dedicados a coordinación conjunta) no justificada: una plaza permanente no equivale a cobertura efectiva, no hay frecuencia medida ni demanda continua acreditada. D (tercera sala o jefe PED) descartada por duplicación de autoridad. No se resuelve déficit creando trabajo artificial; tampoco se obliga a reducir plantilla.

## 3. Autoridad y organización efectiva

CO institucional efectivo Enterprise
- Comandante Defiant: nave, personal naval, disponibilidad, navegación, medios y ejecución naval dentro de mandato. Segundo/guardia legítimos según sucesión de su dominio. Sala bajo este comandante administrativamente, aunque recibe instrucciones de CO dentro de competencia.
- Comandante Infantería Estelar: personal INF, agrupación, disponibilidad y ejecución INF dentro del mandato. Segundo/responsables designados, no mando por rango.
- Primer Oficial: coordinación transversal, informes y órdenes delegadas dentro de ámbito; no reserva de despliegue por cargo ni mando orgánico añadido.
- Jefes ordinarios conservan ámbitos y deber de informar limitaciones. SEG conserva servicio ordinario, Medicina independencia clínica, ING seguridad técnica, GDO recursos/medios, COM canal, TAC evaluación propia; no convertirlos en personal PED.

| Acto | Decide | Participación de otros |
|---|---|---|
| Necesidad, propuesta y alternativas | No autorización todavía | Sala, ambos comandantes y dominios pertinentes elaboran desde conocimiento real. |
| Despliegue, objetivo y cambios reservados | CO efectivo conforme F04/LEG/S22 y autoridad externa válida | Ambos reciben sus obligaciones y límites; sala no aprueba. |
| Disponibilidad y ejecución naval | Comandante naval legítimo en su ámbito | INF informa manifiesto/necesidades; no puede ordenar maniobra naval por grado. |
| Disponibilidad y ejecución INF | Comandante INF legítimo en su ámbito | Naval comunica restricciones de transporte; no manda orgánicamente INF. |
| Coordinación de tareas interdependientes | Responsables acuerdan compatibilidad dentro del mandato | Si no hay acuerdo o excede alcance, elevar al CO; no jerarquía nueva. |
| Aptitud, atención, datos clínicos | Autoridad médica competente | Comandantes reciben lo pertinente, no expediente íntegro por defecto. |
| Orden, transmisión, acuse, ejecución | Autor legítimo, canal y receptor reales, Core valida | Sala transmite si autorizada, no atribuye aceptación por audio. |
| Seguridad ordinaria Enterprise | Jefatura SEG y mando competente | INF presente sólo apoya con mandato, sin desplazar patrullas/custodia. |
| Revisión y consecuencias | Core y autoridad competente según dominio | Debrief separado por ámbitos, evidencia común referenciada, garantías LEG/S22. |

No crear mando táctico universal por embarque. Restricción naval legítima de seguridad/habitabilidad afecta presencia y disponibilidad, no equivale a transferencia de mando orgánico. Autoridad clínica puede impedir declarar apta una persona, no autoriza misión por sí sola. Si dos órdenes incompatibles, conservar última obligación legítima aplicable y resolver por autoridad y reglas existentes; no elegir por dramatismo ni asumir que la orden más reciente llegó. Si cambia CO, sucesión real y revalidación de actos pendientes; no transferir por abrir panel o por ocupar MANDO.

## 4. Ciclo de misión autónoma

1. Necesidad derivada del estado real o solicitud legítima de Flota/Enterprise; no crear incidentes porque el jugador entra en sala. Sala o responsables proponen objetivo, límites, riesgos conocidos, incertidumbres, alternativas, recursos, plazo/condición pertinente y necesidad de ambos componentes.
2. Contraste previo: mando, elegibilidad, competencia, aptitud, descanso, agenda, ubicaciones, medio de traslado, capacidad, suministros, retorno, acceso, enlace, atención y origen protegido. Si falta dato material, propuesta condicionada; no autorización ejecutable basada en supuestos.
3. Decisión CO: autorizar, modificar, rechazar, aplazar o pedir información; distinguir petición de pregunta y orden. Límites y condiciones se mantienen por contrato existente, no nuevos campos definidos aquí. Una orden aceptada no garantiza salida ni resultado.
4. Asignación real por Core: personas y recursos únicos, ocupación actual, manifiesto si procede; recepción, validación y aceptación de cada destinatario independiente. En misión conjunta no partir si dependencia indispensable no se satisface; no exigir presencia de todo el componente. Revalidar si cambia aptitud, recurso o mandato.
5. Ejecución autónoma según agenda/acciones Core, conocimiento y competencia, prioridad, recursos, mandato y consecuencias. No planificador paralelo PED. El mando profesional elige acciones permitidas; el jugador no decide movimientos individuales ni recibe imagen exterior.
6. Cambios e informes: si el mundo cambia, responsables actualizan hechos conocidos y opciones. Lo reservado se eleva; lo delegado continúa. Si falta enlace, seguir sólo dentro de mandato y contingencias legítimas, sin objetivo nuevo; seguridad/recuperación según autoridad. Silencio no equivale a derrota ni éxito.
7. Resultado real, parcial/pendiente/fracasado/obtenido según dominio; observación/recepción pueden demorarse. Retorno físico, reconciliación de personas, recursos, condición y ubicación, recuperación clínica o descanso cuando corresponda; no restablecer todo por cinemática.
8. Debrief: ambos comandantes informan lo conocido, discrepancias y restricciones; sala integra referencias, no produce verdad nueva. Core conserva causa, consecuencia, estado, evidencias F11 y conocimiento de cada participante. Seguimiento normativo/administrativo conforme autoridad, sin sanción, recompensa ni ascenso automático.

Etapas descriptivas, no enum, segundo motor, guion obligatorio o frecuencia de informes. Puede existir una misión conjunta con obligaciones vinculadas o varias misiones con dependencias en contratos existentes; no imponer estructura técnica hasta integración S09/Core. Si una parte termina, la otra sólo continúa cuando mandato y condiciones lo permiten. Cancelación no revierte hechos, acuse no ejecución; orden pendiente sin consentimiento no se ejecuta por defecto.

## 5. Familias de misiones y continuidad

| Familia ficticia | Coordinación necesaria | Criterio de continuidad |
|---|---|---|
| Naval independiente, asistencia a baliza científica | Defiant y sala, INF sigue su agenda Enterprise | No desplegar INF por rutina; si surge necesidad nueva elevar al CO. |
| INF independiente en Enterprise, actividad profesional o apoyo autorizado | INF con autoridad local y SEG si procede | Naval continúa preparación/servicio; INF no sustituye seguridad. |
| Conjunta: asistencia a estación averiada | Naval facilita transporte y apoyo autorizado, INF misión abstracta propia, clínica y recursos según necesidad | Objetivos compartidos, dependencias reales; si traslado no viable no materializar personas. |
| INF fuera por medio alternativo legítimo | INF, medio/autoridad competente y sala sólo si autorización | Defiant puede permanecer alojada o cumplir otra misión compatible; no imponerla como único transporte. |
| Dos solicitudes concurrentes | CO prioriza, responsables presentan conflictos y alternativas | Reservar recursos/personas una sola vez; déficit explícito o aplazamiento. |
| Incidente interior mientras unidad fuera | SEG/CO conserva autoridad local; INF presente y elegible si autorizado | Ausentes no reaparecen; los de descanso no son reserva. |
| Contacto interrumpido, retorno parcial o retrasado | COM, comandantes, sala, atención/recursos | Último informe conocido; recuperación real y revalidación de agendas; no reinicio automático. |

Cada misión se simula por necesidad y estado, no por una secuencia cinemática prefijada. Una misión puede concluir fuera de vista y el jugador enterarse después de manera legítima. Las consecuencias pueden alterar disponibilidad de personal, recursos, obligaciones, relaciones y decisiones futuras según dominios existentes, no mediante puntuación artificial de éxito PED.

## 6. Interfaz de mando, voz y experiencia

La sala física es un lugar visitable de la Enterprise y un recurso humano, no requisito de funcionamiento de comunicaciones. Desde sala, puente, despacho u otro punto autorizado, el jugador consulta informe conocido, último contacto, limitaciones, solicitudes, estado de orden y fuente; puede hablar directamente con comandantes, pedir resumen o detalle, aprobar/modificar/rechazar si autoridad, escuchar intercambio autorizado. Si no es CO efectivo, sólo acciones y conocimiento de su puesto.

COM automático transporta comunicaciones; sala filtra pertinencia y coordina trabajo humano real, no operador por cada mensaje. La persona responsable puede estar ausente: no cortar canal por ello, no sintetizar un coordinador activo. Una petición urgente puede llegar por canal directo legítimo al mando. No todo intercambio privado es audible; voz y subtítulo autorizados, prioridad según necesidad y autoridad, no alarma teatral. Ver anexo B.

## 7. Presencia, instalaciones y preparación

Identidad/agenda/ubicación persistentes aun fuera de cámara. Sólo materializar actores 3D relevantes HOST/UE; al salir, regresar, cambiar LOD o cargar partida no clonar ni cambiar estado. La escena de salida/regreso se sincroniza con transición real; si omitida, no se pierden hechos. Defiant conserva recinto exclusivo bajo deflector, fuera del megahangar; referencias 100–110m no acreditan espacio. Sala candidata cerca de Mando o recinto PED y espacios INF propios ya previstos. No fijar cubierta, aforo, camas ni recursos por aritmética. Preparación conjunta es actividad programable: brief, coordinación y revisión de autoridad, disponibilidad y medios; entrenamiento conjunto abstracto S14/F11, no obligación nueva ni duplicación de cursos anteriores. No doble evaluación ni simulación que altera estado real. Anexo A explicita carga y concurrencia.

## 8. Integración y puerta de control

CoreRPG única autoridad sobre identidades, tiempo, órdenes, decisiones, agenda, hechos, conocimientos, recursos, salud, consecuencias y persistencia. S05 documenta organización, criterios de personal y usos. S09 resuelve misión, F04/F05 autoridad/órdenes; S02/S19 y HOST/UE proyectan datos permitidos y voz. No nuevas estructuras, campos, contratos, eventos, IDs, runtime o motores. Integración futura UD-03.06 I2/I3 sujeta a Dirección Técnica; no declarar que existen conexiones funcionales. S12/S15/S18 conservan instalaciones, objetos y acceso; F11/S14 formación; LEG/S22 garantías. Si interfaz no soporta dependencia, reportar requisito a dueño, no duplicar.

Pendientes PED-03: auditoría de 90 plazas y dos CSV con norma de suficiencia, verificación de agenda conjunta y conflictos de medios, competencia real, tránsito, relevo, aforo, alojamiento y clínica, carga efectiva sala/planificación/COM, apoyo de origen protegido, regímenes breves/prolongados y alta sostenida. Mantener déficits no resueltos, sin N-1/N-2 ni pruebas funcionales. Anexos: testigo aritmético reproducible y 36 casos/20 criterios NOT_RUN. **PED-02 entregada, no ratificada. PED-03 pendiente de dictamen y autorización específica.** No Codex/MSI, workflows, runtime, portal, otros sistemas ni fusión #288.

### Ratificación formal PED-02 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7697122394). **PED-02 RATIFICADA Y CERRADA EN DISEÑO, 8/9 fases.** HEAD auditado `8a800600ea14e58ce7f7dba75419e69b16514b07`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49273542389). A+0, 48 naval (43+5),42 INF,90 especiales,1056 ordinarias,1146 subtotal. Dos mandos hermanos, CO reserva, sala naval y COM automático; autonomía, conocimiento/voz autorizados, sin cámara o micromanejo. Aceptación de orden en modelo no concede derecho general a desobedecer órdenes legítimas. Testigo42d 1068E/168M/72R/456L,9552h INF,770 fuera/3010 dentro hipotéticos; 36 casos/20 oráculos NOT_RUN. Maestro ordena resolver coincidencia seis días de formación D1–5/D22 en PED-03. Sin suficiencia/aforo/N-1/N-2. Autorización expresa posterior habilita PED-03 MUY ALTA.
