# MED-04 — Anexo B: autonomía, confidencialidad, integración y QA

[Expediente](./MED-04_SALUD_MENTAL_BIENESTAR_TRIPULACION.md) | [Agenda](./MED-04_ANEXO_DOTACION_AGENDA_Y_CARGA.md). Diseño de videojuego; no terapia, diagnóstico ni procedimiento real.

## 1. Situaciones jugables (no reglas automáticas)

| Hecho de mundo o necesidad | Respuesta posible dentro de competencia | Qué no inferir |
|---|---|---|
| Nuevo destino, separación de amistades | Adaptación, contacto social, ocio, descanso, solicitud voluntaria de ayuda | Enfermedad por cambio de destino |
| Pérdida de compañero o familiar conocida | Reacciones diversas, apoyo y seguimiento voluntario o clínico pertinente | Todos sufren mismo efecto ni duelo patológico automático |
| Carga profesional sostenida | Fisiología/capacidad real, relevo legítimo, prevención y evaluación si procede | Umbral de estrés = diagnóstico |
| Conflicto interpersonal | Conversación, mediación legítima, relación/memoria por actos acreditados | Psicólogo conoce todos los pensamientos o resuelve relación por orden |
| Experiencia de riesgo o lesión | Atención médica si procede, recuperación, apoyo y valoración según síntomas/necesidad | Evento crea trauma universal o consulta obligatoria |
| Malestar persistente comunicado | Consulta con profesional habilitado, evidencia y seguimiento si autorizado | LLM diagnostica por texto, cura por diálogo |
| Necesidad no diferible | MED-03, médico y cuidados disponibles, escalamiento legítimo | Psicología 24h o médico general especialista universal |
| Paciente no desea sesión voluntaria | Respetar decisión y consecuencias de reglas vigentes; ofrecer alternativas pertinentes | Sanción o pérdida de aptitud automática |
| Protagonista como capitán | Gestionar descanso, recursos y sustituciones, recibir limitaciones pertinentes | Acceso al historial, orden de sentimiento o relación |

No convertir estados normales en penalización, ni diseño de autolesión, técnicas terapéuticas, medicación, pruebas clínicas reales o coerción. No creación de recuerdos, hechos traumáticos o eventos para ocupar NPC. Las capacidades y preferencias de cada actor se usan sólo desde proyección concedida.

## 2. Integración existente contrastada

| Fuente | Competencia y límite |
|---|---|
| [CoreRPG UD-03.05 I2](https://github.com/robdor80/CoreRPG/blob/e187f9176f6124c7135a926e45df7a40b79d6c6e/docs/phases/ud-03-05-i2-contrato.md) | Episodio por linaje/evento/receptor de entrega efectiva con canal acreditado y permiso vivo; recibos e idempotencia. No memoria por presencia ni acceso a episodios ajenos. |
| [CoreRPG UD-03.05 I3](https://github.com/robdor80/CoreRPG/blob/e187f9176f6124c7135a926e45df7a40b79d6c6e/docs/phases/ud-03-05-i3-contrato.md) | Relaciones y objetivos de dueño, política nativa/versionada, ámbito, finalidad y reconocimiento; HOST autentica principal, vista concedida, Inspector separado. No editar afecto, crear voluntad conjunta ni imponer vínculo. |
| [CoreRPG UD-03.05 I4](https://github.com/robdor80/CoreRPG/blob/e187f9176f6124c7135a926e45df7a40b79d6c6e/docs/phases/ud-03-05-i4-contrato.md) | Estrés funcional B4 por exposición/recuperación, separado de afecto; aptitud y capacidad pura de tarea, desconocido si falta entrada; consulta por principal/propósito/concesión. Sin tasa validada clínicamente. No nueva escala o diagnóstico por valor. |
| [CoreRPG UD-03.06 I1](https://github.com/robdor80/CoreRPG/blob/main/docs/phases/ud-03-06-i1-contrato.md) | Contrato leído en rama por defecto: decision_view principal=actor, perfil/memoria/metas/fisiología concedidos, filtros competencia, capacidad, compromisos, ventana y permit; intención sin efecto, wake causal, revalidación, paridad NPC/jugador. No añadir catálogo ni afirmar integración. |
| [Modelo médico](../../gameplay/medical/medical_state_model.json) | Estado real y diagnóstico conocido separados, tratamiento indicado, aptitud, capacidad. No esquema nuevo de salud mental. |
| [Conocimiento](../../gameplay/knowledge/character_knowledge_state.json) | Hecho, inferencia, rumor, confianza, fuente, vigencia y compartibilidad; IA sólo conocimiento disponible. |
| [LEG-01 PR320](https://github.com/robdor80/Videojuego_StarTrek/blob/67a5c6d2d633860f675800cbf5a7fd2d810e1941/mundo/lore/federation/starfleet/disciplinary_system/LEG-01_DERECHOS_DEBERES.md) | D02 dignidad; D03 privacidad y consentimiento libre/específico/revocable; D05 descanso y asistencia; D12 inaptitud documentada y sucesión distinta de mando médico. Fuente documental de PR abierta, no nueva legislación aquí ni integración certificada. |
| MED-01/02/03, F11, S14, S18, S22 | Autoridad clínica limitada, atención ordinaria/urgente, evaluación profesional por evidencia permitida, formación, acceso, garantías. No auditoría integral de implementación. |

Consulta INV-10 por ruta previamente referenciada no disponible en esta rama/default main; no atribuir lectura directa de investigación. I4 cita sus distinciones y I3 sus referencias, se usan contratos leídos, no repetir investigación ni inferir clínica. No se verificaron todas las puertas técnicas .05/.06 ni sus perfiles MSI. Requiere validar consumidores en fase técnica pertinente.

## 3. Transacción conceptual, no contrato nuevo

1. Hecho o necesidad aceptada por Core; actor conoce sólo su perspectiva legítima. Decisión de solicitar atención por actor, o aviso/solicitud autorizados; no vigilancia psicológica global.
2. Seleccionar candidato conocido, competente y disponible mediante agenda y autoridad existentes, cita/ubicación/recursos reales. Propuesta o conversación no ejecutan acto ni mutan estado.
3. Encuentro y comunicación efectiva: consentimiento/permiso y finalidad se validan, conocimiento clínico separado de condición real. Sólo receptor y canal acreditados pueden recibir lo autorizado; no conceder recuerdos internos al profesional.
4. Acto profesional autorizado; resultado y consecuencias por Core y política de confianza existente, no escritura directa por IA. Si no hay regla/permiso, no inventar efecto; registrar carencia y remitir a integración autorizada.
5. Seguimiento según necesidad y agenda; informe de aptitud/limitación por autoridad competente y conocimiento compartible; no duplicar evidencia ni exponer notas clínicas al jefe, entorno, UI o voz. Guardado/carga conserva estado, permisos y recibos, no repetir consulta ni efecto.
6. Si falta disponibilidad, permiso, medio o competencia, replanificar/derivar según urgencia y regla; no teletransporte, sesión simulada como clínica real o recuperación garantizada. 

Un NPC puede continuar sus relaciones y aficiones sin sesión. Jugador puede participar en consulta como paciente, o profesional sólo acreditado, sin minijuego obligatorio ni conocimiento médico real. Capitán no recibe historial ni dirige emociones; gestionar obligaciones operativas según información legítima. HOST/UE proyectan datos concedidos y presencia real, no motor de personalidad ni LLM ejecutando evaluaciones por tick. No duplicar agenda, conocimiento, fisiología, relaciones o memoria; no inventar llamadas APIs o campos clínicos en Core. 

## 4. 36 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|MED-03 ratificada,14 médicos intactos,2 psicología propuestas,16 Medicina/1201 subtotal.|
|02|T mínimos propuestos, no grado real/identidad/ID runtime.|
|03|No Consejería, jefe adicional ni guardia médica duplicada.|
|04|Cinco PED ya censados, apoyo no gratuito, CSV1185.|
|05|Dos agendas/60 jornadas/480h, descanso16/64h.|
|06|42 días con especialista,24 uno/18 dos,60/84 A/B.|
|07|Gamma sin psicología, MED-03 respuesta médica según competencia.|
|08|Alternativas0/1/2/3 y carga, sin ratio epidemiológico.|
|09|Médicos no psicólogos por rango ni agenda simultánea.|
|10|Ventanas355min testigo sin choque, no frecuencia obligatoria.|
|11|Punta/ausencia/sensibilidad y déficit explícito.|
|12|Formación y mentoría consumen agenda, no libres llamados.|
|13|Consulta voluntaria y rechazo sin sanción automática.|
|14|Personalidad y bienestar distintos de diagnóstico.|
|15|Duelo, temor, afecto, conflicto no patologizados automáticamente.|
|16|Estrés funcional separado de afecto y condición clínica.|
|17|Hecho y exposición acreditada, no trauma universal.|
|18|Memoria por receptor/canal/permiso, no presencia suficiente.|
|19|Relación y objetivo no editados por terapia o mando.|
|20|Sólo proyección propia/concedida, no Inspector/verdad oculta.|
|21|Solicitud y propuesta no efectos materiales.|
|22|Acto y consecuencia sólo Core, recibo y revalidación.|
|23|IA no diagnóstico, permiso, cura o pensamiento inventado.|
|24|Seguimiento según estado/agenda, no temporizador universal.|
|25|Confidencialidad por finalidad/permiso, no acceso por rango.|
|26|Aptitud por autoridad competente, no juicio automático del psicólogo.|
|27|Informe funcional no historial clínico, F11 evidencia permitida.|
|28|Jefe médico no sucesión ni sanción por inaptitud.|
|29|Urgencia/derivación legítima, carencia si competencia ausente.|
|30|Privacidad de sala y comunicación, medios pendientes MED-05.|
|31|Vestuario vigente, PIP real, sin nuevo activo.|
|32|NPC fuera de escena y jugador mismos efectos autorizados.|
|33|Guardado/carga no repite sesión ni borra recuerdos.|
|34|Core único, HOST/UE proyección, sin segundo motor ni contrato.|
|35|No suficiencia clínica, integración ni rendimiento certificado.|
|36|Control Maestro ratifica; MED-05 sólo orden posterior.|

Ejecución documental: cuadrante MED-03 contrastado, agendas SM, barridos y ventanas/ausencias; oráculos no ejecutados en runtime. No demanda medida, capacidad clínica, credenciales, espacio/medios ni integración certificados.
