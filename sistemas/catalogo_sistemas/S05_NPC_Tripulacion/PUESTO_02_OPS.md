# S05 — Puesto 02/08: OPS

**Fecha:** 10/12/2026. **Estado:** APROBADO en diseño por Control Maestro General, con aclaración explícita de cobertura técnica temporal; no implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base ya aprobada:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) y [MANDO](./PUESTO_01_MANDO.md). Esta ficha no modifica dichas decisiones.

## 1. Identidad, requisitos y dotación

OPS pertenece a la división de Operaciones. Es el responsable de la coordinación operativa de sistemas, recursos y necesidades de la nave, y segundo al mando habitual de la guardia. Se toma como referencia funcional a Data en TNG, adaptada a nuestra organización de ocho puestos.

| Requisito | Regla aprobada de acceso al puesto ordinario |
|---|---|
| Rango mínimo | Teniente (`lieutenant`); no es un rango único ni máximo |
| Cualificación profesional | OPS, obligatoria |
| Cualificación y habilitación complementaria | Mando temporal de puente, obligatoria |
| Asignación | Destino/puesto válido, disponibilidad, aptitud y habilitación vigente |
| Criticidad | Cobertura efectiva permanente |
| Dotación | Una plaza ordinaria por turno; seis profesionales rotatorios, incluidos en los 48 del puente |

Ambas cualificaciones son requisitos previos a la asignación ordinaria, no opciones voluntarias. La cualificación existente `command_qualified` se reutiliza conforme a su alcance y a la habilitación efectiva de mando temporal. El identificador técnico de cualificación OPS sigue pendiente de conciliación con el catálogo existente; no se inventa uno nuevo.

Ser OPS no equivale al nombramiento institucional de segundo oficial ni permite asumir MANDO por iniciativa propia. El relevo efectivo exige autoridad/designación válida verificada, aptitud, disponibilidad y cobertura de puestos críticos, conforme a [MANDO](./PUESTO_01_MANDO.md) y el [protocolo de verificación y relevo](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md).

## 2. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Segundo al mando | Asistir, asesorar y sustituir temporalmente al oficial al mando cuando proceda |
| Recursos | Coordinar su distribución entre sistemas según necesidades y prioridades autorizadas |
| Energía | Gestionar asignaciones y solicitudes energéticas dentro de capacidades y competencias |
| Sistemas internos | Supervisar disponibilidad operativa y coordinar necesidades |
| Misiones | Organizar recursos requeridos para las tareas y objetivos asignados |
| Departamentos | Coordinar necesidades y actividades simultáneas sin sustituir sus jefaturas |
| Transporte | Coordinar preparación/disponibilidad de transportadores, lanzaderas y hangares |
| Incidencias | Detectar conflictos de recursos y disponibilidad, resolver o elevar propuestas |
| Información | Mantener informado al mando efectivo de novedades y consecuencias |

OPS no es un intermediario obligatorio entre MANDO y el resto del puente. MANDO conserva la dirección, puede ordenar directamente a las estaciones y establece prioridades superiores. OPS coordina dentro de su autoridad; no adquiere autoridad universal sobre departamentos por estar en el puente.

## 3. Sistemas e información

OPS necesita información y capacidades autorizadas relativas a:

- Distribución de energía y reservas, recursos de nave y conflictos de asignación.
- Sistemas internos, disponibilidad operativa y soporte vital.
- Transportadores, lanzaderas y hangares: disponibilidad, necesidades y coordinación.
- Operaciones de misión, tareas, logística y suministros.
- Situación de los departamentos y solicitudes interconsola.

Distinguir consulta, coordinación, autorización y ejecución técnica. Supervisar o coordinar un sistema no significa tener permiso para operarlo íntegramente. Por ejemplo, OPS puede coordinar la preparación de un transportador sin ejecutar la materialización; un operador cualificado y disponible realiza la operación conforme al contrato aplicable. La presencia o ausencia de una estación localizable no concede habilitaciones automáticas. Los detalles de menús LCARS y permisos concretos quedan pendientes.

COMUNICACIONES conserva comunicaciones ordinarias internas y externas; CONN conserva pilotaje y navegación; TÁCTICA opera defensa y armamento; SENSORES detecta y sigue contactos; CIENCIA investiga e interpreta; INGENIERÍA conserva la responsabilidad técnica. OPS no duplica dichas funciones.

## 4. Frontera OPS / INGENIERÍA

| OPS — coordinación operativa | INGENIERÍA — competencia técnica |
|---|---|
| Evalúa necesidades y distribuye recursos disponibles dentro de su autoridad | Determina capacidades técnicas, limitaciones y disponibilidad real |
| Coordina asignaciones energéticas | Gestiona generación, red y sistemas técnicos |
| Aplica prioridades autorizadas; eleva cambios relevantes a MANDO | Evalúa viabilidad técnica y riesgos |
| Solicita recuperación de sistemas | Organiza diagnóstico y reparación con Ingeniería principal y mantenimiento |
| Supervisa disponibilidad operativa | Supervisa estado técnico y comunica degradaciones |

Se reutiliza el [modelo de energía](../../gameplay/ship_operations/power_allocation_model.json) y el contrato aprobado [solicitud de energía Sensores → OPS](../../gameplay/ship_operations/interconsole/sensor_to_operations_power_request.json). Este último atribuye a OPS la evaluación de prioridades globales y permite coordinar la ejecución con Ingeniería o control de energía. Sensores solicita recursos, pero no selecciona el sistema donante ni elude prioridades. OPS puede resolver total o parcialmente una solicitud, denegarla o coordinar su ejecución dentro de las reglas existentes. MANDO conserva la autoridad de modificación de prioridades cuando corresponda.

No se inventa energía, capacidad ni efectos; respetar límites físicos, reservas, fallos, costes y condiciones de asignación. No se fija aquí una nueva arquitectura de control de energía ni se anticipan las funciones detalladas de Ingeniería.

## 5. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo OPS y conocer estado operativo |
| Inicio | Comprobar recursos, solicitudes pendientes, limitaciones, prioridades e incidencias |
| Durante | Supervisar necesidades operativas y disponibilidad |
| Durante | Resolver solicitudes de recursos dentro de competencias |
| Durante | Coordinar actividades entre estaciones y departamentos |
| Según necesidad | Informar y asesorar al mando efectivo |
| Incidencias | Evaluar alternativas, aplicar medidas autorizadas y escalar conflictos |
| Final | Transmitir decisiones, asignaciones vigentes, solicitudes pendientes y novedades al relevo |

El NPC actúa ante necesidades reales sin depender del jugador ni generar tareas artificiales. Se reutilizan agendas, relevos, órdenes e iniciativa; no se define un segundo motor de decisiones.

## 6. Decisiones autónomas y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Resolver conflictos rutinarios de recursos | OPS dentro de prioridades y límites vigentes |
| Conceder energía adicional dentro de límites autorizados | OPS, según capacidad y contratos existentes |
| Solicitar información o apoyo técnico | OPS dentro de sus competencias |
| Coordinar preparación de transportadores y otros servicios | OPS, sin atribuirse ejecución técnica no habilitada |
| Reorganizar recursos ordinarios de una misión | OPS dentro de órdenes y prioridades |
| Proponer cambios importantes de prioridad | OPS; eleva la decisión al mando competente |
| Comprometer recursos críticos fuera de límites autorizados | MANDO si dispone de autoridad; escalar si no |
| Cambiar sustancialmente la misión | Autoridad de mando competente |

OPS recibe las órdenes de MANDO y las transmite o coordina cuando su asignación lo autoriza. Puede emitir instrucciones operativas y solicitudes dentro de su competencia; no puede sustituir arbitrariamente el criterio profesional de otros responsables, alterar prioridades protegidas, ordenar acciones incompatibles con capacidad/seguridad ni atribuirse mando de la nave. Cuando asume MANDO válidamente ejerce la autoridad temporal correspondiente, no la autoridad ilimitada del capitán.

## 7. Emergencias y combate

Caso ilustrativo: daños reducen la capacidad energética.

1. Recibe información técnica de Ingeniería.
2. Evalúa necesidades y prioridades de sistemas y departamentos.
3. Identifica recursos disponibles, restricciones y conflictos.
4. Resuelve lo permitido y presenta alternativas a MANDO para decisiones fuera de su competencia.
5. Coordina redistribuciones autorizadas y su ejecución técnica con Ingeniería/control de energía.
6. Informa a Táctica y demás estaciones/departamentos afectados.
7. Reevalúa según el estado efectivo y el resultado de las medidas.

La respuesta debe ajustarse a la situación conocida, experiencia, competencia y órdenes, sin guion obligatorio. CoreRPG valida los cambios efectivos, causas y consecuencias. No se define el sistema de combate ni se certifican capacidades no implementadas.

## 8. Coordinación con estaciones y departamentos

| Estación | Relación con OPS |
|---|---|
| MANDO | Asesoramiento, necesidades y ejecución de prioridades |
| CONN | Recursos para navegación y maniobras |
| TÁCTICA | Necesidades energéticas y operativas de defensa |
| COMUNICACIONES | Recursos para transmisiones; no duplicar operación de canales |
| SENSORES | Solicitudes de recursos para exploración, detección y seguimiento |
| CIENCIA | Recursos para análisis e investigación |
| INGENIERÍA | Capacidad y restricciones técnicas; coordinación de asignaciones y recuperación |

Coordina con responsables de Ingeniería principal, Seguridad, Enfermería, Ciencias y Control de daños/mantenimiento, y con servicios localizables de transportadores, comunicaciones adicionales y logística. No se dimensionan ni rediseñan esos departamentos aquí.

## 9. Formación

Requisitos ya aprobados: mínimo teniente, cualificación profesional OPS y cualificación/habilitación de mando temporal. Formación funcional propuesta: gestión de recursos, distribución energética, conocimiento general de sistemas de nave, coordinación departamental, protocolos de emergencia y dirección de personal. La formación no convierte al oficial en especialista de cualquier consola. Se registran cualificaciones reales, no habilitaciones inferidas por rango.

## 10. Sustituciones y cuestión pendiente de dictamen

OPS es crítico permanentemente. Para una ausencia ordinaria o cuando su titular deba asumir MANDO, se busca cobertura efectiva de OPS antes de abandonar la estación:

1. CIENCIA, si dispone de habilitación OPS real, está disponible y su estación puede liberarse.
2. INGENIERÍA, si está habilitada y disponible y su estación puede liberarse.
3. Otro profesional cualificado y autorizado disponible, incluido Servicio General.

Nunca se deja sin cobertura otro puesto crítico, incluida criticidad contextual. Se respetan desplazamiento, transferencia efectiva, identidad y adscripción al turno. El sustituto no ocupa simultáneamente dos puestos incompatibles. Al regreso se restablecen las asignaciones mediante relevo. Si no hay sustituto apto se comunica la carencia y se aplica la política aprobada; no se inventan personas.

**Resolución del Control Maestro General (10/12/2026):** se distingue de forma expresa **titular ordinario del puesto OPS** de **operador de relevo técnico temporal de su consola**. Para ser *oficial titular de OPS* siguen siendo obligatorios, sin excepciones ordinarias, el rango mínimo de teniente, la cualificación profesional OPS y la habilitación de mando temporal. Un tripulante de CIENCIA, INGENIERÍA u otra procedencia **solo puede operar temporalmente los controles de OPS** si dispone de la habilitación específica real de consola OPS, está apto y disponible, existe autorización y relevo efectivo, y actúa dentro de permisos técnicos limitados. **No pasa a ocupar el cargo de oficial titular de OPS ni se convierte en segundo al mando** por esta sustitución. Si además está nombrado formalmente como titular de OPS, debe cumplir íntegramente los tres requisitos. Cuando el titular OPS asume MANDO, se convierte en el mando efectivo por el procedimiento autorizado; la segunda autoridad de guardia no se transmite automáticamente al técnico que cubre OPS. Si se necesita otro sustituto de MANDO, se designará expresamente a una persona distinta con cualificación y autoridad válidas según la cadena de sucesión. No se inventan nombramientos, permisos ni duplicaciones.

### Dos tipos de ausencia: breve y prolongada (resolución 10/12/2026)

- **Breve, por minutos:** si MANDO está momentáneamente en el aseo del puente, OPS cualificado ejerce MANDO por ese intervalo y CIENCIA u otro oficial apto cubre técnicamente OPS. **No se nombra un nuevo segundo al mando por ocupar durante minutos la consola de OPS.** El titular de OPS que ejerce MANDO permanece disponible hasta que regrese el mando original; no abandona al mismo tiempo su responsabilidad por una ausencia voluntaria.
- **Prolongada, resto de guardia:** si un oficial debe retirarse por enfermedad o incapacidad para terminar, **no se planifica sostener seis horas una cadena improvisada dentro de las ocho estaciones**. Requerir refuerzo efectivo de Servicios Generales u otra dotación disponible: sustituir al titular MANDO, o asignar el titular OPS a MANDO y cubrir OPS durante las horas restantes con un oficial de OPS plenamente cualificado. Cuando procede, el primer encadenamiento de minutos sirve solo como puente hasta el relevo. Si enferma directamente el titular OPS, se solicita sustituto OPS de continuidad.
- **Si la baja del titular se prolonga a su siguiente guardia del 3×3:** solicitar una cobertura cualificada para cada nueva guardia efectivamente programada mientras no haya alta. Puede intervenir el mismo sustituto o uno diferente, siempre respetando descansos; la solución técnica interior de minutos no se convierte en suplencia indefinida. En saliente/libres no hay guardia que sustituir.
- El profesional que solo maneja técnicamente la consola OPS **no obtiene condición de titular OPS ni autoridad de segundo al mando**; la sustitución prolongada de titular requiere los requisitos ordinarios ya aprobados. No inventar tiempos fijos, personal, autorizaciones ni disponibilidad. Si la baja se agrava, atender urgencia y aplicar contingencia autorizada.
- Regla principal: [modalidades de cobertura aprobadas](./DOTACION_PUENTE_Y_CRITICIDAD.md#4-bis-dos-modalidades-de-cobertura-de-ausencias--decisión-autoral-definitiva-10122026).

## 11. Reutilización y revisión

Referencias: [modelo de estaciones](../../gameplay/ship_operations/bridge_station_model.json), [familia funcional operaciones](../../gameplay/ship_operations/consoles/operations/README.md), contratos de energía y solicitudes interconsola citados, [autoridad F04](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md), [protocolo de informes](../../gameplay/chain_of_command/bridge_watch_reporting_protocol_v0.1.md), F05 órdenes e iniciativa, F11 rango/carrera y protocolo de verificación de autoridad. El modelo genérico de estaciones puede mencionar comunicaciones y sensores en OPS; para esta nave prevalece la propiedad funcional específica aprobada: no duplicar la operación ordinaria de esas estaciones.

Star Trek define las funciones, requisitos, reglas de servicio y prioridades específicas. CoreRPG gestiona identidad, cualificaciones, autoridad, asignaciones, decisiones, recursos/estado autoritativo, efectos y persistencia genéricos; HOST y UE representan el resultado. No se añade motor propio de agenda, mando ni energía.

**Dictamen del Control Maestro General:** OPS 02/08 aprobado en diseño (funciones, energía/recursos, autonomía, relación con Ingeniería y sustitución técnica temporal). Se mantiene íntegro el criterio obligatorio de acceso al puesto titular. **Siguiente puesto autorizado: CONN 03/08**, a estudiar y revisar de manera independiente. Pendientes consumo runtime, cualificaciones/mapeo técnico y verificaciones funcionales; sin Codex ni cambios de CoreRPG.
