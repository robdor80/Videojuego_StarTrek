# S05.EXT-01 — Escalas profesionales, carrera y autoridad
**DEC-09 · Consolidación documental · 28/12/2026 · PR #348.** DEC-01–08 aprobadas por el propietario; entrega de diseño para auditoría REV-01. Pendiente de dictamen independiente y ratificación de Control Maestro. No constituye certificación, fusiones, implementación ni autorización de EXT-02.

## 1. Marco, alcance y precedencia
Vinculantes: [acta EXT-00](https://github.com/robdor80/Videojuego_StarTrek/pull/348#issuecomment-8099785526), [hoja de ruta](./HOJA_RUTA_EXTENSION_SUBOFICIALES_ACADEMIA.md), [matriz de trazabilidad](./S05_EXT_MATRIZ_TRAZABILIDAD.md), [PGAD](../../../proyecto/docs/PROTOCOLO_GENERAL_AUDITORIA_DOT.md), S04 consolidado y S22. Las escalas nuevas complementan a la oficial, no la sustituyen. Se mantienen los requisitos de rango, puesto, mando, habilitación y carrera de las plazas ratificadas. La referencia AG-02 sigue siendo 1.282 militares (1.192 + 90 PED), no es techo ni nuevo objetivo. No se asignan identidades ni recuentos por escala en esta fase. Guinan sigue siendo la única excepción civil.

CoreRPG decide y persiste el estado real, identidad, tiempo, decisiones, efectos y consecuencias. HOST general integra contratos universales y no conoce por defecto nomenclaturas STL; STL/UE presenta e interactúa sin crear por sí solo estado autoritativo. STL define los requisitos específicos. Toda implementación requiere conciliar los contratos existentes, versiones, migraciones y pruebas; no se cambia código, esquema, guardado, pin ni universo dinámico en esta entrega.

## 2. DEC-01/02 — Escalas y grados
| Escala | Identificador conceptual de diseño | Denominación |
|---|---|---|
| Tropa | E-1 | Tripulante de tercera |
| Tropa | E-2 | Tripulante de segunda |
| Tropa | E-3 | Tripulante de primera |
| Suboficiales | E-4 | Suboficial de tercera |
| Suboficiales | E-5 | Suboficial de segunda |
| Suboficiales | E-6 | Suboficial de primera |
| Suboficiales | E-7 | Suboficial jefe |
| Suboficiales | E-8 | Suboficial jefe superior |
| Suboficiales | E-9 | Suboficial jefe maestro |

E-1 a E-9 constituyen una secuencia ordenada de grados no comisionados, con dos escalas profesionales distintas, coherente con los tracks existentes enlisted (tropa) y non_commissioned (suboficiales). Los identificadores son etiquetas documentales, p. ej. enlisted:E-1 y non_commissioned:E-4, no códigos de serialización ni valores numéricos F11. La escala oficial y sus identificadores históricos (ensign a fleet_admiral, incluido fleet_captain conforme a su tratamiento excepcional) quedan íntegros; cadete/alumno no es grado profesional equivalente. La precedencia formal de oficiales sobre suboficiales y tropa no confiere todas las atribuciones a cualquier oficial. Rango, autoridad, competencia, antigüedad y destino son datos diferentes; no deducir uno de otro ni comparar números de escalas como enteros.

### Compatibilidad obligatoria
[F11 P05-A02-00](../../../proyecto/docs/roadmap/master/fases/F11/F11-P05-A02-00_CONTRATO_IDENTIDAD_RANGOS_AUTORIDAD_2026-11-11.md) y [ranks vigente](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json) tienen alcance contractual existente; conservar códigos oficiales F11 1101–1106 y reglas/políticas oficiales tal como están. F11 crea la identidad profesional de 128 bits en comisión/migración según su contrato vigente; extender a la entrada no comisionada exige diseño versionado posterior y reconciliación, con una sola identidad de carrera a través de cambios de escala y conservación del historial; no reinterpretar los valores legados 0/1/8/10 ni aplicar por analogía las promociones oficiales. E-1 a E-9 no son ya valores admitidos por HOST/CoreRPG. El perfil actual no se reescribe. Toda futura modificación tendrá aceptación y plan de interoperabilidad separado.

## 3. DEC-03 — Uniformidad
Mismo uniforme reglamentario para las tres categorías; color departamental según pertenencia reglada, no según categoría. Galones distintos que permitan distinguir escala y grado sin confundirlos con insignias de oficial. **El diseño visual concreto de los galones queda reservado al autor**, sin fijar geometría, número de barras, material ni posición. Las propuestas gráficas previas no son requisito. La interfaz puede comunicar el rango por texto mientras se decide su representación visual. No cambiar assets ni uniformes existentes aquí.

## 4. DEC-04 — Formación de acceso
| Centro | Duración | Formación | Salida profesional |
|---|---:|---|---|
| Escuela de Tripulantes | 1 año | 3 meses básica; 6 técnica; 3 prácticas | E-1 al completar los requisitos y primera incorporación |
| Escuela de Suboficiales | 2 años | 6 meses militar, jurídica y organizativa; 12 especialización avanzada; 3 liderazgo de equipo e instrucción; 3 prácticas | E-4 al completar los requisitos |
| Academia de oficiales | 4 años ordinarios | Itinerario oficial vigente CL-06/F10; vía de promoción interna según DEC-06 | Alférez conforme al régimen aplicable |

Acceso directo a Escuela de Suboficiales desde población civil elegible o promoción interna desde tropa; se permiten convalidaciones acreditadas, no automáticas. Distinguir acceso, alumno/candidato, formación, aptitud, graduación, reconocimiento del grado, habilitación y destino. No asignar rango E-1/E-4 por mera matrícula; un profesional que estudia mantiene su identidad e historial, con situación administrativa resuelta según su expediente, sin duplicar plazas. Selección conforme a requisitos académicos, médicos, aptitud y normativa de cada vía; no se fija nota, cupo ni edad nueva. Centros pueden compartir instalaciones, docentes y actividades con asignaciones reales, sin triple cómputo ni capacidad infinita. EXT-04 definirá organización, convivencia, carga de docentes, horarios y recursos; EXT-05 continuidad de NPC. La interacción eventual de Rise con sus alumnos e instructores será causal.

No se reabre CL-06: para Rise se conserva Academia 2383–2387, cuatro años, tutorial aproximado de 30 minutos, graduación/Alférez/Enterprise garantizados incluso si obtiene 0; la formación previa o nota no otorga por sí misma licencias ni destinos especializados. No convertir estas garantías de Rise en garantías universales de alumnos NPC. No sustituir Academy Life (20 pasos) ni el expediente/contratos existentes.

## 5. DEC-05 — Ascensos de tropa y suboficiales
| Tránsito | Tiempo mínimo en grado | Mínimo acumulado desde entrada en su escala |
|---|---:|---:|
| E-1 → E-2 | 2 años | 2 |
| E-2 → E-3 | 3 años | 5 |
| E-4 → E-5 | 3 años | 3 |
| E-5 → E-6 | 4 años | 7 |
| E-6 → E-7 | 4 años | 11 |
| E-7 → E-8 | 5 años | 16 |
| E-8 → E-9 | 5 años | 21 |

El reloj de servicio en cada grado comienza con su adquisición efectiva, no al ingresar en la escuela. Los mínimos son elegibilidad, no promesa de ascenso. Se exigen conjuntamente: (1) tiempo, (2) evaluaciones de desempeño, (3) capacitación/cualificaciones exigibles, (4) méritos y experiencia acreditados, (5) situación disciplinaria compatible conforme a S22, (6) plazas de ascenso autorizadas. La decisión formal de autoridad competente produce evento persistente con fecha, grado anterior/nuevo y fundamento; los detalles del órgano y procedimiento versionado se conciliarán con F11 y S22 en EXT-06. No promocionar por tiempo transcurrido, relación personal, genialidad ni disponibilidad ficticia. E-9 es el grado máximo y prestigioso de esta escala, no un rango oficial. E-3→E-4 es acceso/formación de otra categoría, no ascenso automático; se aplica DEC-04. La plaza de ascenso autorizada y el destino efectivo no son lo mismo; no inventar vacantes para conceder ascensos. 
Carrera de oficiales preexistente intacta. Las evaluaciones y sanciones no producen por sí mismas cambios retroactivos de rango; seguir autoridad y procedimiento legítimos. Los tiempos se computan en tiempo de mundo autoritativo, no tiempo real del jugador, y cualquier efecto de bajas/excedencias o interrupciones depende del régimen aplicable sin inventar reglas aquí.

## 6. DEC-06 — Promoción interna a oficiales
Tanto tropa como suboficiales pueden acceder directamente a la oficialidad (sin obligación de ascender antes a E-4): mínimo 4 años de servicio activo, titulación académica exigida, evaluación favorable, situación disciplinaria compatible, selección y aptitud. Ningún requisito inventado de edad; conservar los aplicables S04 y del acceso ordinario. La academia ordinaria dura cuatro años; la vía de promoción autorizada dura entre dos y cuatro según convalidaciones reales, sin exención automática de materias de mando, legislación, estrategia y responsabilidad. Formación y evaluación pendientes no se sustituyen por antigüedad. Al graduarse obtiene Alférez, no rango de oficial superior por haber sido E-9. Mantener la misma identidad, competencias previamente adquiridas que sigan vigentes, hechos conocidos, méritos, experiencia e historial. No coexistencia de dos carreras/titulares ficticios ni borrado de la trayectoria previa.

El acto de cambio de escala y el destino posterior son eventos distintos, con plaza real y habilitación. El candidato conserva historial y situación legítima mientras estudia; la vacante anterior, relevo y situación efectiva se resolverán en EXT-02/06. No se crea una plaza durante la transición por conveniencia ni se adjudican puesto superior o licencia de mando en función del grado anterior. No modifica la ruta de Rise, que es cadete de oficialidad según S04/CL-06, no tropa ni suboficial.

## 7. DEC-07 — Autoridad y transmisión de conocimiento
Tres dimensiones complementarias: **jerárquica** (precedencia por escala y rango, límites normativos), **orgánica** (responsabilidad real del puesto, dependencia y área), **técnica/operativa** (tarea, cualificación, turno, orden y competencia otorgada). El oficial conserva la responsabilidad de mando; un suboficial acreditado puede ser responsable técnico, organizar a su equipo, instruir y supervisar a un oficial novel y evaluar su desempeño dentro de su cometido. Puede reportar errores y detener una operación insegura dentro de su ámbito y por procedimiento, sin asumir mando de nave, sancionar por iniciativa propia o conceder una licencia que no le compete. La interrupción tiene causa, aviso/escalado y responsable de resolución. El oficial no puede invocar su grado para eludir una cualificación, seguridad o norma; el suboficial no puede invertir jerarquía fuera de la tarea. La tropa puede instruir o coordinar en competencias que tenga acreditadas y asignadas, sin extender ese acto a mando institucional. En mando de guardia y emergencia rigen los relevos y competencias preexistentes, no excepciones inferidas de este documento. S22 conserva investigación, garantías y autoridad disciplinaria.

### Modelo de aprendizaje de Rise: el jugador decide qué, Rise ejecuta el cómo
El jugador controla intenciones y decisiones del personaje, no adquiere personalmente una profesión técnica. Elige aceptar una instrucción, dialogar, asistir a una práctica o realizar una tarea estando en condiciones de hacerlo. Rise realiza por sí mismo el procedimiento interno usando sus aptitudes y conocimientos (incluidas las capacidades S04), el contexto y la ayuda realmente disponible. La representación UE puede mostrar pasos de Rise, charla breve del instructor, actividad, resultado y progreso. No se requiere que el humano memorice procedimientos técnicos, aprenda a manejar físicamente consolas, supere minijuegos técnicos obligatorios ni responda exámenes de ingeniería en lugar de Rise. Esta regla no elimina el tutorial interactivo ni las evaluaciones de CL-06 ya aprobadas. Tampoco sustituye decisiones de mando, sociales o tácticas que sí correspondan al jugador.

Flujo conceptual (no API ni implementación):
1. Una intención válida o actividad tutelada se acepta según servicio, horario, lugar, seguridad y disponibilidad. Identificar instructor competente y autorización aplicable. La relación puede ser profesional ordinaria, no intimidad impuesta.
2. Rise observa, recibe explicación, practica y aplica lo aprendido; NPC instructor trabaja/supervisa con sus competencias y tiempo real del mundo. Evaluación de desempeño de Rise, no del humano; considerar experiencia previa, capacidades, calidad de instrucción, condiciones y esfuerzo. No se genera aprendizaje de presencia pasiva sin actividad causal; no confundir conocimiento con memoria del mundo.
3. CoreRPG resolverá y registrará efectos válidos, adquisición/progreso de conocimiento o destreza, evaluación, práctica acreditada e incidencias mediante mecanismos reutilizados y contratos futuros. Habilitación es un acto separado de autoridad acreditadora; una clase no otorga un certificado ni un ascenso. Si faltan instructor, medios, tiempo o autorización se replanifica, pospone, limita a simulación lícita o deniega según el caso. No sumar simultáneamente tiempo de guardia y de instrucción incompatible. Una sesión suspendida no se acredita como completada.
4. Si el humano elige después, p. ej., «Transportar equipo», Rise actúa sobre la consola: comprueba condiciones, configura el equipo y ejecuta el procedimiento autónomamente. La resolución está condicionada a competencias, medios, órdenes y permisos; puede completarse, fallar o denegarse. No se presenta al humano un examen de cómo calibrar un transportador. Su formación previa debe tener efecto causal verificable, no un diálogo decorativo. Los conocimientos y cualificaciones no aparecen mágicamente por selección de diálogo. 
5. Historial y aprendizaje persisten; la información sobre NPC que Rise realmente conozca puede alimentar su Cuaderno Personal mediante S06, no se vuelca información privilegiada ni se actualizan expedientes automáticamente por los cambios del mundo. CORE y HOST general no incorporan terminología STL a sus protocolos universales.

### Conciliación con mentoría vigente
El [modelo actual](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json) contempla que tenientes y oficiales superiores puedan llegar a mentorizar a oficiales jóvenes cuando el puesto y cualificación lo permitan; no declara habilitada la mentoría por suboficiales. No se edita ni se considera que ya los admita. Reutilizar su ciclo de cualificación (teoría, simulación, práctica supervisada, evidencia operativa, evaluación, cualificación y suspensión/revocación) y su relación de mentoría con alcance, plazo y observaciones; no crear un sistema de XP paralelo. EXT-03 deberá distinguir mentoría profesional/técnica acreditada de las responsabilidades del mentor oficial, supervisor, evaluador y autoridad de cualificación; comprobar selección, asignación, alcance, disponibilidad, experiencia, resultados, recursos y causalidad. Un mentor técnico no sustituye al oficial habilitado cuando la licencia, mando o contrato exija este último. No imponer mentor universal ni destino exclusivamente tutelado por una nota baja; garantizar servicio ordinario real y habilitación donde proceda, con supervisión cuando esté exigida. Mantener la garantía de incorporación de Rise (Mando, CONN o RC según las condiciones vigentes), incluso nota 0 y sin una vacante ficticia. Los 15 mínimos de Alférez no equivalen a 15 ofertas indiscriminadas, ni licencia. Esta obligación pasa a EXT-02/06 sin cambiar las tablas actuales.

## 8. DEC-08 — Especialidades, perfiles y destinos
Separar: identidad persistente; escala y rango; división/rama y departamento; especialidad; certificaciones y vigencia; puesto/adscripción y titularidad; orden de destino; guardia/disponibilidad/presencia; tareas autorizadas; autoridad funcional; experiencia. Una especialidad no es un rango ni una plaza, un NPC puede acreditar varias, pero no prestar dos servicios incompatibles a la vez. La cualificación puede adquirirse, mantenerse, suspenderse o revisarse según el contrato y norma aplicables. No dar licencias generales por rango.

Ejemplos de aplicación (no nuevas plazas ni unidades): mantenimiento e ingeniería, operación de transportadores, logística y abastecimiento, seguridad, ciencia y sanidad/apoyo clínico, operaciones y comunicaciones; funciones técnicas de GDO y demás departamentos donde las atribuciones y condiciones existentes lo permitan. Un especialista de tropa/suboficial puede desempeñar trabajo real sin ser oficial comisionado; en clínica, mando, seguridad y otros ámbitos regulados se exige autorización específica. En todos los casos preservar los mínimos y los perfiles establecidos para puestos concretos. Los departamentos mantienen sus jefaturas.

| Función | Acceso de diseño condicionado |
|---|---|
| Capitán, primer oficial, jefatura institucional departamental, guardia del puente con autoridad de mando | Oficiales habilitados y conforme a los mínimos vigentes. |
| Jefatura técnica de instalación, equipo de mantenimiento u operación | Oficiales o suboficiales acreditados, si el puesto y régimen lo permiten. |
| Instructor, operador, especialista o apoyo | Cualquiera de las escalas cuando su perfil, certificación y plaza lo permitan; no implica mando ni licencia. |
| Destinos específicos de élite / especiales | Solo si su norma propia admite categoría y grado; nunca por mera especialidad. |

Destinos potenciales de NPC: naves, estaciones, instalaciones, centros de formación, astilleros, investigación y especialidades autorizadas. Asignación por necesidades reales, plaza, habilitación, expediente y preferencias cuando sean compatibles con el servicio, sin garantizar carrera idéntica en cada partida. Un destino no es teleportación: cambio autorizado, historial, presencia, traslados y cobertura de origen/destino conciliarán F11, S05, S06 y UD. No hay colocación automática por egreso fuera de las garantías expresas de Rise. 
**Excepciones y restricciones vinculantes:** la [Defiant y Sala de Control](./DEF_DIRECTRIZ_SELECCION_PERSONAL_ELITE.md) conservan sus 48 plazas (43 embarcables + 5 sala), grado mínimo absoluto Teniente y selección de élite; no destinar allí tropa, suboficiales o oficiales por debajo del mínimo, ni reducir requisitos. Las plazas de Infantería/PED conservan sus criterios propios, sin generalizar excepciones; Rise no tiene destino jugable Defiant ni Infantería (visita/observación según reglas vigentes). Guinan única civil; Beverly Crusher nunca físicamente en la Enterprise. No alterar los puestos, relevos, jefaturas ni distribución del puente ratificados. Primer oficial elegible desde las tres ramas, sujeto a requisitos, adscrito a Mando al nombramiento, titularidad única (EXT-06). 

## 9. DEC-09 — Cierre de la entrega, puertas y criterios
Decisiones DEC-01–08 incorporadas. La matriz enlazada asigna reservas de EXT-00, obligaciones S04 y condiciones de continuidad. No se adoptan nuevas decisiones autorales. Se conserva el censo histórico, sin nuevas plazas, cambios de grado o personas; no se ratifica el antiguo perfil de 20 civiles. El número adicional se estudiará por carga, especialidad, habilitación, simultaneidad, turnos, medios, cobertura N-1/N-2, formación y habitabilidad en EXT-02. El expediente incorpora los siguientes casos de aceptación de diseño (razonados, no ejecutados):
| Caso | Resultado requerido para implementación futura |
|---|---|
| E-6 con competencia transportadores frente a alférez sin licencia | Puede instruir y ejercer autoridad técnica asignada; el alférez no hereda licencia por rango; jerarquía y S22 intactos. |
| Rise acepta formación; el jugador no sabe operar una consola | Rise practica y aplica de forma autónoma; evidencia causal y persistente, sin prueba técnica del humano. |
| Instructor ausente, simulador ocupado, sesión interrumpida | No se acredita práctica inexistente; relevo válido o replanificación con tiempo real y sin duplicidad. |
| Rise aprendido frente a no aprendido, manteniendo el resto de condiciones | Efectos coherentes con las capacidades S04, el conocimiento y las autorizaciones; no éxito fijo ni prohibitivo artificial. Guardar/reabrir y preservar hechos. |
| E-3 con muchos años / E-6 con mínimo cumplido sin plaza | No ascenso automático. Acceso a suboficiales/formación/selección o espera según reglas. |
| E-9 accede a oficialidad | Tras requisitos y graduación, Alférez; misma identidad, historia y títulos legítimos, no dos puestos. |
| Especialista E-8 solicita Defiant | No admisible por grado, no excepción de mérito. |
| Rise obtiene 0 en Academia | Alférez/Enterprise garantizados, destino ordinario legítimo; no licencia inventada; aplicar S04 y CL-06. |
| NPC multiespecialista cubre dos turnos simultáneos | Rechazar doble presencia/cobertura; reorganizar según disponibilidad. |
| Cambio de puesto de NPC desconocido por Rise | El estado real cambia; Cuaderno no se actualiza sin conocimiento causal. |
| Códigos, perfiles y promociones oficiales preexistentes | Regresión sin reinterpretación; cambios futuros versionados y auditados. |

### Condición expresa del propietario sobre aprendizaje
El diseño de autonomía es aprobado como propuesta, **su funcionamiento no se dará por aceptado hasta verlo en acción**. Exigir demostración funcional futura en MSI: misma operación con y sin formación de Rise (controlando estado/aptitud/permiso), instrucción real, evidencia de actividad, efectos de aprendizaje, acción con interfaz simplificada, fallos/denegaciones legítimos y persistencia tras guardar/reabrir. Comprobar que el humano no ejecuta el procedimiento técnico ni adquiere la competencia en lugar de Rise. Estado actual: NOT_RUN; no se afirma que la funcionalidad exista. El detalle de la integración se delimitará por contratos con CoreRPG/HOST/STL; no extender UD-03.06 ni introducir un subsistema de aprendizaje paralelo.

### Puerta de EXT-01
Auditoría Data REV-01 conforme PGAD: taxonomía y rangos intactos, cronologías, accesos, autoridad, mentoría y carrera, requisitos S04/EXT-00 y compatibilidad real de los contratos; trazabilidad, cambios solo documentales, límites de Defiant/S22 y preservación de la base AG-02. No iniciar EXT-02 ni fusionar hasta acta de Control Maestro; las integraciones, pruebas físicas, galones concretos y deltas de dotación siguen pendientes conforme a sus responsables.
