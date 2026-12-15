# MED-02 — Anexo B: circuito asistencial, dependencias y QA

[Expediente](./MED-02_ASISTENCIA_ORDINARIA_SALUD_TRIPULACION.md) | [Agenda](./MED-02_ANEXO_DOTACION_CUADRANTE_Y_CARGA.md) | Diseño de videojuego; no guía de medicina real ni nuevo contrato.

## 1. Circuito de atención ordinaria, NPC y jugador

| Situación | Actuación jugable y límite |
|---|---|
| Síntoma observado, lesión, petición voluntaria o revisión autorizada | Paciente solicita atención o aviso legítimo; distinguir conocimiento de condición real, identidad, ubicación, permiso y necesidad. No generar enfermedad por calendario. |
| Recepción y triaje | Profesional habilitado evalúa información disponible; reutilizar niveles minor/delayed/urgent/immediate/expectant_or_deceased del modelo, sin inferir estado oculto. Si urgente/no diferible, respuesta y escalamiento según MED-03. |
| Consulta | Médico competente realiza valoración abstracta, registra evidencia y alternativas; puede solicitar prueba o consultar otro profesional, no requiere conocimientos médicos reales del jugador. |
| Diagnóstico y pruebas | Personal cualificado, recurso y permiso reales; resultado aceptado aporta información, no certeza automática ni dato fabricado. Si falta medio, informar, reprogramar o derivar conforme riesgo. |
| Indicación y atención | Tratamiento sólo por indicación conocida o razonable conforme reglas; enfermería ejecuta cuidados autorizados, diagnóstico aporta evidencia, médico evalúa. No describir dosis/técnicas clínicas reales, no curación por animación. |
| Seguimiento, ingreso o alta | Según estado, pronóstico, competencia y recursos; reevaluar cambios, preservar continuidad de caso; alta clínica y aptitud no equivalen a estar inmediatamente en puesto. |
| Aptitud y retorno | Autoridad médica registra duty_fitness conforme reglas; mando recibe restricciones pertinentes y reasigna; Core actualiza disponibilidad y ubicación, no diagnóstico por orden ni retorno ficticio. |
| Prevención | Reconocimiento indicado o programación legítima, orientación y revisión de factores conocidos, no enfermedad/consulta obligatoria artificial. |
| Salud mental | Distinguir bienestar, personalidad, relaciones y atención clínica; apoyo autorizado y derivación a MED-04, no diagnóstico por tristeza, estrés o conversación. |

Una visita puede no necesitar prueba, tratamiento ni ingreso; no obligar a recorrer todos los pasos. Información clínica por permiso/finalidad, no rango ni amistad; mantener confidencialidad en conversaciones ambientales, LCARS, voz e informes. El paciente y médico reciben información de acuerdo con conocimiento y comunicación efectiva. F11 sólo hechos/evidencia permitidos, medical_duty_status no historial íntegro. El jugador puede acudir a enfermería, interactuar con médico, recibir recomendaciones/restricciones, recuperarse y volver al servicio, o como médico cualificado participar en decisiones disponibles. Como capitán gestiona sustituciones y recursos, no cambia estado clínico. Si está fuera de escena la misma actividad y consecuencias se resuelven por Core, no LOD causal ni NPC decorativo. IA explica datos accesibles y propuestas, nunca diagnostica/crea resultado autoritativo, permisos o curación. 

## 2. Dependencias de capacidad, no dotación anticipada

| Perfil/recurso | Necesidad que MED-03/05 deberá cuantificar | No asumir |
|---|---|---|
| Médico de respuesta | 24h responsabilidad disponible y relevo, respuesta no diferible, consulta en paralelo | Jefe/PED como reserva, médico único sin pausas, doble ubicación |
| Enfermería y cuidados | Vigilancia, cuidados autorizados, recepción/triaje dentro de competencia, asistencia y relevo por franja; carga de ingresados y pacientes que requieren continuidad | Licencia médica, ratio automático, camas por enfermero, atención continua acreditada |
| Diagnóstico y apoyo | Pruebas y análisis no diferibles, custodia, preparación, horarios y tiempo de entrega | Todos laboratorios 24h, prueba instantánea o técnico por aparato |
| Instalación y recursos | sickbay_capacity, medical_staff_available, beds_available, critical_care_capacity, supplies, isolation_capacity, overflow_locations del modelo existente | Cama libre = tratamiento disponible, medios infinitos, geometría/aforo certificados |
| ING/GDO/SEG/MANDO | Mantenimiento, suministro, accesos, seguridad y coordinación operativa según autoridad | Ingeniería diagnostica, Seguridad sanciona por enfermedad, mando cambia aptitud |
| PED | Atención de sus pacientes y entrega/evacuación cuando procede, apoyo autorizado con origen protegido | Cinco plazas adicionales o atención exterior24h |

Un médico de guardia puede ejecutar prueba o cuidado sólo si su cualificación lo permite, no consume simultáneamente otra tarea y no pierde respuesta exigida; no contar dos profesiones simultáneas. Dos pacientes no diferibles y un médico disponible = carencia/contingencia, no simular atención completa por una orden. MED-03 define ventanas de urgencia, aislamiento, expediciones, medios y expansión legítima; MED-05 cuantifica enfermería/diagnóstico y recursos. No crear nuevos estados de salud/agenda, tabla de citas persistente ni scheduler: usar mecanismos autoritativos existentes cuando la integración se autorice. 

## 3. Fuentes verificadas y fronteras

[Modelo médico](../../gameplay/medical/medical_state_model.json): condición real distinta de diagnóstico, evidencia y tratamiento indicado, aptitud condiciona disponibilidad, capacidad asistencial y expansión. [Órdenes](../../gameplay/orders/starship_order_contract.json): autoridad por dominio, ejecutor, capacidad, estado, recurso y seguridad, Core muta, IA no. [Evidencia F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json): hechos, cualificación, observación autorizada y medical_duty_status, no evaluación por afinidad. [MED-01](./MED-01_ORGANIZACION_AUTORIDAD_PERFILES_MEDICOS.md), [norma suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [hoja de ruta](./HOJA_RUTA_DIVISION_CIENCIAS_CIE_MED.md), [PED-03](./PED-03_ANEXO_AGENDA_FORMACION_Y_SUFICIENCIA.md). CIE-07 blob y cinco plazas PED verificados directamente; nueve CSV conciliados en CIE-07, no reparseo completo aquí. CoreRPG estado real, identidad, salud, conocimiento, agenda, recurso, autoridad, decisión, consecuencias y persistencia; S05 organización; HOST/UE representación; F04/F05/F11, S09/S12/S14/S15/S18/S19 y LEG/S22 competencias existentes a conciliar, no afirmar integración. Vestuario médico azul/variantes sanitarias aprobadas, protección según actividad, PIP real; MED-05 concreta sin activo nuevo ni verificación MSI. 

## 4. 36 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|9 nuevas propuestas,10 Medicina,61 Rama,1195 diseño condicionado, CSV1185 intacto.|
|02|1 TC/8 T mínimos propuestos, C exacto jefe ratificado, no rango real inventado.|
|03|Cinco PED no duplicados ni reserva clínica gratuita.|
|04|TC interino elegible/nombrado, origen protegido, no dos agendas.|
|05|Tres SG por franja,42d/270 jornadas/2160h, descanso nominal16h.|
|06|126 guardias 108 de2/18 de3, Gamma civil correcto.|
|07|Jefe240h aparte, no guardia fija.|
|08|Testigo intrafranja480min sin hueco, 95min relevo y330 programables.|
|09|Frontera10min condicionada,21h adicionales no gratuitas.|
|10|15 consultas Alfa testigo sin solape ni partir tarea.|
|11|Población1200/1500/1800 sensibilidad, no tasa real ni techo.|
|12|Carga ordinaria/punta por franja y déficit explícito.|
|13|Pérdida1:108 guardias sin segundo, no N-1.|
|14|Vacaciones D8–14 y déficit semanal, no libres llamados.|
|15|Dos bajas y falta de respuesta, contingencia legítima.|
|16|Curso/mentor consume agenda y competencia, no crédito gratuito.|
|17|Médico en consulta exclusiva no respuesta simultánea.|
|18|Dos urgencias, recurso/actor exclusivo, escalar MED-03.|
|19|Enfermería/diagnóstico pendientes; no sustitución médica por rango.|
|20|Paciente solicita por necesidad/estado real, no enfermedad artificial.|
|21|Triaje según evidencia y permiso, no rango/afinidad.|
|22|Prueba aporta evidencia, no verdad oculta.|
|23|Indicación válida, atención y recursos reales, no cura instantánea.|
|24|Seguimiento/ingreso/alta por estado, continuidad y ubicación.|
|25|Aptitud informa disponibilidad, no orden médica ficticia por capitán.|
|26|Confidencialidad por finalidad, no historial íntegro a mando.|
|27|F11 evidencia permitida, no detalles íntimos.|
|28|Consentimiento/privacidad/aislamiento según normas existentes.|
|29|Salud mental MED-04, no patologizar personalidad.|
|30|NPC atiende fuera de cámara, paridad de consecuencias.|
|31|IA no crea estado, diagnóstico, recursos o permisos.|
|32|Medio/competencia ausentes bloquean y registran carencia.|
|33|Alternativas 6/9/12/15 y rotación comparadas, sin alta automática.|
|34|Core persistencia, HOST/UE proyección, sin segundo motor sanitario.|
|35|No suficiencia clínica, N-1/N-2, integración o aforo certificado.|
|36|Control Maestro ratifica; MED-03 y CSV sólo autorización posterior.|

Ejecución documental: nueve agendas, barrido126 guardias, minuto a minuto intrafranja, empaquetado de tareas, sensibilidad y ausencias; oráculos no ejecutados en runtime. No demanda medida, clínica real, medios, competencia o suficiencia certificada. 
