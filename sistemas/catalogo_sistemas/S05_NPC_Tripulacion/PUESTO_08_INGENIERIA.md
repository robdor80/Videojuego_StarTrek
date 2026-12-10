# S05 — Puesto 08/08: INGENIERÍA

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO por Control Maestro General**: rango mínimo teniente de Operaciones, especialidad Ingeniería, cualificación profesional vigente, experiencia acreditada y evaluación favorable conforme a F11; **no implementado**.
**Ámbito:** puente principal USS Enterprise NCC-1701-D, Valhalla (Galaxy Refit A2).
**Base:** [dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [OPS](./PUESTO_02_OPS.md) y [CIENCIA](./PUESTO_07_CIENCIA.md), siete puestos precedentes aprobados en diseño.

## 1. Identidad, requisitos y dotación

INGENIERÍA (station_id existente `engineering_aux`, tipo `engineering`) supervisa técnicamente la nave desde el puente y enlaza con Ingeniería principal y los equipos de intervención. No es una segunda sala de máquinas ni un duplicado de OPS.

| Concepto | Requisito |
|---|---|
| Rango mínimo titular ordinario | **Teniente (`lieutenant`)**, superiores admisibles |
| División y especialidad | Operaciones (`operations`), Ingeniería (`engineering`) |
| Cualificación | Ingeniería profesional vigente y adecuada a funciones de puente |
| Experiencia | Previa, operativa, pertinente, acreditada y evaluada favorablemente |
| Asignación | Destino, aptitud, disponibilidad y permisos válidos |
| Mando temporal | No requerido para titularidad de Ingeniería |
| Formación complementaria | OPS si habilitado; no obligatoria universalmente |
| Criticidad | Variable; elevable por MANDO |
| Dotación | Una plaza por turno, seis profesionales dentro de los 48 del puente |

Reutilizar [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json) y [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json). No crear identificadores de cualificación antes de conciliar catálogo.

## 2. Justificación y trayectoria

El criterio no deriva de criticidad fija: deriva de madurez profesional para interpretar telemetría, identificar causas y fallos en cascada, elegir intervenciones seguras y recomendar al mando qué capacidades conserva realmente la nave. Conocimientos, inteligencia, rango, experiencia y cualificación no son intercambiables. Un ingeniero joven puede destacar en su especialidad sin estar preparado aún para titularidad de guardia en puente.

| Rango | Trayectoria orientativa, no obligatoria |
|---|---|
| Alférez | Mantenimiento, diagnóstico, reparaciones y trabajo técnico en equipos |
| Teniente júnior | Especialización, guardias supervisadas y responsabilidad progresiva |
| Teniente | Elegible para Ingeniería de puente si reúne todos los requisitos |
| Teniente comandante y superiores | Posibilidad de mayores responsabilidades y jefatura por nombramiento |

No imponer paso por un puesto concreto, años, misiones, XP, ni todos los cursos ENG. El mínimo no es regla de acceso a toda Ingeniería ni de jefatura departamental.

## 3. Acreditación de experiencia

Aplicar el criterio F11 ya aprobado para CIENCIA, adaptado a Ingeniería: [modelo de evidencias](../../gameplay/careers/starfleet_service/professional_evidence_model.json) y [reglas de carrera](../../gameplay/careers/starfleet_service/career_progression_rules.json). Evidencias pertinentes y suficientes: `operational_event_log`, `service_record`, `qualification_history`, `mission_debrief`, `formal_report` o `supervisor_observation`; no exigir todas. Ejemplos: diagnóstico y reparación acreditados, guardia técnica supervisada, intervención ante daños, trabajo sobre propulsión/energía o sistemas críticos, coordinación de equipos y trabajos equivalentes con responsabilidad real. No exigir haber sufrido una emergencia real.

Evaluación por superior/evaluador competente que contraste ejecución técnica, procedimiento, criterio, comunicación, trabajo en equipo, gestión de presión y preparación para responsabilidad: interpretar síntomas y evidencia; valorar límites y riesgos; decidir acciones técnicamente seguras; coordinar intervención e informar al mando. No exigir dominio de todas las especialidades: puede apoyarse en especialistas.

Resultado conceptual apto/no apto/pendiente de evidencias, con motivos y referencias. Solo apto más requisitos restantes permite considerar un destino ordinario; no lo concede automáticamente ni confiere mando. Rango, título, antigüedad, afinidad o IA no sustituyen evidencias; IA puede resumir pero no fabricar hechos. NPC procedurales: experiencia previa solo desde historial persistente, consistente y autorizado. Mantener incertidumbre y permisos de consulta. No crear un motor de evaluación nuevo; verificador y mapeos F11/CoreRPG pendientes.

## 4. Responsabilidades

| Área | Función |
|---|---|
| Estado técnico | Supervisar telemetría, fallos, disponibilidad y restricciones |
| Energía | Generación, reservas, distribución física, límites, averías y ejecución técnica autorizada |
| Propulsión | Estado de warp/impulso y capacidad segura; CONN conserva navegación y pilotaje |
| Integridad | Daños estructurales, contención, soporte vital y sistemas afectados |
| Diagnóstico | Distinguir síntomas, causa probable, fallos encadenados y datos insuficientes |
| Recuperación | Proponer prioridades, coordinar diagnóstico, reparación, aislamiento y recuperación |
| Mantenimiento | Coordinar necesidades y avisos con Ingeniería principal y equipos responsables |
| Asesoramiento | Comunicar capacidades, riesgos, alternativas y estimaciones justificadas a MANDO/OPS |

## 5. Información y sistemas

Reutilizar [modelo de estaciones](../../gameplay/ship_operations/bridge_station_model.json), cuyos sistemas típicos para engineering son power, propulsion_monitoring, damage_control y engineering_status; [modelo de energía](../../gameplay/ship_operations/power_allocation_model.json) y [familia consola Ingeniería](../../gameplay/ship_operations/consoles/engineering/README.md), todavía pendiente de definición detallada. Acceso a datos autorizados de generación, reservas, transferencias, fallos, propulsión, integridad, órdenes y tareas técnicas en la medida en que existan capacidades. No certificar telemetría ni controles LCARS aún. No introducir otro modelo de energía/daños ni control paralelo del motor.

## 6. Fronteras con OPS e Ingeniería principal

OPS coordina necesidades, prioridades y asignaciones de recursos dentro de su autoridad; INGENIERÍA determina viabilidad técnica, restricciones y ejecuta o coordina cambios autorizados; MANDO resuelve prioridades fuera de la autonomía delegada. Ejemplo: TÁCTICA solicita más energía; OPS evalúa prioridades globales; Ingeniería verifica capacidad, riesgos y ejecuta técnicamente cuando corresponda. No duplicar acciones, ni crear energía, ni confundir una orden con un cambio efectivo. Respetar [solicitud Sensores → OPS](../../gameplay/ship_operations/interconsole/sensor_to_operations_power_request.json) y modelo energético.

Ingeniería principal conserva intervención física, equipos, mantenimiento y gestión interna conforme a su autoridad. El oficial de puente coordina necesidades técnicas, solicita diagnóstico/reparación, puede actuar remotamente solo si sistema, permiso y procedimiento lo permiten; no manda automáticamente sobre el jefe departamental ni ejecuta presencialmente desde el puente. El cargo existente `chief_engineering_officer` es diferente de la plaza rotatoria: su titular puede cubrirla si cualificado, asignado y con agenda compatible; sin doble cómputo ni mando de guardia automático. No dimensionar departamento, equipos o jefaturas todavía.

## 7. Guardia y flujo técnico

Inicio: relevo, estado, averías, restricciones, órdenes y trabajos pendientes. Durante: supervisar, atender incidencias y peticiones, coordinar mantenimiento y cambios autorizados. Ante fallo: verificar síntomas y procedencia, diagnosticar o pedir especialista, valorar consecuencias, advertir al mando, recomendar alternativas, solicitar recursos a OPS y coordinar ejecución con Ingeniería principal. Verificar resultado real y registrar progreso, capacidad residual e incertidumbre; al final entregar trabajos pendientes y restricciones. No reiniciar tareas por cambio de guardia, no fabricar averías en guardias tranquilas. El jugador ausente no detiene la actividad legítima.

## 8. Autonomía, órdenes y emergencias

| Decisión | Competencia propuesta |
|---|---|
| Consultar estado, diagnosticar y realizar comprobaciones permitidas | Ingeniería |
| Solicitar intervención de equipos y mantenimiento ordinario | Ingeniería dentro de atribuciones |
| Aislar fallo, conmutar redundancia o restablecer sistema | Ingeniería si autorizado por procedimientos, capacidad y permisos |
| Redistribuir energía entre necesidades de misión | OPS/autoridad competente; ejecución técnica según contrato |
| Recomendar limitar warp, proteger soporte vital o suspender sistema | Ingeniería; informar al mando y afectados |
| Alterar misión, comprometer recursos críticos o asumir riesgos fuera de delegación | MANDO/autoridad competente |
| Protección inmediata ante peligro | Solo automatismos o actuación de emergencia previstos y autorizados; informar y registrar |

No conceder permisos de eyección, parada de sistemas críticos, sobrecarga o intervención física por mera ocupación de consola; respetar reglas existentes y capacidad real. Si no puede actuar, comunicar carencia y solicitar autoridad/refuerzo. MANDO eleva criticidad de Ingeniería ante daño grave o necesidad técnica imprescindible, sin rebajar puestos mínimos protegidos.

Ejemplo: impacto reduce generación y capacidad de transferencia. Ingeniería detecta caída, informa de límites y recomienda reducir consumos o aislar fallo; OPS reevalúa asignaciones y MANDO decide prioridades cuando proceda; equipos reparan según competencia. TÁCTICA y CONN reciben capacidades reales; no se recupera energía ni integridad hasta confirmación autoritativa. Distinguir pérdida de energía de daño físico.

## 9. Coordinación

MANDO: estado, riesgos, recomendaciones, órdenes. OPS: recursos y ejecución coordinada. CONN: capacidad y restricciones de propulsión. TÁCTICA: capacidad técnica de armamento/escudos sin operar su misión táctica. COMUNICACIONES: estado técnico de equipos sin gestionar canales. SENSORES: averías y capacidad instrumental sin alterar observaciones; CIENCIA: apoyo técnico y límites de investigación. Ingeniería principal, mantenimiento, control de daños, Seguridad y Enfermería: coordinación según competencias, permisos y ubicación efectiva. No sustituir SENSORES/F06, S09, CONN/S11 ni S18; reutilizar F04/F05/F11 y [protocolo de informes](../../gameplay/chain_of_command/bridge_watch_reporting_protocol_v0.1.md).

## 10. Formación y sustituciones

Reutilizar [currículo Ingeniería](../../gameplay/careers/academy_path/curriculum/branches/engineering/branch_curriculum_v1_0.json): generación, distribución, propulsión, diagnóstico, aislamiento, reparación priorizada, control de daños, sistemas encadenados, guardia y emergencia; no imponer todos los cursos ni rediseñar Academia.

INGENIERÍA → OPS: posibilidad ya aprobada de cobertura técnica breve si habilitación OPS real, aptitud, disponibilidad, autorización, relevo efectivo y puesto de origen liberable o cubierto; no convierte a Ingeniería en titular de OPS ni segundo al mando. CIENCIA sigue como primera candidata según secuencia aprobada para OPS cuando OPS asume MANDO. No imponer habilitación cruzada universal. OPS permanece crítico; no designarlo sustituto habitual de Ingeniería por mera afinidad. Para ausencia breve de Ingeniería, si liberable, autorización y automatización/transferencia realmente disponible; si requiere cobertura, personal real habilitado y disponible sin abandonar otro puesto crítico. No proponer sustituto interno fijo sin evidencia. Baja prolongada: refuerzo profesional cualificado de Servicio General u otra dotación disponible para el resto y guardias programadas posteriores, respetando aptitud, descanso y titularidad; si no existe, declarar carencia y escalar. Cuando sea crítica no abandonar sin cobertura.

## 11. Integración y aceptación

Star Trek define requisitos y competencias específicas de Valhalla; CoreRPG conserva identidades, expedientes, asignaciones, permisos, decisiones, estado y efectos autoritativos, persistencia y agenda. HOST/Unreal/LCARS consumen estado y órdenes autorizadas sin crear otro motor. Pendientes: IDs de cualificación, verificación de experiencia F11, límites técnicos reales, consumidores de energía/daños/propulsión, permisos, automatización, pruebas de relevos e integración. Verificar en implementación: rechazo de rango inferior o experiencia no acreditada en titularidad ordinaria; aceptación solo con todos los requisitos; relevo técnico OPS sin mando; respeto a criticidad; energía y recuperación sin duplicación ni estados ficticios; persistencia de averías y tareas. No son pruebas ejecutadas.

**DICTAMEN DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** aceptados el rango mínimo **teniente**, división **Operaciones**, departamento **Ingeniería**, cualificación profesional de Ingeniería de puente y experiencia operativa pertinente acreditada con **evidencias F11 y evaluación profesional favorable**. La exigencia de rango obedece a criterio y responsabilidad técnica, **no a criticidad**; conserva posibilidad de liberación contextual. Se respetan las fronteras OPS/Ingeniería principal/MANDO, las atribuciones ante emergencias, la formación cruzada condicionada y los límites de autorizaciones. No se exigen años, misiones, XP, todos los cursos ENG ni experiencias de emergencia real como requisito obligatorio. **8/8 puestos del puente aprobados en diseño.** Queda **autorizado el estudio y dimensionamiento documental de Ingeniería principal** en S05, **no su implementación funcional** ni una duplicación de los contratos CoreRPG/energía/daños. La PR permanece abierta en borrador. Pendientes: identificación técnica de cualificaciones, verificación efectiva F11, permisos, automatización, integración y pruebas runtime.
