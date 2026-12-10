# S05 — Puesto 07/08: CIENCIA

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO** por el propietario y Control Maestro General (10/12/2026), incluidos el mínimo teniente y la acreditación de experiencia mediante F11; **no implementado**.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [dotación y criticidad](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) y [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md). Los seis puestos precedentes están aprobados en diseño.

## 1. Identidad, requisitos y dotación

CIENCIA es el puesto de investigación, análisis e interpretación científica del puente. Transforma observaciones autorizadas en explicaciones, hipótesis, evaluaciones de riesgo y recomendaciones útiles para el mando efectivo.

| Concepto | Requisito |
|---|---|
| Rango mínimo del titular ordinario | **Teniente (`lieutenant`)**, aprobado por el propietario; admite rangos superiores |
| División | Ciencias (`sciences`) |
| Cualificación profesional | Oficial científico, efectiva y vigente |
| Experiencia profesional | **Previa, pertinente y acreditada por evidencias F11 y evaluación profesional favorable**; no basta el rango, la titulación o el tiempo transcurrido |
| Formación complementaria | SENSORES y OPS conforme a matriz aprobada |
| Asignación | Destino válido, disponibilidad, aptitud y permisos vigentes |
| Mando temporal | No requerido para titularidad CIENCIA |
| Criticidad | Variable; elevable por MANDO |
| Dotación | Una plaza ordinaria por turno, seis profesionales rotatorios incluidos en los 48 del puente |

Reutilizar [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json) y [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json). Identificador de cualificación científica y criterio técnico de experiencia pendientes de conciliación; no inventar IDs ni un sistema de carrera nuevo.

## 2. Justificación del rango mínimo: criterio aprobado por el propietario

No se eleva el mínimo por criticidad de la consola: CIENCIA continúa siendo temporalmente liberable. Se eleva por la madurez profesional necesaria para interpretar fenómenos desconocidos, distinguir evidencia de hipótesis, valorar riesgos y asesorar al mando en decisiones que pueden afectar a la nave y tripulación.

Un alférez cualificado puede operar SENSORES o trabajar en laboratorios; incluso puede destacar intelectualmente y realizar descubrimientos. Sin embargo, la titularidad científica del puente exige criterio consolidado y experiencia profesional en naves estelares, exploración y eventos espaciales. La especialización y experiencia operativa son distintas de la inteligencia, los conocimientos teóricos y el rango. El ascenso a teniente no concede por sí solo cualificación, experiencia, destino ni autoridad.

Distinguir inteligencia, conocimientos/formación, experiencia vivida e historial de servicio, y cualificación acreditada. Reutilizar F11 y los mecanismos de CoreRPG previstos para identidad, capacidades, experiencia y carrera. No fijar años, número de misiones ni puntuaciones arbitrarias; la equivalencia de experiencia se concretará con los contratos existentes. No certificar capacidades de CoreRPG no verificadas.

| Rango | Trayectoria orientativa, no automática |
|---|---|
| Alférez | Sensores, laboratorios, investigación y experiencia inicial |
| Teniente júnior | Consolidación, especialización e investigación con responsabilidad progresiva |
| Teniente | Puede acceder a CIENCIA en el puente si cumple los requisitos restantes |
| Teniente comandante y superiores | Posibilidad de jefatura científica mediante nombramiento válido |

La tabla no fija rango mínimo de la jefatura departamental, que se estudiará cuando corresponda. No prohíbe que oficiales jóvenes aporten análisis, ni presupone que todo científico deba pasar por SENSORES. El rango mínimo es una regla de titularidad ordinaria de esta nave, no una regla general para todo investigador.

## 2 bis. Acreditación de experiencia científica — DECISIÓN APROBADA (10/12/2026)

Para asignar a alguien como **titular ordinario de CIENCIA del puente de Valhalla**, comprobar **todos** estos requisitos, sin sustituir unos por otros:

1. **Rango mínimo teniente y división Ciencias**, más destino/asignación, aptitud y disponibilidad válidos.
2. **Cualificación científica profesional vigente**, adecuada a su especialización y a las tareas del puesto. No es necesario dominar todas las ciencias; puede apoyarse en especialistas.
3. **Experiencia operativa científica pertinente demostrable**, contrastada con su expediente de servicio, y **evaluación profesional favorable** emitida por autoridad competente sobre evidencias reales. Ser inteligente, brillante académicamente, tener antigüedad o haber ascendido **no acredita por sí solo** esa experiencia ni la aptitud para asesorar al mando.

### Cómo se acredita sin un sistema nuevo

Reutilizar exclusivamente [modelo de evidencias profesionales F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) y [reglas de carrera F11](../../gameplay/careers/starfleet_service/career_progression_rules.json). Son fuentes válidas cuando **realmente existan y puedan verificarse**: `operational_event_log` (acciones/hechos operativos), `service_record` (destinos, responsabilidades), `mission_debrief`, `formal_report` o trabajo científico registrado, `supervisor_observation` (observación profesional) y `qualification_history`. **No exigir todos los tipos de documento ni un número fijo de registros.** Deben ser suficientes, relevantes, coherentes y trazables para sustentar el juicio.

La evaluación competente comprobará, a partir de trabajos/misiones reales o actividad profesional equivalente acreditada, capacidad para:

- **Interpretar evidencia:** distinguir observaciones, inferencias, hipótesis e incertidumbres; revisar conclusiones ante nuevos datos.
- **Evaluar consecuencias:** identificar riesgos y límites de conocimiento, y formular recomendaciones científicas proporcionadas.
- **Actuar en servicio:** comunicar resultados útiles a MANDO y colaborar con SENSORES, especialistas y los servicios implicados.

Son pruebas posibles la investigación de una anomalía, el análisis de un fenómeno durante una exploración, un trabajo científico relevante en nave o laboratorio con responsabilidad acreditada, una guardia científica supervisada o un informe operativo fundamentado. **No se obliga a pasar antes por SENSORES**, completar todos los cursos SCI, cumplir X años, X misiones ni superar un umbral de XP. Tampoco se confunde formación académica con experiencia operativa: puede valorarse un trabajo equivalente **solo si está acreditado y demuestra el criterio profesional necesario**.

**Decisión administrativa sencilla:** tras revisar los hechos y la cualificación, el superior/evaluador competente deja constancia de **apto, no apto o pendiente de evidencias** para la titularidad científica de guardia, con referencia al expediente y motivo profesional. Estos son **estados conceptuales de valoración**, no nuevos identificadores técnicos ni un motor de evaluaciones. Un apto habilita para considerar un destino, **no concede automáticamente plaza, rango, acceso a archivos o mando**. Una situación pendiente o no apta impide el nombramiento ordinario hasta nueva evaluación favorable.

La personalidad, afinidad, amistad o favoritismo no sustituyen evidencias; la IA puede **resumir** antecedentes accesibles, pero jamás fabricar investigaciones, guardias, evaluaciones o ascensos ausentes del registro. Para un NPC generado proceduralmente, su experiencia anterior solo podrá utilizarse si existe un **historial persistente, consistente y autorizado** con los antecedentes necesarios, creado conforme a los mecanismos genéricos de generación/historial y no inventado al solicitar el puesto. No revelar al evaluador información que no le competa.

La aprobación **es de diseño**. F11/CoreRPG deberá validar posteriormente los registros, el actor evaluador, vigencias y equivalencias profesionales; no afirmar que hoy exista un verificador runtime de este requisito.

## 3. Relación con el jefe científico

El cargo existente `chief_science_officer` y la plaza rotatoria de CIENCIA son distintos. El jefe de Ciencias podrá ocuparla si cumple los mismos requisitos y existe asignación válida, compatible con sus obligaciones departamentales. Puede delegar actividad presencial en responsables cualificados. No se cuenta dos veces a la persona, no se añade una plaza rotatoria, no se confiere mando del puente por rango superior. Un teniente cualificado puede ser oficial científico de guardia sin ser jefe de departamento. La organización de laboratorios, jefatura y personal científico se abordará al dimensionar Ciencias.

## 4. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Análisis | Interpretar observaciones legítimamente disponibles |
| Anomalías | Investigar naturaleza, causas, evolución y posibles consecuencias |
| Investigación | Formular preguntas, hipótesis, comparaciones y estudios |
| Exploración | Evaluar cuerpos celestes, entornos, fenómenos y hallazgos |
| Vida y materiales | Analizar datos biológicos, químicos y físicos, respetando competencia médica |
| Riesgos | Evaluar consecuencias científicas para misión y nave |
| Asesoramiento | Presentar conclusiones, incertidumbre y alternativas a MANDO |
| Coordinación | Solicitar observaciones, recursos y colaboración de especialistas |
| Registro | Incorporar conclusiones con procedencia y confianza al dossier correspondiente |

No es un especialista universal infalible. Puede resolver cuestiones dentro de su competencia y solicitar apoyo de laboratorios o especialistas cuando excedan sus conocimientos. No sustituye a Medicina, TÁCTICA, SENSORES, CONN ni INGENIERÍA.

## 5. Sistemas e información

Consulta autorizada de observaciones, biblioteca/base científica, análisis y comparación de datos, expedientes de contactos, tareas de investigación y sus resultados, información cartográfica y propuestas S11, simulaciones científicas si existen capacidades, solicitudes de sondas y estudios de muestras según permisos y equipos reales.

Reutilizar [dominio Ciencia](../../gameplay/science/README.md), [modelo de análisis](../../gameplay/science/sensor_analysis_model.json) y [consola Ciencia](../../gameplay/ship_operations/consoles/science/README.md). El catálogo histórico del dominio incluye operaciones de adquisición; en Valhalla la vigilancia, adquisición instrumental y seguimiento ordinarios son responsabilidad de SENSORES. CIENCIA define necesidades científicas y solicita observaciones, no crea otro motor sensor. No diseñar aún menús LCARS ni afirmar disponibilidad de simulación, sondas, laboratorios o equipos sin validación.

## 6. Flujo de investigación y conocimiento

1. Recibir pregunta, orden o transferencia de observaciones autorizadas.
2. Revisar evidencia, contexto, calidad, procedencia y conocimientos propios o de base de datos accesible.
3. Formular hipótesis y comparar explicaciones.
4. Si faltan datos, solicitar observaciones específicas a SENSORES o apoyo de especialista, laboratorio o estudio autorizado.
5. Evaluar riesgos, confianza y alternativas; distinguir dato confirmado, estimación, hipótesis, contradicción y desconocido.
6. Informar al mando efectivo cuando sea relevante; transmitir resultados a destinatarios autorizados.
7. Registrar conclusiones con procedencia, confianza y vínculo a datos originales; mantener tareas pendientes y revisar ante nueva evidencia.

Reutilizar [tarea de análisis entrante](../../gameplay/ship_operations/consoles/science/incoming_analysis_task_contract.json), [handoff SENSORES → CIENCIA](../../gameplay/ship_operations/interconsole/sensor_to_science_analysis_handoff.json) y [F06-P03](../../../proyecto/docs/roadmap/master/fases/F06/MEMORIA_CIENCIA_EVENTOS_P03.md). Los hallazgos se incorporan al mismo dossier persistente, sin sobrescribir observaciones de Sensores ni crear duplicados. Una hipótesis no se convierte en verdad por guardarla. CoreRPG confirma estado y eventos efectivos; no equiparar cálculo o candidato a informe, transferencia o commit real.

**DEC-0021 conserva precedencia para Valhalla:** resultados ordinarios fiables, correctos, completos e inmediatos de propiedades observables cuando el refit esté operativo. No pedir reescaneos de relleno ni reducir prestaciones por rango. Una investigación auténtica sobre la naturaleza de un fenómeno puede necesitar datos nuevos, tiempo y especialistas; distinguir esta necesidad de una espera artificial para obtener lecturas ordinarias. No filtrar verdad oculta ni inventar resultados con IA.

## 7. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo; revisar estudios, observaciones, órdenes, prioridades y riesgos |
| Durante | Analizar datos, atender peticiones y coordinar investigación |
| Durante | Supervisar estudios en curso y consultar conocimiento autorizado |
| Según necesidad | Solicitar datos o colaboración y comunicar conclusiones pertinentes |
| Incidencias | Priorizar estudios urgentes, evaluar riesgos y asesorar a MANDO |
| Final | Transmitir asuntos pendientes, hallazgos, incertidumbres y prioridades |

Puede haber guardias tranquilas sin fenómenos ni investigaciones urgentes. No inventar anomalías o acciones artificiales. Las tareas pueden continuar entre guardias, manteniendo identidad, progreso y datos; el relevo no reinicia investigaciones. El personal puede actuar autónomamente con jugador ausente mediante agenda y decisiones existentes.

## 8. Autonomía, autoridad y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Analizar datos disponibles y consultar referencias autorizadas | CIENCIA |
| Formular hipótesis, comparar resultados y revisar conclusiones | CIENCIA |
| Solicitar observaciones adicionales | CIENCIA, ejecución SENSORES según permisos |
| Solicitar colaboración de laboratorio o especialistas | CIENCIA dentro de atribuciones |
| Solicitar energía o recursos | CIENCIA; asignación OPS/autoridad competente |
| Reordenar investigaciones ordinarias | CIENCIA dentro de prioridades y órdenes |
| Advertir peligro y recomendar medidas | CIENCIA |
| Proponer lanzamiento de sonda, acercamiento o estudio arriesgado | CIENCIA; autorización y ejecución por responsables competentes |
| Cambiar destino, exponer nave a riesgo significativo o alterar misión | MANDO/autoridad competente |
| Autorizar primer contacto o vulnerar restricciones de no interferencia | Autoridad competente conforme a protocolos; no es prerrogativa de CIENCIA |

El oficial científico asesora y ejecuta tareas científicas autorizadas, no asume decisiones de navegación, combate, diagnóstico clínico ni representación diplomática. Los hallazgos urgentes se comunican al mando efectivo sin demoras artificiales y a las estaciones afectadas conforme a permisos. Reutilizar F04/F05, S18 y [protocolo de informes](../../gameplay/chain_of_command/bridge_watch_reporting_protocol_v0.1.md). La cualificación no concede mando ni acceso irrestricto.

## 9. Emergencias y ejemplo operativo

Sensores detecta una anomalía gravitacional y entrega medidas observadas. CIENCIA compara los datos con conocimiento disponible, evalúa posibles causas y efectos, solicita información adicional solo cuando sea necesaria, comunica a MANDO y CONN la incertidumbre y riesgos, y recomienda alternativas. MANDO decide el curso de acción y CONN ejecuta navegación autorizada. Si nuevos datos contradicen la hipótesis, CIENCIA la revisa y preserva su procedencia. No se garantiza explicación inmediata de fenómenos extraordinarios.

| Situación | Actuación |
|---|---|
| Anomalía espacial | Interpretar datos y evaluar consecuencias |
| Radiación o entorno peligroso | Estimar riesgos, recomendar protección y avisar a responsables |
| Combate | Apoyar con análisis científicos pertinentes a defensas o fenómenos; TÁCTICA conserva S09 |
| Daños o lecturas contradictorias | Revisar calidad de observaciones, coordinar con SENSORES/INGENIERÍA |
| Exploración planetaria | Interpretar datos físicos, atmosféricos, biológicos y ambientales |
| Hallazgo biológico | Investigar con especialistas; Medicina mantiene autoridad clínica |
| Primer contacto | Apoyar análisis de tecnología, cultura o fenómeno dentro de competencia, sin asumir contacto diplomático |

MANDO podrá elevar CIENCIA a crítico si el análisis es imprescindible para la seguridad o misión, revisando la condición cuando cambie el contexto.

## 10. Coordinación con estaciones y S11

| Estación | Relación con CIENCIA |
|---|---|
| MANDO | Informes, asesoramiento, órdenes y prioridades |
| OPS | Solicitud de recursos y coordinación de investigaciones |
| CONN | Riesgos, fenómenos y recomendaciones para navegación |
| TÁCTICA | Análisis de fenómenos y propiedades relevantes para defensa |
| COMUNICACIONES | Apoyo científico a señales, lingüística y primer contacto según especialidad |
| SENSORES | Observaciones, solicitudes adicionales y handoff |
| INGENIERÍA | Capacidades técnicas, límites y apoyo especializado |

CIENCIA coordina con laboratorios, especialistas y Enfermería cuando corresponda, sin dimensionarlos todavía. Astrometría (S11) puede visualizar y solicitar estudios mediante [handoff S11 → CIENCIA](../../gameplay/ship_operations/interconsole/s11_astrometrics_to_science_study_v0.1.json); CIENCIA conserva interpretación científica, no controla rutas ni ejecuta maniobras. No confundir propuesta visual con observación nueva o conclusión confirmada. La integración S11 está pendiente.

## 11. Formación y habilitaciones

Propuesta de competencias: ciencias espaciales, física y astrofísica, metodología científica, análisis de anomalías, interpretación de datos, evaluación de riesgos, protocolos de exploración y emergencia, comunicación de incertidumbre y coordinación multidisciplinar. No exigir dominio avanzado de todas las especialidades: permitir perfiles y consultas a especialistas. Reutilizar [currículo existente Ciencias/Sensores](../../gameplay/careers/academy_path/curriculum/branches/science_sensors/branch_curriculum_v1_0.json) como antecedente de formación y evaluación, sin imponer todos sus cursos ni rediseñar Academia.

Cualificación profesional vigente, experiencia pertinente acreditada y evaluación favorable conforme a **§2 bis** son requisitos obligatorios para titularidad ordinaria junto al mínimo teniente. Formación cruzada OPS y SENSORES ya prevista; no se propone doble habilitación universal obligatoria. Quien efectivamente cubra cualquiera de dichas consolas debe poseer habilitación real y autorización suficiente.

## 12. Sustituciones y continuidad

- **CIENCIA → SENSORES:** primera opción interna aprobada para suplencia técnica breve si habilitación real, disponibilidad, aptitud, autorización y relevo efectivos, con CIENCIA liberable o realmente cubierta.
- **CIENCIA → OPS:** cobertura técnica breve aprobada si habilitada, disponible y liberable; no confiere titularidad ordinaria de OPS ni segunda autoridad de guardia. Especialmente cuando OPS asume MANDO. No confundir cualificación de operaciones con mando temporal.
- **Conflicto:** CIENCIA no cubre simultáneamente OPS y SENSORES ni abandona su propia cobertura crítica. MANDO selecciona solución real y pide refuerzo si procede; no introducir prioridad universal nueva.
- **Ausencia breve propia:** si CIENCIA es liberable, mantener investigaciones y automatismos disponibles con autorización, sin fingir trabajo manual. Si necesita cobertura presencial, utilizar otro profesional científicamente habilitado disponible. No se fija a SENSORES como sustituto habitual de CIENCIA sin estudio y cualificación específicos.
- **Baja prolongada/persistente:** refuerzo cualificado de Servicio General u otra dotación disponible, respetando requisitos de titularidad ordinaria, aptitud, descansos y guardias programadas. Relevo interno solo transitorio.

Preservar identidad, agenda, tareas pendientes, desplazamiento y transferencia efectiva; no doble cómputo ni asignaciones incompatibles. Ante carencia real escalar y adaptar la actividad conforme a protocolo.

## 13. Integración y petición de dictamen

Star Trek fija funciones profesionales, rango, rama, cualificación, experiencia necesaria y competencias específicas. CoreRPG conserva identidad, historial profesional, conocimientos, capacidades, agenda, autoridad, decisiones y consecuencias persistentes; F06, Ciencia, S11, F11, S18 y contratos existentes se reutilizan. HOST y Unreal representan estado autorizado. No crear un motor científico, de experiencia, agenda, permisos o mando paralelo.

**DICTAMEN DEFINITIVO DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** validada la ficha profesional completa; titular ordinario mínimo **teniente de Ciencias**, con cualificación científica vigente, **experiencia científica operativa pertinente acreditada** y **evaluación favorable sustentada en evidencias profesionales F11** (véase §2 bis). El rango se justifica por madurez de criterio y asesoramiento, **no por criticidad**; CIENCIA sigue siendo normalmente liberable. Se mantienen los límites SENSORES/OPS/S11/Medicina/TÁCTICA, autonomía científica y suplencias breves condicionadas, sin doble habilitación universal. **S05 autorizado a preparar INGENIERÍA 08/08** para revisión individual. Pendientes implementación/verificación técnica de evaluaciones F11, identificadores de cualificaciones, permisos, integración CoreRPG/HOST/UE y pruebas; no se certifica runtime ni se altera F11. PR #274 permanece en borrador, sin fusionar.
