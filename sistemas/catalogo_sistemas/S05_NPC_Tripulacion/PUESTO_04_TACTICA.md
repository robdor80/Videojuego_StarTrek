# S05 — Puesto 04/08: TÁCTICA

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO** por Control Maestro General el 10/12/2026, incluida la formación cruzada SENSORES → TÁCTICA bajo requisitos de habilitación real y autoridad limitada. No implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md); MANDO, OPS y CONN aprobados en diseño.

## 1. Identidad, requisitos y dotación

TÁCTICA es el puesto responsable del armamento, escudos, defensa y coordinación táctica. Es una plaza de cobertura efectiva permanente.

| Concepto | Requisito definitivo aprobado en diseño |
|---|---|
| Rango mínimo de titular ordinario | Teniente (`lieutenant`); admite rangos superiores |
| División | Operaciones (`operations`), obligatoria para titular ordinario |
| Preparación profesional | Cualificación efectiva de Táctica y Seguridad, con cursos, formación especial y evaluación apropiados |
| Asignación | Destino o designación válida, disponibilidad, aptitud y permisos vigentes |
| Dotación | Una plaza por turno; seis profesionales rotatorios, incluidos en los 48 del puente |
| Criticidad | Permanente, incluso en navegación tranquila |

Se reutilizan los catálogos existentes de [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json) y [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json). No se inventan identificadores de cualificaciones ni un cargo institucional nuevo. Un oficial con rango de teniente puede ocupar TÁCTICA sin ser jefe departamental. El rango no sustituye la formación ni confiere mando del puente.

## 2. Relación con el jefe de Seguridad

Siguiendo como referencia funcional a Worf en TNG, el jefe de Seguridad (`chief_security_officer`) podrá ocupar personalmente TÁCTICA si cumple los mismos requisitos. El cargo departamental no se confunde con el puesto de guardia ni con el cargo existente de jefe táctico (`chief_tactical_officer`).

| TÁCTICA | Jefe de Seguridad |
|---|---|
| Puesto operativo del puente | Cargo departamental |
| Control de armamento y defensas | Dirección de personal y seguridad interior |
| Evaluación de amenazas y coordinación de respuesta | Organización de patrullas, servicios e incidentes de su departamento |
| Asignación de guardia | Puede disponer de agenda propia |
| Subordinación al mando efectivo durante guardia | Autoridad profesional/departamental conforme a su cargo |

Una persona podrá ejercer ambas funciones cuando sea compatible. Si ocupa la plaza ordinaria de un turno cuenta una sola vez dentro de sus ocho integrantes; si releva a un titular, ocupa la misma plaza temporalmente sin crear otra. Se preserva la cobertura de Seguridad mediante delegación y responsables disponibles; no hay dos asignaciones presenciales incompatibles ni doble cómputo. La organización concreta de la jefatura de Seguridad se determinará al estudiar ese departamento. Un jefe de Seguridad de mayor rango no adquiere mando del puente por ese motivo.

## 3. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Armamento | Control de sistemas ofensivos instalados y disponibles |
| Escudos | Control y supervisión de defensas |
| Amenazas | Evaluación táctica de contactos conocidos y comunicación de incertidumbre |
| Combate | Ejecución de órdenes tácticas válidas |
| Protección | Proponer y aplicar medidas defensivas autorizadas |
| Seguridad interior | Enlace operativo y coordinación de respuesta |
| Abordajes | Coordinar respuesta con Seguridad dentro de competencias |
| Preparación | Mantener disponibilidad y conocer limitaciones de sistemas tácticos |
| Asesoramiento | Presentar opciones, riesgos y consecuencias al mando efectivo |

## 4. Sistemas e información de la estación

Armamento fáser y torpedos, escudos, blindaje desplegable si instalado, sensores tácticos, selección de objetivos y control de tiro, rayo tractor en su función táctica, evaluación de amenazas y coordinación con Seguridad.

Cada sistema se utiliza únicamente si está instalado, operativo, permitido por su configuración y accesible al actor habilitado. La superioridad tecnológica prevista de Valhalla no equivale a equipamiento instalado ni capacidad runtime demostrada. La disponibilidad del rayo tractor u otros sistemas compartidos se concilia con sus contratos y usos autorizados, sin crear otro controlador. La presentación LCARS y permisos concretos quedan pendientes.

Reutilizar [estado táctico](../../gameplay/tactical/tactical_state.json), [bucle táctico](../../gameplay/tactical/README.md) y [reconocimiento de amenazas de Valhalla](../../gameplay/conflict/enterprise_d_valhalla_threat_recognition_v0.1.json). No duplicar contactos, estado de escudos, munición, armas ni soluciones de tiro. Los contactos derivan de información conocida de Sensores, no de la verdad oculta del universo.

## 5. Fronteras profesionales

| Puesto/departamento | Competencia |
|---|---|
| SENSORES | Detectar, identificar y seguir contactos |
| TÁCTICA | Interpretar su relevancia como amenaza y coordinar respuesta defensiva/ofensiva autorizada |
| Seguridad | Protección física de instalaciones y personas, intervención y servicios interiores |
| MANDO | Dirección operativa, decisiones superiores y autorización dentro de atribuciones |

TÁCTICA solicita información adicional cuando procede, no reemplaza la vigilancia ordinaria de SENSORES. OPS coordina recursos/energía; INGENIERÍA determina capacidad y estado técnico. TÁCTICA no repara equipos ni decide maniobras de vuelo por cuenta propia. Las solicitudes a Seguridad no conceden autoridad departamental ilimitada.

## 6. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo, órdenes, postura y novedades |
| Inicio | Comprobar armamento, defensas, disponibilidad, contactos y amenazas conocidas |
| Durante | Supervisar situación táctica y preparación de sistemas |
| Durante | Coordinar incidencias pertinentes con Seguridad |
| Según necesidad | Solicitar informes y recursos; asesorar a MANDO |
| Incidencias | Proponer respuestas y ejecutar actuaciones autorizadas |
| Final | Transmitir contactos, órdenes, estado, limitaciones e incidencias al relevo |

El NPC puede supervisar sin generar actuaciones artificiales en periodos tranquilos; responde a eventos reales sin depender del jugador.

## 7. Decisiones autónomas y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Evaluar contactos y amenazas | TÁCTICA |
| Solicitar información a SENSORES | TÁCTICA |
| Comprobar disponibilidad de armamento | TÁCTICA |
| Preparar sistemas | TÁCTICA dentro de protocolos y órdenes vigentes |
| Solicitar energía adicional | TÁCTICA, coordinando con OPS |
| Solicitar intervención de Seguridad | TÁCTICA dentro de atribuciones |
| Recomendar alerta amarilla o roja | TÁCTICA |
| Cambiar alerta general | MANDO competente o automatismo autorizado |
| Ordenar un ataque | Autoridad de mando competente |
| Ejecutar orden de fuego | TÁCTICA, con autorización, capacidades y reglas aplicables |
| Responder ante peligro inmediato | Solo dentro de autoridad de emergencia/defensa y protocolos vigentes |

Una clasificación hostil no autoriza automáticamente el fuego. Se reutilizan [reglas de enfrentamiento](../../gameplay/conflict/war_authority_rules_of_engagement_contract_v0.1.json), [estados de alerta](../../gameplay/ship_operations/alert_state_model.json) y contratos F04/F05 de autoridad y órdenes. Respetar identidad, autoridad, órdenes, jurisdicción, restricciones, proporcionalidad y legítima defensa; no inventar permisos ni cambiar el estado político del conflicto por la mera clasificación de amenaza. Las excepciones o infracciones modeladas se resuelven según los contratos existentes y consecuencias persistentes, sin añadir aquí reglas universales.

## 8. Emergencias y combate

Secuencia ilustrativa del comportamiento profesional: recibir información conocida de Sensores; evaluar amenaza; informar y asesorar a MANDO; preparar sistemas conforme a órdenes; coordinar recursos con OPS, limitaciones con INGENIERÍA y maniobras con CONN; ejecutar actuaciones autorizadas; reevaluar resultados e informar. En amenazas interiores coordinar con Seguridad y mando efectivo; no asumir personalmente una intervención física incompatible con la cobertura del puente.

La experiencia, conocimientos y personalidad pueden influir en valoraciones y recomendaciones mediante los mecanismos genéricos existentes o pendientes de CoreRPG. No se garantiza acierto ni se inventan bonificaciones. **S09 — Combate espacial** conserva la resolución de combate, efectos, daños y reglas tácticas del dominio; S05 define quién ocupa la estación, sus capacidades, agenda y comportamiento profesional. No se diseña ni implementa otro sistema de combate.

## 9. Coordinación con estaciones y departamentos

| Estación | Relación con TÁCTICA |
|---|---|
| MANDO | Órdenes, informes de amenaza y asesoramiento |
| OPS | Solicitudes de recursos y energía |
| CONN | Coordinación de maniobras autorizadas |
| COMUNICACIONES | Identificación, advertencias y mensajes autorizados |
| SENSORES | Contactos, posiciones y capacidades conocidas |
| CIENCIA | Informes de fenómenos que afecten a las defensas |
| INGENIERÍA | Disponibilidad y limitaciones de armamento y escudos |

TÁCTICA es enlace operativo con Seguridad para incidentes interiores, activación de equipos de respuesta, protección de instalaciones críticas, abordajes, visitantes, equipos de desembarco y refuerzos. Si coincide con el jefe de Seguridad, podrá ejercer sus atribuciones compatibles desde el puente y delegar actuaciones físicas. Reutilizar [Seguridad](../../gameplay/security/README.md) y S18 para identidad, autenticación y acceso; no duplicar credenciales ni permisos. No dimensionar aún Seguridad ni otros departamentos.

## 10. Formación y habilitaciones

Se ha comprobado el [currículo existente de Seguridad/Táctica](../../gameplay/careers/academy_path/curriculum/branches/security_tactical/branch_curriculum_v1_0.json):

| Curso existente | Denominación |
|---|---|
| SEC-201 | Seguridad y Táctica II |
| SEC-202 | Seguridad y Táctica III |
| SEC-203 | Operaciones tácticas integradas |
| SEC-101 | Seguridad/Táctica avanzada I |
| SEC-102 | Seguridad/Táctica avanzada II |

Formación profesional requerida propuesta: táctica espacial, armamento, defensas, evaluación de amenazas, seguridad interna, reglas de enfrentamiento, coordinación de equipos y protocolos de emergencia. Reutilizar los contenidos y evaluación existentes, sin crear otra Academia ni imponer al jugador realizar íntegramente los cinco cursos. Pendiente equivalencia exacta entre formación, acreditación y habilitación efectiva, y conciliación con la simplificación prevista de la Academia. Los cursos documentados no prueban una cualificación efectiva por persona.

## 11. Relevo técnico breve SENSORES → TÁCTICA

**Formación cruzada SENSORES → TÁCTICA APROBADA EN DISEÑO por propietario y Control Maestro General (10/12/2026).** Su ejecución no se considera implementada y no acredita que el personal ya tenga dicha habilitación.

Se propone SENSORES como primera opción de relevo técnico interno de TÁCTICA por su familiaridad con contactos y seguimiento. Se añade formación complementaria específica en Táctica a la ya prevista para cubrir COMUNICACIONES. La familiaridad con sensores no es cualificación táctica: debe existir habilitación efectiva para las operaciones que asumirá, aptitud, disponibilidad y autorización válida.

- Ausencia breve: SENSORES habilitado y temporalmente liberable cubre técnicamente TÁCTICA, tras relevo efectivo. Aunque pertenezca a Ciencias, no cambia de división, no adquiere titularidad ordinaria, cargo de jefe de Seguridad ni autoridad de mando.
- Si SENSORES es crítico, está cubriendo otra estación o carece de habilitación, no se deja desatendido ni se duplica su identidad; buscar otro candidato real cualificado. No imponer una cadena de relevos inviable.
- Si no existe candidato interno, solicitar refuerzo cualificado y gestionar la carencia conforme a las reglas ya aprobadas. Ausencia prolongada: personal disponible de Servicio General u otra dotación, con requisitos de titular ordinario cuando se cubra la plaza durante el resto de la guardia. Baja persistente: reemplazo guardia por guardia, respetando aptitud, descansos y disponibilidad.
- TÁCTICA no queda sin cobertura ordinaria ni se emplea como donante dejando otro puesto crítico sin atención. Los desplazamientos y relevos consumen tiempo; no hay doble asignación incompatible ni cambio permanente de turno.
- **Decisión definitiva sobre suplencia técnica:** rango mínimo de teniente y división Operaciones aplican al **titular ordinario** de TÁCTICA. Para una **suplencia brevísima de consola** desde SENSORES no se exige automáticamente el rango o la división del titular, pero sí **habilitación táctica de consola comprobada**, formación en seguridad del puesto y reglas de enfrentamiento, autorización individual y aptitud efectiva. La habilitación tendrá que cubrir las acciones necesarias para **mantener realmente atendida la estación crítica en la situación de ese momento**: si no permite una respuesta táctica indispensable, no se contará como cobertura suficiente. Operar la consola no crea cargo de titular TÁCTICA ni de jefe de Seguridad; **tampoco autoriza a disparar** por sí mismo. Cualquier fuego requiere habilitación para armas/operación concreta, autoridad de mando o legítima defensa aplicable, validaciones de sistemas y reglas de enfrentamiento vigentes. Formación y permisos se verifican por persona y momento, nunca se infieren de trabajar en SENSORES.

La propuesta resuelve un hueco de formación cruzada en diseño, pero no acredita que cada turno tenga ya personal con esa habilitación ni cubre todas las ausencias simultáneas. La suficiencia de la dotación se verificará cuando estén definidos los ocho puestos y los refuerzos.

## 12. Integración y petición de dictamen

Star Trek fija puestos, formación, requisitos, normas específicas y competencias. CoreRPG conserva identidad, cualificaciones, disponibilidad, órdenes, autoridad, decisiones y consecuencias persistentes; S09 resuelve el dominio de combate, S18 aporta identidad/accesos, HOST y UE representan el estado autorizado. Reutilizar contratos de F04/F05/F11 y no duplicar motores.

**DICTAMEN DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** aceptados requisitos de titular (mínimo teniente, Operaciones, Táctica y Seguridad), funciones, límites de autoridad/uso de fuerza, compatibilidad del jefe de Seguridad y **SENSORES → TÁCTICA como primera opción condicionada de relevo breve**. No suponer que la formación de SENSORES basta, no otorgar fuego automático ni mantener la estación como cubierta si no se pueden ejercer las funciones críticas necesarias. Pendientes técnicos no bloqueantes de diseño: identificadores de cualificación, permisos LCARS, disponibilidad real de sistemas, integración CoreRPG/S09/S18 y pruebas. **S05 autorizado a preparar COMUNICACIONES 05/08**. Sin Codex ni implementación; la PR permanece Draft.
