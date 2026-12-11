# S05 — ING-06: Servicio General, reserva operativa, relevos y contingencias

**Fecha:** 11/12/2026. **Estado:** APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado. ING-01–06 cerrados en diseño; incremento neto **+24 ratificado**, subtotal 288. No implementado. ING-07 autorizado.
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Valhalla).
**Base:** [orden ING-06 y hoja de ruta](./HOJA_RUTA_INGENIERIA_ING01_ING08.md), [turnos](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [puestos](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md), [ING-01](./ING-01_EQUIPOS_MOVILES_REPARACION.md), [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md), [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md), [ING-04A](./ING-04A_ESPECIALISTAS_MATRIZ_COBERTURA.md), [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md), [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md). Conservar [pendiente megahangar](./PENDIENTE_GESTION_OPERACIONES_MEGAHANGAR.md) para Gestión de Operaciones tras ING-08; no abrirlo aquí.

## 1. Principios y recuento de partida

No cambiar 3×3 ni tres ramas operativas bajo Jefe de Ingeniería; 01 y coordinador ING-02 y responsable ING-03 pares, I+D apoyo directo sin mando sobre ellos. No usar personal en descanso como cobertura ordinaria ni computar dos destinos incompatibles. Separar plantilla, programación, presencia efectiva, cualificación, disponibilidad, acceso, autoridad y capacidad técnica. Una persona programada puede estar en tránsito, incapacitada, ocupada, en formación o carecer de medios. El jugador ocupa una plaza real si procede; no generar sustituto por presencia o ausencia del jugador.

| Adscripción | Plantilla única aprobada | Régimen | Programación simultánea de referencia |
|---|---:|---|---|
| Sala Ingeniería Principal (01–07) | 42 | 3×3 | 7 por guardia |
| Reactor (08–11) | 24 | 3×3 | 4 por guardia |
| Ingeniería del puente (08 estación) | 6 | 3×3 | 1 por guardia, incluido en 48 |
| ING-01 equipos móviles | 36 | 3×3 | 6 por guardia, tres binomios |
| ING-02 intervención | 108 | SG fijo A/B/G, 18 equipos | 24–30 por franja en ejemplo aprobado |
| ING-02 coordinación | 6 | SG fijo A/B/G | 1–2 programados, un coordinador efectivo |
| ING-03 equipos | 32 | SG A/B, 8 equipos | Alpha 12–16, Beta 8–12, Gamma 0 |
| ING-03 dirección/planificación | 3 | SG/agenda | Según agenda |
| ING-04B I+D | 6 | SG/agenda | Según agenda |
| Jefe | 1 | Agenda | Según agenda |
| **Total** | **264** | **108 rotatorios + 156 SG/agenda** | 258 fuera del puente |

Mínimos nominales programados antes de ausencias, excluidas agendas de jefe, I+D y dirección M: Alpha 18+25+12=55, Beta 18+25+8=51, Gamma 18+25=43, contando ingeniero puente. No son disponibilidad libre ni fuerza de intervención. 3×3: 24 h de guardia por ciclo de 6 días (28 h/semana nominales); no implica que 12 h adicionales hasta una jornada hipotética sean reserva inmediata, ni se impone semana laboral a rotatorios. Cómputos SG sobre hipótesis de 5×8 aprobada para ING-02/03; descansos/carga real pendientes. Día operativo 08–08; Gamma pertenece al día civil siguiente al de Alpha. Para ejemplo SG por día civil, franja Gamma 00–08 se consulta en fecha civil correspondiente. No confundir turno con franja.

## 2. Matriz de cobertura y criterio de efectividad

Usar [F04-P02 guardias, agendas y exclusividad](../../../proyecto/docs/roadmap/master/fases/F04/GUARDIAS_AGENDAS_P02.md), [contrato de guardias](../../gameplay/duty_system/shipboard_watch_generation_contract_v0.1.json), [asignación](../../gameplay/duty_system/duty_assignment_model.json), [relevo](../../gameplay/duty_system/watch_handoff_model.json), [cualificación/mentoría](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json) y [F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json). El contrato ya distingue relief_pool y on_call_pool, vacantes, fatiga, requisitos, asignaciones y autoridad; no crear motor, IDs o esquemas. Sus ratios son orientativos no regla de Valhalla. La tabla identifica cobertura documental, no personal individual habilitado ni certificación de criticidad física de cada consola. Criterio: verificar en estado real qué funciones deben mantenerse continuamente; guardia crítica no obliga a ocupación estática de cada pantalla.

| Función / puesto | Nominal por guardia/franja | Competencia/continuidad exigida | Sustitución efectiva posible / límites |
|---|---:|---|---|
| Ingeniería puente (08) | 1, seis titulares | Teniente mínimo, experiencia y habilitación puente/Ingeniería; elevable a crítico por contexto | Jefe o reserva cualificada expresamente si liberable; cobertura técnica breve según ficha puente, no autoridad OPS ni pérdida de origen |
| 01 dirección técnica | 1, seis titulares | Teniente comandante mínimo, dirección y habilitación; autoridad efectiva continua | 02 candidato breve si habilitado, cobertura 02 real y autorización; para sustitución completa, reserva senior apta; jefe no reserva permanente |
| 02 gestión energética | 1, seis titulares | Teniente, generación/distribución, continuidad conforme estado | 03 candidato técnico breve si habilitado y cubierto; reserva energía; no duplicar decisiones OPS |
| 03 diagnóstico/mantenimiento | 1, seis titulares | Teniente júnior, diagnóstico, seguimiento y custodia nocturna; función según criticidad | 02 u otro cualificado con cobertura, reserva técnica; no exigir presencia física en almacén |
| 04 vitales y 05 generales | 1+1, seis por puesto | Alféreces mínimos, competencia específica; asegurar vigilancia/actuaciones que estado requiera | Cruzar si cualificación y cobertura compatibles; reserva vital/general; no un operador ejecutando dos trabajos incompatibles |
| 06 Warp y 07 impulso | 1+1, seis por puesto | Teniente/teniente júnior, control técnico propulsión; contexto crítico | Cruzar solo si cualificados y origen cubierto; reserva propulsión/energía; no sustituir operador CONN |
| 08 materia, 09 reacción/contención, 10 antimateria, 11 transferencia | 4, 24 titulares | Alférez/teniente/alférez/alférez; habilitación específica, 09 avanzada; no reducir dotación aprobada ni asumir que cualificación de 09 cubre 08/10/11 | Relevo por especialista de reactor autorizado con cobertura de origen y protecciones; reserva avanzada según plaza. Si no hay, limitar capacidad y elevar; no dejar puesto crítico sin responsable ficticiamente |
| ING-01 A/B/C | 3 binomios, seis personas | Responsables teniente júnior, técnicos alférez; competencia de familia y requisitos de cooperación | Reserva móvil o técnica apta por persona; reasignar prioridad, si falta segundo y tarea exige dos no ejecutarla. No desviar guardia crítica |
| ING-02 coordinación | 1 efectivo, 1–2 programados por franja | Teniente comandante mínimo, dirección de emergencias, autoridad única | Segundo coordinador de franja si programado y habilitado; reserva senior específica por designación; 01 no es sustituto automático |
| ING-02 equipos | 4–5 programados de seis, antes de ausencias | Seis perfiles complementarios, protección y medios; mínimo nominal 4 equipos, no garantía | Reorganizar miembros habilitados de propios equipos programados si conserva capacidad; reserva apta; no contar 5 miembros como equipo completo cuando requiere 6 |
| ING-03 equipos | A 3–4, B 2–3, G 0 | Programado, especialidades y ventanas; cobertura no esencial 24/7 por plaza | Redistribuir trabajos y reprogramar; refuerzo compatible, no llamada rutinaria nocturna ni consumir reserva protegida por tareas diferibles |
| ING-03 responsable/planificación/seguimiento | 3 según agenda | Dirección/planificación y verificación; no puesto administrativo 24/7 | Relevo cualificado conforme ficha; 01/03 coordinan urgencias en su ámbito, no asumen orgánicamente ING-03 |
| I+D | 6 según agenda | Investigadores y responsable; autorización, medios, competencia y seguridad; no guardia permanente | Aplazar/transferir proyecto o especialista habilitado; no usar célula como reserva habitual ni perder autoría/estado; apoyo voluntario/ordenado compatible |
| Jefe de Ingeniería | 1 según agenda | Comandante, responsabilidad institucional y decisión técnica; no exige presencia 24/7 | Interinidad legítima según ficha, mínimo teniente comandante cualificado si procede, no ascenso ni asumir otro puesto sin cobertura |

Cobertura efectiva de cada trabajo/puesto = persona real asignada y presente o con acceso operativo válido, habilitación vigente para tarea/configuración, rango/autoridad exigidos, aptitud, agenda y descanso compatibles, medios y ruta disponibles. No computar quien aún no ha llegado, está prestado, bloqueado o sin herramienta; no marcar puesto cubierto porque hay candidato localizable. Para equipo, requerir todos los perfiles y tamaño que la tarea realmente exige, no dividirlo artificialmente. Matriz individual futura en I3 vinculará identidad, vigencia de competencia, familiarización, evidencia, destino, sustitutos habilitados y restricciones; no inventar cualificaciones actuales. No clasificar como crítica cada consola, ni garantizar reemplazo para toda familia 24/7: remitir carencias avanzadas de ING-04A.

## 3. Por qué una reserva específica y alternativas

Reorganizar primero: ING-02 tiene por franja 6 equipos × 5 jornadas=30 equipos-jornada semanales, 28 requeridas para cuatro diarios; dos jornadas de margen, no reserva garantizada. Una semana de ausencia de equipo completo deja 25, déficit 3 frente a 28 aunque se redistribuya, sin movilización extra; una sola persona ausente puede impedir completar equipo si no se cubre su perfil. Coordinadores: 2×5=10 jornadas, 7 necesarias, margen 3; uno ausente toda su semana deja 5, déficit 2. ING-03 Alpha 5×5=25 frente a 21 para tres equipos/día, Beta 3×5=15 frente a 14 para dos: margen 4/1; una ausencia de equipo toda semana reduce a 20/10, déficit 1/4 respectivamente; mantenimiento permite reprogramar, no justifica duplicar toda plantilla. Los 108 rotatorios tienen exactamente 18 titulares por guardia, ninguna plaza de relevo programada adicional; seis turnos cubren 18×3×7=378 plazas-guardia semanales medias (108×3.5), no reserva de plantilla. Un titular en permiso pierde sus guardias concretas, no se puede cubrir habitualmente con salientes.

Opciones evaluadas:
- **+0**: formación cruzada, reorganización y apoyo de SG existente; imprescindible, pero no aporta horas nuevas y puede consumir cobertura de origen de ING-01/02/03. No existe matriz individual de personas liberables cualificadas que pruebe cobertura sostenida de bajas críticas. Usar I+D como reserva rutinaria contradice continuidad de investigación.
- **+12 (4 por franja)**: 20 personas-jornada/franja por semana; no asegura ni tres diarios los siete días (21), menos aún un senior, perfil reactor, energía/general y móvil simultáneos. Un único senior por franja trabaja 5 días, no 7. Solo alternativa si futura evidencia permite integrar otras personas realmente libres.
- **+24 (8 por franja)**: 40 personas-jornada/franja/semana, permite cinco diarios (35), con cinco jornadas-persona adicionales repartidas. Dos candidatos por familia con descansos disjuntos permiten al menos uno programado por familia cada día, antes de ausencias. Propuesta de base razonada para sustitución individual y varias demandas compatibles, no resultado de una tasa inventada ni garantía de bajas múltiples. Alternativa +18 (6 por franja) 30 jornadas, permite cuatro diarios (28) pero tres pares de perfiles, obligaría a combinar familia o perder duplicación de un perfil; menos margen simultáneo. No imponer techo si futuras pruebas muestran insuficiencia.

Se propone **+24 plazas netas** como reserva de Ingeniería SG fijo, para proteger la operación crítica y emergencias sin utilizar descansos sistemáticamente. La cifra se justifica por cuatro familias de sustitución, redundancia de calendario y demanda mínima de diseño; no por porcentaje canónico de plantilla. ING-08 reevalúa necesidad y suficiencia con inventario de cualificaciones/carga y medios, sin reducir automáticamente ni aprobar más por defecto. Control Maestro puede ratificar/corregir. No se crea octavo turno, nuevos equipos 3×3 ni jefatura de reserva.

## 4. Reserva operativa ratificada (24 personas)

| Perfil por franja fija | Plazas por franja | Total 3 franjas | Rango mínimo propuesto | Cualificación/funciones |
|---|---:|---:|---|---|
| R1 dirección técnica / coordinación | 2 | 6 | Teniente comandante | Experiencia y evaluación F11, habilitación para dirección 01 y coordinación de daños (objetivo de doble habilitación individual, no automática); sustitución por designación y ámbito. Sin mando sobre otras ramas por estar de reserva |
| R2 propulsión / reactor | 2 | 6 | Teniente | Candidatos avanzados para 06 y 09 y funciones 08–11/07 según cualificaciones específicas; familiarización y seguridad de reactor. No equivalencia de licencias entre puestos |
| R3 energía / sistemas generales y vitales | 2 | 6 | Teniente | Competencia principal EPS/energía o sistemas generales/vitales, diagnóstico 02/03/04/05 según evaluación; formación cruzada realista, no dominio universal. Candidatos a cubrir Ingeniería puente únicamente con habilitación profesional específica y experiencia |
| R4 intervención móvil / daños | 2 | 6 | Teniente júnior | Experiencia pertinente, apoyo a binomios ING-01, segundo de equipo ING-02, técnico y protección según tarea; habilitación concreta por familia. No sustituir jefe de equipo que exige teniente sin cumplir rango/nombramiento aplicable |
| **Total** | **8** | **24** | | **6 TC + 12 tenientes + 6 tenientes júnior** |

Todos Operaciones/Ingeniería; rango superior elegible, no nuevos IDs. R1 ambos candidatos para 01 y coordinación ING-02 como objetivo de formación porque funciones de dirección avanzada se relacionan, no inferir que el título garantiza ambas. R2 objetivo contar al menos un candidato de propulsión/reactor avanzado programado por franja; planificar familiarización y habilitación específica de 09 y otras posiciones sin pretender intercambiabilidad automática. R3 dos candidatos por familia amplia con competencias complementarias, no presencia de cada subespecialidad diaria; si solo uno posee 02 o 04/05, el día de descanso no hay respaldo garantizado para esa competencia. R4 habilitación ordinaria y emergencia de base, competencia técnica específica; si requiere jefe teniente, usar R2/R3 apto o relevo ING-02 habilitado conforme reglas, no R4 por mera antigüedad. Para plantilla inicial se busca cobertura cruzada según matriz, no exigir que cada persona aprenda todos los sistemas. Requisitos de formación y evaluación individuales son condición de despliegue. Los perfiles son plazas, no equipos de dos necesariamente trabajando juntos.

**Adscripción:** reserva funcional de Ingeniería directamente gestionada por Jefe de Ingeniería con planificación coordinada entre responsables actuales; no cuarto mando operativo, no coordinador permanente nuevo, no cambiar rangos titulares. En cada asignación recibe orden válida y depende funcionalmente del responsable del servicio de destino durante alcance/intervalo. 01 y coordinador de daños pueden solicitar refuerzos horizontalmente, jefe prioriza; en urgencia autoridad operativa competente según protocolo y delegación. Si R1 sustituye 01 o coordinador, registrar autoridad efectiva y duración, sin dualidad ni mando sobre otra rama; no se convierte en jefe institucional. La gestión de programación y carga administrativa se evaluará en ING-07, no se prejuzga ayudante. Suplencia de la reserva es otra persona real disponible, no grupo ficticio adicional.

## 5. Horarios y ejemplo verificable de programación

Servicio General fijo Alpha 08–16, Beta 16–00, Gamma 00–08, cinco jornadas de ocho horas y dos descansos por semana como hipótesis de diseño. Ocho adscritos a cada franja, no ocho diarios ni 24 simultáneos. Ejemplo de descansos por día civil, repetible por franja con desfase opcional:

| Candidato | Descansos |
|---|---|
| R1a | lunes/martes |
| R1b | jueves/viernes |
| R2a | lunes/miércoles |
| R2b | viernes/sábado |
| R3a | martes/jueves |
| R3b | sábado/domingo |
| R4a | miércoles/viernes |
| R4b | domingo/lunes |

| Día civil | L | M | X | J | V | S | D | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Personas programadas por franja | 5 | 6 | 6 | 6 | 5 | 6 | 6 | 40 |

Cada par tiene descansos disjuntos: al menos un miembro de cada perfil programado por día, no cobertura garantizada de cada licencia específica ni disponibilidad libre. 24×40=960 horas-persona/semana nominales, antes de ausencias, desplazamientos, relevos, pausas, formación y trabajos; no 960 horas netas de intervención. 3×40=120 personas-jornada/semana. Si una persona de un perfil falta sus cinco jornadas, 35 restantes por franja equivalen aritméticamente a cinco diarios, pero no garantizan cinco diarios con ese horario ni perfil todos los días (el otro tiene dos descansos). Replanificar respetando jornada y descanso; si no hay candidato, declarar limitación. No sustituir ausencia indefinida con horas extra habituales. Descansos no fijos perpetuamente, calendario validado por Core; día operativo y civil conforme 3×3. Los SG no pertenecen a los seis turnos, aunque cubran una guardia temporal.

Actividad cuando no hay sustituciones: rondas y apoyo ordinario interrumpible, preparación, revisión de herramientas/depósitos según ING-05, formación/mentoría programada, inspecciones, diagnóstico, colaboración con mantenimiento si liberable. No trabajo decorativo ni ocupar sistemáticamente taller/banco. Proteger capacidad prevista para cobertura: tareas no interrumpibles solo previa evaluación y registro de que otra persona apta conserva cobertura o que mando acepta limitación. No contar a toda reserva como libre mientras trabaja. La dotación mínima programada de 5–6 no es reserva instantánea; si ya cubre una baja, su plaza de reserva queda comprometida.

## 6. Descanso, permisos, bajas, formación y movilización

Distinguir cuatro estados funcionales (no enums nuevos): **refuerzo programado** (trabajo real adicional con horario), **reserva habilitada de servicio** (programada, asignable tras comprobar tarea, competencia y ubicación), **localizable** (puede recibir solicitud, no está en servicio ni cuenta como cobertura; permisos/descanso/ubicación pueden impedir respuesta), **movilización extraordinaria** (orden válida, causa y duración, aptitud, tránsito, relevo y deuda de fatiga). No convertir localizable en reserva activa, ni reservar todos los días libres de todos los NPC.

| Situación | Política de diseño |
|---|---|
| Pausa breve/descanso en guardia | Preparar relevo válido o actividad compatible sin abandono de función crítica; no imponer duración universal sin reglas. Si no hay cobertura, coordinar, elevar y registrar pausa aplazada y recuperación; no trabajo perpetuo |
| Vacaciones/licencia prevista | Planificar por guardias concretas antes de aprobar; revisar cualificación, coincidencias, descansos, medios y sustituto. Autoridad de personal competente decide; respetar derechos/reglas aplicables y no denegar arbitrariamente por diseño. Si conflicto, negociar fechas/replanificar o escalar, no eliminar permiso ya autorizado |
| Baja médica inesperada | Marcar unable_to_report/limitación real, no pedir trabajo a incapacitado; activar sustitución y reevaluar futuras guardias hasta alta, sin cubrir sus salientes/libres ficticiamente. Medicina determina aptitud; preservar confidencialidad, informe solo disponibilidad pertinente |
| Formación y evaluación | Agenda y tiempo reales; no computar aprendiz como titular hasta habilitación, supervisor no duplicado; escalonar cursos y cubrir origen. Aprovechar mentoría F11/ING-04A, laboratorio/banco solo si compatible; no habilitación instantánea ni obligar a formar durante descansos |
| Cambio de destino/baja prolongada | Replanificar intervalos y solicitar sustitución/destino real a autoridad competente; no convertir reserva temporal en dos plazas ni usar indefinidamente una movilización extraordinaria |
| Incidente mayor/alerta | MANDO competente ordena movilización según protocolos vigentes; aplicar preempción explícita, registrar causa/orden, fatiga, llegada, relevo, recuperación; no romper descanso por rutina. Ausente, no apto, fuera de nave o en función crítica incompatible no es disponible automático |

Mantener descansos nominales 3×3 aprobados (24 h M→T, 24 T→N, 72 N→M), no usar saliente sistemáticamente. SG fijo tiene descanso planificado; toda extensión/cambio autorizado computa tiempo, fatiga y compensación/descanso posterior según reglas aplicables, sin inventar máximos médicos, umbrales o tasas. Relevo no es instantáneo: programar llegada, transferencia y salida; aplicar contrato F04 [inicio, fin), solapamiento real autorizado consume tiempo (guía 10–20 min ordinario/15–30 complejo es orientativa, no duración obligatoria ni tránsito medido). Si entrante no llega o no cumple requisito, mantener dirección válida mientras sea seguro, pedir sustituto y comunicar hueco, no teletransportar ni prolongar indefinidamente guardia. Traspasar órdenes, hechos conocidos, peligros, restricciones, tareas, ubicaciones, material prestado/reservado y progreso; nada de verdad oculta ni duplicar consumo. No reescribir pertenencia a turno por sustitución puntual.

## 7. Procedimiento de asignación y escalado

1. Detectar vacante/solicitud, intervalo, competencia, criticidad, tarea, localización y duración estimada; verificar si precisa cobertura continua, binomio/equipo completo o trabajo aplazable.
2. Resolver con relevo breve habilitado dentro del servicio si origen sigue atendido; reorganizar trabajo no crítico, formación compatible, medios y ventanas antes de crear demanda adicional.
3. Buscar reserva SG programada, compatible y cualificada; comprobar orden, rango, aptitud, descanso, disponibilidad, tránsito, herramientas, accesos, instalación y cobertura origen. Seleccionar candidato, no por rango solo. Si dos peticiones compiten, prioridad por vida/seguridad/capacidad/órdenes y consecuencias reales, no FIFO ciego.
4. Asignación y relevo efectivos, registrar intervalo y alcance de autoridad, pausa/reprogramación de trabajo previo, llegada, custodia y efectos. Si no hay candidato, declarar vacante/limitación (reutilizar unfilled_watch_slot cuando corresponda), avisar jefe y mando competente, aplicar contingencia autorizada.
5. Considerar apoyo SG ya existente liberable, otros departamentos cualificados y movilización extraordinaria solo con autoridad, aptitud, cobertura y descanso; pedir apoyo externo/Flota cuando capacidad, piezas o instalación excedan nave. No inventar personal, medios, ETA o disponibilidad de astillero.
6. Finalizar sustitución al relevo real/alta/fin del trabajo; registrar deuda de descanso, devolución/transferencia de material y trabajos diferidos. No ascenso automático ni efecto retroactivo.

Ante incidentes conjuntos 01/coordinador ING-02/responsable ING-03 coordinan horizontalmente; jefe o mando efectivo competente prioriza y designa dirección de incidencia explícita; no doble autoridad. OPS conserva asignación operativa de recursos, CONN maniobra, Táctica operación de defensa, Seguridad acceso/evacuación, Medicina aptitud y asistencia. Ingeniería puente informa limitaciones. No anticipar dotación de otros servicios. Apoyo externo sujeto a capacidad, localización, permisos, tiempo, compatibilidad y ruta real; reparación pesada conforme repair_requirement, reformas tecnológicas en astillero con doble autorización vigente. La reserva no elimina carencias de ING-04A ni sustituye infraestructura ING-05.

## 8. Escenarios documentales de demanda y duración (no pruebas runtime)

Hipótesis explícitas, no tasas de bajas, tiempos de tránsito, probabilidad ni pronóstico. Todos los ejemplos suponen personas programadas presentes y aptas cuando se indica, medios y permisos compatibles; si no, resultado empeora. Una unidad de demanda de puesto = una persona durante una guardia de 8 h si se pide jornada completa; una tarea de 2/4 h es ejemplo de duración de asignación, no tiempo de reparación validado.

| Escenario | Demanda / duración hipotética | Resultado con propuesta, límites |
|---|---|---|
| Baja individual 09 Gamma | 1 guardia de 8 h | Si R2 está habilitado específicamente para 09, llega y acepta relevo, cubre; queda comprometido. Si no, relevo autorizado real o limitación/escalado; no operar fuera de competencia |
| Vacaciones de 01 | Un ciclo de seis días: tres guardias M/T/N, 24 h de cobertura nominal | Planificar R1 en cada franja/fecha civil correspondiente, no la misma persona rotando automáticamente ni cubrir S/L/L. Confirmar habilitación y ausencia de otras obligaciones; si no hay, replanificar/autoridad. No garantiza vacaciones simultáneas |
| Baja 01 + único coordinador efectivo en Gamma | 2 plazas senior, 8 h cada una | Si ambos R1 programados y habilitados para respectivos ámbitos, cubren tras relevo; si solo uno, no puede asumir ambas. Segundo coordinador programado/otro candidato legítimo o escalar y limitar capacidad. 01 no se subordina ni sustituye automáticamente |
| Baja 06 y 09 simultáneas | 2 especialistas 8 h | Si dos R2 aptos, uno por puesto; si solo uno o licencia insuficiente, priorizar cobertura crítica y limitar capacidad, pedir apoyo. No duplicar R2 ni inferir cualificación por nombre |
| Falta de técnico de binomio y segundo de equipo de daños | 2 personas, ejemplo 4 h cada una solapadas | Dos R4 aptos o R4 más candidato compatible; si uno, no completar ambos. Priorizar emergencia, restringir trabajo a una persona solo si seguro/autorizado. No declarar equipo completo de 6 si falta perfil |
| Baja de equipo ING-02 completo una semana | 5 jornadas-equipo perdidas en franja, 25 frente a 28 necesarias | Déficit 3 jornadas-equipo aun tras redistribuir; reserva de 5–6 personas no es equipo de 6 con los perfiles requeridos, y puede estar comprometida. Buscar sustitutos individualmente, reorganizar equipos, movilización extraordinaria justificada o cobertura degradada. No garantía de cuatro equipos diarios |
| Baja simultánea de ambos R1 en una franja | Dos indisponibles, ejemplo 8 h | Reserva de dirección no efectiva; buscar habilitados de servicios sin desguarnecer, jefatura/interinidad válida según alcance; si no, comunicar limitación, no crear mando |
| Mantenimiento requiere especialidad auxiliar fuera de su disponibilidad programada | Trabajo diferible de 4 h, competencia avanzada necesaria | Reprogramar ventana, solicitar apoyo compatible; no convocar I+D o noche por defecto. El equipo auxiliar está adscrito a Alpha; Beta no dispone de equipo auxiliar propio, Gamma no fija ING-03 |
| Tres averías ordinarias y cuatro frentes graves | Tres binomios ING-01 y cuatro equipos ING-02 comprometidos durante ventana hipotética de 4 h | Reserva solo si disponible, perfil y medios; no multiplicar equipos ni convertir cinco reservistas en equipo completo sin requisitos. Si nuevos frentes, repriorizar, escalar o aplazar |
| Relevo con incidencia abierta y herramienta prestada | Trabajo atraviesa final de franja; duración restante desconocida | Transferir autoridad, progreso, custodia y riesgos sin reinicio; llegada efectiva, descanso y herramienta real; no doble reserva/consumo |
| Saturación de taller/banco, Gamma sin administrativo | Cuatro posiciones comprometidas, una prueba bloquea recurso compartido; una reparación urgente adicional de 2 h hipotéticas | 01/03 coordinan retirada autorizada, preparación no es quinta posición ni banco libre equivale a plaza. Liberar seguro, usar alternativa compatible o aplazar/escalar; no asignar reserva si falta banco/medio/ruta. Si permiso especial no disponible, bloquear |
| Depósito de emergencia inaccesible, varios equipos | Cuatro o cinco equipos programados, medios compartidos y ruta bloqueada | Coordinador verifica alternativas, kits/condición, reserva y traslado; déficit real exige reasignación/apoyo; no teleportar material ni stock. Más personal no resuelve falta de herramienta/protección |
| Formación de especialista 02/09 | 4 h hipotéticas, coincide guardia | Solo formación si relevo cualificado y cobertura de origen, mentor disponible; no titularidad por curso, no doble agenda. Reprogramar si falta |
| Emergencia prolongada | Extensión más allá de guardia nominal, sin duración final conocida | Activar relevo escalonado y movilización legítima, registrar fatiga y recuperación; no disponibilidad perpetua ni prometer reparación completa. Apoyo externo si capacidad excedida |

## 9. Carga, medios y criterios de aceptación futura

Reutilizar [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md) §§4.1/6.1/7.1: cuatro posiciones hipótesis, preparación y banco no sumados automáticamente; accesos, custodia, reservas de trabajo, herramientas, depósitos, restricciones. SG reserva puede preparar/custodiar material dentro de permisos y tareas compatibles, no crea almacenero permanente. Si una persona está entregando material, en tránsito, inspeccionando o en ensayo no está disponible instantáneamente. No resolver saturación con más personas cuando falta espacio, material, instrumento, energía, acceso, permiso o capacidad de reparación. Mantener carencia de préstamo/custodia temporal y reserva por trabajo para conciliación futura con contratos existentes, sin modificar runtime.

A contrastar en ING-08 y futura integración/arquitectura: distribución real de cualificaciones y titulares/reservas por franja, guardias concretas perdidas por permisos/bajas (sin tasas supuestas), tareas concurrentes y tiempos efectivos (preparación, tránsito, relevo, intervención, pausa), espera y trabajos diferidos, disponibilidad de medios/bancos, cobertura de competencias avanzadas (Warp, contención, computadora, defensa, transportadores y equipos auxiliares), horas de reserva consumidas en sustituciones, formación y apoyo, fatiga y deuda de descanso, continuidad de mando. Si una carencia persiste tras reorganizar y formar, justificar nueva plaza específica con horario y tarea; si la reserva resulta sobredimensionada, revisar con evidencia y dictamen. No fijar SLA o umbral de ocupación arbitrario, número de depósitos ni dimensiones. No exigir medir ahora sin activos/ejecución.

**Criterios futuros (no ejecutados):** comprobar calendario de 6 turnos y SG sin alterar; sustitución individual por competencia real; doble ausencia sin doble asignación; relevo y autoridad única; baja prolongada y permiso con guardias exactas; descanso protegido y movilización con deuda; cobertura de Gamma sin administrativo; especialista no habilitado; falta de medio/ruta, préstamo abierto, saturación e incidente prolongado; apoyo externo no disponible; persistencia, guardado/carga y jugador ausente. CoreRPG resuelve estado, agendas, acciones, permisos, inventario y consecuencias; Star Trek aporta política, puestos y perfiles, UD-03.06 I2/I3 y HOST/UE futura ejecución/representación. No crear motor paralelo, nuevos contratos ni certificar implementación. Cálculos y escenarios son contraste documental, no pruebas funcionales.

## 10. Recuento conciliado y remisión

| Concepto | Plantilla única |
|---|---:|
| Rotatorios Ingeniería (sala 42 + reactor 24 + puente 6 + ING-01 36) | 108 |
| SG y agendas existentes (ING-02 114 + ING-03 35 + I+D 6 + jefe 1) | 156 |
| **Subtotal aprobado ING-01–05** | **264** |
| Reserva ING-06 ratificada, 8 por franja fija | **+24** |
| **Subtotal identificado** | **288** |
| **Subtotal identificado fuera del puente** | **282** |
| SG/agenda ratificado | 180 |

Seis de puente siguen dentro de 48; no multiplicar reserva por seis ni contar sustitutos como nuevos titulares. Con +24 ratificados, mínimos nominales programados por franja antes de ausencias y agendas individuales: Alpha 55+5=60, Beta 51+5=56, Gamma 43+5=48. Incluyen personal de reserva programado, no libre; si sustituye una baja, el total efectivo disminuye por la ausencia, no sumar sustituto otra vez. No plantilla final ni suficiencia certificada.

**Petición a Control Maestro General:** ratificar o corregir +24, perfiles/rangos/horarios, agenda y cobertura de reserva, procedimiento de relevos, vacaciones/bajas, formación y movilización, escenarios y límites. 288 es subtotal aprobado en diseño tras dictamen; 282 fuera del puente. Pendientes habilitaciones individuales, capacidad de medios, geometría, carga y suficiencia; no decidir ayudantes ING-07 ni abrir Gestión de Operaciones/megahangar. Mantener 3×3, SG fijo ING-02, ING-03 A/B, I+D agenda, política de astillero, jerarquía y precedentes cerrados. No Codex/MSI, runtime, implementación, pruebas ni fusión; ING-07 autorizado tras dictamen.


### Resolución Control Maestro — ING-06 (11/12/2026)

**Resolución vigente (11/12/2026): ING-06 APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado.** Ratificada reserva funcional +24 plazas SG fijo (8 por franja Alpha/Beta/Gamma, cinco jornadas de 8 h y descansos escalonados; 5–6 programados por franja antes de ausencias), 6 tenientes comandantes dirección/coordinación, 6 tenientes propulsión/reactor, 6 tenientes energía/general/vitales y 6 tenientes júnior intervención móvil/daños. Rango mínimo y habilitación individual, no licencia universal. Bajo Jefe de Ingeniería, asignación temporal bajo autoridad de servicio de destino, sin nueva jefatura ni cuarta rama operativa. Ratificados matriz, relevos, permisos, bajas, formación, descanso, movilización extraordinaria, restricciones y escenarios. Verificados calendario, 40 personas-jornada/franja, 960 horas-persona/semana nominales y márgenes aritméticos ING-02/03. 264 +24 = **288 efectivos identificados (282 fuera del puente); 108 rotatorios +180 SG/agenda**. Mínimos nominales Alpha 60, Beta 56, Gamma 48, sin agendas individuales ni ausencias, no reserva libre ni capacidad certificada. No contar sustitutos dos veces ni sacrificar descanso por rutina. Pendientes habilitaciones, carga, geometría, medios y suficiencia ING-08 y futura QA. Mantener 3×3, jerarquía, astillero y doble autorización; sin runtime ni fusión.

ING-07 autorizado según hoja de ruta.


### Auditoría complementaria posterior a cierre funcional (11/12/2026)
[Orden oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7631260153), [auditoría](./ING_AUDITORIA_COMPLEMENTARIA_COBERTURA.md) y anexos. Censo vigente 291 y 24 reservas ratificados; A3 propone +57 netos (39 reserva y 18 daños), 348 condicionado; no modifica funciones ni censo aprobado hasta dictamen. La unión parcial vigente es 496 tras ratificación puente; propuesta 553. El calendario histórico de este documento conserva trazabilidad.

### Resolución final de Control Maestro — 11/12/2026

[Dictamen oficial ratificado por el propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7632581755). **Ingeniería CERRADA EN DISEÑO (ING-01–08 y auditoría complementaria); A3 ratificada +57 efectivos netos.** Censo vigente **348 Ingeniería (342 fuera del puente), 108 rotatorios +240 SG/agenda; mínimos 1 C/23 TC/105 T/71 TJ/148 A.** Reservas 63: R1 9, R2R 9, R2P 9, R3E 9, R3V 9, R4 9, RB 9; tres por perfil/franja SG fijo 5×8. ING-02 132 (21 equipos de seis y 6 coordinadores), cinco equipos nominales por franja/día, cuatro tras pérdida semanal de uno antes de otras ausencias. Unión parcial vigente **553 = 48 titulares puente +342 ING fuera puente +145 GDO fuera puente +18 reserva Mando**; GDO151 intacto. A4 (+8 mantenimiento) no ratificada, revisar solo si carga/ventanas lo justifican. Los censos, propuestas y estados anteriores se conservan como evidencia histórica y quedan supersedidos por este dictamen en lo relativo a dotación y cierre. Sin subsanaciones documentales pendientes de Ingeniería; permanecen pendientes habilitaciones, medios, ubicación, tiempos, carga y QA efectiva, no garantía N-2. Próximo expediente Seguridad, previa autorización específica; rango de jefe Seguridad pendiente. Sin implementación, fusión ni cambio de workflows.
