# S05 — Puesto 05/08: COMUNICACIONES

**Fecha:** 10/12/2026. **Estado:** propuesta funcional remitida por el propietario para revisión de Control Maestro General. No implementado.  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Base:** [ocho puestos](./DOTACION_PUENTE_Y_CRITICIDAD.md), [política específica](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [cuadrante 3×3](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md). MANDO, OPS, CONN y TÁCTICA aprobados en diseño.

## 1. Identidad, requisitos y dotación

COMUNICACIONES es el puesto independiente responsable de comunicaciones internas y externas, canales y transmisiones. Referencia profesional: Uhura en Star Trek (2009), línea Kelvin, como inspiración del puesto, sin trasladar automáticamente sus rangos ni reglas históricas al juego.

| Concepto | Requisito propuesto para validación |
|---|---|
| Rango mínimo de titular ordinario | Alférez (`ensign`), según propuesta del propietario; admite rangos superiores |
| División | Operaciones (`operations`) |
| Departamento relacionado | Comunicaciones (`communications`) |
| Cualificación principal | Comunicaciones, efectiva y vigente |
| Formación complementaria | CONN; se propone hacer obligatoria la habilitación efectiva de pilotaje/navegación para titulares ordinarios |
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

Formación cruzada CONN ya prevista por la matriz aprobada. **Propuesta adicional de S05 para dictamen:** exigir a cada titular ordinario de COMUNICACIONES habilitación complementaria efectiva de CONN, para que cada turno disponga de un posible relevo interno del piloto. No se considera aprobada definitivamente por la mera remisión de esta ficha. No equivale a pertenecer a Mando, titularidad de CONN ni autoridad de mando. La disponibilidad real y criticidad se verifican en cada relevo; una doble cualificación no garantiza que ambas consolas puedan cubrirse simultáneamente.

Quedan por conciliar los identificadores técnicos de cualificación, formación y permisos específicos con el catálogo existente; no se crea otra Academia.

## 12. Sustituciones y continuidad

- **Ausencia breve propia:** COMUNICACIONES puede quedar temporalmente desocupada con autorización de MANDO y automatismos adecuados si el contexto lo permite. Si necesita atención presencial, SENSORES habilitado y disponible podrá cubrirla; no abandonar una estación elevada a crítica.
- **Ausencia breve de CONN:** COMUNICACIONES habilitado puede cubrir técnicamente CONN según la matriz aprobada, sin cambiar de división ni asumir titularidad. Comunicaciones se mantiene mediante automatización o transferencia autorizada; si necesita atención presencial, SENSORES habilitado puede cubrirla si es liberable.
- **Conflicto de relevos:** SENSORES es también primera opción interna aprobada de cobertura técnica de TÁCTICA. Si debe cubrir dos estaciones incompatibles, MANDO selecciona una solución viable considerando criticidad, disponibilidad y cualificación. No se duplica el NPC ni se deja un puesto crítico sin cobertura. Buscar otro candidato real o refuerzo si no hay solución; no inventar una prioridad universal.
- **Ausencia prolongada o baja persistente:** aplicar política ya aprobada de sustitución cualificada por Servicio General u otra dotación disponible, para el resto de guardia y cada guardia programada posterior, respetando descansos y aptitud. El relevo interno es transitorio.
- Relevos efectivos, sin teletransporte, con transferencia de asuntos pendientes y preservación de adscripción habitual al turno. No confundir relevo técnico con titularidad, mando ni habilitación automática.

## 13. Integración y petición de dictamen

Star Trek fija funciones profesionales, requisitos, normas específicas y competencias. CoreRPG conserva identidad, conocimientos, cualificaciones, permisos, autoridad, agenda, decisiones, estado y consecuencias persistentes. Los contratos existentes de Comunicaciones, idiomas, primer contacto, S18 y F04/F05/F11 se reutilizan; HOST y Unreal representan el resultado. No se duplica ningún motor de comunicaciones, traducción, diálogo, mando o acceso.

**Solicitud a Control Maestro General:** validar ficha funcional, mínimo alférez de Operaciones, cualificación principal, autonomía, confidencialidad, coordinación y relevos; decidir expresamente si la habilitación complementaria efectiva CONN debe ser obligatoria para todo titular ordinario de COMUNICACIONES. La matriz y requisitos definitivos no se alteran antes de ese dictamen. Pendientes: identificadores de cualificación, permisos técnicos, alcance de automatismos y consumo runtime. No iniciar SENSORES 06/08 hasta el visto bueno de COMUNICACIONES. Sin Codex, implementación ni pruebas funcionales nuevas.
