# S05 — Puesto 01/08: MANDO

**Fecha:** 10/12/2026. **Estado:** aprobado en diseño por Control Maestro General el 10/12/2026, según PR #274 y registro de control. No implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base aprobada:** [ocho puestos, criticidad y formación cruzada](./DOTACION_PUENTE_Y_CRITICIDAD.md), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) y [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json). No se altera ninguna de estas decisiones generales.

## 1. Identidad, responsabilidad y dotación

MANDO pertenece a la división de Mando. Su titular dirige operativamente la guardia del puente, toma decisiones y supervisa el cumplimiento de órdenes y objetivos dentro de su autoridad vigente. Existe una plaza por turno y seis titulares rotatorios de base, ya incluidos en los 48 profesionales del puente. Es un puesto de cobertura efectiva permanente. Los siete oficiales restantes están subordinados operativamente al mando efectivo; OPS es el segundo al mando ordinario de la guardia: todo titular de OPS debe contar previamente con rango mínimo de teniente, cualificación profesional de OPS y cualificación/habilitación de mando temporal. La asunción efectiva del mando requiere nombramiento o delegación válida, disponibilidad y aptitud.

Capitán y primer oficial tienen agenda propia y no se contabilizan como plazas rotatorias. Pueden asumir y devolver expresamente el mando conforme a la cadena de autoridad; su mera presencia no implica relevo. El oficial de guardia conserva su adscripción al turno y queda a sus órdenes mientras el superior ejerce el mando. El mando operativo de guardia no equivale al mando institucional permanente de la nave.

## 1 bis. Propuesta de ceremonia y relevo hablado de superior (11/12/2026)

**ANUNCIOS APROBADOS POR EL PROPIETARIO, pendiente de revisión final de Control General; no cambia el protocolo de autoridad vigente.** El oficial titular de MANDO mantiene su guardia cuando el capitán **accede al puente desde el exterior** y alguien anuncia **«¡Capitán en el puente!»**, o cuando el Primer Oficial accede desde el exterior y se anuncia **«¡Primer oficial en el puente!»**. **El despacho privado del capitán forma parte del área del puente**: pasar de él a la sala operativa, o viceversa, **no exige anuncio**. Si el capitán permanece en el despacho, MANDO de guardia dirige operativamente el puente; si el capitán había tomado MANDO, lo devuelve expresamente antes de retirarse, sin transferencia tácita por cruzar la puerta. Si el superior expresa su voluntad de asumir el puente (ejemplo: «Tomo el mando de la nave, señor Rodríguez»), se autentica la orden, se informa la situación y se registra el relevo efectivo: **solo entonces** el superior pasa a ejercer MANDO; el oficial relevado se aparta y permanece disponible para órdenes. La vuelta requiere orden y relevo (ejemplo: «El puente es suyo, señor Rodríguez»), con validación del profesional receptor. El abandono físico del superior **no crea un relevo tácito**; hay que garantizar continuidad real.

[Protocolo completo propuesto](./PROTOCOLO_ENTRADA_Y_RELEVO_PUENTE.md). No se altera el titular ordinario 01/08, seis rotatorios MANDO, ni la norma de ocho estaciones / 48 oficiales, ni la cadena de sucesión institucional.

## 2. Rangos y habilitaciones

**Criterio acordado con el propietario en esta conversación y sometido al visto bueno general:**

| Función | Rango mínimo | Requisitos adicionales |
|---|---|---|
| Titular ordinario de MANDO | Teniente comandante (`lieutenant_commander`) | Cualificación de mando del puente, nombramiento/asignación, aptitud y habilitación vigentes |
| Sustituto temporal de MANDO, titular de OPS | Teniente (`lieutenant`) | **Obligatorio para ocupar OPS:** cualificación profesional de OPS y cualificación/habilitación de mando temporal; para asumir efectivamente MANDO: designación válida, disponibilidad y aptitud |

**Aclaración definitiva de rango:** «teniente comandante» es el **mínimo**, no un rango único ni máximo. Un oficial con rango de **comandante (`commander`)** también puede ser titular ordinario de MANDO si está destinado y habilitado para ello, **sin ser primer oficial**. El rango de comandante no convierte automáticamente a nadie en primer oficial; ese es un cargo institucional distinto, con nombramiento específico y agenda propia. Una persona de rango suficiente no obtiene MANDO por su mera graduación: se comprueban plaza/turno, designación y aptitud. Los seis titulares de MANDO siguen contados dentro de los 48 profesionales del puente.

Se reutilizan los rangos existentes de [Flota Estelar](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json) y la [cualificación de mando](../../../mundo/lore/federation/starfleet/qualifications/command_qualification.json), identificador `command_qualified`, que ya distingue `duty_officer` y `acting_command`. No se crea una nueva cualificación genérica ni se presupone que una cualificación otorgue por sí sola el nombramiento. La formación complementaria en OPS tampoco equivale por sí misma a habilitación de mando.

**Todo titular ordinario de OPS deberá ser, como mínimo, teniente y poseer antes de ser asignado las cualificaciones de OPS y mando temporal. No existen operadores ordinarios de OPS sin estos requisitos.** Un teniente destinado a OPS puede asumir temporalmente MANDO sin ascenso, pero no ser su titular ordinario por debajo del rango mínimo. La sustitución no concede automáticamente competencias reservadas al capitán ni cambia el rango o el destino. Los mínimos corresponden a esta política de guardia de Valhalla; no se modifican las reglas históricas de otras naves ni las sucesiones institucionales excepcionales.

Formación requerida propuesta: mando del puente, dirección de personal, procedimientos generales de navegación y operaciones, emergencias, procedimientos tácticos generales, normativa de la Flota Estelar. No exige ser especialista de todas las consolas. Los mecanismos existentes de formación, evaluación y autorización determinarán las capacidades reales. La distinción rango/destino/puesto/cualificación/autoridad se preserva.

## 3. Responsabilidades profesionales

- Dirigir el funcionamiento del puente y la coordinación operativa de la nave durante la guardia.
- Cumplir y supervisar la misión y las órdenes permanentes; priorizar tareas dentro de competencias.
- Recibir, valorar y solicitar informes; ordenar acciones a las estaciones y responsables de departamentos.
- Autorizar maniobras, medidas de protección y respuestas operativas permitidas.
- Mantener la cobertura efectiva de los puestos críticos, autorizar ausencias y relevos, solicitar refuerzos y decidir criticidad contextual.
- Coordinar la respuesta ante incidencias, alertas, averías y emergencias.
- Escalar al capitán o primer oficial cuando la gravedad, las órdenes permanentes o la autoridad requerida lo determinen.
- Entregar al siguiente mando el estado conocido, órdenes, incidencias y tareas pendientes.

OPS asiste a MANDO y coordina operaciones; no es un intermediario obligatorio. MANDO puede impartir órdenes directamente a cualquiera de los siete puestos dentro de sus atribuciones. La autoridad profesional de jefes departamentales, médicos y especialistas se respeta.

## 4. Información y sistemas

La familia funcional `command` proporciona información resumida autorizada, no todas las consolas ni la verdad oculta del universo.

| Área | Información disponible / finalidad |
|---|---|
| Estado general | Disponibilidad y degradaciones de sistemas |
| Navegación | Rumbo, velocidad, destino, maniobras previstas |
| Táctica | Amenazas conocidas, alertas, escudos, armamento y postura defensiva |
| Sensores y Ciencia | Contactos, anomalías, informes y resultados conocidos |
| Comunicaciones | Canales relevantes, mensajes e informes autorizados |
| Ingeniería | Propulsión, energía, sistemas vitales y averías |
| Tripulación | Cobertura de guardia, responsables, disponibilidad y carencias operativas |
| Misión | Objetivos, órdenes vigentes, delegaciones y tareas |
| Alertas e incidencias | Prioridades, respuesta y seguimiento |
| Registro de guardia | Decisiones, órdenes y novedades transferibles |

Distinguir consulta, decisión/orden y ejecución. Por ejemplo, MANDO ordena aumentar velocidad a Warp 6 y CONN ejecuta si la orden es válida y la capacidad lo permite. MANDO no duplica el control técnico de vuelo, armas, comunicaciones, sensores ni ingeniería. Las operaciones directas propias de mando (decisiones autorizadas, órdenes, alertas según competencia, relevos) deben usar contratos existentes; no se definen todavía árboles LCARS ni permisos técnicos completos.

## 5. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo; conocer misión, navegación, alertas, limitaciones, contactos conocidos y asuntos pendientes |
| Inicio | Comprobar personal, habilitaciones, cobertura y prioridades |
| Servicio ordinario | Supervisar navegación, misión, recursos y estado general |
| Servicio ordinario | Recibir informes, solicitar datos adicionales, resolver incidencias y transmitir órdenes |
| Según necesidad | Autorizar ausencias y relevos, elevar/revisar criticidad y solicitar refuerzos |
| Incidencias | Evaluar riesgos, organizar respuesta y escalar cuando proceda |
| Final | Entregar mando e información operativa pendiente al relevo efectivo |

La supervisión puede ser tranquila: no generar órdenes artificiales ni consultas constantes a LLM. El NPC puede esperar eventos y actuar cuando exista una necesidad real, sin depender del jugador. La frecuencia y mecanismos genéricos de evaluación pertenecen a CoreRPG.

## 6. Decisiones y límites de autoridad

| Decisión | Autoridad habitual |
|---|---|
| Ordenar escaneo adicional o pedir informes | Oficial al mando de guardia |
| Autorizar ausencia breve y relevo | Oficial al mando de guardia |
| Elevar/revisar criticidad de una estación liberable | Oficial al mando de guardia |
| Corregir rumbo o velocidad | Oficial al mando dentro de órdenes vigentes; ejecución CONN |
| Medidas defensivas urgentes y alertas | Oficial al mando según protocolos, delegación y restricciones |
| Solicitar refuerzos o movilizar recursos autorizados | Oficial al mando según necesidad y autoridad |
| Alterar sustancialmente la misión | Capitán o autoridad expresamente habilitada |
| Reorganizar permanentemente la nave/cuadrante | Capitán conforme a política y reglas vigentes; no altera el 3×3 aprobado como diseño |
| Compromisos diplomáticos importantes | Capitán o representante autorizado |

El oficial NPC resuelve asuntos rutinarios sin interrumpir constantemente al capitán. Debe informar cuando una orden permanente, gravedad o límite de autoridad lo requiera. Las órdenes recibidas del capitán, primer oficial u otra autoridad válida condicionan su actuación. No se inventan recursos, conocimiento, habilitaciones o permisos; se respetan salvaguardas técnicas, autoridad médica, normativa y Primera Directriz. Una orden no equivale a ejecución exitosa: F05 y CoreRPG deben validar destinatario, autoridad, capacidad, ejecución y consecuencias. No se redefine la matriz general de autoridad.

## 7. Emergencias y combate

Caso ilustrativo: Sensores detecta una nave desconocida acercándose. MANDO recibe el informe, valora la información conocida, puede ordenar ampliar el análisis, solicitar a COMUNICACIONES establecer contacto y a TÁCTICA adoptar medidas preventivas permitidas. Puede elevar la criticidad de SENSORES y COMUNICACIONES, solicitar informes a Ingeniería y avisar al capitán cuando corresponda. Reevalúa según las novedades.

En una emergencia, combate o avería, prioriza seguridad y continuidad operativa, coordina las estaciones, ordena respuestas autorizadas, controla la cobertura crítica y solicita refuerzos cuando proceda. No se prescribe una reacción idéntica para todos los NPC ni se autoriza automáticamente cualquier uso de la fuerza o cambio de misión. Personalidad, experiencia, conocimiento y competencia pueden influir en las decisiones mediante CoreRPG, dentro de reglas y permisos reales. No se diseña aquí el sistema de combate.

## 8. Coordinación con departamentos

| Dependencia | Ejemplo de orden operativa |
|---|---|
| Ingeniería principal | Preparar propulsión para una maniobra |
| Seguridad | Reforzar vigilancia de una cubierta |
| Enfermería | Preparar atención de heridos |
| Ciencias | Investigar una anomalía detectada |
| Control de daños y mantenimiento | Inspeccionar una avería e informar |

MANDO fija objetivos y prioridades operativas autorizadas; el responsable correspondiente organiza la ejecución profesional sin necesidad de micromanagement. Recibe novedades y resultados. Se mantiene la cadena de mando y el alcance de las órdenes; no se dimensionan departamentos en esta ficha.

## 9. Sustitución y criticidad

MANDO es siempre crítico. Para una ausencia ordinaria, el titular de OPS (cuyos requisitos de rango y habilitación son obligatorios desde su asignación) asume temporalmente MANDO cuando haya designación válida y esté apto y disponible una vez garantizada la cobertura efectiva de OPS por CIENCIA habilitada y liberable o, si no procede, INGENIERÍA habilitada y liberable u otro candidato válido. Se coordinan los relevos y desplazamientos, sin duplicar personas ni asignaciones presenciales incompatibles. Al regresar el titular se restablecen los puestos y la autoridad mediante relevo efectivo. No cambia la pertenencia al turno.

El mando efectivo debe evaluar y puede elevar temporalmente la criticidad de COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA. No puede rebajar MANDO, OPS, CONN ni TÁCTICA. Una estación elevada no presta personal si queda desatendida; motivo, autoridad y vigencia/revisión quedan registrados. Si surge criticidad durante una ausencia, se procura recuperar cobertura; si no es posible se declara la carencia real. Si no existe relevo apto, se recurre a Servicio General u otro profesional disponible y habilitado; no se inventan NPC. Una urgencia o incapacidad se gestiona conforme al estado real y reglas de sucesión, sin fingir cobertura.

### Ausencias: minutos frente a baja durante la guardia (decisión definitiva 10/12/2026)

- **Minutos y retorno inmediato previsto:** una ausencia ordinaria breve del titular MANDO (por ejemplo, ir al aseo del puente) se cubre dentro de la misma guardia: OPS habilitado ejerce temporalmente MANDO y CIENCIA/INGENIERÍA habilitada ocupa los controles de OPS, siempre que su propia estación sea liberable. Ninguna transferencia crea un nuevo segundo al mando entre los sustitutos técnicos de OPS. Al volver el titular, los puestos se restituyen. El oficial que ocupa MANDO no se ausenta también voluntariamente dejando el mando vacío; el sistema debe evitar dobles ausencias incompatibles.
- **Baja o ausencia larga:** si el titular de MANDO está indispuesto y no puede acabar, por ejemplo, las seis horas restantes de la guardia, **movilizar un relevo externo real del Servicio General u otra persona disponible cualificada**: (a) un sustituto MANDO hasta el cambio de guardia; o (b) OPS pasa a MANDO y se cubre OPS con un profesional de OPS cualificado por el resto de la guardia. La cobertura interna inicial puede mantenerse solo el tiempo seguro necesario para la llegada del refuerzo. Se preserva turno de origen del ausente y se registran actuaciones, disponibilidad y relevos.
- **Si la indisposición sigue en el siguiente servicio asignado:** tramitar un relevo cualificado para **cada guardia futura** que deba cubrir ese mismo tripulante. Puede repetirse el sustituto solo con disponibilidad y descansos válidos; si no, elegir otro. Su turno original permanece sin cambios y no requiere cobertura en días libres.
- **No hay umbral universal en minutos:** el criterio es la duración previsible, posibilidad de retorno, criticidad de estaciones, seguridad y recursos. Si cambia el pronóstico, la ausencia se reclasifica. En emergencia médica, asistencia y sucesión válida prevalecen frente al deseo de no dejar la consola; no inventar NPC.
- Ver [política general aprobada de cobertura](./DOTACION_PUENTE_Y_CRITICIDAD.md#4-bis-dos-modalidades-de-cobertura-de-ausencias--decisión-autoral-definitiva-10122026). No cambia el modelo 3×3 ni las 8 plazas.

## 10. Autoridad de visitantes y verificación del relevo — APROBADO

En el puente, **rango, cargo, destino, cualificación, nombramiento y mando efectivo son cosas distintas**. Un comandante de otro departamento puede tener mayor rango que el teniente comandante que ejerce MANDO, pero **no se sienta ni lo releva** por rango, aunque tenga cualificación de puente. El titular conserva su asiento y su autoridad hasta una transferencia válida. Un comandante cualificado y formalmente destinado a MANDO puede ocupar ese puesto **sin ser primer oficial**.

El capitán o el primer oficial, en el ejercicio de su competencia institucional, pueden asumir el mando del puente. Al hacerlo, el titular de guardia informa de la situación y cede mando y asiento de forma efectiva. **Si solo entran a consultar o visitar el puente, su presencia no crea automáticamente un relevo**. Sigue existiendo un solo mando operativo efectivo y los ocho puestos rotatorios no aumentan.

**No fiarse de la palabra del solicitante.** Antes de ceder el mando a un tercero, el oficial verifica, mediante la computadora o una orden recibida por canal autenticado, quién ha autorizado la cesión, a quién, en qué ámbito y hasta cuándo; se contrastan identidad, cualificación, rango exigido, aptitud, designación y revocaciones. Una orden verbal del capitán autenticado también puede originar la autorización, sin burocracia ficticia, **pero no basta que el visitante diga «me envía el capitán»**.

La autorización y la transferencia efectiva son acontecimientos diferentes: hasta completar relevo e información de servicio, no cambia el responsable efectivo. Se preserva la cobertura de OPS y las demás estaciones críticas. Ante denegación, caducidad o verificación imposible se mantiene MANDO y se solicita confirmación, salvo aplicación legítima de protocolos de sucesión/emergencia; éstos también requieren justificación y registro. No se inventan permisos ni transferencias por un asistente de IA.

Procedimiento transversal aprobado: [Verificación y relevo de autoridad](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md). Su uso por otros departamentos respeta sus propias competencias y no generaliza permisos de puente.

## 11. Reutilización y revisión

- [F04 — autoridad y nombramientos](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md): diferencia mando permanente, mando de guardia y sucesión/delegación.
- [Protocolo de informes](../../gameplay/chain_of_command/bridge_watch_reporting_protocol_v0.1.md): destinatario es el mando efectivo, no siempre capitán.
- [Autoridad operativa y delegaciones](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json): respetar dominios y límites.
- [Contrato de relevo](../../gameplay/duty_system/watch_handoff_model.json), F05 órdenes e iniciativa, F11 carrera/rangos y [familia de consola Mando](../../gameplay/ship_operations/consoles/command/README.md).

Star Trek define puestos, mínimos de rango, formación, protocolos y reglas de Flota. CoreRPG decide y persiste identidades, cualificaciones, habilitaciones, autoridad efectiva, acciones, agendas, sustituciones y consecuencias. HOST y Unreal consumen y representan estado autorizado. No se crea un motor nuevo de mando ni se certifica que las capacidades pendientes existan en runtime.

**MANDO: DISEÑO APROBADO POR CONTROL MAESTRO GENERAL (10/12/2026)**, incluidos mínimos de rango, autoridad efectiva, verificación y relevo. **Autorizado S05 a continuar por OPS (02/08)** de uno en uno. Sin implementación funcional.

**Decisión posterior del propietario y Control Maestro General:** queda fijado que todo titular de OPS tiene rango mínimo teniente, cualificación de OPS y de mando temporal como requisitos obligatorios de acceso al puesto; no se redactará la ficha OPS como si su habilitación de mando fuera opcional. Se mantiene la diferencia entre estar cualificado y ejercer efectivamente la autoridad (designación/relevo). Pendientes: habilitaciones concretas de otros puestos, matriz final de sustitución táctica, permisos técnicos LCARS y ejecución integrada. El visto bueno de MANDO está concedido; OPS es el siguiente puesto autorizado, sin iniciar otros departamentos. Sin Codex, implementación ni pruebas funcionales nuevas.
