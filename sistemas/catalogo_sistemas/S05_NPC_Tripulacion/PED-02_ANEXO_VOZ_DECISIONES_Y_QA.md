# S05 — PED-02 anexo B: comunicaciones por voz, decisiones y QA

14/12/2026 | [Expediente](./PED-02_COORDINACION_CONJUNTA_MISIONES_AUTONOMAS.md) | [DEF-02 voz y autoridad](./DEF-02_ANEXO_SEGUIMIENTO_VOZ_AUTORIDAD_Y_QA.md). Diseño de experiencia de Star Trek Legends; sin contrato nuevo ni ejecución.

## A. Experiencia del capitán

La voz es el medio principal de seguimiento exterior. El jugador puede estar en la sala de control, puente, despacho u otro lugar autorizado, consultar información por LCARS o conversar de forma natural con los comandantes. Si desea escuchar un canal operativo, únicamente los intercambios permitidos y realmente recibidos. No hacer que un NPC narre un hecho desconocido ni leer conversaciones internas sin permiso. Silencio natural cuando no hay información relevante. No obligar a desplazamiento físico para recibir aviso válido. El capitán puede pedir conexión directa aunque haya coordinador; no usar la sala como cuello de botella artificial. Si no es titular efectivo, permisos del cargo real.

Propuesta editorial de selección de informes (no enum, cadencia, SLA ni contrato):
- Decisión reservada: solicitud con alternativas conocidas, limitación y plazo/condición real si existe; avisar al CO efectivo por canal legítimo.
- Cambio relevante: hecho conocido que cambia viabilidad, alcance, necesidad de apoyo o retorno; informe pertinente, distinguir certeza de incertidumbre.
- Rutina: registro consultable según acceso, resumen si se pide o corresponde al relevo; evitar repetición sonora.
- Privado o restringido: sólo destinatarios y canales legítimos; el capitán recibe efecto operativo pertinente, no detalle clínico innecesario.

Se conserva el protocolo de órdenes DEF-02, y los estados de enlace separados de communications_model y subspace; no proponer otros. Informe, transmisión, recepción, comprensión, acuse, aceptación y ejecución distintos. Si voz interrumpida por interfaz o el usuario silencia audio, no alterar por ello recepción autoritativa; historial/subtítulo autorizado según S02/S19. Si canal real se pierde, no simular audio recibido, mostrar último contacto conocido y condición de enlace permitida. Si retraso de síntesis TTS, la representación puede llegar después, sin modificar tiempos ni duplicar hechos. Si se repite informe, mismo hecho referenciado; una recepción legítima posterior puede actualizar conocimiento sin ejecutar dos veces. Si no existe voz disponible, subtítulos/texto autorizado como degradación propuesta, no reemplazar acto de orden ni fingir voz.

## B. Interlocutores y decisiones

| Interlocutor | Habla sobre | No puede |
|---|---|---|
| Responsable sala/coord. disponible | Seguimiento integrado conocido, restricciones, propuesta y petición al mando | Crear hecho, ejercer mando INF, aprobar despliegue. |
| Comandante Defiant | Situación naval conocida, propuesta, capacidad y resultado propio | Garantizar objetivo INF ni acceder a sus datos privados sin permiso. |
| Comandante INF | Estado, necesidad y resultado propio conocido | Autorizar salida naval ni asumir mando por embarque. |
| PM-E / planificador INF autorizado | Información propia, enlace, coordinación de obligaciones | Sustituir CO, duplicar informe como resultado. |
| COM automático o personal competente | Estado de enlace/recepción, gestión técnica legítima | Inventar contenido exterior o ordenar misión. |
| Computadora/LCARS | Proyección de consultas permitidas | Revelar World Truth, decidir por jugador, ejecutar orden inválida. |

Orden verbal: reconocer intención comunicativa y destinatario, consultar cargo/ámbito/competencia y estado real, pedir aclaración si parámetro material ambiguo, validar con Core, transmitir y esperar recepción real. Un «sí, capitán» no es confirmación de resultado. Cambio de objetivo requiere decisión reservada legítima y recepción; si todavía no llegó, seguir mandato previo permitido. Si la conversación contiene una propuesta y una pregunta, no convertir ambas en órdenes. Si varios destinatarios, no afirmar aceptación conjunta sin las aceptaciones requeridas; aplicar contratos existentes, no transacción nueva.

## C. Tres escenas ilustrativas (no guiones fijos)

**Misión conjunta de asistencia científica.** Sala: «Capitán, ambos comandantes han remitido sus propuestas. La Defiant confirma disponibilidad conocida; Infantería necesita confirmar un recurso antes de la salida». CO: «Solicite una alternativa y avíseme cuando esté validada». Sala: «Recibido; todavía no está confirmada». Si se valida y autoriza por autoridad, salida real; cinemática opcional. Durante la misión, comandante INF: «Hemos recibido confirmación de una parte de la asistencia; el resto está pendiente». El jugador puede solicitar datos o decidir cambio reservado; no elige acciones individuales. Si Core produce resultado parcial, comandante informa sólo de lo confirmado y queda seguimiento real.

**Dos solicitudes y jugador ocupado.** Desde despacho, aviso de una necesidad de decisión legítima; si no responde, no se bloquea el tiempo. Responsables continúan actuaciones autorizadas, lo reservado pendiente salvo autoridad válida prevista. Una prioridad puede quedar sin atender; no inventar consentimiento. Al volver a consultar, resumen de lo ocurrido y de lo todavía pendiente, sin repetir todo el audio.

**Pérdida de enlace y recuperación.** COM: «No tenemos comunicación confirmada con la Defiant. El último informe recibido indicaba que la misión seguía en curso». No afirmar situación presente. Core continúa la operación según mandato y circunstancias. Al recuperar, se recibe un informe retrasado; mostrar que describe un momento anterior, preservar dudas y solicitar actualización si procede. La misión no se reinicia; resultado y regreso reales se registran una sola vez. Si el regreso todavía no ocurrió, no mostrar tripulantes retornados.

No fijar frases, tonos, latencia, actuación, voces o catálogo TTS definitivo aquí. Ejemplos demuestran el significado, no añaden hechos al juego. Personajes pueden tener estilos profesionales distintos sin modificar autoridad, conocimiento o competencia.

## D. 36 casos de aceptación futura — NOT_RUN

| Caso | Inyección | Oráculo |
|---|---|---|
|01|Censo inicial|48+42=90, 1056 ordinarias intactas, subtotal1146, sala una vez.|
|02|Mínimo naval|1 C/3 TC/44 T, sin TJ/A ni ascenso automático.|
|03|Especialista INF TJ|Admisible si experimentado y habilitado; no novato.|
|04|Misión naval independiente|INF conserva agenda, no embarque automático.|
|05|Misión INF interior|SEG conserva autoridad ordinaria, apoyo legítimo.|
|06|INF medio alternativo|Sólo si medio y mandato reales; DEF no obligatoria.|
|07|Conjunta, llegada pendiente|No etapa dependiente prematura.|
|08|Conjunta, objetivo parcial|Una obligación puede acabar; otra sólo sigue legítimamente.|
|09|Capacidad no acreditada|No presentar manifiesto como viable.|
|10|Aforo hipotético50, 59 presentes|Déficit9, no desaparecer personas ni reducir guardia sin validar.|
|11|Dos reservas del mismo recurso|No doble reserva, resolver por reglas de dominio.|
|12|Médico en dos lugares|Rechazar incompatibilidad, no duplicar actor.|
|13|D13 interior|34 presentes no equivalen a 34 disponibles.|
|14|Dos informes exclusivos en25min|Déficit20 con un coordinador, sin inventar cobertura.|
|15|Sala sin coordinador|Canal automático puede seguir, no actor simulado.|
|16|Necesidad clínica nocturna|No asistencia equivalente a médico ni capacidad 24h.|
|17|Alta naval sostenida|Conservar déficit DEF-03, INF no releva ING/CONN por grado.|
|18|Comandante naval da orden orgánica INF|No mando cruzado por rango; validar ámbito real.|
|19|CO sustituido legítimamente|Autoridad efectiva actual, revalidar pendientes.|
|20|Jugador no CO|Consulta/acción sólo según cargo y permiso.|
|21|Orden ambigua|Aclaración, sin parámetros materiales inventados.|
|22|Orden emitida no recibida|No aceptación ni ejecución supuestas.|
|23|Acuse sin resultado|No anunciar misión realizada.|
|24|Cambio reservado sin respuesta|Pendiente o autoridad válida existente; tiempo continúa.|
|25|Cancelación tardía|No revertir consecuencias ya producidas.|
|26|Pérdida enlace|Último informe, incertidumbre, mandato vigente.|
|27|Informe retrasado|Momento/fuente y recepción distinguibles.|
|28|Informes contradictorios|Conservar fuentes e incertidumbre; aclarar legítimamente.|
|29|Dato clínico privado|Sólo efecto pertinente autorizado, no expediente completo.|
|30|Audio silenciado/TTS indisponible|Estado real no cambia; proyección permitida alternativa.|
|31|Duplicado de audio/informe|No doble consecuencia, conservar referencia causal.|
|32|Jugador abandona sala|Misión autónoma, sin pausa ni guion sustituto.|
|33|SAVE/LOAD a mitad de orden/recepción|Sin duplicar personas, actos, resultados ni conocimiento.|
|34|Cinemática omitida/LOD|No salto autoritativo, clon ni pérdida de agenda.|
|35|Regreso tardío o incompleto|Presencia real, recuperación revalidada, sin reinicio.|
|36|Debrief/formación|Evidencia individual y garantías; sin premio/sanción automática ni doble curso.|

## E. 20 criterios de puerta futura — NOT_RUN

1. Censo y adscripción únicos, rangos mínimos vigentes, ausencia de identidades inventadas.
2. Dos mandos hermanos y reserva CO efectivo, sucesión y límites normativos.
3. Planificación y sala existentes reutilizadas, ninguna nueva jerarquía.
4. Misión naval, INF y conjunta factibles sólo con condiciones verificadas.
5. Presencia y manifiesto por identidad, transiciones reales y aforo.
6. Agenda, pausas, tránsito, relevos, descanso y recuperación compatibles.
7. Competencia, aptitud y vacantes no sustituidas por rango o interfaz.
8. Concurrencia de recursos y apoyo con origen protegido.
9. Déficits clínicos, sala nocturna y alta naval preservados.
10. Orden natural interpretada y validada, pregunta/propuesta no orden.
11. Transmisión/recepción/aceptación/ejecución y resultado separados.
12. Enlaces degradados/perdidos y recuperación sin falsos hechos.
13. Información conocida, fuente, momento, incertidumbre y corrección.
14. Permiso, privacidad y visibilidad por participante.
15. Voz, texto y LCARS como proyección, sin vídeo ni micromanejo.
16. Autonomía sin jugador, decisiones reservadas no asumidas.
17. Persistencia de recursos, hechos, consecuencias y conocimiento sin duplicación.
18. HOST/UE representación y cinemática sin autoridad, escalabilidad a validar.
19. F11/S14/LEG/S22 evidencias, formación y garantías sin sistema paralelo.
20. Auditoría independiente PED-02, PED-03 con 90 perfiles y dos CSV condicionados al dictamen, no fusión ni publicación portal anticipadas.

No se ejecutaron pruebas funcionales. Oráculos para integración y auditoría posteriores, no evidencia PASS de runtime.
