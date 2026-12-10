# S05 — Puesto 06/08: SENSORES

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO** por Control Maestro General (10/12/2026), incluidas funciones, DEC-0021 y suplencia técnica breve CIENCIA → SENSORES con habilitación real. No implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) y [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md). MANDO, OPS, CONN, TÁCTICA y COMUNICACIONES aprobados en diseño.

## 1. Identidad, requisitos y dotación

SENSORES es el puesto encargado de detectar, buscar, localizar, medir, seguir y volver a observar elementos del universo materializado. Constituye un destino profesional inicial para oficiales jóvenes de Ciencias.

| Concepto | Requisito definitivo aprobado en diseño |
|---|---|
| Rango mínimo del titular ordinario | Alférez (`ensign`); admite rangos superiores |
| División | Ciencias (`sciences`) |
| Cualificación profesional | Sensores, real, vigente y adecuada a la nave |
| Formación complementaria | COMUNICACIONES y TÁCTICA conforme a la matriz aprobada |
| Asignación | Destino válido, disponibilidad, aptitud y permisos vigentes |
| Mando temporal | No requerido para la titularidad |
| Criticidad | Variable; temporalmente liberable bajo condiciones y elevable a crítico por MANDO |
| Dotación | Una plaza ordinaria por turno; seis profesionales rotatorios, incluidos en los 48 del puente |

Reutilizar [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json) y [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json). El identificador técnico exacto de la cualificación de Sensores queda pendiente de conciliación; no inventar otro. Rango, rama, cualificación, destino y autorización son dimensiones distintas.

## 2. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Vigilancia | Supervisar espacio circundante y novedades automáticas |
| Detección | Localizar naves, objetos, señales y fenómenos observables |
| Identificación | Determinar características observables y confianza |
| Seguimiento | Actualizar posición, vector y trayectoria de contactos relevantes |
| Exploración | Barridos de planetas, sistemas y sectores conforme a capacidades |
| Búsqueda | Localizar objetivos y firmas específicas |
| Análisis instrumental | Obtener, organizar, comparar y comunicar observaciones |
| Interferencias | Detectar y compensar degradaciones cuando existan medios |
| Información | Informar al mando efectivo de novedades relevantes |
| Distribución | Transferir datos a estaciones y destinatarios autorizados |

SENSORES obtiene y organiza observaciones; no interpreta en profundidad fenómenos científicos ni decide respuestas tácticas o navegación. El oficial puede iniciar actuaciones profesionales rutinarias autorizadas sin depender del jugador.

## 3. Sistemas bajo responsabilidad: reutilización F06

Se conserva íntegramente el diseño funcional existente de [consola de Sensores](../../gameplay/ship_operations/consoles/sensors/README.md) y [F06](../../../proyecto/docs/roadmap/master/fases/F06/README.md):

| Familia | Función |
|---|---|
| 01. Estado de sensores | Matrices, alcance, potencia, integridad, interferencia y operación |
| 02. Barridos | Corto, largo y focalizado; configuración cuando proceda |
| 03. Búsqueda/localización | Objetivos y firmas observables |
| 04. Contactos | Identificación, clasificación, consulta y marcado |
| 05. Seguimiento | Actualización y recuperación de contactos |
| 06. Lectura sensorial | Medidas y firmas |
| 07. Interferencias | Detección y compensación |
| 08. Configuración | Sensibilidad, resolución, filtros, perfiles y ajustes autorizados |
| 09. Resultados | Lecturas, comparación, guardado y transferencia conforme a permisos |
| 10. Diagnóstico | Autoprueba y solicitud de soporte técnico |

S05 no rediseña menús, motor de resolución ni modelos de contacto. Estas familias no implican que todas las capacidades estén disponibles o implementadas. F06 conserva sus pruebas de referencia y pendientes de integración, sin cambiar su estado. Los errores profesionales posibles no anulan la doctrina específica de fiabilidad de Valhalla.

## 4. Superioridad sensorial de Valhalla: DEC-0021

Prevalece la decisión autoral específica para la Enterprise-D modernizada, [contrato de superioridad sensorial](../../gameplay/ship_operations/sensor_resolution/enterprise_d_valhalla_sensor_superiority_v0.1.json), cuando el refit correspondiente esté instalado y operativo.

| Característica | Funcionamiento aprobado en diseño |
|---|---|
| Vigilancia automática | Adquisición y actualización de observaciones según contexto/capacidades |
| Operación manual | Disponible a demanda del oficial/jugador |
| Objetivos ordinarios | Lecturas fiables, correctas y completas de propiedades observables en contexto operativo |
| Análisis táctico ordinario | Una petición, resultado inmediato; sin grind ni esperas artificiales |
| Configuración avanzada | Disponible, no obligatoria para rutina |
| Excepciones extraordinarias | Tecnología singular o acontecimiento narrativo aprobado, con causa y procedencia |

No introducir falsas lecturas ordinarias, reescaneos de relleno, retrasos ficticios ni incertidumbre aleatoria para compensar rango o habilidad del operador. La aptitud profesional puede afectar la interpretación operativa, elección de actuaciones, gestión de incidencias y operaciones avanzadas/extraordinarias dentro de los contratos, nunca degradar artificialmente el rendimiento ordinario garantizado por DEC-0021. Los resultados correctos se basan en observaciones autorizadas del mundo existente; no filtrar verdad oculta ni información clasificada. NPC y jugador comparten resultados preparados; no se necesita LLM para resolver sensores. El objetivo técnico de respuesta del contrato es una meta de aceptación, no una capacidad certificada. No generalizar a otras naves.

## 5. Fronteras profesionales

| Puesto | Competencia |
|---|---|
| SENSORES | Obtiene, mide, organiza y entrega datos observables, incluidos paquetes tácticos disponibles |
| CIENCIA | Interpreta científicamente, formula explicaciones y nuevas conclusiones |
| TÁCTICA | Evalúa significado operativo de amenazas y respuesta defensiva/ofensiva autorizada |
| CONN | Utiliza datos pertinentes para navegación y maniobras |
| OPS | Decide asignaciones de recursos dentro de su autoridad |
| INGENIERÍA | Determina capacidades técnicas y ejecuta reparaciones |
| MANDO | Dirige la guardia, recibe informes y decide prioridades superiores |

No es obligatorio que CIENCIA o TÁCTICA intermedien los informes a MANDO. Ejemplo: Sensores detecta y mide una anomalía gravitacional, Ciencia investiga su naturaleza y CONN utiliza las observaciones para navegación segura. La clasificación instrumental/paquete táctico de DEC-0021 no otorga al operador de Sensores autoridad de armas, mando ni competencia científica universal.

## 6. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo, órdenes, contactos, incidencias y operaciones pendientes |
| Inicio | Comprobar estado, disponibilidad y restricciones del equipo |
| Durante | Supervisar vigilancia automática |
| Durante | Ejecutar barridos y búsquedas necesarios |
| Durante | Mantener seguimiento de contactos relevantes |
| Según necesidad | Informar a MANDO, transferir observaciones y solicitar apoyo |
| Incidencias | Investigar anomalías instrumentales, compensar o solicitar asistencia |
| Final | Transmitir novedades, operaciones, seguimiento y limitaciones al relevo |

Durante navegación tranquila puede permanecer supervisando, sin generar escaneos o acciones artificiales. No se crea una agenda paralela ni una evaluación continua mediante LLM.

## 7. Decisiones autónomas y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Realizar barridos rutinarios | SENSORES dentro de órdenes y capacidades |
| Identificar contactos detectados | SENSORES |
| Iniciar seguimiento relevante | SENSORES dentro de permisos, prioridades y capacidad |
| Ajustar sensibilidad/resolución | SENSORES según equipo, permisos y potencia asignada |
| Compensar interferencias | SENSORES dentro de capacidades y límites |
| Comparar lecturas anteriores | SENSORES con acceso autorizado |
| Comunicar datos | SENSORES a destinatarios autorizados |
| Solicitar análisis científico | SENSORES |
| Solicitar energía adicional | SENSORES |
| Autorizar recursos adicionales | OPS dentro de límites, o autoridad competente |
| Solicitar reparación de una matriz | SENSORES; ejecución técnica de INGENIERÍA |
| Modificar prioridades generales de misión | MANDO o autoridad competente |

Barridos activos que comprometan sigilo o contradigan órdenes/restricciones requieren autorización conforme a reglas vigentes; no se otorgan poderes generales por rango. El operador puede elegir procedimientos técnicamente válidos y debe informar de impedimentos o resultados. Validar actor, asignación, capacidad, permiso, recursos y estado mediante mecanismos existentes. No confundir solicitud, resultado calculado, comunicación efectiva y consecuencia confirmada.

## 8. Ejemplo autónomo de guardia

La Enterprise navega a Warp 6 y adquiere un contacto desconocido:

1. Vigilancia automática detecta el contacto si es observable.
2. El sistema obtiene el paquete de información previsto según DEC-0021 y el contexto.
3. El oficial revisa los resultados disponibles.
4. Informa al oficial al mando efectivo de la novedad relevante.
5. Transfiere los datos pertinentes a TÁCTICA y CONN conforme a permisos.
6. Mantiene seguimiento cuando proceda.
7. Comunica cambios relevantes.

Puede ocurrir con el jugador en su camarote o en cualquier actividad. No se fuerza una intervención del jugador ni se inventa una respuesta del capitán. El destinatario es el mando efectivo de guardia, no necesariamente el capitán ni el oficial presente de mayor rango. Reutilizar [protocolo de informes](../../gameplay/chain_of_command/bridge_watch_reporting_protocol_v0.1.md) y [verificación de autoridad](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md). Distinguir canal COMPUTADORA (acción/consulta) y OFICIAL AL MANDO (diálogo); hablar no ejecuta automáticamente un barrido. Core confirma eventos reales; resultados candidatos F06 no son informes pronunciados ni acciones completadas.

## 9. Emergencias y combate

| Situación | Actuación propuesta |
|---|---|
| Combate | Mantener datos relevantes de contactos y entregar observaciones autorizadas |
| Contacto perdido | Intentar recuperar seguimiento con medios disponibles |
| Nave desconocida | Obtener características observables según doctrina Valhalla |
| Anomalía espacial | Detectar, medir e informar |
| Interferencias | Aplicar compensaciones disponibles y solicitar apoyo si procede |
| Daños en sensores | Evaluar degradación y solicitar asistencia |
| Búsqueda y rescate | Localizar naves, balizas o formas de vida detectables |
| Exploración planetaria | Obtener datos superficiales, atmosféricos y biológicos observables |
| Peligro de navegación | Informar prioritariamente a CONN y MANDO |

MANDO puede elevar SENSORES a crítico cuando la misión, el peligro o la necesidad de seguimiento lo exijan, revisar dicha condición y ordenar cobertura. No se simula conocimiento inexistente ni se presupone que una matriz dañada conserve todas sus capacidades. S09 mantiene la resolución de combate.

## 10. Coordinación con estaciones y contratos existentes

| Estación | Relación con SENSORES |
|---|---|
| MANDO | Informes, novedades, órdenes de exploración y prioridades |
| OPS | Solicitudes energéticas y recursos |
| CONN | Obstáculos, contactos y peligros de navegación |
| TÁCTICA | Observaciones de naves, armamento y defensas detectadas |
| COMUNICACIONES | Localización de emisores y señales |
| CIENCIA | Transferencia de datos para análisis científico |
| INGENIERÍA | Diagnóstico, degradaciones y mantenimiento técnico |

Reutilizar [solicitud de energía SENSORES → OPS](../../gameplay/ship_operations/interconsole/sensor_to_operations_power_request.json): SENSORES pide potencia, no selecciona sistema donante ni altera asignaciones unilateralmente. OPS resuelve prioridades y coordina ejecución con Ingeniería cuando corresponda.

Reutilizar [transferencia SENSORES → CIENCIA](../../gameplay/ship_operations/interconsole/sensor_to_science_analysis_handoff.json), [paquetes interconsola](../../gameplay/ship_operations/interconsole/interconsole_data_package_contract.json) y [F06-P03](../../../proyecto/docs/roadmap/master/fases/F06/MEMORIA_CIENCIA_EVENTOS_P03.md): transferir observaciones reales, con procedencia y confianza; preservar original y permitir que Ciencia genere una conclusión/observación propia. No otorgar conocimiento universal por guardar datos. El registro y persistencia efectivos corresponden a CoreRPG; no duplicar memoria/dossier ni certificar handoffs que solo sean candidatos referenciales.

## 11. Formación y habilitaciones

Formación profesional propuesta: sistemas de sensores, barridos y detección, identificación de firmas, seguimiento, análisis instrumental, compensación de interferencias y procedimientos de emergencia. Formación cruzada complementaria ya prevista: COMUNICACIONES y TÁCTICA.

No imponer una nueva obligatoriedad universal de doble habilitación como requisito del titular de SENSORES; la matriz define formación complementaria, no permisos automáticos. Quien efectivamente releve otra estación debe poseer habilitación real suficiente y autorización. Un alférez de Ciencias puede ejercer relevo técnico breve de TÁCTICA, si cumple las condiciones aprobadas de TÁCTICA 04/08; el rango de teniente y división Operaciones se reservan al titular ordinario de TÁCTICA. No adquiere mando, titularidad ni autorización automática de fuego. No inventar identificadores de cualificación o cursos adicionales.

## 12. Sustituciones y continuidad

- **SENSORES → TÁCTICA:** primera opción interna aprobada para suplencia técnica breve, solo con habilitación táctica real suficiente, aptitud, disponibilidad, autorización, relevo efectivo y puesto de origen liberable. Aplicar [ficha TÁCTICA](./PUESTO_04_TACTICA.md), órdenes y reglas de enfrentamiento.
- **SENSORES → COMUNICACIONES:** relevo técnico si habilitado, disponible y liberable; aplicar [ficha COMUNICACIONES](./PUESTO_05_COMUNICACIONES.md).
- **CIENCIA → SENSORES:** **primera opción habitual aprobada** de relevo técnico breve, solo si CIENCIA posee habilitación real de consola Sensores, está apta, disponible y autorizada, y su estación puede liberarse sin desatender funciones elevadas a críticas. Es cobertura técnica, no titularidad ordinaria de SENSORES ni traslado de rama. La formación complementaria por sí sola no acredita habilitación. En caso de ausencia prolongada, solicitar reemplazo profesional real desde Servicio General u otra dotación disponible, guardia por guardia.
- **Ausencia breve propia:** vigilancia automática solo si existe capacidad adecuada, MANDO autoriza y el contexto lo permite; si requiere atención presencial, CIENCIA u otro profesional apto puede cubrir.
- **Conflicto de relevos:** SENSORES no puede cubrir TÁCTICA y COMUNICACIONES simultáneamente ni abandonar su propia cobertura crítica. MANDO selecciona candidatos compatibles; no imponer una prioridad universal, ni crear un sustituto ficticio. Si SENSORES está elevado a crítico, debe permanecer cubierto.
- **Ausencia prolongada/baja persistente:** solicitar profesional cualificado real de Servicio General u otra dotación disponible; gestionar cada guardia programada, respetar aptitud y descanso. Relevo interno solo transitorio; sin cambio permanente de turno.
- Preservar identidad, desplazamiento y relevo efectivos, sin duplicar oficiales ni asignaciones incompatibles. Si no existe cobertura válida, declarar carencia y aplicar contingencia autorizada.

## 13. Integración y petición de dictamen

Star Trek fija funciones profesionales, requisitos, normas específicas y competencias. CoreRPG conserva estado autoritativo, identidad, cualificaciones, conocimiento, agenda, permisos, decisiones, órdenes, consecuencias y persistencia; F06 y el dominio Sensores aportan sus contratos existentes; HOST y UE presentan resultados autorizados. No crear un segundo motor de Sensores ni modificar F06, S09, S11 u otros sistemas. DEC-0021 conserva precedencia para Valhalla.

**DICTAMEN CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** aceptados requisitos del titular (mínimo alférez, Ciencias, habilitación efectiva de Sensores), funciones, autonomía, interfaces con CIENCIA/TÁCTICA/OPS y prioridad de DEC-0021 para Valhalla. Se aprueba CIENCIA como primera opción de relevo técnico breve de SENSORES solo si está habilitada, disponible y liberable; no imponer doble cualificación universal ni permitir coberturas ficticias. Mantener SENSORES → COMUNICACIONES/TÁCTICA sujeto a las habilitaciones y permisos propios, sin autorizaciones de fuego automáticas. Pendientes técnicos no bloqueantes: mapeo de identificadores, capacidades efectivas, permisos, integración y pruebas F06/CoreRPG/HOST/UE. **S05 autorizado a preparar CIENCIA 07/08**, seguida de INGENIERÍA 08/08, una a una. Sin Codex ni implementación; la PR permanece Draft.
