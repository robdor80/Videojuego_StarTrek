# MED-03 — Anexo B: respuesta sanitaria, medios, coordinación y QA

[Expediente](./MED-03_URGENCIAS_CONTINGENCIAS_AISLAMIENTO_MISIONES.md) | [Cuadrante](./MED-03_ANEXO_DOTACION_RELEVO_Y_ESCENARIOS.md). Diseño de RPG, no manual clínico, epidemiológico o intervención real.

## 1. Respuesta a necesidades existentes

El modelo médico v0.1.0 conserva condición/lesión real, síntomas observados, vital_state, pruebas y diagnósticos conocidos, tratamiento, pronóstico, duty_fitness e isolation_status. Triage minor/delayed/urgent/immediate/expectant_or_deceased existente: usar valoración competente y evidencia, no asignar por diálogo o rango; no nuevos niveles/estados, protocolos clínicos concretos ni resultado automático. Casos, tiempos, ubicación, capacidad y permisos reales en Core; atención no depende del jugador ni de cámara. Una alerta sanitaria indica necesidad, no crea paciente ni autoriza toda acción.
| Situación | Respuesta de diseño | Límite |
|---|---|---|
| Urgencia individual | Aviso legítimo, profesional disponible, valoración y atención autorizadas, seguimiento/entrega | No llegada instantánea, no curación por animación |
| Dos o más urgencias | Designación de actores distintos, priorizar por necesidad, reasignar agenda, pedir apoyo legítimo | No usar el mismo médico ni recurso simultáneo |
| Accidente/combate con múltiples afectados | Triage, coordinación mando, expansión autorizada de capacidad real, logística y evacuación si viable | No sala/medios/actores infinitos, no garantía de atención total |
| Paciente crítico/acto complejo | Médico con competencia específica, cuidados y medios reales, reserva de duración y relevo | T/TC no equivale a especialidad, no abandono de acto no interrumpible |
| Aislamiento | Valoración médica y reglas vigentes, control de accesos, atención segregada según capacidad, seguimiento | No infección omnisciente, no sanción clínica o regla de confinamiento nueva |
| Traslado/evacuación | Autoridad de misión y transporte, origen/destino real, entrega de caso, restricción de aptitud | No teletransporte, destino debe aceptar y tener capacidad |
| Expedición | Manifiesto y necesidad real, personal competente, equipo y retorno, origen protegido | No médico duplicado en nave y exterior |
| Avería clínica | ING mantiene/repara, GDO recursos, Medicina prioriza y limita, informar al mando | No recurso creado por IA, cama libre no implica tratamiento |
| Jefe o sanitario PED ocupado | Continuidad por profesionales habilitados/autoridad legítima, registrar carencia | No reserva automática ni nueva adscripción |

## 2. Dependencias de MED-05 y criterios de capacidad

No se fijan camas, quirófanos, instalaciones ni plazas de enfermería todavía. Para cada caso, reservar a la vez actor(es) competente(s), medio(s), ubicación, tiempo, acceso y consumibles reales; si recurso faltante, déficit no subsanable añadiendo médicos sin medio. 
| Capacidad modelo existente | Necesidad de contraste MED-05/06 |
|---|---|
| medical_staff_available | Médico y cuidados distintos, disponibilidad efectiva por franja, preparación, relevos, tránsito y competencia |
| sickbay_capacity / beds_available | Recepción, consulta e ingreso; capacidad operativa no aforo, pacientes realmente asignados, recuperación y alta válida |
| critical_care_capacity | Personal y medios adecuados a caso crítico, simultaneidad y entrega; no presumir quirófano/acto complejo por puesto |
| isolation_capacity | Atención segregada, acceso, medios y personal, no doble contar camas/actores con clínica ordinaria |
| supplies | GDO/inventario real, condición, energía y reposición autorizada; ING mantenimiento, no replicación infinita |
| overflow_locations | Espacio auxiliar sólo habilitado por autoridad y capacidad efectiva, personal/medios trasladados con origen protegido; no declarar holocubierta clínica automática |

Casos de inyección puramente simbólicos (no capacidades aprobadas): 3 casos requieren medio crítico exclusivo y sólo2 compatibles → al menos1 sin medio hasta alternativa; 2 casos de aislamiento incompatibles y una capacidad aislable → no compartir, declarar déficit/derivar; 4 pacientes y 4 médicos, sólo1 profesional de cuidados hipotético con dos intervenciones simultáneas → carencia de cuidados, médico no sustituye dos roles. Si recurso crítico averiado durante caso, preservar paciente y estado y escalar según reglas; no simular recuperación. No prescribir dosis, procedimientos ni equipos reales. 
MED-05: cuidados cualificados continuos con pausas/relevo, cuantificar atención ordinaria, urgencia y vigilancia, apoyo crítico/aislamiento y diagnóstico no diferible, formación, vestuario y lugares. No fijar ratio enfermero/médico ni un técnico por máquina; cubrir tareas y ventanas. Enfermería J prioritaria en Valhalla, cubierta/aforo/activos aún no decididos. Uniformes sanitarios aprobados y protección específica por actividad, no asset nuevo ni uniformes por urgencia.

## 3. Fronteras, conocimiento y jugabilidad

Jefe Médico tiene autoridad clínica dentro de dominio, MANDO decide prioridades operativas, misiones y recursos respetando restricciones válidas; XO coordinación transversal, OPS/GDO recursos, CONN transporte, ING medio, SEG accesos y apoyo permitido, Ciencia investigación no clínica, LEG/S22 reglas jurídicas. No inventar potestad de aislamiento/coacción ni destituir al capitán. Si médico limita aptitud, mando recibe información funcional pertinente, no historial íntegro; caso clínico y conocimiento por actor, informes emitidos≠recibidos≠decisión ejecutada. Consentimiento y excepciones conforme reglas existentes, no nueva legislación. 
CoreRPG único autoritativo en estado, identidad, decisiones, permisos, agenda, consecuencias y persistencia; contrato de órdenes valida autoridad/ejecutor/capacidad/recurso; F11 evidencia permitida sin datos íntimos. [Misiones](../../gameplay/missions/emergent_mission_from_world_state_contract.json) nacen de estado/mandato real, no por proximidad ni necesidad narrativa; no crear epidemias, accidentes o misión automáticamente. B06/Ciencia pueden analizar evidencia autorizada, no clínica ni propagación artificial. HOST/UE y voz proyectan información permitida, no omnisciencia ni vídeo exterior obligatorio, no LLM autoritativo. Jugador médico acreditado decide en su ámbito, capitán coordina recursos y restricciones, resto recibe atención/avisos pertinentes; NPC resuelven autónomamente incluso fuera de escena, sin micromanejo obligatorio. No nuevo contrato, estado, sistema o mecanismo de tiempo. 
PED propios cinco, sus mandos mantienen administración/operaciones y profesionales criterio clínico; enlace, transporte, entrega y destino válidos, no reserva ordinaria, no duplicación. Si Defiant despliega e INF acompaña, testigos PED-03 mantienen límites sanitarios, no convertirlos en cobertura Enterprise; apoyar desde Enterprise sólo presencia/medio real y autoridad. 

## 4. 44 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|MED-02 ratificada, 9 base, +4 propuesta,14 Medicina y1199 diseño.|
|02|1 C exacto/1 TC/12 T mínimos, no rango real ni adjunto exclusivo.|
|03|Cinco PED ya censados, jefe separado, CSV1185 intacto.|
|04|13 agendas,390 jornadas/3120h,42 días sin solape.|
|05|Cuatro fijos por franja, flexible una agenda G/A/B.|
|06|Descansos mínimos16h, flexible48h fin semana, fijos64h.|
|07|114 guardias3/12 guardias4, Gamma civil correcto.|
|08|9/12/13/14/15 alternativas comparadas, 12<63 jornadas.|
|09|13 mínimo aritmético familia5×8 para tres nominales, no óptimo universal.|
|10|Flexible elegible/aptitud y régimen ratificados; si no, alternativa fija.|
|11|Fronteras y21h condicionadas, no horas extra gratuitas.|
|12|Pérdida uno deja2, no N-1 efectivo.|
|13|Pérdida dos deja1 en114 guardias, déficit explícito.|
|14|Punta con baja, sensibilidad población y colas sólo diferibles.|
|15|Vacaciones/interinidad consumen agenda, origen protegido.|
|16|Formación/mentor no reserva, revalidar otras bajas.|
|17|Testigo P/S/Q 480min sin hueco intrafranja, dos urgencias50min solapadas.|
|18|Tercero no consulta exclusiva mientras reserva.|
|19|Dos casos continuos más respuesta1440 frente1275, déficit165.|
|20|Competencia específica no deriva de rango/guardia general.|
|21|Triage por evidencia y riesgo, no verdad oculta.|
|22|Atención y evolución por Core, no cura instantánea.|
|23|Múltiples afectados, capacidad real y déficit no oculto.|
|24|Medio exclusivo sólo una reserva; avería reduce capacidad.|
|25|Aislamiento sólo indicación y autoridad válidas.|
|26|No contagio/diagnóstico por proximidad gráfica.|
|27|SEG/LEG acceso y ejecución legítimos, no castigo clínico.|
|28|Espacio auxiliar autorizado, personal/medios reales.|
|29|Evacuación origen/destino, aceptación y entrega efectiva.|
|30|Expedición D2A deja3 candidatos, no misión aprobada.|
|31|Salida de guardia3 pierde redundancia, replanificar.|
|32|Retorno tardío y descanso, no teleportación.|
|33|PED fuera no reserva, apoyo legítimo origen protegido.|
|34|Médico y enfermería distintos, diagnóstico no sustituye médico.|
|35|Cuidados24h/medios pendientes MED-05, no camas por etiqueta.|
|36|Jefe/TC interinidad según MED-01, no doble agenda.|
|37|Aptitud clínica no cambia por orden del capitán.|
|38|Confidencialidad por finalidad/permiso, informe no expediente.|
|39|NPC autónomo, jugador no micromaneja ni genera urgencia.|
|40|Misión nace de estado/mandato real, no incidente artificial.|
|41|Core autoritativo, HOST/UE proyección, sin LOD causal.|
|42|IA no crea diagnóstico, resultado, permiso ni recurso.|
|43|No suficiencia clínica, N-1/N-2 integral, aforo o integración certificada.|
|44|Dictamen independiente; MED-04 sólo autorización posterior.|
Ejecución documental del cuadrante, barridos, ventanas y ausencias; oráculos no ejecutados en runtime. No demanda medida, clínica real, medios, competencias, rendimiento o integración acreditados. 
