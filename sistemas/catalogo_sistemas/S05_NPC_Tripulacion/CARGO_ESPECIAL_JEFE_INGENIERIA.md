# S05 — Jefe de Ingeniería y responsable de la división de Operaciones

**Fecha:** 11/12/2026. **Estado:** propuesta funcional remitida por el propietario para análisis de Control Maestro General. Decisiones expresas del propietario: rango obligatorio comandante y responsabilidad sobre toda Operaciones. Ficha con dictamen favorable de Control Maestro General; encaje orgánico y dependencia directa del capitán ratificados por el propietario el 11/12/2026. Interinidad con dictamen favorable; implementación pendiente. No implementado.
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).
**Base:** [dotación](./INGENIERIA_PRINCIPAL_COBERTURA_PRESENCIAL.md), [once puestos de guardia](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md), [Primer Oficial](./CARGO_ESPECIAL_PRIMER_OFICIAL.md), [Capitán](./CARGO_ESPECIAL_CAPITAN.md), [OPS](./PUESTO_02_OPS.md), [Ingeniería de puente](./PUESTO_08_INGENIERIA.md) y [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json). El puente permanece cerrado en diseño; los once destinos tienen dictamen favorable y el puesto 09 Reacción y Contención tiene mínimo teniente ratificado.

## 1. Identidad, requisitos y dotación

| Concepto | Requisito |
|---|---|
| Cargo | Jefe de Ingeniería, `chief_engineering_officer` existente |
| Rango del titular ordinario | **Comandante (`commander`), obligatorio; no mero mínimo**, conforme a la decisión del propietario |
| División / especialidad | Operaciones (`operations`) / Ingeniería (`engineering`) |
| Uniforme | Mostaza de Operaciones, tres pips dorados de comandante |
| Función dual | Jefatura técnica de Ingeniería y responsabilidad orgánica de toda la división Operaciones |
| Experiencia | Amplia, pertinente, acreditada por evidencias F11 y evaluación profesional favorable |
| Cualificaciones | Ingeniería avanzada, dirección técnica, liderazgo y organización; habilitaciones efectivas según tareas |
| Nombramiento | Destino institucional legítimo, aptitud y disponibilidad, por autoridad competente |
| Agenda | Individual, despacho propio, fuera del ciclo rotatorio 3×3 |
| Dotación | Una persona, incluida en el subtotal histórico de 67 (sala 42 + reactor 24 + jefe 1) y en las 291 plazas ratificadas de [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md); no se crea otra jefatura de división ni plaza rotatoria |
| Dependencia | Responde directamente ante el capitán como jefe de división; el Primer Oficial conserva dirección ejecutiva y coordinación general, sin ser intermediario obligatorio |

Reutilizar [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones y departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json), [catálogo de cargos](../../../mundo/lore/federation/starfleet/positions/positions.json), [evidencias F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) y formación existente. No inventar identificadores de cualificación, fechas de servicio, años mínimos, XP ni nombramientos. La jefatura no exige por sí sola habilitación de mando de nave/puente ni concede competencia profesional universal. No se designa todavía un NPC concreto: La Forge es referencia funcional, no nombramiento.

## 2. Dirección orgánica de la división de Operaciones

Decisión autoral: el Jefe de Ingeniería será también responsable de toda Operaciones en Valhalla. El catálogo vigente distingue la división `operations` de cinco departamentos integrantes; no confundir con el departamento de Gestión de Operaciones (`operations_management`) ni con el puesto rotatorio OPS.

**Encaje orgánico aprobado por el propietario (11/12/2026):** Capitán → Jefe de Ingeniería / jefe de la división de Operaciones → responsables de sus cinco departamentos. Cada departamento tendrá un responsable que dirige su servicio, informa y responde ante el jefe de Operaciones, quien responde directamente ante el capitán. El jefe de Ingeniería conserva su propia jefatura técnica; no se añade una plaza por la doble responsabilidad. El Primer Oficial coordina la nave en ejercicio de su cargo ejecutivo, no como escalón orgánico obligatorio entre el capitán y Operaciones.

| Departamento del catálogo | Alcance de dirección |
|---|---|
| Ingeniería (`engineering`) | Dirección técnica directa y jefatura de personal, sala, reactor, equipos e intervenciones |
| Gestión de Operaciones (`operations_management`) | Supervisión orgánica de preparación, personal, necesidades y coordinación; OPS conserva sus atribuciones operativas |
| Seguridad (`security`) | Supervisión orgánica y coordinación de recursos; Jefe de Seguridad conserva competencias propias |
| Táctica (`tactical`) | Supervisión orgánica, preparación y coordinación; operadores y responsables conservan funciones tácticas |
| Comunicaciones (`communications`) | Supervisión orgánica, formación, disponibilidad y coordinación; operadores conservan funciones específicas |

Esta decisión establece superioridad jerárquica orgánica real, no mera supervisión: puede impartir órdenes de servicio, fijar objetivos y exigir informes y resultados dentro de sus atribuciones, respetando las competencias propias de cada responsable. Las identidades, rangos, dotaciones y posibles acumulaciones de cargos subordinados se concretarán al desarrollar cada departamento. El detalle de sus responsables, rangos, dotaciones, relación de Control de daños/mantenimiento y servicios transversales se resolverá al estudiar cada departamento, sin prejuzgar plazas adicionales. No modificar catálogo global de Flota: regla específica de Valhalla.

**Autoridad orgánica ≠ autoridad operativa ≠ sucesión institucional.** La supervisión de personal, formación, preparación e inspecciones no otorga por sí sola dirección efectiva del puente, permiso para disparar armas, pilotar, operar consolas ajenas o anular órdenes legítimas. El Jefe de Seguridad seguirá siendo Segundo Oficial institucional y tercero en la cadena de mando si está habilitado, apto y disponible. Si ejerce legítimamente el mando de nave, el Jefe de Ingeniería respeta esa autoridad efectiva aunque sea su superior orgánico dentro de la división. OPS conserva condición de segundo de guardia, no segundo institucional. No modificar sucesión, ocho puestos, criticidad, relevos o reglas ceremoniales cerradas.

## 3. Responsabilidad técnica integral de la nave

| Área | Funciones concretas |
|---|---|
| Propulsión Warp | Supervisar núcleo/reactor, dilitio, barquillas, bobinas, estabilidad, rendimiento, márgenes y capacidad técnica segura; coordinar especialistas 06 y 08–11 |
| Propulsión de impulso | Supervisar motores, sistemas técnicos de maniobra, reactores de fusión cuando estén instalados, potencia, rendimiento y mantenimiento |
| Energía | Generación, reservas, auxiliares, red EPS y capacidad de transferencia, diagnóstico, recuperación y ejecución física de asignaciones autorizadas |
| Reparaciones | Dirigir diagnóstico, priorizar intervenciones dentro de directrices, asignar equipos competentes, estimar necesidades/tiempos y comprobar restauración |
| Mantenimiento | Planificar prevención, inspecciones, revisiones correctivas, disponibilidad de componentes y trabajos pendientes |
| Control técnico de daños | Coordinar evaluación de integridad, aislamiento autorizado, estabilización y recuperación de sistemas, junto a responsables y equipos correspondientes |
| Sistemas vitales | Soporte vital, atmósfera, presión, temperatura, gravedad, amortiguadores de inercia e integridad estructural |
| Computadora | Infraestructura, redes, redundancia, mantenimiento y recuperación técnica; no acceso universal a datos ni funciones de CoreRPG |
| Sistemas generales | Estado técnico y reparación de transportadores, replicadores, holocubiertas, turboascensores, sensores, comunicaciones, armamento y defensas instalados |
| Innovación | Estudiar mejoras, adaptaciones, configuraciones alternativas y soluciones técnicamente viables; solicitar permisos pertinentes |

El jefe responde del estado técnico de la nave independientemente de quién utiliza un sistema. No sustituye a su operador, ni a Medicina, Ciencia, Seguridad, Táctica, CONN, COMUNICACIONES ni OPS. El servicio de Control de daños/mantenimiento ya definido como crítico deberá concretarse después, sin duplicar plazas o competencias. Solo se atribuyen sistemas realmente instalados y disponibles: no inferir nuevas capacidades por lore o rango.

## 4. Responsabilidades como responsable de Operaciones

| Materia | Responsabilidad |
|---|---|
| Personal | Supervisar necesidades, destinos, cualificaciones, aptitud, disponibilidad y rendimiento; coordinar responsables |
| Guardias | Supervisar cobertura de seis turnos comunes, relevos y Servicio General, sin alterar unilateralmente 3×3 |
| Formación | Establecer prioridades de preparación y especialización, promover entrenamiento y verificar competencia |
| Disciplina | Evaluar y tramitar incidencias según normas y atribuciones; no sancionar arbitrariamente |
| Coordinación | Organizar colaboración entre departamentos, resolver dependencias y elevar conflictos |
| Inspecciones | Verificar preparación, funcionamiento, seguridad y cumplimiento profesional |
| Recursos | Evaluar necesidades de personal, herramientas, repuestos y mantenimiento, solicitar refuerzos legítimos |
| Evaluaciones | Informar de méritos, desempeño y evidencias F11; tramitar propuestas de carrera sin ascensos automáticos |
| Planificación | Preparar mantenimiento, proyectos, mejoras y necesidades futuras |
| Informes | Mantener informado al Primer Oficial y capitán, comunicar limitaciones y alternativas |

No asume todo el trabajo de los responsables subordinados. La autoridad profesional de estos y la del Primer Oficial siguen vigentes. No accede por rango a expedientes médicos, privados o clasificados sin permiso; recibe información autorizada pertinente al servicio.

## 5. Autonomía, decisiones y límites

| Decisión | Tratamiento propuesto |
|---|---|
| Organizar reparaciones ordinarias y asignar equipos técnicos | Autónoma, dentro de autoridad y recursos reales |
| Convocar responsables, inspeccionar y supervisar | Autónoma en ámbito orgánico |
| Planificar mantenimiento preventivo | Autónoma dentro de directrices y ventanas operativas autorizadas |
| Solicitar personal, herramientas, repuestos y energía | Puede solicitar y coordinar; decisión reservada según autoridad |
| Proponer mejoras y modificaciones | Puede formular propuestas justificadas |
| Limitar un sistema técnicamente inseguro | Según protecciones, procedimientos y autoridad efectiva; informar de consecuencias |
| Alterar asignaciones energéticas operativas | Coordinación con OPS; ejecución física por Ingeniería, respetando prioridades y salvaguardas |
| Cambiar misión, rumbo, política general o prioridades mayores | Capitán/MANDO/autoridad competente según alcance; jefe propone |
| Autorizar modificaciones importantes | Autoridad competente y requisitos técnicos/normativos |
| Ordenar ataques o maniobras de vuelo | No por el cargo de jefe de Ingeniería |

Se conserva el contrato de autoridad del capitán: manual, propuesta sujeta a aprobación y delegación autónoma por ámbitos. No exigir confirmación para cada intervención rutinaria ya autorizada. El jefe debe advertir de órdenes técnicamente inviables, ofrecer alternativas, expresar riesgo y comunicar restricciones sin inventar recursos ni resultados. Las protecciones de seguridad y procedimientos de emergencia se respetan; no atribuir un derecho de veto general ni anulación indiscriminada de órdenes.

## 6. Guardia de Ingeniería y relación con la jefatura

La dirección departamental permanente no obliga a asumir cada guardia. El **oficial al mando de Ingeniería 01**, teniente comandante como mínimo conforme a la ficha de guardia vigente, coordina a los otros diez profesionales en servicio. El jefe puede trabajar en despacho, inspeccionar sala/reactor, dirigir planificación o dar órdenes legítimas dentro de su autoridad sin asumir la coordinación cotidiana de la guardia.

| Situación | Responsable |
|---|---|
| Guardia ordinaria | Oficial al mando de Ingeniería |
| Reparación habitual | Profesionales cualificados y autorizados, coordinados por 01 |
| Supervisión global y planificación | Jefe de Ingeniería |
| Incidencia que requiere intervención del jefe | Dirección técnica según alcance de la intervención y autoridad vigente |
| Descanso o ausencia breve del jefe | Servicio continúa bajo 01; escalar asuntos reservados si procede |
| Crisis técnica extraordinaria | Dirección técnica claramente atribuida y comunicación con mando efectivo |

Si el jefe asume la dirección técnica de una incidencia o de la guardia, explicitar qué coordina y qué autoridad conserva 01; registrar transferencia cuando cambie la dirección efectiva, sin órdenes incompatibles, duplicación de personal o abandono de cobertura. Al devolverla, comunicar estado, pendientes y riesgos. Esto es una propuesta de coordinación técnica departamental, **no** copia automática del ceremonial del puente, no obliga a anunciar entrada del jefe ni modifica su protocolo aprobado. El jefe no ocupa una de las once plazas por estar presente.

## 7. Coordinación con el puente y mandos

| Interlocutor | Coordinación |
|---|---|
| Capitán | Estado técnico, límites, riesgos, alternativas y decisiones reservadas |
| Primer Oficial | Dirección ejecutiva, personal, planificación y preparación |
| MANDO de guardia | Informes urgentes, limitaciones y repercusión en misión |
| OPS | Prioridades, recursos y asignaciones energéticas |
| CONN | Viabilidad, márgenes y restricciones de propulsión |
| TÁCTICA | Estado técnico de defensas, armas y sistemas afectados |
| COMUNICACIONES | Disponibilidad y recuperación técnica de comunicaciones |
| SENSORES | Diagnóstico y recuperación de instrumental |
| CIENCIA | Apoyo técnico a investigaciones y propuestas autorizadas |
| INGENIERÍA del puente | Enlace y supervisión técnica continua; no reemplazar sus seis titulares rotatorios |

Mantener protocolo existente de informes y autoridad; no crear un intermediario obligatorio que retrase alertas urgentes. La jefatura orgánica no modifica el mando efectivo de puente ni sustituye los responsables operativos. En conflicto de órdenes aplicar verificación, alcance, prioridad y escalado conforme a F04/F05/S18.

## 8. Emergencias y recuperación

| Incidencia | Función del jefe |
|---|---|
| Fallo reactor Warp | Coordinar diagnóstico, estabilización y respuesta técnica; valorar alternativas |
| Pérdida de propulsión | Organizar recuperación, comunicar restricciones a puente |
| Daños de combate | Coordinar equipos, recursos y reparación técnica según prioridades |
| Soporte vital comprometido | Priorizar medidas técnicas de recuperación y colaborar con Medicina/Seguridad |
| Pérdida de energía | Evaluar capacidad, reservas y recuperación con OPS |
| Fallo informático | Coordinar restauración de infraestructura autorizada |
| Daños múltiples | Evaluar fallos encadenados, personal, prioridades, tiempos y riesgos |
| Riesgo grave de reactor | Aplicar protocolos y salvaguardas vigentes, escalar decisiones reservadas |

Ejemplo: el equipo de reactor detecta una degradación, informa a 06 y 01, 03 apoya diagnóstico. El jefe, si la gravedad lo requiere, coordina la respuesta técnica y comunica al puente márgenes y alternativas. OPS distribuye recursos autorizados, MANDO decide prioridades operativas; especialistas ejecutan trabajos reales. Verificar resultado antes de declarar recuperación. No esperar al jefe cuando la respuesta urgente esté ya autorizada. No fijar aquí procedimientos técnicos detallados, acciones irreversibles o excepciones de seguridad no existentes.

## 9. Despacho, agenda y autonomía del NPC

Agenda individual, no seis turnos ni presencia 24/7. Actividades orientativas: revisar informes y prioridades en despacho; reuniones e entrevistas; inspeccionar sala, reactor y departamentos; supervisar reparaciones relevantes en talleres y zonas de trabajo; evaluar y formar personal; asistir a reuniones de mando; investigar soluciones; comidas, descanso, aficiones, relaciones y vida privada.

Puede iniciar tareas y decisiones pertinentes sin jugador presente a partir de estado conocido, órdenes, personalidad, experiencia y necesidades reales. No generar reuniones de relleno, averías artificiales ni llamadas continuas a LLM; no fijar horarios rígidos todavía. El jefe puede permanecer en despacho mientras 01 dirige la guardia. El despacho y reactor son modelos documentados, no geometría nueva validada. La agenda y posición se mantienen al pasar de simulación lógica a representación física; no duplicar identidad, no teletransportar ni certificar ejecución de animaciones.

## 10. Improvisación e innovación

Inspiración funcional en La Forge: capacidad de proponer soluciones creativas ante problemas técnicos, configuraciones alternativas, modificaciones temporales, recuperación de componentes y mejoras de rendimiento. La calidad depende de conocimientos, inteligencia, experiencia, creatividad y personalidad en la medida en que existan en CoreRPG/INV-10, sin inventar atributos obligatorios.

Reutilizar [bucle de Ingeniería](../../gameplay/engineering/engineering_loop.json): una propuesta requiere componentes, energía, herramientas, personal, tiempo, conocimientos, límites, seguridad y autorización reales. CoreRPG valida acciones y consecuencias; puede fracasar, degradar sistemas o exigir reparación posterior. No generar soluciones milagrosas por diálogo o IA, ni instalar automáticamente capacidades inexistentes.

## 11. Ausencias e interinidad

**Propuesta para dictamen:** ante ausencia prolongada, nombramiento interino legítimo de teniente comandante cualificado, con experiencia, aptitud, disponibilidad y competencia suficientes para el alcance delegado. El rango de comandante sigue siendo obligatorio para titular ordinario. La interinidad no es promoción, nueva plaza ni nombramiento permanente. No designar automáticamente a 01 por su rango: garantizar cobertura de su puesto de guardia si fuera elegido. Separar sustitución de dirección técnica de guardia y jefatura orgánica completa; alcance, duración y permisos explícitos. Descanso, comidas y ocio no requieren interinidad automática. Si no hay candidato válido, elevar a Primer Oficial/capitán para solución autorizada.

## 12. Dotación e integración

| Adscripción | Profesionales |
|---|---:|
| Sala Ingeniería Principal | 42 |
| Reactor Warp | 24 |
| Jefe de Ingeniería | 1 |
| **Subtotal fuera del puente** | **67** |
| Ingeniería del puente (ya dentro de 48) | 6 |
| **Subtotal de especialidad identificado** | **73** |

No constituye plantilla completa de Ingeniería ni de Operaciones. No se crea un segundo jefe para la responsabilidad divisional, ayudantes, reservas ni especialistas nuevos. Mantener 11 por guardia + jefe, 66 rotatorios, 8/48 puente y seis turnos 3×3.

Reutilizar dominio Ingeniería, modelo energético, F04/F05/S18, evidencias F11, contratos de agenda/órdenes/autoridad y reglas de CoreRPG; S06/INV-10 para relaciones y conducta. Star Trek define responsabilidades específicas, CoreRPG conserva estado, identidad, permisos, decisiones, efectos y persistencia; HOST/UE representan. La ejecución física detallada de recorridos, interacción con consolas, tareas y conversaciones se desarrollará en UD-03.06 I2 conforme a planificación vigente. No se diseña aquí un motor nuevo ni se acredita implementación.

## 13. Solicitud de análisis a Control Maestro General

Validar la ficha y las decisiones expresas del propietario: **titular comandante obligatorio, jefe técnico y responsable de toda la división Operaciones**. Encaje orgánico de los cinco departamentos ratificado por el propietario; Control General emite dictamen favorable sobre autonomía, coordinación 01, responsabilidades técnicas, agenda, innovación e interinidad desde teniente comandante. Mantener sucesión del Jefe de Seguridad y atribuciones operativas de MANDO/OPS y especialistas. Pendientes: habilitaciones concretas, relación con Control de daños y mantenimiento, jefaturas subordinadas y personal adicional, geometría real de sala y reactor, integración y pruebas. No cerrar Ingeniería Principal completa ni avanzar a otro departamento sin dictamen. Sin Codex, MSI, implementación funcional, pruebas runtime ni fusión de PR.


## 14. Organización de guardia ordinaria y Control de Daños — aprobada (11/12/2026)

**Resolución del 11/12/2026:** ING-01 cerrado en diseño (36 plazas, tres binomios por guardia). ING-02 aprobado y cerrado en diseño (114 plazas SG, 108 intervención + 6 coordinación, 25 programados por franja como mínimo antes de ausencias). El oficial al mando de Ingeniería de guardia (01) y el coordinador efectivo de Control de Daños, ambos mínimo teniente comandante, son pares con dependencia directa del Jefe de Ingeniería; 01 dirige sala/reactor/ING-01 y el coordinador dirige ING-02. Coordinación horizontal; en incidentes conjuntos, dirección y prioridades explícitas por autoridad competente, sin subordinación automática ni duplicidad de órdenes. Excepción de cobertura crítica por SG fijo 24/7, sin alterar 3×3. Subtotal identificado 223 profesionales de Ingeniería, 217 fuera del puente, 43 programados simultáneos como mínimo incluyendo al ingeniero de puente, más jefe si está de servicio. No plantilla final ni capacidad efectiva certificada. Reservas, bajas, carga, geometría, medios e integración pendientes. Siguiente autorizado: ING-03.


## 15. Tercera rama: mantenimiento programado (aprobada en diseño, 11/12/2026)

**Resolución vigente (11/12/2026): ING-03 aprobado y cerrado en diseño por Control Maestro General, por delegación expresa del propietario.** 35 plazas SG (8 equipos de 4, cinco Alpha y tres Beta; 3 de dirección/planificación), responsable mínimo teniente comandante par de 01 y coordinador ING-02 bajo Jefe de Ingeniería. Subtotal identificado 258 (252 fuera del puente); no plantilla final ni capacidad efectiva certificada. ING-04 autorizado como siguiente bloque: inventariar capacidades existentes, elaborar matriz de cobertura/especialidades y justificar carencias antes de proponer plazas nuevas; +0 es válido si cobertura suficiente. No crear una cuarta rama automáticamente.


### ING-04 — ampliación aprobada: I+D tecnológica a bordo (11/12/2026)

**Decisión expresa del propietario:** incorporar a ING-04 la [orden de investigación y desarrollo tecnológico](./ING-04_ORDEN_AMPLIACION_ID_TECNOLOGICA.md). Ciencias, Ingeniería y jugador pueden originar descubrimientos y propuestas; NPC pueden innovar autónomamente según capacidades, personalidad, experiencia y evidencia. Estudiar equipo pequeño de I+D, seis perfiles como hipótesis no ratificada, SG/agenda propia, integración sin duplicidades; 258 sigue siendo subtotal aprobado. Desarrollar viabilidad, experimentación, prototipos, resultados inciertos, riesgos, recursos, informes, reconocimiento, instalación, pruebas y persistencia/reversión. **Toda mejora tecnológica operativa de la nave requiere autorización del Capitán Y del Mando de la Flota.** Diferenciar mantenimiento, investigación y despliegue. Mantener matriz de especialistas original y tres ramas ya aprobadas hasta dictamen de nueva organización. Ciencias se completará en su expediente. Si S05 presenta un diseño convincente, evaluar transferencia genérica a CoreRPG y otros videojuegos; separar mecanismos de contenido Star Trek, reutilizar contratos, no abrir nueva fase/PR CoreRPG ni implementar sin encargo posterior. ING-04 sigue en desarrollo, no avanzar ING-05 sin dictamen. No modificar dotación aprobada, turnos, código ni fusionar PR.


### Resolución vigente de Control Maestro — ING-04 (11/12/2026)

**ING-04A/B cerrados en diseño por ratificación delegada.** +0 especialistas de servicio (condicionado a ING-06/08); +6 I+D dedicada (SG/agenda propia), célula de apoyo directo al Jefe de Ingeniería sin autoridad sobre las tres ramas operativas. Subtotal identificado 264 (258 fuera del puente). Investigación, pruebas, doble autorización Capitán y Flota, persistencia y reconocimiento ratificados en diseño. Mantener instalación de reformas tecnológicas en astillero conforme a LORE-02 D/B06; excepción de adaptación menor a bordo reservada al propietario, no aprobada. Recomendación favorable de estudiar transferencia portable a CoreRPG bajo encargo específico, sin crear fase ni PR en ese repositorio. ING-05 autorizado: medios de I+D, talleres, laboratorios, bancos de pruebas compartidos y capacidades reales; distinguir trabajo a bordo de instalación en astillero. No ejecución ni certificación funcional.


### ING-05 — instalaciones, medios y repuestos: desarrollo remitido (11/12/2026)

[Ficha completa ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md). **Propuesta +0 plazas: subtotal 264 (258 fuera del puente).** Recuperadas distribución interior PR #265 e inventario de medidas 05/11; no acreditan taller/laboratorio/almacén específicos ni geometría final. Proponer un taller central (cuatro posiciones multifunción como hipótesis), área de preparación compartida, almacén técnico central, puntos técnicos y depósitos de emergencia distribuidos según sectores/rutas, área técnica en hangar, laboratorio I+D y banco aislable compartido; no construir ni fijar cotas, ubicaciones o número de depósitos aún. Clasificación J/A/L de trabajo; preservar continuidad megahangar–Ingeniería y referencias F/G, sin aprobar planos. Herramientas, reservas, condición, préstamos, traslado, consumo, devolución, reposición y exclusividad; Ingeniería define necesidad y compatibilidad, Gestión de Operaciones futura coordina suministro. Reutilizar inventario, bucle técnico, mantenimiento, requisitos de reparación, B06 y contratos existentes. Prototipos y ensayos a bordo bajo permisos, sin modificar sistemas operativos; conservar doble autorización y astillero para instalación de mejoras. Sin nuevos responsables ni almaceneros por defecto; medir carga en ING-06/07. Remitido para dictamen independiente, no autoaprobado ni iniciar ING-06. Pendientes geometría MSI/UE, capacidades de activos, concurrencia, recursos y pruebas. Sin Codex, runtime ni fusión.


### Resolución Control Maestro — ING-05 (11/12/2026)

**Resolución vigente (11/12/2026): ING-05 APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado**, tras contraste independiente S05 de §§4.1, 6.1 y 7.1. Ratificados programa funcional, cuatro posiciones de taller como hipótesis inicial (sin contar preparación/banco como plazas adicionales), custodia y acceso controlado 24/7 por puestos existentes, depósitos distribuidos por riesgo y rutas alternativas, protección de reservas y logística trazable; +0 plazas, subtotal 264 (258 fuera del puente). No implica capacidad certificada ni planos definitivos. Pendientes geometría/ubicaciones/stock, capacidades, carga, concurrencia, cualificaciones, reservas y conciliación futura de préstamo/custodia y reserva por trabajo en contratos existentes. Mantener doble autorización y astillero. No reabrir ING-01–04 ni crear almacenero permanente por defecto.

ING-06 siguiente autorizado según hoja de ruta.


### Resolución Control Maestro — ING-06 (11/12/2026)

**Resolución vigente (11/12/2026): ING-06 APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado.** Ratificada reserva funcional +24 plazas SG fijo (8 por franja Alpha/Beta/Gamma, cinco jornadas de 8 h y descansos escalonados; 5–6 programados por franja antes de ausencias), 6 tenientes comandantes dirección/coordinación, 6 tenientes propulsión/reactor, 6 tenientes energía/general/vitales y 6 tenientes júnior intervención móvil/daños. Rango mínimo y habilitación individual, no licencia universal. Bajo Jefe de Ingeniería, asignación temporal bajo autoridad de servicio de destino, sin nueva jefatura ni cuarta rama operativa. Ratificados matriz, relevos, permisos, bajas, formación, descanso, movilización extraordinaria, restricciones y escenarios. Verificados calendario, 40 personas-jornada/franja, 960 horas-persona/semana nominales y márgenes aritméticos ING-02/03. 264 +24 = **288 efectivos identificados (282 fuera del puente); 108 rotatorios +180 SG/agenda**. Mínimos nominales Alpha 60, Beta 56, Gamma 48, sin agendas individuales ni ausencias, no reserva libre ni capacidad certificada. No contar sustitutos dos veces ni sacrificar descanso por rutina. Pendientes habilitaciones, carga, geometría, medios y suficiencia ING-08 y futura QA. Mantener 3×3, jerarquía, astillero y doble autorización; sin runtime ni fusión.

ING-07 autorizado según hoja de ruta.


### ING-07 — propuesta de apoyo a la jefatura (11/12/2026)

[Expediente ING-07](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md) remitido a dictamen delegado: tres ayudantes SG/agenda propuestos, personal/guardias, coordinación técnica/departamental y despacho/agenda. No modifica titularidad, rango obligatorio, autoridad, interinidad, dependencia del capitán ni tres ramas operativas; no crea intermediario obligatorio ni segundo jefe. Incremento neto +3 condicionado a ratificación; no implementación.


### Resolución Control Maestro — ING-07 (11/12/2026)

**Resolución vigente (11/12/2026): ING-07 APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado.** +3 ayudantes de Ingeniería/jefatura divisional de Operaciones: personal/guardias/disponibilidad (teniente mínimo, Alpha), coordinación técnica/departamental (teniente mínimo, Alpha) y despacho/agenda/comunicaciones (teniente júnior mínimo, Beta); SG/agenda flexible, 5×8, descansos escalonados, 120 horas-persona/semana nominales. Ratificadas funciones, dependencia directa, autoridad limitada, transmisión de órdenes auténticas, interinidad previa, canales directos de urgencia, privacidad, suplencias y agenda. Sin nuevo segundo jefe, superioridad sobre responsables, filtro obligatorio ni secretaría nocturna permanente. En Gamma el servicio actúa mediante 01/coordinador y autoridad competente; el ayudante de personal Alpha solo revisa/prepara seguimiento cuando esté disponible, no retarda una sustitución nocturna. Verificado ejemplo de calendario, sin tres simultáneos por horario A/A/B salvo ajuste legítimo. **288 +3 = 291 efectivos identificados (285 fuera del puente); 108 rotatorios +183 SG/agenda.** Contabilizar ayudantes una sola vez en Ingeniería, no repetir en otros departamentos. Conservar mínimos nominales previos Alpha 60, Beta 56, Gamma 48 excluidas agendas individuales, no suficiencia certificada. Pendientes carga/automatización, cualificaciones, espacio y capacidad efectiva en ING-08 y QA posterior. Sin runtime, cambios de contratos ni fusión.

ING-08 autorizado según hoja de ruta.


### Resolución Control Maestro — cierre ING-08 e Ingeniería (11/12/2026)

**Resolución vigente (11/12/2026): ING-08 APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado. DEPARTAMENTO DE INGENIERÍA: 8/8 CERRADOS EN DISEÑO.** Recuento independiente por servicios, rangos mínimos y franjas conciliado: 291 efectivos (285 fuera del puente, seis ya dentro de los 48), 108 rotatorios y 183 SG/agenda; 1 comandante exacto, 20 tenientes comandantes, 69 tenientes, 65 tenientes júnior y 136 alféreces como mínimos de plazas, no rangos reales de NPC. +0 plazas ING-08. Verificadas sumas de calendario, mínimos nominales A60/B56/G48 antes de ausencias y agendas, organigrama, competencias, mapa de tareas, medios, autoridad, interfaces y trazabilidad. No suficiencia certificada ni planos definitivos; quedan pendientes habilitaciones, carga, geometría, accesibilidad, inventario/medios, capacidad efectiva, contratos, ejecución UD-03.06 I2/I3, F04/F11, HOST/UE y QA. Mantener política de astillero y doble autorización; excepción menor reservada. Se cierra diseño de Ingeniería, no Operaciones ni S05 completo ni integración. Preservar todas las resoluciones anteriores y contabilizar jefe/ayudantes y puente sin duplicidad.

Gestión de Operaciones siguiente autorizada según orden de desarrollo.
