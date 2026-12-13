# S05 — COM-03: comunicaciones externas y subespaciales, coordinación y disponibilidad

**13/12/2026 | ALTA, proporcionada a jugabilidad secundaria y automática | Entrega para dictamen.** Autorización expresa del propietario para COM-03. [Directriz vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767), [COM-02 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671814722), base `b447107d8c6dcfd3dce302c78b04b0e986cfd497`. **A0 +0 propuesta; 7 COM y 1054 únicas parciales ratificadas intactas.** [Hoja de ruta](./HOJA_RUTA_COMUNICACIONES_COM01_COM07.md), [anexo de casos y carga residual](./COM-03_ANEXO_CASOS_Y_CARGA_RESIDUAL.md). No iniciar COM-04 sin dictamen y autorización.

## 1. Objetivo y reutilización

El jugador pide contacto con una nave, persona, estación, planeta, autoridad o unidad conocida y autorizada; recibe aviso de comunicación entrante y accede directamente al intercambio autorizado. El juego establece y gestiona el enlace, sus parámetros, traducción y presentación sin micromanejo. COM-02 preserva continuidad ordinaria durante pausa, cambio de guardia, ausencia y offscreen. La disponibilidad del servicio para solicitar y recibir no significa disponibilidad universal de todos los destinos, aceptación obligatoria, entrega instantánea o permiso ilimitado. Las excepciones técnicas o narrativas legítimas ya existentes se resuelven y comunican sin inventar averías, esperas, contactos ni tareas. No consola de juego obligatoria, ni minijuegos incluso si el jugador ocupa el puesto de COM.

| Fuente comprobada | Reutilización y límite |
|---|---|
| [COM-01](./COM-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [COM-02](./COM-02_GUARDIA_COMUNICACIONES_INTERNAS_CONTINUIDAD_RELEVOS.md), [PUESTO_05](./PUESTO_05_COMUNICACIONES.md), [política puente](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) | Seis titulares, jefe, autonomía, criticidad, privacidad y relevos ratificados. No reabrir plantilla ni establecer otra guardia. |
| [Bucle comunicaciones](../../gameplay/communications/README.md), [modelo](../../gameplay/communications/communications_model.json), [contrato subespacial](../../gameplay/communications/subspace_communication_contract.json) | Reusar canales, estado, relés, acceso, distancia, señal, latencia, traducción, respuesta y registro. Lectura funcional; no fórmulas físicas ni nuevo motor. |
| [Primer contacto](../../gameplay/first_contact/starfleet_first_contact_operational_protocol_v0.1.json), [lenguas](../../gameplay/languages/language_runtime_model.json), [traductor](../../gameplay/first_contact/universal_translator_bootstrap_v0.1.json) | Autoridad, Primera Directriz, identidad, comprensión limitada y negativa; COM-04 desarrolla excepciones lingüísticas/seguridad. |
| [Autoridad capitán](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), F04/F05/F11, [S18](../S18_Identidad_Accesos/CONTROL.md), LEG/S22 | Autoridad, autenticación, permisos, revocación y evidencias; no poderes nuevos por abrir enlace. |
| [Registro operacional](../../gameplay/ship_operations/operational_event_log/operational_event_contract.json), [handoff](../../gameplay/duty_system/watch_handoff_model.json), [conocimiento](../../gameplay/knowledge/character_knowledge_state.json) | Referencias persistentes y conocimiento solo autorizado y recibido; no segunda cola, registro, agenda o motor de diálogo. |
| [Presentación comunicaciones](../../../audiovisual/presentation/communications_screen/README.md), [UI comunicaciones](../../../audiovisual/ui/communications/README.md), [consola](../../gameplay/ship_operations/consoles/communications/README.md), S02 | Directorios de presentación reservados; no pantalla acreditada. Requisitos de resultado, no diseño detallado de LCARS, assets ni implementación. |

CoreRPG es autoritativo en identidades, estado, tiempo, alcance, permisos, conocimiento, agenda y consecuencias; HOST y UE proyectan. No crear contratos, estados, IDs runtime o motor de transmisión, ni modelar cada paquete. No fijar velocidades, frecuencias, potencia, alcance, capacidad de canales, número de relés o latencia por ausencia de evidencia.

## 2. Servicio automático visto por el jugador

| Situación | Resultado jugable esperado |
|---|---|
| Solicitud saliente a X | Selección por identidad conocida y permiso; aclarar ambigüedad solo si necesaria. El juego cursa automáticamente; si responde, acceso directo a conversación autorizada o datos reales. |
| Comunicación entrante de Y | Aviso pertinente al destinatario legítimo; indicar identidad conocida o incertidumbre, sin exponer contenido restringido. Aceptar/rechazar si procede, o entrega automática si protocolo lo dispone. |
| Interlocutor ocupado, ignora o rechaza | Informar estado conocido, no generar diálogo falso ni insistencia automática sin autorización. Si no se conoce causa, no inventarla. |
| Enlace no inmediato | Informar retraso relevante, permitir continuar otras actividades y avisar cuando llegue respuesta efectiva; no bloquear al jugador en consola. |
| Datos sin diálogo | Presentar contenido autorizado cuando se reciba, no abrir conversación inexistente. |
| Enlace degradado, bloqueado o perdido | Gestionar alternativa válida si existe y está autorizada; comunicar restricción real y resultado. No imponer ajustes técnicos manuales ni fingir éxito. |
| Comunicación oficial o sensible | Aplicar permisos y alcance de representación; pedir decisión de mando solo si realmente reservada, no por cada llamada ordinaria. |

Flujo conceptual (no máquina de estados): solicitud o entrada → identidad/destino y permisos → intento y condición real del enlace → contenido transmitido y recibido → respuesta voluntaria, si existe → presentación e historial autorizados. Cada paso corresponde a información existente, no a clic del jugador. Ejemplo: «Comunique con la almirante Janeway»; si está disponible y autorizada, acceso al diálogo; si responde más tarde, el juego avisa; si no responde o no es accesible, informa sin inventar motivo. Otro: «Comunicación entrante de la estación»; el usuario accede al intercambio legítimo. No presuponer presencia, ubicación, aceptación o conocimiento de ningún personaje.

No confundir respuesta con aceptación de orden, identidad con autenticidad, canal abierto con entrega, entrega con comprensión, traducción con acceso, ni contacto con compromiso diplomático. Revalidar autorización pertinente antes de ejecutar/transmitir/mostrar; revocación no borra lo legítimamente aprendido antes. No introducir conocimiento de mensajes aún en tránsito o no recibidos. Una llamada no permite al interlocutor IA saber toda la misión ni el universo; usa identidad, relación, objetivos, estado emocional y conocimiento permitido existentes. No notificar todas las comunicaciones de otros NPC; una alerta para el jugador depende de pertinencia y destinatario.

## 3. Familias de enlace existentes

| Canal del modelo | Uso narrativo/operativo | Límite |
|---|---|---|
| internal | Comunicaciones de la propia nave (COM-02) | No sustituir automáticamente enlace externo por interno. |
| direct_subspace | Contacto externo directo si condiciones lo permiten | No garantía de alcance, respuesta o latencia nula. |
| relay_subspace | Enlace mediante relés reales autorizados | No materializar relé, energía o ruta inexistente. |
| tight_beam | Enlace dirigido cuando capacidad y reglas existentes lo permitan | No fijar parámetros técnicos ni presuponer privacidad/indetectabilidad. |
| broadcast | Aviso dirigido a audiencia legítima según alcance | No afirmar recepción por toda entidad ni acceso indiscriminado. |
| distress | Señal de socorro por reglas existentes | Priorizar recepción e informe; rescate/alerta/rendición los decide autoridad competente (COM-04). |

El modelo de comunicaciones mantiene sus estados connecting/open/degraded/blocked/jammed/lost/closed; el contrato subespacial tiene not_attempted/acquiring/connected/degraded/delayed/store_and_forward/blocked/jammed/lost/recipient_refused. No crear tercer vocabulario ni equivalencias técnicas no aprobadas. A nivel de experiencia se informa «conectando», «comunicación disponible», «retrasada», «no disponible» o resultado conocido según estado y visibilidad; textos ilustrativos, no enums. Almacenamiento y reenvío solo cuando contrato, ruta, permisos y medios reales lo permitan; no afirmar entrega por envío ni retransmitir fuera de plazo/autoridad. Si se guarda/carga durante tránsito, preservar el estado y los hechos legítimos, no reiniciar reloj, reenviar por cámara, duplicar aviso o generar respuesta retroactiva. No introducir una cola persistente nueva: usar referencias y continuidad de dominios existentes, conciliación técnica posterior.

## 4. Disponibilidad y coordinación profesional

Separar disponibilidad técnica (emisor/receptor, relés, ruta, energía, interferencia y capacidad real), disponibilidad del interlocutor, autoridad/privacidad, conocimiento/recepción y disponibilidad de atención humana. Un oficial presente no arregla equipo por decreto; uno ausente no apaga el servicio ordinario. La operación automática comprueba estado y recursos existentes, selecciona opción autorizada, mantiene seguimiento y presenta resultado. No inventar degradación por turno ni aplicar penalización de latencia por carga humana ordinaria. Si hay tarea exclusivamente profesional no disponible, conservar pendiente y escalar legítimamente; no fingir intervención ni bloquear intercambios que no dependen de ella.

| Interlocutor o ámbito | Función COM | Dominio que conserva decisión |
|---|---|---|
| Naves, estaciones, planetas, personas, Flota | Enlace, intercambio permitido, aviso y seguimiento pertinente | Interlocutor decide respuesta; MANDO/autoridad competente contenido oficial, órdenes, acuerdos y misiones. |
| Lanzaderas, Workbee, megahangar, tránsito | Cursar mensajes y autorizaciones existentes | CONN/control de vuelo dirige tráfico en su ámbito, GDO logística; COM no concede permiso de vuelo o asigna plazas. |
| Defiant/Marines (PED) | Contacto con unidad autorizada según estado | CO y mandos PED propios; no despliegue, dirección ni censo COM. |
| SENSORES/CIENCIA | Solicitar datos de emisor o análisis autorizado | SENSORES detección/seguimiento, CIENCIA interpretación; DEC-0021 intacta, demora de enlace no degrada artificialmente identificación ordinaria. |
| OPS/ING/GDO | Informar limitaciones, solicitar recursos/apoyo, confirmar utilidad profesional según estado | OPS coordina recursos, ING certifica y repara, GDO logística; no inventar instalación o disponibilidad. |
| SEG/S18/LEG/S22 | Notificar anomalías y conservar evidencia autorizada | Seguridad/acceso/norma y justicia según competencias; COM no investiga ni sanciona por cargo. |
| TÁCTICA/S09/MANDO | Canal operativo, informes y avisos legítimos | Táctica y S09 combate; MANDO decisiones y criticidad; no adoptar ROE ni aceptar rendición. |

Primer contacto se mantiene sujeto a protocolo y Primera Directriz; detección no autoriza comunicación oficial. Si contacto inevitable, informar y aplicar protocolo, no bloquear artificialmente hecho ya ocurrido. Solicitudes rutinarias de identificación dentro de órdenes vigentes; comunicación oficial, revelación y compromisos solo bajo autoridad. No desarrollar diplomacia, criptografía, interferencia o emergencias en profundidad en COM-03; COM-04 aborda excepciones relevantes sin manejo técnico.

## 5. NPC autónomos: actividad residual

El titular supervisa enlaces relevantes, atiende excepciones reales y no cada hail, recibe resultados automáticos pertinentes, coordina solicitudes de recursos, consulta a SENSORES/CIENCIA, informa a MANDO cuando haya decisión o limitación real, revisa pendientes autorizados y entrega continuidad. Puede trabajar lógicamente fuera de cámara; UE muestra interacción profesional, LCARS, comunicación, tránsito o reuniones pertinentes, sin animación que cree estado. Jefe organiza preparación, prioridades profesionales, evidencias F11 y cobertura, sin convertirse en operador permanente ni reserva automática. No inventar un equipo subespacial, operador de relés, segundo puesto, despacho especial o lingüista dedicado en este bloque. Mentor e instructor no plazas nuevas.

Prioridades por autoridad, urgencia real, criticidad, competencia y plazo existente; no catálogo nuevo. Tráfico rutinario puede continuar mientras una excepción consume atención. Si dos tareas humanas no diferibles coinciden, no contar a un actor dos veces: escalado o relevo legítimo, conservar déficit si falta. Tarea diferible se entrega con plazo y causa, no se declara realizada. Mantener PUESTO_05 y COM-02: liberación breve solo autorizada, SENSORES técnico suficiente y liberable, no simultáneamente TÁCTICA, CONN exige habilitación y origen protegido; suplencia prolongada plena real. Si se eleva a crítica durante pausa, revalidar y registrar hueco profesional hasta aceptación real; no interrumpir por ello mensajes automáticos que siguen viables. Sin usar libres/saliente, jefe, RT ajenos o reserva CONN como personal COM ordinario.

## 6. Carga humana integrada provisional

Se mantienen 126 guardias/1008h nominales y presupuesto ilustrativo415min netos por guardia de COM-02. El anexo propone incrementos externos exclusivos de30/45/25min A/B/G, distintos de60/80/40 internos: integrado **90/125/65 min por guardia,196h/42 días (126 internas +70 externas)**. No es medición, frecuencia de incidencias, tiempo obligatorio, garantía ni carga total de COM; COM-04 integrará solo tareas nuevas y no sumará otra vez las compartidas. Tráfico ordinario, espera de respuesta, duración de enlace y traducción automática no son minutos manuales; una excepción se cuenta una vez por actividad/actor, no por canal, etiqueta o mensaje. No sumar simultáneamente supervisión como ejecución exclusiva ni carga de ING/OPS. Saldo hipotético675,5h incluye supervisión/otros dominios y no capacidad continua garantizada. Ventanas simultáneas, pausas, ausencias, formación y contingencias pueden producir déficit con saldo agregado positivo; ejemplos en anexo. No extrapolar a nuevas plazas ni recortar por automatizar.

**A0 +0 recomendada:** conservar 7 COM, priorizar y automatizar ordinario, evaluar cualificación/agenda antes de reservar. Si COM-06 demuestra huecos residuales que no se resuelven con estas medidas, justificar refuerzo por competencia y franja; no copiar Táctica ni predeterminar techo. Formación COM-01 7×4h/31,5h agenda hipotética se conserva (no añadir otro curso por bloque); COM-05 testigo, recursos y mentoría, COM-06 cobertura integrada. Sin implementación, certificación efectiva o N-1/N-2.

## 7. Conciliación y petición de dictamen

Cinco CSV fuente intactos: 66+348+151+484+22−18=1053; jefe ratificado +1 aún no exportado, total1054. Seis BR-Tn-05 mínimo alférez y jefe T agenda propia, sin incremento ni reducción. Se contrastan42 filas del calendario COM-02, 126 guardias y descansos nominales; no acreditar frontera, tránsito, permisos, medios, automatismos reales o carga medida. CSV COM-07 obligatorio 18 campos, seis BR literales, restantes solo plazas ratificadas. [Anexo](./COM-03_ANEXO_CASOS_Y_CARGA_RESIDUAL.md): 26 casos y12 criterios funcionales NOT_RUN. Pendientes: integración técnica, traducción/seguridad/emergencias COM-04, medios/formación COM-05, carga y suficiencia COM-06, QA y cierre COM-07. Solicitar ratificación COM-03 +0; COM-04 no iniciada. Solo PR #288, sin Codex/MSI, runtime, contratos, workflows, portal, fusión u otros sistemas.
