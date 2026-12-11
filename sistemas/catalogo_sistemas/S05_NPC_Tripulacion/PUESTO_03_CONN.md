# S05 — Puesto 03/08: CONN

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO** por Control Maestro General tras revisión de 10/12/2026. Los requisitos de acceso, funciones, autonomía, modalidades conceptuales de pilotaje y suplencias quedan aceptados. **No implementado**.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [MANDO](./PUESTO_01_MANDO.md) y [OPS](./PUESTO_02_OPS.md), estos dos últimos aprobados en diseño.

## 1. Identidad, requisitos y dotación

CONN es el responsable profesional del pilotaje y navegación de la nave. Reúne las familias funcionales de control de vuelo y navegación en una sola estación ordinaria, sin crear otra plaza de timón ni duplicar el motor de navegación.

| Concepto | Regla |
|---|---|
| Rango mínimo del titular ordinario | Alférez (`ensign`), ya aprobado; admite rangos superiores |
| División del titular | Mando (`command`), obligatoria, uniforme de Mando |
| Departamento relacionado | Control de vuelo/navegación (`flight_control_navigation`) |
| Cualificación profesional | Pilotaje y navegación efectivamente habilitados, obligatorios |
| Asignación | Destino válido, disponibilidad, aptitud y permisos vigentes |
| Formación complementaria | Procedimientos de OPS |
| Criticidad | Cobertura efectiva permanente, incluso con piloto automático |
| Dotación | Una plaza por turno; seis profesionales rotatorios, incluidos en los 48 del puente |

Se reutilizan los identificadores de rango y división del catálogo de Flota: [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json) y [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json). El identificador técnico exacto de la cualificación de vuelo sigue pendiente de conciliación; no se inventa uno nuevo.

CONN sirve de destino formativo real para oficiales jóvenes de Mando. Un oficial de otra rama no puede ser titular ordinario por su mero ascenso: necesita cambio formal de rama/destino, cualificación y asignación válida. Se conserva la excepción aprobada para suplencias técnicas breves desde otra división. Pilotar no confiere mando operativo, condición de segundo al mando ni permisos de OPS.

## 2. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Pilotaje | Control efectivo del movimiento de la nave |
| Navegación | Calcular/validar rutas, rumbos y trayectorias mediante el sistema existente |
| Velocidad | Gestionar movimiento a impulso y warp dentro de límites y órdenes |
| Maniobras | Ejecutar maniobras ordinarias y especiales autorizadas |
| Órbitas | Entrada, mantenimiento y salida, según capacidades |
| Atraque | Aproximación, atraque y desatraque conforme a autorización e infraestructura |
| Intercepción | Calcular y ejecutar trayectorias de intercepción autorizadas |
| Seguridad | Prevenir colisiones y peligros conocidos; reaccionar conforme a protocolos |
| Información | Comunicar a MANDO progreso, ETA, alternativas, incidencias y restricciones |

CONN no decide por sí solo el objetivo estratégico de la misión. MANDO conserva la dirección; CONN aporta criterio técnico y ejecuta decisiones válidas.

## 3. Sistemas e información de la estación

- Control de impulso, navegación warp y maniobras.
- Computadora de navegación y cartografía estelar disponible.
- Piloto automático y asistencia a la navegación, según capacidades reales.
- Control orbital, aproximación y atraque.
- Posición, trayectoria, rumbo, velocidad, destino, rutas y ETA.
- Peligros, contactos y restricciones conocidos; información técnica de propulsión y energía relevante.

Se distingue consulta, propuesta, orden autorizada y ejecución. CONN controla el desplazamiento, no la generación de energía, reparación de motores ni configuración técnica de propulsión. OPS coordina recursos; INGENIERÍA establece capacidades y limitaciones técnicas. COMUNICACIONES conserva la operación ordinaria de canales y transmisiones; CONN recibe y utiliza las autorizaciones de tráfico, aproximación y atraque que correspondan.

Reutilizar [NavigationState](../../gameplay/navigation/navigation_state.json) y las familias funcionales existentes [CONN](../../gameplay/ship_operations/consoles/conn/README.md) y [Navegación/Astrometría](../../gameplay/ship_operations/consoles/navigation/README.md). No crear una segunda posición, ruta, reloj ni verdad de navegación.

## 4. Modalidades propuestas de pilotaje

| Modalidad | Utilización |
|---|---|
| Automática | Seguir una ruta autorizada mediante automatismos disponibles, con supervisión de CONN |
| Asistida | El oficial selecciona y ejecuta maniobras con ayuda de la computadora |
| Manual | Maniobras especiales, emergencias u otras situaciones que requieran intervención directa y en las que exista dicha capacidad |

La distinción es funcional, no exige crear tres motores ni tres estados técnicos nuevos. Las modalidades se conciliarán con el sistema existente, sus capacidades y el futuro diseño de interacción. No se presupone que cualquier maniobra pueda pilotarse manualmente o que todos los automatismos estén implementados. El piloto automático reduce actuaciones repetitivas pero no libera la plaza crítica de CONN. No se especifica todavía un árbol LCARS ni un simulador de vuelo manual.

## 5. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo de CONN y órdenes vigentes |
| Inicio | Comprobar posición, rumbo, velocidad, destino y modo de movimiento |
| Inicio | Revisar ruta, restricciones, peligros conocidos y limitaciones |
| Durante | Supervisar progreso, desviaciones y estado de navegación |
| Durante | Actualizar ETA cuando cambie la información pertinente |
| Durante | Ejecutar órdenes válidas de MANDO |
| Según necesidad | Calcular y proponer alternativas de ruta o velocidad |
| Incidencias | Corregir dentro de competencias, advertir riesgos y solicitar decisiones si procede |
| Final | Transmitir ruta activa, órdenes, ETA, riesgos e incidencias al relevo |

El NPC puede supervisar navegación tranquila sin generar órdenes, consultas o movimientos de consola innecesarios. La actividad responde a necesidades y acontecimientos reales y no depende del jugador. Las agendas y decisiones se integrarán con CoreRPG y F04/F05.

## 6. Autonomía, autoridad y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Corregir desviaciones pequeñas o ajustes rutinarios | CONN, dentro de la ruta, órdenes, límites y permisos |
| Calcular rutas alternativas o actualizar ETA | CONN; proponer no equivale a ejecutar una ruta distinta |
| Evitar colisión inminente | CONN según procedimientos de seguridad y autoridad de emergencia aplicables |
| Proponer cambio de velocidad | CONN |
| Cambiar sustancialmente la velocidad autorizada | MANDO o autoridad competente; salvedad de medidas inmediatas permitidas |
| Cambiar destino | MANDO o autoridad competente |
| Iniciar persecución/intercepción | MANDO o autoridad competente |
| Abandonar misión | Autoridad competente conforme a órdenes y delegaciones |

La autonomía profesional no depende exclusivamente del rango. Un alférez habilitado puede realizar las acciones ordinarias permitidas. Las actuaciones de emergencia se limitan a protocolos, capacidades y permisos efectivos; se informa al mando tan pronto como sea posible. No se otorga un permiso general para ignorar restricciones, órdenes o interbloqueos de seguridad. Las órdenes ambiguas requieren aclaración, y las inviables o no autorizadas reciben respuesta motivada conforme al contrato existente.

## 7. Ejecución de órdenes: ejemplo

MANDO: «CONN, rumbo a Vulcano, velocidad Warp 6».

1. Recibir y reconocer la orden; resolver destino y parámetros.
2. Consultar cartografía y conocimientos disponibles; aclarar ambigüedades.
3. Preparar solución y ruta mediante Navegación.
4. Validar autoridad, propulsión, energía, velocidad, daños, riesgos y restricciones conocidas.
5. Ejecutar mediante el sistema existente si procede; de lo contrario, informar de impedimento o pedir aclaración.
6. Comunicar rumbo, velocidad y ETA autorizada/calculada al mando efectivo.
7. Supervisar el progreso y actualizar ante cambios, hasta completar, cancelar o modificar válidamente la orden.

Reutilizar [navigation_order_contract.json](../../gameplay/navigation/navigation_order_contract.json), [bucle de navegación](../../gameplay/navigation/README.md) y F05. La orden natural no muta directamente el estado. La navegación genera ruta y progreso temporal persistente; no teletransporta la nave. No inventar destinos conocidos, datos de sensores, rutas válidas ni capacidad de warp.

## 8. Emergencias y combate

| Situación | Actuación propuesta |
|---|---|
| Combate | Ejecutar maniobras tácticas/evasivas autorizadas, coordinando con TÁCTICA |
| Persecución | Calcular y mantener intercepción autorizada con datos disponibles |
| Avería de motores | Adaptar desplazamiento a capacidades y límites técnicos reales |
| Anomalía espacial | Proponer o ejecutar alternativas autorizadas según riesgos conocidos |
| Colisión inminente | Adoptar las medidas urgentes permitidas, avisar al mando |
| Retirada | Preparar y ejecutar ruta de salida ordenada o amparada por protocolo |
| Pérdida de navegación automática | Utilizar medios alternativos que existan y para los que esté habilitado; declarar limitación si no hay solución |

La experiencia, conocimientos y habilidad del oficial podrán influir en la calidad de las soluciones y maniobras mediante capacidades existentes de CoreRPG, sin inventar una bonificación ni superar límites físicos. El piloto no conoce automáticamente información oculta del universo. No se diseña aquí el sistema de combate ni su implementación.

## 9. Coordinación con estaciones y departamentos

| Estación | Relación con CONN |
|---|---|
| MANDO | Órdenes, alternativas de navegación, progreso e incidencias |
| OPS | Recursos necesarios para desplazamiento |
| TÁCTICA | Coordinación de maniobras y requisitos tácticos |
| COMUNICACIONES | Autorizaciones y mensajes pertinentes de tránsito, aproximación y atraque |
| SENSORES | Información conocida de contactos, obstáculos y peligros |
| CIENCIA | Informes sobre anomalías y fenómenos espaciales |
| INGENIERÍA | Capacidades y limitaciones de propulsión |

### Astrometría (S11)

Astrometría 360° puede presentar cartografía y proponer rutas. CONN, mediante Navegación y la autoridad pertinente, valida y ejecuta el desplazamiento. Reutilizar [handoff de propuesta de ruta S11 → Navegación](../../gameplay/ship_operations/interconsole/s11_astrometrics_to_navigation_route_proposal_v0.1.json) y [S11 diseño](../../gameplay/astrometrics/S11_ASTROMETRIA_360_DISENO_v1.md). El contrato S11 está aprobado en diseño, no ejecutable: no se afirma integración runtime. Una propuesta no cambia la posición de la nave ni concede autoridad.

## 10. Formación y habilitaciones

Base ya aprobada: pertenecer a Mando para titularidad ordinaria, rango mínimo alférez y cualificación real de pilotaje/navegación.

Formación funcional propuesta: pilotaje de naves estelares, navegación estelar, procedimientos de impulso y warp, maniobras orbitales y atraque, protocolos de emergencia, y procedimientos complementarios de OPS. Estos últimos no habilitan automáticamente a ocupar OPS. La cualificación de mando temporal del puente no es un requisito obligatorio de CONN; obtenerla posteriormente exige formación y autorización propias. La formación no sustituye aptitud, designación ni permisos vigentes.

## 11. Sustituciones y continuidad

CONN nunca queda desatendido durante operación ordinaria, ni siquiera en piloto automático.

- **Minutos:** COMUNICACIONES con cualificación real de vuelo/navegación, disponibilidad, aptitud y autorización puede cubrir técnicamente CONN. Otro oficial habilitado puede cubrirlo si corresponde. No requiere cambio de división, no crea titular ordinario ni autoridad de mando.
- **Cobertura de COMUNICACIONES:** automatización o transferencia autorizada, si es adecuada; cuando se necesite atención presencial, SENSORES habilitado puede cubrirla si no deja sin cobertura un puesto crítico. No se abandona una estación elevada a crítica sin cobertura.
- **Ausencia prolongada:** refuerzo cualificado para CONN del Servicio General u otra dotación disponible, preferentemente con requisitos de titular ordinario. La suplencia interna es transitoria hasta el refuerzo real.
- **Baja persistente:** gestionar cada guardia programada mientras dure la baja, respetando disponibilidad y descanso; no generar suplencias en saliente/libres. Se mantiene la adscripción habitual al turno.

Relevo efectivo, sin teletransporte ni doble asignación presencial incompatible. La transferencia incluye navegación en curso, órdenes, riesgos, limitaciones y tareas pendientes. Si no existe candidato válido, comunicar carencia y aplicar contingencia autorizada; no inventar cobertura. Urgencias médicas se gestionan según política aprobada.

## 12. Carrera profesional orientativa

| Rango | Posibilidad profesional |
|---|---|
| Alférez | Puede ocupar CONN si cumple requisitos |
| Teniente júnior | Consolidar experiencia de navegación y puente |
| Teniente | Puede optar a formación y habilitación de mando temporal, sin conferirle mando automáticamente |
| Teniente comandante | Puede optar a titular de MANDO si cumple cualificación, destino y autorización |
| Comandante | Responsabilidades superiores conforme al cargo y cualificaciones |
| Capitán | Mando de nave mediante nombramiento válido |

No constituye un itinerario obligatorio, ascenso automático ni garantía de destino. Se reutiliza F11; no se introduce una carrera paralela.

## 13. Reutilización y revisión

Star Trek fija funciones de CONN, rangos, rama, cualificaciones, protocolos y reglas específicas de la nave. CoreRPG conserva estado autoritativo, identidad, decisiones, órdenes, capacidades, agenda y consecuencias; Navegación existente resuelve rutas y desplazamiento conforme a esa autoridad. HOST y Unreal representan el resultado. No se crea un motor de vuelo, órdenes, agendas ni mando alternativo.

**DICTAMEN DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** validada la ficha funcional completa, incluyendo límites de autonomía, modalidades conceptuales automática/asistida/manual, coordinación con Ingeniería, OPS, S11, sistema existente de Navegación, prevención de colisiones y suplencias. Se confirma que dichas modalidades no constituyen una implementación de pilotaje manual ni confieren permisos de mando. Pendientes para la integración posterior: identificador técnico exacto de cualificación de vuelo, capacidades ejecutables, permisos e interfaz LCARS/UE. **S05 autorizado a preparar TÁCTICA 04/08**, de uno en uno. PR #274 permanece en borrador, sin fusionar. Sin Codex ni implementación o pruebas funcionales nuevas.
