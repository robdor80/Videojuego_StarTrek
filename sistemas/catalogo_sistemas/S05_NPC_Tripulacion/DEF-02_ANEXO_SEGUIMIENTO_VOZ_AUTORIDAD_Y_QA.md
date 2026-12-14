# S05 — DEF-02 anexo B: seguimiento por voz, autoridad, conocimiento y aceptación

> **DIRECTRIZ VINCULANTE VIGENTE — 14/12/2026.** [Orden expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7692040162). Defiant y su Sala de Control de Misiones son destino de élite: mínimo absoluto **Teniente**, experiencia y competencia acreditadas, selección favorable previa. No alféreces, tenientes júnior, cadetes ni recién egresados en dotación asignada. Se conservan mínimos superiores y 48 plazas (43 embarcables+5 sala; mínimos 1 C/3 TC/44 T). Prevalece sobre mínimos anteriores de actas históricas preservadas. Sin ascensos automáticos, cambio de función ni cuadrante. No se extiende automáticamente a Infantería Estelar ni personal ordinario de apoyo. PED-03 aplicará mínimos vigentes al CSV.


14/12/2026 | [Expediente](./DEF-02_SALA_CONTROL_MISIONES_SEGUIMIENTO_REMOTO.md) | base `31adbeb44bef9bd8672195cbad9306cdabc422b7`. Diseño funcional de experiencia ficticia, no guion de misión fijo, simulador de operaciones reales, contrato ni implementación.

## A. Autoridad y recorrido de decisión

| Acto | Quién puede proponer/informar | Quién decide | Qué no implica |
|---|---|---|---|
| Propuesta de misión | Sala, comandantes, autoridad competente | CO institucional efectivo en límites | No despliegue por propuesta ni generación de incidente. |
| Autorizar salida/objetivo reservado | CO efectivo después de información pertinente | CO exclusivamente, sucesión legítima F04 | No delegación genérica a sala, XO, MANDO o PM-E. |
| Ejecución profesional | Comandante naval/Infantería, sus subordinados | Autoridad propia dentro de mandato | No control directo del jugador, no mando orgánico cruzado. |
| Petición de cambio/recursos | Comandante o sala con información/permiso | Autoridad de dominio; CO si decisión reservada | No sustituir Medicina, ING, CONN, Seguridad o Táctica. |
| Transmitir orden | COM automático o emisor autorizado | Autor de orden legítima | Envío no recepción, recepción no aceptación, aceptación no ejecución. |
| Interinidad sala | Candidato T competente y disponible | Designación legítima dentro de ámbito | No CO naval ni Enterprise por cargo. |
| Informe de resultado/debrief | Actor conocedor, responsables | Core resuelve resultado, autoridad decide seguimiento | Informe no crea hechos, grado, éxito o sanción. |

Ciclo conceptual reutiliza starship_order_contract: petición natural del jugador dirigida a interlocutor o a sistema según S02/F05, distinguir pregunta, propuesta y orden. Si ambigua, solicitar aclaración cuando sea necesaria, no completar parámetros materiales por IA sin autorización. Identificar actor, cargo/ámbito real, destinatario, mandato, recursos/capacidad/estado, límites normativos y permisos, validar por Core. Si válida, emisión y canal real; aceptación/negativa/aclaración/pendiente legítimos. Solo tras recepción y validación ejecutar dentro de alcance, registrar resultado real (accepted/clarification_required/queued/executing/completed/failed/refused/cancelled son vocabulario existente de órdenes, no nuevo estado PED). Una respuesta de voz no aprueba orden por sí sola; reconocimiento distingue recibido/entendido/aceptado, no decir «hecho» antes de resultado. CO puede revisar o cancelar dentro de autoridad y límite; efecto según recepción, estado, consecuencias y reglas; no borrar lo ejecutado, no cancelar por cerrar interfaz. Si delegación expira o cambia CO, revalidar actos pendientes según reglas, no inventar transferencia ni invalidar retroactivamente hechos legítimos. Sala puede elevar petición, no cambiar mandato. Pérdida de enlace: continuidad y actuación profesional de seguridad/recuperación según PED-01 ratificada, sin nuevo objetivo ni automatismo universal de aborto/continuación. Sin respuesta del jugador, decisión reservada sigue pendiente o se resuelve por autoridad/mandato vigente si existe; no inventar consentimiento, no pausar universo para esperar.

## B. Matriz de mensajes e información

Prioridad es descripción editorial del criterio de pertinencia, no nuevo enum, SLA ni frecuencia. Usar estados y permisos de comunicaciones existentes. Se distingue contenido operativo de conversación privada y canal directo de informe de sala; no todo intercambio entre miembros desplegados se retransmite. 
| Mensaje de juego | Emisor → destinatario legítimo | Causa y conocimiento necesario | Pertinencia / respuesta | Referencia existente orientativa |
|---|---|---|---|---|
| Propuesta preparada | Responsable sala → CO efectivo | Necesidad real, alternativas y disponibilidad conocida | Decisión reservada; preguntar/aceptar/modificar/rechazar | REQUEST_MADE / REPORT_MADE |
| Confirmación disponibilidad | Comandante naval o Infantería → sala/CO según mandato | Estado conocido de personal/recursos, restricciones | Si cambia decisión, informar; si rutinaria, registro/consulta | REPORT_MADE |
| Autorización de despliegue | CO efectivo → comandante naval | Mandato válido, verificación autoridad/recursos | Orden reservada, acuse real | ORDER_ISSUED / ORDER_ACKNOWLEDGED |
| Salida confirmada | Comandante/PM-E → sala/CO autorizado | Resultado real de transición Core y conocimiento del emisor | Confirmación relevante, no repetir por escena | ACTION_COMPLETED referenciado / REPORT_MADE |
| Objetivo en curso | Comandante/PM-E → sala o interlocutor autorizado | Informe recibido o hecho observado | Resumen pertinente; no requiere siempre decisión | REPORT_MADE |
| Actualización de Infantería | Comandante Infantería o actor autorizado → sala/Defiant/CO según canal | Su propio estado conocido y misión, no visión total | Permitir escuchar canal legítimo; no duplicar por reenviar | REPORT_MADE |
| Limitación técnica | Responsable competente → comandante → sala/CO según necesidad | Diagnóstico o informe conocido, no inferir por retraso | Elevar si afecta mandato o seguridad, no micromanejo | DIAGNOSTIC_RUN / REPORT_MADE |
| Solicitud de instrucciones | Comandante → CO efectivo (sala puede transmitir) | Necesidad real, alcance vigente y alternativas conocidas | Decisión reservada; mientras, mandato legítimo | REQUEST_MADE / ORDER_CLARIFICATION_REQUESTED si aplica |
| Pregunta del capitán | CO/usuario autorizado → responsable o comandante | Permiso y canal real | Responder con conocimiento disponible o incertidumbre, no inventar | REQUEST_MADE / REPORT_MADE |
| Orden recibida/clarificación/negativa | Destinatario → emisor autorizado | Recepción efectiva, validación de orden | Acuse real, falta recurso/autoridad o ambigüedad | ORDER_ACKNOWLEDGED / ORDER_REFUSED / ORDER_CLARIFICATION_REQUESTED |
| Cambio de estado de enlace | COM/sistema o responsable conocedor → autorizado | Estado real de enlace, no situación exterior inferida | Aviso si pertinente; último informe y tiempo | REPORT_MADE, referencia dominio existente |
| Contacto recuperado | Emisor/COM → sala/CO permitido | Enlace real y contenido recibido, no hechos no transmitidos | Actualizar conocimiento, conservar histórico | DATA_RECEIVED / REPORT_MADE |
| Corrección de informe | Emisor autorizado → destinatarios pertinentes | Evidencia nueva, referencia anterior | Corregir sin borrar ni repetir resultado | REPORT_CORRECTED |
| Regreso/resultado confirmado | Comandante → sala/CO | Estado y resultado realmente conocidos, recepción efectiva | Éxito parcial/fracaso/pendiente/desconocido posibles | RESULT_CREATED referenciado / REPORT_MADE |
| Debrief/seguimiento | Responsables → autoridad/áreas competentes | Evidencia legítima, pendientes y evaluación F11 | Decidir pasos siguientes; no nota automática | REPORT_MADE / RESULT_REVIEWED |

Tipos de evento solo cuando existe hecho correspondiente y catálogo aplicable, no registrar DATA_RECEIVED y REPORT_MADE como el mismo resultado contado dos veces ni generar un evento operacional por cada línea audible. Utilizar referencias causales estables, actor distinto de sujeto, ámbito de misión, momento de hecho, registro y recepción real; no inventar campos o tipos. Misión y resultado permanecen autoritativos en dominio propio. La sala puede resumir, no duplicar dato ni adoptar World Truth. Cuando se repite informe o se reanuda audio/escena, mismo hecho referenciado; una nueva consulta/recepción legítima no reinicia misión ni orden.

## C. Conocimiento y voz: reglas de proyección

Para hablar, NPC necesita hechos conocidos, fuente, momento, confianza y permiso; puede tener información incompleta, antigua o contradictoria, distinguir observación, informe, inferencia y desconocido. En recepción, sólo contenido efectivamente transmitido, recibido y accesible entra en conocimiento; no todo actor de sala sabe cada hecho por presencia. Las dos capas de enlace mantienen sus estados: communications_model (connecting/open/degraded/blocked/jammed/lost/closed), subspace (not_attempted/acquiring/connected/degraded/delayed/store_and_forward/blocked/jammed/lost/recipient_refused); no unificar ni inventar equivalencias técnicas. Enlace disponible no obliga interlocutor a contestar. Traducción, cifrado, identidad, autenticidad, acceso, recepción y comprensión separados. Revocación/reclasificación limita nuevos accesos y retransmisión, no borra lo legítimamente aprendido. Un reporte contradictorio no se resuelve por escoger el más dramático; identificar fuente/actualidad, pedir aclaración si pertinente y dejar incertidumbre. No revelar contenido privado, clínico o clasificado por ser capitán fuera del ámbito válido, ni comunicar pensamientos.

Propuesta de proyección S02/S19: mostrar emisor/rol, fuente y momento de información, enlace y última confirmación, petición de decisión si procede; subtítulos autorizados, posibilidad de silenciar/consultar historial, volumen y accesibilidad; no video exterior ni mapa omnisciente. La UI distingue hablar a un personaje de emitir orden a computadora, siguiendo protocolo existente; no imponer interfaz nueva ni microgestión. Audio de participante en canal directo o altavoz autorizado; conversaciones locales de sala solo por percepción legítima, no duplicar voz sintetizada con segundo informe de sala sin causa; no narrador en tercera persona. S19 determina voz persistente, mezcla, localización y transcripción si corresponde; no proveedor ni voces inventadas. Si audio falla, canal lógico no se cae por fallo de render, proyección alternativa accesible si autorizada. Si canal real se pierde, no fingir voz por disponibilidad de TTS. No esperar a que termine una frase para que Core avance, ni repetir orden por reanudar audio. Si jugador se aleja o silencia, el universo continúa; puede recibir aviso según canal real o consultar resumen de hechos autorizados al volver. No atribuir conocimiento al avatar por render no oído ni por mera existencia de registro. Registro persistente autorizado, corrección añade nueva referencia, no sustituye historia. No nuevos motores, esquemas, eventos, SLA, telemetría ni assets.

## D. Dos escenas orientativas de experiencia — condicionadas a hechos reales de juego

**Escena A, misión de asistencia a una nave científica (ejemplo ficticio, no plantilla que cree incidente).** Existe una necesidad real de misión en Core y una propuesta de la Defiant. En sala, responsable informa: «Capitán, la Defiant comunica que está disponible. Tenemos una solicitud de asistencia y una propuesta para comprobar el estado de la nave científica». El jugador CO puede pedir información, aceptar/modificar/rechazar dentro de reglas. Si orden válida, recibida y ejecutada, se confirma salida y se presenta cinemática si procede; no comienza por la frase. Más tarde, si efectivamente se recibe informe: «Enterprise, Defiant. Hemos establecido comunicación con la nave científica. Aún no podemos confirmar su estado completo». Sala: «Capitán, ésa es la última información confirmada. La Defiant solicita autorización para ampliar el objetivo». El jugador puede pedir alternativa, conservar mandato o autorizar cambio legítimo; no manejar nave ni equipo. Si llegada de datos demora, mantiene incertidumbre y puede seguir otras actividades. Si Core registra rescate, regreso parcial o imposibilidad, informe refleja ese resultado y sus consecuencias; no final feliz obligatorio.

**Escena B, misión conjunta con Infantería Estelar (ejemplo ficticio, sin detalle táctico).** CO ha autorizado misión y grupo asignado. La Defiant informa de inicio de la tarea; desde la fuerza desplegada solo se oyen mensajes realmente enviados y permitidos. «Defiant, aquí Infantería Estelar. Tenemos una limitación que afecta al objetivo previsto. Solicitamos confirmar las nuevas instrucciones». Sala transmite lo conocido, no inventa causa ni identifica ausentes sin fuente. El capitán pregunta por estado y alternativas autorizadas; si contacto se pierde, no se oye una conversación imaginaria de los miembros ni se muestra vídeo, sólo la incertidumbre conocida. La misión sigue conforme mandato y contingencia ratificada. Si recupera contacto y llega un informe parcial, puede decidir sobre objetivo reservado o recuperación según límites; luego debrief basado en hechos. Si el jugador abandona sala antes de la respuesta, no reiniciar escena al volver. «Hijos de Odín» puede surgir como apodo informal entre NPC, nunca nombre oficial de unidad ni clave de orden. Los diálogos son ilustrativos, no audio generado, secuencia obligatoria ni decisión que escriba Core directamente.

### Testigo causal no omnisciente (tiempos relativos ficticios, no SLA)

| Instante lógico | Hecho en Core / dominio | Conocimiento legítimo Enterprise | Presentación permitida |
|---|---|---|---|
| t0 | CO emite orden válida O | CO sabe emisión | «Orden transmitida» solo si envío real; no decir recibida. |
| t1 | Defiant recibe O | Si aún no recibe acuse, Enterprise solo conoce envío | Pendiente de confirmación. |
| t2 | Aceptación y acuse transmitido | Aún no recibido en Enterprise | No afirmar aceptación. |
| t3 | Acuse recibido | Enterprise conoce aceptación, no resultado | Voz/informe de recibido. |
| t4 | Suceso de misión no comunicado | Enterprise no lo conoce | No vídeo ni narración del suceso. |
| t5 | Enlace degradado/perdido conocido | Última información t3, estado enlace conocido | «Sin confirmación posterior»; no deducir bajas. |
| t6 | Informe parcial recibido tras recuperación | Solo subconjunto autorizado | Actualizar último informe, mantener desconocidos. |
| t7 | Resultado confirmado recibido | Conoce resultado reportado y su fuente | Informe y debrief, sin revelar otros hechos. |
| t8 | SAVE/LOAD, reproducción/consulta del mismo informe | Conserva conocimiento legítimo | No repetir O, misión, recepción causal ni consecuencia. |

Si el CO cambia en t4, mandato y actos posteriores se validan por reglas vigentes; conocimiento no salta al sucesor sin relevo/briefing real. No fijar tiempos reales, no evento nuevo ni simulación ejecutada.

## E. 36 casos documentales

| Caso | Inyección abstracta | Criterio esperado |
|---|---|---|
| C01 | Seis CSV originales | PASS documental1080−24=1056. |
| C02 | 38 embarcables +5 sala | PASS cálculo43 provisional, Planificación7, sin duplicar2 PM-E. |
| C03 | Dos PM-E embarcados | No ocupan sala, cinco propios separados. |
| C04 | PM-E reasignado a Enterprise | Baja presencia embarcada, no alta adicional ni doble agenda. |
| C05 | A1 3 sala |6/9 primario bajo hipótesis, no certeza de falta en misión tranquila. |
| C06 | A2 4 sala |9/9 primario,0 apoyo nominal. |
| C07 | A3 5 sala |9/9 primario,3 apoyo,6 sin, descanso interno comprobado. |
| C08 | A4 7 sala |9 apoyo, no necesidad demostrada ni N-2. |
| C09 | S1 baja D1A | S4 posible si legítimo, pierde apoyo, transición real. |
| C10 | S2 baja D1B | Sin apoyo programado, déficit si crítica. |
| C11 | Ausencia S2 prevista | S4 sustituye agenda completa, no sumar. |
| C12 | Dos bajas, S4 único | No dos franjas, déficit residual. |
| C13 | J asume/cede tarea | Designación, competencia y origen protegido. |
| C14 | Pausa crítica | Candidato efectivo; sensibilidad378min sin apoyo, no corte automático. |
| C15 | Sala sin misión | No presencia24h ni avisos artificiales, agenda legítima. |
| C16 | 1000 mensajes ordinarios |0min manual por mensaje, no capacidad técnica ilimitada. |
| C17 | Ventana20+25/25 | Déficit20 con1, dos condicionados. |
| C18 | Punta445/415 | Déficit30 o pendiente legítima, no promedio. |
| C19 | J carga445/425 | Déficit20, no sumar reserva automática. |
| C20 | MANDO ordena salida sin CO | Rechazo de autoridad reservada, no ejecutar. |
| C21 | CO legítimo ordena | Verificación de mandato/estado/recursos, no éxito garantizado. |
| C22 | Orden ambigua | Aclarar parámetros necesarios, no inventar. |
| C23 | Orden enviada no recibida | No aceptación/ejecución por envío. |
| C24 | Cambio/cancelación | Autoridad y recepción vigentes, hechos previos intactos. |
| C25 | Informe perdido | No conocimiento ni voz falsa de contenido. |
| C26 | Información contradictoria | Fuente/confianza/actualidad, corrección no borrar histórico. |
| C27 | Privado/clasificado/medicina | Proyección y acceso real, no escucha global. |
| C28 | Pérdida de contacto | Última confirmación, autonomía dentro mandato, sin nuevo objetivo. |
| C29 | Recuperación parcial | Solo hechos recibidos, no completar desconocido. |
| C30 | Jugador no CO | Información/decisiones de su puesto, no mando por protagonista. |
| C31 | Jugador sale de sala/silencia | Misión continúa, consulta posterior autorizada, no pausa. |
| C32 | Reproducción/SAVE-LOAD | No repetir orden, resultado o efecto causal. |
| C33 | Petición vídeo exterior | No cámara remota, seguimiento por voz/informe. |
| C34 | Formación sin mentor o sala | Reprogramar, no licencia ni doble actor. |
| C35 | Sala/activo sin validar | No aforo, cubierta, puesto o equipo instalado por nombre. |
| C36 | Apodo Hijos de Odín | Solo uso informal, Infantería Estelar oficial; no nueva unidad. |

## F. 20 criterios futuros de aceptación — todos NOT_RUN

1. Censo naval38+5 provisional, dos PM-E incluidos, 1056 ordinarias intactas y dos CSV solo al cierre.
2. Cinco plazas de sala con competencias, rangos, autoridad de ámbito, agenda y relevo efectivos, sin tercer comandante.
3. Identidad/localización únicas, sin mismo actor simultáneo en sala, Defiant o misión.
4. Actividad en calma y misión según demanda; no guardia permanente por estética.
5. Turnos, descanso, bajas, pausas, frontera, tránsito, concurrencia y cobertura crítica verificables.
6. Carga residual por tarea exclusiva, deduplicación, ventanas, plazos y cola legítima; no minutos por mensajes.
7. Propuestas nacidas de hechos/estado real, no misión por necesidad de diálogo.
8. Reserva de despliegue/asignación/cambio al CO efectivo, sucesión y límites normativos.
9. Pregunta/orden/propuesta distinguidas, validación/clarificación y mandato legítimo.
10. Emisión, transmisión, recepción, aceptación, ejecución y consecuencia separados.
11. Autonomía de ambos comandantes, contingencia y pérdida de contacto conforme PED-01.
12. Enlace ordinario automático, no operador o presencia de jugador como requisito.
13. Conocimiento por fuente/recepción/permiso, incertidumbre, no narración omnisciente.
14. Informes y escalado pertinentes, CO/guardia y sala no duplican COM u otros servicios.
15. Voz de interlocutores y proyección LCARS accesible autorizada, no vídeo ni control remoto.
16. Continuidad si jugador ausente/silencia, recapitulación legítima y SAVE/LOAD sin efectos duplicados.
17. Corrección, debrief, F11/S22 evidencia y garantías, no nota o sanción por audio.
18. Sala física y vestuario/medios/acceso validados por S12/S15/S18/UE, no aforo inventado.
19. S14/F11 preparación, recursos/mentor/agenda y aislamiento, sin licencia automática.
20. CoreRPG único autoritativo, HOST/UE/S02/S19 consumidores, revisión DEF-03/PED-03 y dictamen independiente.

PASS únicamente de cálculo, lectura y testigo documental; no prueba de ejecución, audio, diálogo, sala, agenda real, N-1/N-2 ni suficiencia. Mantener oráculos anteriores. DEF-03 pendiente de autorización tras dictamen.


### Ratificación formal DEF-02 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7691580427). **DEF-02 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 3/9 fases ratificadas.** HEAD auditado `63932bafe2700b7abeed24bc56a982e078529b62`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49231995520). A3 ratificada como base provisional: +5 plazas propias de sala (1 TC responsable,4 T coordinadores),38 embarcables B conservadas, total naval provisional43; Planificación7 (2 PM-E ya incluidos en38+5 sala), no manifiesto/mínimo seguro/aforo/CSV. Mínimos navales1 C/3 TC/14 T/3 TJ/22 A. Seis CSV ordinarios intactos1080−24=1056, +0 ordinario. Sala en Enterprise, responsable local bajo comandante Defiant, informes al CO efectivo, sin tercer comandante, mando de Infantería o potestad de despliegue. Infantería Estelar separada, Hijos de Odín apodo informal. Ratificada experiencia de voz e informes autorizados desde sala/puente/despacho u otro punto autorizado, diálogo directo con comandantes, propuestas y decisiones reservadas CO; sin cámara exterior, micromanejo, narrador omnisciente, escucha universal, hechos/avisos/cortes artificiales ni pausa por ausencia del jugador. Distinguir emisión/recepción/aceptación/ejecución/resultado, conocimiento y autoridad; 15 clases de mensajes orientativas, tipos de evento y estados de orden/enlace contrastados sin nuevo vocabulario, voz/LCARS proyección S02/S19, Core autoritativo. A0/1/2/3/4 de0/3/4/5/7 sala comparadas; testigo72h reproducido,9 guardias primarias/72h,3 apoyo/24h,6 sin apoyo, J24h aparte, cada persona24h, descansos internos16/24h. Pausa crítica63min×9=567,189 con apoyo nominal y378 sin, frontera90min adicional condicionada; 150/135/90min por franja,18h45 carga hipotética,83h netas,64h15 saldo antes exclusividad,61h06 tras189min apoyo, no capacidad garantizada. Ventana20+25/25 déficit20, punta445/415 déficit30, J445/425 déficit20; no frecuencia observada ni N-1/N-2. Formación5×4h=20h+2,5h tránsito,22,5h agenda; grupo teórico4,5h sala/5h mentor o cinco individuales22,5h sala/25h mentor, no agenda aprobada. Sala física propia pequeña candidata próxima a mando o recinto PED, sin fijar cubierta/aforo/activos ni usurpar TAC/megahangar; no cinco consolas obligatorias. DEF-03 debe validar necesidad de seguimiento continuo, regímenes, descansos, bajas, presencia efectiva, relevo, duración de misión, dos PM-E/3 COM y medicina, medios y geometría, sin incremento o recorte automático. 36 casos/20 oráculos NOT_RUN; sin suficiencia efectiva ni ejecución. DEF-03 pendiente autorización específica, MUY ALTA. Sin Codex/MSI, runtime, contratos, workflows, portal, fusión #288 ni otros sistemas. Prevalece sobre estados históricos de propuesta; preservar evidencias.
