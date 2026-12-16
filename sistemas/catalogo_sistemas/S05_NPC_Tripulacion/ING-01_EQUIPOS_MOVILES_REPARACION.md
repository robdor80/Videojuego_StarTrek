# S05 — ING-01: equipos móviles de reparación e intervención

**Fecha:** 11/12/2026. **Estado:** dotación de tres binomios (6 por guardia, 36 plazas adicionales) y alcance ordinario aprobados expresamente por el propietario; dictamen favorable de Control Maestro General registrado el 11/12/2026; cerrado en diseño. No implementado.
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Valhalla).
**Base:** [hoja de ruta](./HOJA_RUTA_INGENIERIA_ING01_ING08.md), [orden Operaciones](./ORDEN_DESARROLLO_DEPARTAMENTOS_OPERACIONES_2026-12-11.md), [once puestos de guardia](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md), [Jefe de Ingeniería](./CARGO_ESPECIAL_JEFE_INGENIERIA.md), [turnos](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md). No reabrir dotación 7+4 y jefe ni los seis ingenieros de puente.

## 1. Objetivo y alcance

Proporcionar capacidad técnica presencial distribuida por la nave, además de supervisión de sala y reactor: acudir a una avería, inspeccionar, diagnosticar en el lugar, ejecutar mantenimiento y reparaciones autorizadas, comprobar y comunicar resultados. Los equipos existen y trabajan aunque el jugador no los vea; no son NPC decorativos ni aparecen por entrar el jugador en una cubierta.

Distinguir monitorización central, intervención física, mantenimiento planificado y respuesta extraordinaria de daños. **Límite expresamente acordado por el propietario:** ING-01 cubre mantenimiento e intervenciones ordinarias; sus seis profesionales no constituyen la fuerza principal de respuesta ante daños masivos, combate o catástrofes. ING-02 tendrá una dotación adicional propia de control de daños y emergencias técnicas, pendiente de dimensionar y aprobar, y estudiará refuerzos extraordinarios. ING-01 podrá colaborar o prestar primera respuesta dentro de su competencia cuando se ordene y sea viable, sin contar otra vez a esas personas ni presuponer cobertura simultánea de trabajos ordinarios interrumpidos. No duplicar dotación. ING-03 determinará carga de mantenimiento; ING-04 especialización profunda; ING-05 medios e instalaciones; ING-06 reservas y relevos.

## 2. Dotación aprobada por el propietario y justificación

**Tres equipos móviles de dos profesionales por guardia = seis efectivos adicionales en servicio; seis turnos comunes = 36 profesionales adicionales. Dotación aprobada por el propietario el 11/12/2026, dictamen general favorable.** Binomio estable como unidad habitual de intervención: facilita cooperación, comprobación, comunicación y seguridad; no implica que dos personas basten para todos los trabajos. Dos equipos pueden intervenir en dos incidencias distintas y el tercero realizar mantenimiento/inspección o estar disponible para otra necesidad. No se reserva obligatoriamente un equipo ocioso ni se garantiza capacidad para toda emergencia.

| Equipo funcional de referencia | Responsable | Técnico | Por guardia | Seis turnos |
|---|---|---|---:|---:|
| A — energía y propulsión | Teniente júnior | Alférez | 2 | 12 |
| B — sistemas vitales y estructura | Teniente júnior | Alférez | 2 | 12 |
| C — sistemas generales y electrónica | Teniente júnior | Alférez | 2 | 12 |
| **Total** | **3** | **3** | **6** | **36** |

Los rótulos A/B/C son referencias internas documentales, no guardias Alpha/Beta/Gamma ni turnos nuevos; cada Turno 1–6 incluye los tres binomios estables. Las tres familias son prioridad de competencia, no compartimentos estancos ni exclusividad territorial. Los tres pueden atender otras incidencias si sus habilitaciones, herramientas y riesgos lo permiten. No obligar a que cada binomio tenga todas las especialidades avanzadas.

Justificación de alternativa: dos binomios ofrecen solo dos actuaciones simultáneas y menos margen ante desplazamientos y una tercera necesidad; cuatro binomios elevarían plantilla en 48 y capacidad a cuatro actuaciones ordinarias sin evidencia de carga que lo exija. Se acepta comenzar con tres (36) por decisión del propietario, como hipótesis de dimensionamiento equilibrada, **no capacidad ya demostrada ni cifra canónica**. No inferir de los 405 de la antigua clase Valhalla. Verificar demanda, distancias, duración, trabajos que requieren más personas, descansos y disponibilidad en ING-06/08; ajustar solo mediante decisión justificada. La geometría exacta aún no se ha verificado.

## 3. Identidad, requisitos y autoridad de los binomios

Todos propuestos como oficiales de división Operaciones, especialidad Ingeniería, uniforme mostaza conforme a vestuario vigente. Rango mínimo de responsable de binomio teniente júnior (`lieutenant_junior_grade`), del técnico alférez (`ensign`), superiores elegibles con competencia y asignación reales. Esta escala se propone para plazas móviles ordinarias y no decide todavía si otros perfiles de personal no comisionado existirán en el departamento completo.

**Responsable de binomio:** experiencia operativa pertinente acreditada por F11, cualificación profesional en familia asignada, aptitud para dirección de trabajos y evaluación favorable; recibe tareas, comprueba condiciones de acceso, riesgos, recursos y competencias, dirige intervención local, coordina al compañero, detiene trabajo inseguro según reglas, solicita apoyo, verifica y comunica resultados. No asume mando de guardia, no concede permisos ni autoriza cambios mayores. No necesita habilitación de mando de puente.

**Técnico:** cualificación profesional de Ingeniería y específica de tareas; ejecuta comprobaciones, prepara material, colabora en reparación, comunica observaciones, registra resultados y propone soluciones. Puede realizar por sí solo tareas sencillas permitidas (consultas, inspecciones, diagnóstico sin riesgo) cuando organización, accesos y protocolos lo autoricen; no implica poder cubrir en solitario una intervención que requiera dos personas. No atribuir competencia avanzada por graduación ni autorización automática por trabajar acompañado.

Reutilizar [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [formación ENG](../../gameplay/careers/academy_path/curriculum/branches/engineering/branch_curriculum_v1_0.json), [evidencias F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json). No crear nuevos IDs, cursos obligatorios, años mínimos o puntuaciones.

## 4. Familias de intervención y tareas concretas

| Equipo | Trabajo habitual | Incidencias y límites |
|---|---|---|
| A Energía y propulsión | Revisiones e inspecciones de equipos energéticos distribuidos, redes EPS, auxiliares, equipos de impulso y propulsión autorizados; comprobar estado, localizar degradaciones, colaborar con especialistas | Aislamiento/reparación autorizados, sustitución de componentes disponibles, verificación. Coordina con 02/06/07 y reactor; no interviene en núcleo o contención crítica sin cualificación y condiciones específicas, no sustituye la dotación 08–11 |
| B Sistemas vitales y estructura | Revisar equipos de habitabilidad, presión, temperatura, gravedad, integridad, sistemas ambientales y amortiguación; inspeccionar puntos de servicio accesibles | Diagnóstico y recuperación técnica local, apoyo a estabilización bajo protocolos; ante fuego, descompresión u otros riesgos excediendo capacidad ordinaria escalar a ING-02 y responsables de seguridad/salud. No decide evacuación global ni aptitud clínica |
| C Sistemas generales y electrónica | Revisar terminales, redes físicas, sistemas informáticos, equipamiento auxiliar, turboascensores, replicadores, holocubiertas y transportadores; equipos de comunicaciones, sensores y defensas desde vertiente técnica | Diagnóstico, reparación autorizada, pruebas de servicio con operador competente. No maneja armas, sensores, transportadores, navegación ni adquiere acceso a información restringida por reparar infraestructura |

Todas las funciones dependen de sistemas instalados y de estado real. Compartir especialistas cuando haga falta; no imponer especialidad rígida a cada consola. Los operadores de otros servicios aportan observaciones y pruebas funcionales; el equipo móvil no reemplaza sus competencias.

### Ejemplos de intervenciones ordinarias (aclaración aprobada de alcance)

- A: revisar equipos de barquillas o impulso, diagnosticar pérdida de suministro en una cubierta, reparar un componente EPS cuando esté autorizado.
- B: atender incidencias de climatización de camarotes, gravedad artificial, oxígeno o puertas de aislamiento, inspecciones estructurales ordinarias.
- C: reparar replicador, terminal LCARS, turboascensor, holocubierta o electrónica de transportador/comunicaciones según competencia real.

Cuando no existan averías, realizar inspecciones, mantenimiento preventivo, comprobaciones, calibraciones, preparación de medios o formación conforme a necesidades reales. No provocar averías para justificar actividad. Brechas de casco, incendios, descompresiones, daños de combate simultáneos y catástrofes pertenecen al dimensionamiento principal de ING-02; los binomios ordinarios son complemento, no sustituto de esa fuerza.

## 5. Cadena de dirección y coordinación

- Jefe de Ingeniería: responsable institucional, establece directrices, prioridades técnicas y criterios de preparación; responde directamente ante capitán. No dirige personalmente cada reparación.
- Oficial al mando de Ingeniería 01 (ya existente, mínimo teniente comandante): propuesta de coordinación operativa de los tres binomios durante guardia, junto con 11 efectivos de sala/reactor; no añadir otro supervisor rotatorio por defecto. El 03 Diagnóstico y mantenimiento apoya evaluación, priorización y seguimiento técnico; no ocupa automáticamente otro mando. Si carga de coordinación lo exige, estudiar ING-07.
- Responsables de binomio: reciben y confirman tareas válidas, coordinan localmente, elevan impedimentos y reportan al 01/03. No bloquean comunicaciones urgentes.
- Especialistas 02/04/05/06/07/09: apoyo técnico según sistema, sin doble asignación. Ingeniería del puente informa de capacidad/riesgo, OPS coordina recursos y prioridades operativas, MANDO decide prioridades superiores y CONN conserva navegación.
- Seguridad/Medicina: control de zona, permisos, protección y asistencia según competencias; otros departamentos notifican anomalías, solicitan intervención y verifican funcionalidad cuando proceda. Gestión de Operaciones/logística conserva aprovisionamiento y coordinación según definición posterior; Ingeniería define necesidad técnica y utiliza material autorizado.

El 01 pasaría de coordinar diez profesionales de sala/reactor a coordinar también tres responsables móviles y sus tres técnicos: 16 profesionales bajo su responsabilidad de guardia, además del propio 01 (10+6), con interlocución habitual por tres responsables de binomio y especialistas ya existentes. No alterar autoridad institucional o puestos aprobados. Encaje aprobado en diseño; capacidad efectiva de supervisión pendiente de contraste en ING-07/08.

## 6. Flujo de trabajo y autonomía

Reutilizar [bucle de Ingeniería](../../gameplay/engineering/engineering_loop.json), [modelo de daños y reparaciones](../../gameplay/damage_and_repairs/damage_control_model.json), [mantenimiento](../../gameplay/logistics/maintenance_state_model.json), [requisitos de reparación](../../gameplay/logistics/repair_requirement_model.json), [inventario](../../gameplay/logistics/resource_inventory_state.json) y [solicitud SENSORES → Ingeniería](../../gameplay/ship_operations/interconsole/sensor_to_engineering_support_request.json). Los contratos son referencias de diseño existentes, no prueba de ejecución runtime.

1. Origen: solicitud de operador, aviso de telemetría, hallazgo en inspección o mantenimiento planificado; referenciar trabajo real y ubicación, sistema, observaciones, prioridad y riesgos. No crear averías por presencia del jugador.
2. Evaluación 01/03: contrastar urgencia, seguridad, efectos, capacidad, cualificación, disponibilidad, medios y tránsito. Seleccionar equipo real; agrupar intervenciones próximas solo si prioridad y seguridad lo permiten.
3. Asignación: confirmar orden y responsables; disponer de herramientas/repuestos y permisos, iniciar desplazamiento real. No consumir material antes de uso confirmado ni prometer llegada instantánea.
4. Llegada: verificar identificación, diagnóstico y riesgo local, coordinar con operador y protección si procede. Si falta capacidad, bloquear/elevar o solicitar refuerzo; no fingir reparación.
5. Ejecución: intervención autorizada según competencia, recursos y reglas del sistema; mantener progreso y costes reales. Ajustes ordinarios pueden resolverse autónomamente dentro de orden y atribuciones; cambios de alcance, riesgos extraordinarios o decisiones reservadas se elevan.
6. Verificación: prueba técnica y funcional cuando corresponda; resultado restaurado, parcial, degradado estable, fallido, empeorado o requiere dique según modelo existente. Una reparación temporal no es reparación definitiva.
7. Cierre/relevo: informar al 01/03 y servicio afectado, registrar estado y evidencias, devolver recursos no utilizados, programar pendientes; si continúa otra guardia, transferir trabajo y riesgo sin reiniciarlo.

No introducir otra cola de trabajos, motor de daños, inventario, decisiones o autorizaciones. Reusar IDs, tareas y estados existentes o mapear en fase pertinente. La asignación a binomio no basta para validar todas las acciones; CoreRPG verifica actor, herramientas, permisos, estado y efectos.

## 7. Guardias, movilidad y cobertura

Cada uno de los seis turnos comunes incluye tres binomios (6 efectivos), rota en Alpha 08–16, Beta 16–00, Gamma 00–08 con 3×3. En una jornada normal hay seis profesionales móviles de guardia, no 36. Los turnos entrantes reciben tareas en curso, ubicación, riesgos, herramientas y medidas pendientes. El desplazamiento y la transferencia consumen tiempo según estado, sin cambios de posición por mera hora.

Cobertura del servicio móvil 24/7, no presencia obligatoria en un puesto fijo. Inicio de guardia: novedades, trabajos, material y distribución; durante: intervenir, rondas justificadas, inspecciones, mantenimiento permitido, preparación y pausa cuando proceda; final: entrega de trabajos abiertos, verificación y comunicación de pendientes. Sin tareas ficticias, rondas repetidas por relleno ni disponibilidad permanente sin descanso. Pueden permanecer en zona técnica, taller o desplazarse según agenda y trabajo. El servicio no desaparece fuera de la escena del jugador.

El 01 puede reordenar tareas dentro de directrices, interrumpir trabajo no urgente con parada segura y reasignación registrada. Mantener cobertura real: un equipo en reparación no está libre simultáneamente; tareas a dos requieren dos disponibles. Si falta un integrante, suplencia por profesional realmente cualificado y disponible, no duplicar turnos/puestos; si no hay, limitar alcance a tareas individuales seguras y elevar solicitud. No desguarnecer sala/reactor ni puente para cubrir por defecto. Las reservas de ING-06 se dimensionarán después y no se dan por disponibles ahora.

## 8. Instalaciones, equipo y representación

Reutilizar sala Ingeniería Principal, despacho, reactor y red interior ya prevista como orígenes, destinos y puntos de coordinación según acceso y geometría. Propuesta de zonas de preparación/almacenamiento compartidas y puntos técnicos distribuidos: no exigir tres salas exclusivas, tres mesas fijas ni un taller por cubierta. ING-05 definirá talleres, herramientas, almacenes, repuestos, puntos de servicio y grado de representación. No certificar que existan modelos ni capacidades específicas no verificadas.

Material conceptual según tarea: instrumental diagnóstico, herramientas de reparación, componentes autorizados, protección adecuada y comunicación. No fijar inventario de unidades, modelos, pesos o herramientas especiales sin contratos/activos. Reutilizar inventario real; replicación no crea piezas sin capacidad y recursos. Las zonas fuera de representación 3D pueden mantener identificadores y tránsito lógico, sin fingir reparación inmediata o presencia física imposible.

NPC con mono de mantenimiento o uniforme mostaza según reglas de vestuario y actividad que se validarán; no crear vestuario nuevo en esta ficha. En UE el jugador podrá ver a dos compañeros desplazarse, dialogar, inspeccionar un panel o colaborar en una intervención real. Animaciones, puntos de interacción, navegación y tiempos exactos serán objeto de UD-03.06 I2/I3 y HOST/UE, no se implementan ahora.

## 9. Casos de prueba de diseño (no ejecutados)

| Caso | Resultado esperado |
|---|---|
| Fallo de panel/terminal | C acude, diagnostica, corrige si tiene medios, comprueba e informa; no aparece por visitar el jugador |
| Dos incidencias distintas simultáneas | A y B atienden necesidades adecuadas; C continúa otra tarea o queda disponible según prioridad |
| Tercera incidencia urgente mientras los tres trabajan | 01 reevalúa, puede detener trabajo seguro de menor prioridad, reasignar, solicitar apoyo o declarar espera/limitación; no cuarto equipo ficticio |
| Avería grave excede binomio | Solicitar especialistas/refuerzos, coordinar ING-02, estabilizar dentro de capacidades; no garantizar reparación |
| Falta de repuesto/permiso | Bloquear o estabilizar de forma autorizada, solicitar suministro/acceso, informar; no crear componente |
| Un técnico ausente | Sustitución efectiva si disponible; no simular dos personas ni movilizar otro puesto crítico sin cobertura |
| Relevo con trabajo abierto | Mantener estado, progreso, ubicación, riesgos, recursos y responsables válidos; no reiniciar |
| Jugador ausente, viaje o carga | Mismas identidades, asignación, efectos y tiempos; representación según relevancia, sin duplicados |

La idoneidad cuantitativa deberá contrastarse con concurrencia real de incidencias, duración (incluido tránsito), demanda por familia, cola de mantenimiento, capacidad de refuerzo y descansos. No establecer tiempos máximos o frecuencias de averías inventados.

## 10. Recuento conciliado y dictamen solicitado

| Adscripción | Por guardia ordinaria | Plantilla única |
|---|---:|---:|
| Sala Ingeniería Principal (aprobada) | 7 | 42 |
| Reactor (aprobado) | 4 | 24 |
| Jefe (aprobado, agenda propia) | No rotatorio | 1 |
| **Subtotal existente fuera del puente** | **11 + jefe si presente** | **67** |
| Equipos móviles ING-01 (dotación aprobada por propietario; dictamen favorable) | 6 | 36 |
| **Subtotal fuera del puente según dotación aprobada por propietario** | **17 + jefe si presente** | **103** |
| Ingeniería del puente (ya dentro de 48) | 1 | 6 |
| **Subtotal de especialidad según dotación aprobada por propietario** | **18 + jefe si presente** | **109** |

Incremento de dotación +36 aprobado por el propietario (18 responsables de binomio mínimo teniente júnior y 18 técnicos mínimo alférez, sin imponer rango superior máximo). No se duplica 01, 03, jefe, personal de reactor ni puente. No computar los mismos binomios de nuevo en ING-02/03/04 por realizar otra función. No es plantilla definitiva ni cobertura de ausencias acreditada.

**Dictamen favorable de Control Maestro General (11/12/2026):** ratificados en diseño dotación y alcance ordinario (tres binomios de dos, 36 plazas adicionales), composición, rangos, familias, mando 01 y apoyo 03, trabajo móvil, autonomía y suplencias condicionadas; cualquier modificación de la dotación deberá justificarse y someterse a decisión del propietario. ING-02 dimensionará separadamente la fuerza principal de respuesta a daños graves. Pendientes: evaluación carga/tránsito y geometría, equipos de emergencia ING-02, mantenimiento, especialistas, talleres, medios, reservas y ayudantes; integración y pruebas runtime. Sin Codex, MSI, modificación de CoreRPG, implementación ni fusión. Tras dictamen de ING-01, desarrollar ING-02.


## Luz verde del propietario — 11/12/2026

El propietario autoriza expresamente continuar con ING-02, manteniendo las 36 plazas de ING-01 y su ámbito ordinario. Dictamen independiente de Control General favorable registrado en esta PR; ING-01 cerrado en diseño. [ING-02 — propuesta](./ING-02_CONTROL_DANOS_EMERGENCIAS.md) se desarrolla para análisis general por esta instrucción expresa, sin reabrir ING-01.


### Política de vestuario ratificada — 11/12/2026

[Política transversal aprobada](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md). Mono naranja para reparación física, reglamentario mostaza para actividad ordinaria; no alterar rangos o efectivos. Validación de activos UE5 y ejecución pendientes; sin cambios de código ni plantilla.
