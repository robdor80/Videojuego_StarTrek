# S05 — Puesto 05/08: COMUNICACIONES

**Fecha:** 10/12/2026. **Estado:** **APROBADO EN DISEÑO** por Control Maestro General el 10/12/2026; no implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md). MANDO, OPS, CONN y TÁCTICA aprobados en diseño.

## 1. Identidad, requisitos y dotación

COMUNICACIONES es el puesto independiente responsable de comunicaciones internas y externas, canales y transmisiones. Referencia profesional: Uhura en Star Trek (2009), línea Kelvin, como inspiración del puesto, sin trasladar automáticamente sus rangos ni reglas históricas al juego.

| Concepto | Requisito definitivo aprobado en diseño |
|---|---|
| Rango mínimo de titular ordinario | Alférez (`ensign`); admite rangos superiores |
| División | Operaciones (`operations`) |
| Departamento relacionado | Comunicaciones (`communications`) |
| Cualificación principal | Comunicaciones, efectiva y vigente |
| Formación complementaria | CONN recomendable y prevista para la cobertura cruzada, **no obligatoria para ocupar COMUNICACIONES**. La suplencia real de CONN sí exige habilitación vigente de pilotaje/navegación |
| Asignación | Destino válido, disponibilidad, aptitud y permisos vigentes |
| Criticidad | Variable: temporalmente liberable bajo condiciones aprobadas; MANDO puede elevarla a crítica |
| Dotación | Una plaza ordinaria por turno; seis profesionales rotatorios, incluidos en los 48 del puente |

Se reutilizan los catálogos de [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones/departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json) y [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json). No se inventan identificadores de cualificaciones. No se exige cualificación de mando temporal del puente. El puesto permite experiencia profesional temprana a oficiales jóvenes de Operaciones; rango o antigüedad no otorgan por sí mismos permisos ni ascensos.

## 2. Responsabilidades profesionales

| Responsabilidad | Función |
|---|---|
| Comunicaciones externas | Establecer contactos con naves, planetas y estaciones |
| Comunicaciones internas | Coordinar comunicaciones operativas de la nave |
| Subespacio | Gestionar transmisiones a distancia y rutas de enlace disponibles |
| Lingüística | Analizar idiomas y apoyar al traductor universal |
| Cifrado | Gestionar canales seguros y comunicaciones clasificadas conforme a permisos |
| Emergencias | Recibir, analizar y priorizar señales de socorro |
| Interferencias | Detectar problemas y buscar canales alternativos permitidos |
| Registro | Gestionar el historial autorizado de transmisiones |
| Identificación | Verificar origen y autenticidad cuando sea posible; comunicar incertidumbre |
| Asesoramiento | Informar a MANDO sobre incidencias y posibilidades de comunicación |

La titularidad ordinaria de comunicaciones corresponde a este puesto en Valhalla, no a OPS ni CONN. Esto no impide que otros oficiales se comuniquen directamente por canales autorizados. No confundir operación de un enlace con autoridad sobre su contenido, interlocutor o decisión diplomática.

## 3. Sistemas e información

Comunicaciones subespaciales, canales internos, traductor universal, cifrado/descifrado autorizado, señales de emergencia, frecuencias, redes de repetidores, registro persistente, análisis de señales y comunicaciones audiovisuales cuando existan.

Reutilizar [modelo de comunicaciones](../../gameplay/communications/communications_model.json), [contrato subespacial](../../gameplay/communications/subspace_communication_contract.json), [bucle de comunicaciones](../../gameplay/communications/README.md) y [traductor universal](../../gameplay/first_contact/universal_translator_bootstrap_v0.1.json). Ya contemplan canales, estados de enlace, distancia, latencia, interferencias, cifrado, traducción, pérdida de señal y registro persistente. El enlace depende de capacidades reales, relés y respuesta del receptor; no se presupone comunicación instantánea universal. Se preserva la separación de cifrado, acceso y traducción, y no se crean permisos de descifrado por mero acceso a la consola.

El modelo general admite que otras clases o épocas integren comunicaciones en OPS/Táctica; prevalece la estación independiente de esta nave según su política específica. No se crea un segundo motor de comunicaciones ni se modifica la configuración de otras naves.

## 4. Comunicaciones internas

| Tipo | Gestión propuesta |
|---|---|
| Conversación privada mediante comunicador | Automática cuando exista capacidad y permisos |
| Comunicación rutinaria entre departamentos | Automática cuando proceda |
| Aviso general a tripulación | COMUNICACIONES, MANDO o automatismo autorizado |
| Comunicación operativa prioritaria | COMUNICACIONES, conforme a protocolos |
| Emergencia general | COMUNICACIONES y protocolos automáticos autorizados |
| Canal restringido | Según autorización y nivel de seguridad |

COMUNICACIONES supervisa la red y gestiona incidencias; no es intermediario obligatorio de todas las conversaciones. No recibe por defecto el contenido de conversaciones privadas o restringidas. Registro persistente no implica acceso indiscriminado: se respetan identidad, confidencialidad, permisos, revocaciones y conocimiento efectivamente recibido mediante CoreRPG y S18. No se duplica diálogo ni relaciones de NPC.

## 5. Tareas durante una guardia de ocho horas

| Momento | Actividad |
|---|---|
| Inicio | Recibir relevo y revisar órdenes, canales, estado técnico y transmisiones pendientes |
| Durante | Supervisar frecuencias y canales operativos |
| Durante | Recibir, gestionar y encaminar mensajes autorizados |
| Durante | Establecer comunicaciones solicitadas |
| Según necesidad | Analizar señales e idiomas desconocidos |
| Incidencias | Informar al mando, solicitar recursos/apoyo técnico y buscar alternativas permitidas |
| Final | Transmitir enlaces activos, mensajes pendientes, incidencias y limitaciones al siguiente oficial |

El NPC actúa ante necesidades reales, sin generar transmisiones artificiales ni depender del jugador. La actividad no convierte los canales automáticos en trabajo manual permanente.

## 6. Autonomía, autoridad y órdenes

| Decisión | Autoridad propuesta |
|---|---|
| Ajustar frecuencias y canales | COMUNICACIONES dentro de límites y permisos |
| Buscar ruta alternativa de transmisión | COMUNICACIONES |
| Resolver interferencias ordinarias | COMUNICACIONES, coordinando recursos o reparación cuando proceda |
| Analizar señal desconocida | COMUNICACIONES, con apoyo científico si es necesario |
| Recibir llamada externa | COMUNICACIONES, respetando protocolos |
| Solicitar identificación rutinaria | COMUNICACIONES, salvo restricciones de misión/contacto |
| Priorizar señal de socorro | COMUNICACIONES e informe prioritario al mando |
| Transmitir mensaje oficial | Según autorización, destinatario y alcance |
| Iniciar primer contacto diplomático | Autoridad de mando competente según protocolos y Primera Directriz |
| Revelar información clasificada | Autoridad competente y permisos vigentes |
| Adoptar compromisos diplomáticos | Autoridad competente |

El alférez cualificado puede resolver incidencias técnicas rutinarias sin solicitar permiso para cada ajuste, dentro de órdenes vigentes. Establecer un canal no confiere representación diplomática. Las órdenes y transmisiones requieren autenticación, autoridad y alcance válidos conforme a F04/F05, S18 y al protocolo transversal de relevo. No equiparar recepción técnica con aceptación del contenido o concesión de autoridad. Reutilizar [protocolo de primer contacto](../../gameplay/first_contact/starfleet_first_contact_operational_protocol_v0.1.json).

## 7. Lingüística y traductor universal

Caso ilustrativo: recibir una transmisión desconocida; segmentar y analizar señal y patrones lingüísticos; utilizar el traductor universal; interpretar resultados, incertidumbre y ambigüedades; obtener nuevas muestras cuando el contacto esté autorizado; informar a MANDO. Se reutiliza el aprendizaje progresivo y persistente del contrato del traductor universal, sin generar un segundo modelo de idiomas. La experiencia, inteligencia, conocimientos y aptitudes lingüísticas del oficial pueden influir en su análisis mediante mecanismos genéricos de CoreRPG, sin inventar bonificaciones ni comprensión perfecta.

Una traducción puede ser parcial; la gramática correcta no garantiza comprensión cultural. Se respeta conocimiento disponible, restricciones de primer contacto, confidencialidad y permisos. Especialistas de CIENCIA pueden apoyar el análisis. No se da acceso a información no transmitida ni se fuerza una respuesta de otra entidad.

## 8. Ejemplo de actuación ordinaria

MANDO: «Oficial de comunicaciones, abra un canal con la estación espacial».

1. Identificar destino, aclarando ambigüedad si procede.
2. Seleccionar canal apropiado y autorizado.
3. Intentar establecer enlace mediante el sistema existente.
4. Comprobar aceptación, respuesta y calidad real del enlace.
5. Informar al mando efectivo de apertura si se confirma, o de retraso, negativa, pérdida u otra incidencia.
6. Transferir la comunicación al interlocutor autorizado.

El destinatario puede responder, rechazar, ignorar o contestar posteriormente. Abrir un canal no garantiza respuesta. El contenido transmitido y recibido condiciona el conocimiento persistente, no la mera solicitud de apertura.

## 9. Emergencias y combate

| Situación | Actuación propuesta |
|---|---|
| Señal de socorro | Recepción, análisis e informe prioritario |
| Interferencias enemigas | Buscar alternativas permitidas y coordinar recursos |
| Combate | Mantener canales operativos autorizados |
| Pérdida de comunicaciones internas | Coordinar alternativas disponibles y apoyo técnico |
| Solicitud de rendición enemiga | Informar de inmediato a MANDO; no aceptarla por iniciativa propia |
| Evacuación | Coordinar comunicaciones de emergencia |
| Transmisión desconocida | Analizar contenido y origen probable sin fingir certeza |
| Primer contacto | Apoyar identificación y traducción conforme a autorización |

MANDO podrá elevar COMUNICACIONES a crítico durante cualquiera de estas situaciones y revisar la criticidad al cambiar el contexto. Una estación elevada no puede quedar sin cobertura efectiva. S09 mantiene sus responsabilidades en combate; COMUNICACIONES no decide ataques ni modifica reglas de enfrentamiento.

## 10. Coordinación con estaciones y departamentos

| Estación | Relación con COMUNICACIONES |
|---|---|
| MANDO | Transmisiones oficiales, mensajes prioritarios, informes y autorizaciones |
| OPS | Recursos y energía necesarios |
| CONN | Autorizaciones y mensajes de tránsito, aproximación y atraque |
| TÁCTICA | Advertencias y comunicaciones durante combate |
| SENSORES | Localización, seguimiento y datos de emisores conocidos |
| CIENCIA | Análisis de señales y fenómenos desconocidos |
| INGENIERÍA | Disponibilidad técnica, limitaciones y averías |

Coordinar con departamentos y servicios localizables cuando corresponda; no se dimensionan ni rediseñan en esta ficha. OPS coordina recursos; INGENIERÍA diagnostica/repara; COMUNICACIONES opera el enlace. El especialista de comunicaciones no obtiene por ello acceso ilimitado al resto de estaciones.

## 11. Formación y habilitaciones

Formación profesional propuesta: sistemas de comunicaciones, comunicaciones subespaciales, protocolos de transmisión, lingüística y traducción, cifrado y seguridad de comunicaciones, procedimientos de emergencia y primer contacto. Competencia lingüística variable según persona; no todos deben alcanzar idéntico dominio de idiomas.

**Resolución del Control Maestro General (10/12/2026):** se mantiene la **formación cruzada CONN como preparación complementaria recomendada**, **sin exigir a todos los titulares ordinarios de COMUNICACIONES la habilitación completa de vuelo**. La plaza conserva su especialidad principal y puede ser ocupada por un alférez de Operaciones cualificado en Comunicaciones sin ser piloto. Para efectuar **una sustitución real de CONN**, el oficial de COMUNICACIONES que la asuma **sí debe poseer habilitación efectiva vigente de pilotaje/navegación**, aptitud, disponibilidad y autorización; estar formado de modo introductorio o ser oficial de comunicaciones no otorga por sí solo esa habilitación. Es conveniente planificar cualificados de refuerzo por guardia cuando los haya, **sin prometer cobertura interna universal ni forzar una doble cualificación en los seis titulares**. Si no existe sustituto habilitado y liberable, recurrir a otro personal real autorizado/Servicio General y no permitir una ausencia voluntaria que deje CONN crítico sin cobertura. La doble cualificación no implica pertenecer a Mando, titularidad de CONN ni autoridad operativa del puente. Si Comunicaciones es crítica en ese momento, no se abandona sin cobertura efectiva.

Quedan por conciliar los identificadores técnicos de cualificación, formación y permisos específicos con el catálogo existente; no se crea otra Academia.

## 12. Sustituciones y continuidad

- **Ausencia breve propia:** COMUNICACIONES puede quedar temporalmente desocupada con autorización de MANDO y automatismos adecuados si el contexto lo permite. Si necesita atención presencial, SENSORES habilitado y disponible podrá cubrirla; no abandonar una estación elevada a crítica.
- **Ausencia breve de CONN:** COMUNICACIONES habilitado puede cubrir técnicamente CONN según la matriz aprobada, sin cambiar de división ni asumir titularidad. Comunicaciones se mantiene mediante automatización o transferencia autorizada; si necesita atención presencial, SENSORES habilitado puede cubrirla si es liberable.
- **Conflicto de relevos:** SENSORES es también primera opción interna aprobada de cobertura técnica de TÁCTICA. Si debe cubrir dos estaciones incompatibles, MANDO selecciona una solución viable considerando criticidad, disponibilidad y cualificación. No se duplica el NPC ni se deja un puesto crítico sin cobertura. Buscar otro candidato real o refuerzo si no hay solución; no inventar una prioridad universal.
- **Ausencia prolongada o baja persistente:** aplicar política ya aprobada de sustitución cualificada por Servicio General u otra dotación disponible, para el resto de guardia y cada guardia programada posterior, respetando descansos y aptitud. El relevo interno es transitorio.
- Relevos efectivos, sin teletransporte, con transferencia de asuntos pendientes y preservación de adscripción habitual al turno. No confundir relevo técnico con titularidad, mando ni habilitación automática.

## 13. Integración y petición de dictamen

Star Trek fija funciones profesionales, requisitos, normas específicas y competencias. CoreRPG conserva identidad, conocimientos, cualificaciones, permisos, autoridad, agenda, decisiones, estado y consecuencias persistentes. Los contratos existentes de Comunicaciones, idiomas, primer contacto, S18 y F04/F05/F11 se reutilizan; HOST y Unreal representan el resultado. No se duplica ningún motor de comunicaciones, traducción, diálogo, mando o acceso.

**DICTAMEN DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (10/12/2026):** aprobados puesto, rango mínimo alférez, división Operaciones, cualificación profesional de Comunicaciones, funciones internas/externas, privacidad, cifrado, lingüística, primer contacto, autonomía, coordinación y régimen de relevos. **No se aprueba exigir habilitación CONN a todos los titulares como requisito de acceso**, aunque se mantiene su formación complementaria y la habilitación efectiva obligatoria para quien cubra CONN realmente. El sistema podrá fomentar una cobertura interna cualificada por turno, sin generar personas o permisos inexistentes. Pendientes técnicos no bloqueantes: identificadores de cualificación, permisos, automatismos realmente disponibles, integración y pruebas funcionales. **S05 autorizado a preparar SENSORES 06/08.** Sin Codex ni implementación; la PR permanece Draft.


## Directriz vinculante — Comunicaciones automáticas y jugabilidad secundaria (13/12/2026)
[Orden expresa del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767). **Comunicaciones es un servicio automático, permanente y funcional del videojuego, no una mecánica de manejo manual de consola por el jugador.** Esta directriz prevalece sobre interpretaciones anteriores que impliquen micromanejo o trabajo manual ordinario innecesario. Se conserva COM-01 ratificada: 7 COM, 1054 plazas únicas parciales, sin incremento ni reducción en esta decisión.

- Jugador: solicita comunicación con X (persona, nave, estación o departamento) o recibe aviso de comunicación entrante de Y; accede directamente al intercambio autorizado. El juego gestiona establecimiento, enrutamiento, selección de canales, parámetros técnicos, traducción y presentación. No minijuegos, procedimientos manuales obligatorios, manipulación de frecuencias/cifrados ni dependencia de que el jugador opere la consola. No exigirle manejarla aunque su destino profesional sea Comunicaciones.
- Servicio funcional permanente: disponibilidad ordinaria para cursar solicitudes y avisos, independientemente de cámara, pausas, animaciones o atención individual de un NPC. Esto no obliga al destinatario a responder, ni anula permisos o limitaciones narrativas/técnicas legítimas ya existentes; el sistema gestiona e informa esas excepciones sin trasladar micromanejo al jugador. No inventar averías, demoras o interrupciones para generar actividad.
- NPC: oficiales y jefatura conservan actividad profesional autónoma, tanto visible (LCARS, presencia, interacciones, desplazamientos, relevos, informes) como lógica fuera de cámara, según agenda y estado autorizado. Supervisan, atienden excepciones y tareas profesionales pertinentes, se forman y coordinan; no simulan hechos falsos ni son mero atrezo. La automatización de la operación ordinaria no equivale a eliminar la tripulación ni a convertir cada mensaje en trabajo manual. No duplicar estado o efectos: CoreRPG autoritativo; HOST/UE proyectan.
- COM-02–04: concentrar el diseño en continuidad automática, solicitudes y avisos al jugador, actividad NPC útil, excepciones significativas y competencias; no desarrollar un simulador técnico de telecomunicaciones. Mantener autoridad, privacidad, criticidad variable y cobertura real de tareas que requieran intervención.
- COM-05: formación y medios proporcionados a las funciones realmente simuladas; sin centro o instructor específico por defecto. COM-06: recalcular carga humana residual tras automatización, separar tráfico de mensajes e intervención profesional, justificar refuerzos/relevos mediante demanda residual y contingencias, sin copiar Táctica ni recortar arbitrariamente. COM-07: consolidar estas decisiones y entregar CSV de 18 campos con plazas ratificadas, conciliación y referencias compartidas.

Criterios futuros (NOT_RUN): solicitar contacto saliente y recibir entrante sin manejo de consola; continuidad ordinaria durante pausa o ausencia de NPC sin dependencia de cámara; negativa o incidencia legítima comunicada automáticamente; NPC profesional visible y offscreen coherente con Core; carga residual sin contabilizar como tarea manual cada operación automatizada. Se mantienen los requisitos profesionales, cualificación, turnos y ratificaciones anteriores. Sin implementación, nuevos contratos ni cambio de otros sistemas. COM-02 sigue pendiente de autorización específica.
