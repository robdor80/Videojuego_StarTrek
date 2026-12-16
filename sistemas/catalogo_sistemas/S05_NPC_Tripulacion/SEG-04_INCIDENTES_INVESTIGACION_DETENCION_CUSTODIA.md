# S05 — SEG-04: Incidentes, investigación, detención y custodia

**12/12/2026 | Profundidad MUY ALTA | Entrega documental para evaluación y ratificación.** El propietario da luz verde expresa a SEG-04 en conversación S05 y ordena registrar en PR. Conforme a secuencia aprobada, se interpreta como aceptación de SEG-03 para continuar: 48 rotatorios, 8 por guardia, Seguridad 211, unión parcial 764. No consta comentario de dictamen independiente posterior en #288 a la base 01021cc13ed2ad5baea7759111e0f71b14323086; se deja trazabilidad de la autorización directa y se somete esa conciliación a Control Maestro. [Hoja de ruta](./HOJA_RUTA_SEGURIDAD_SEG01_SEG08.md). Exclusivamente #288; SEG-05–08 pendientes. Sin implementación.

## 1. Misión, alcance y propuesta

Gestionar sucesos interiores que precisan atención profesional, investigar hechos sin conocimiento omnisciente, proteger a personas afectadas, conservar evidencias legítimas, presentar conclusiones a la autoridad competente y mantener custodia humana y segura mientras exista fundamento válido. El servicio opera sin intervención del jugador, con agendas, límites de conocimiento y consecuencias persistentes. No crea delitos por necesidad de entretenimiento ni aplica derecho terrestre contemporáneo automáticamente a Flota Estelar.

Separar cinco responsabilidades:
- Primera atención y estabilización del incidente (SEG-02/03 ya dimensionados, SEG-04 apoya si requiere competencia específica).
- Investigación y gestión de expedientes: hechos, fuentes, versiones, hipótesis, incertidumbre, revisión; no adjudicación de culpa.
- Decisión de restricción, detención o sanción: autoridad y fundamento aplicable de Flota/territorio, no facultad universal del investigador.
- Custodia temporal y atención de personas bajo responsabilidad legítima: continuidad, derechos, bienestar, documentación, revisión y salida/entrega.
- Resolución disciplinaria/judicial y consecuencias profesionales: autoridades competentes y Core/F04/F11; no segundo motor de justicia.

**Propuesta A3 +60 efectivos netos: 48 rotatorios (8/guardia) y 12 investigadores de Servicio General fijo Alpha/Beta (seis equipos de dos).** Dirección operativa de casos y custodia 24/7, investigación inicial permanente y capacidad especializada programada sin absorber patrullas. No predimensionar intervención SEG-05, ni instalaciones/equipos definitivos SEG-06, ni reservas SEG-07. No nuevos NPC nominados ni autoridad judicial inventada.

## 2. Evidencias recuperadas y precedencia

| Fuente | Aplicación y estado |
|---|---|
| [Modelo disciplinario Flota](../../../mundo/lore/federation/starfleet/disciplinary_system/discipline_model.json), [README](../../../mundo/lore/federation/starfleet/disciplinary_system/README.md) | Medidas documentadas, contexto obligatorio, revisión y autoridad; no tabla universal falta→sanción. El catálogo incluye warning, negative_note, restriction, formal_reprimand, remove_from_position, disciplinary_transfer, demotion, brig_confinement, court_martial y stripped_of_rank_or_commission. No convertir custodia provisional en brig_confinement sancionador. |
| [LORE-04D04](../../../proyecto/docs/roadmap/lore_04_d/D04_justicia_seguridad.md) | Candidato documental, no código judicial ni norma universal: autoridad, materia, territorio, hecho, norma y procedimiento; garantías y privacidad. No promover candidato a ley aprobada. |
| [Disciplina gameplay](../../gameplay/careers/disciplinary_actions/README.md) | Directorio reservado; no consta aquí procedimiento runtime de investigación/custodia/adjudicación implementado. |
| [Operational Event Log](../../gameplay/ship_operations/operational_event_log/operational_event_contract.json), [catálogo](../../gameplay/ship_operations/operational_event_log/event_type_catalog.json), [visibilidad](../../gameplay/ship_operations/operational_event_log/visibility_projection_rules.json) | Registro append-only, hechos y referencias, correcciones por nuevos eventos, acceso investigation_authorized y canales de conocimiento; no culpabilidad, nota ni exposición universal. Catálogo pequeño; no añadir enums sin caso e integración aprobada. |
| [Conocimiento de personaje](../../gameplay/knowledge/character_knowledge_state.json) | observed/reported/inferred/rumor y confianza, fuente, vigencia, clasificación y compartición; verdad Core separada de conocimiento NPC. |
| [Evidencia profesional F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) | Informe y evaluación con referencias; log no asigna notas, afinidad separada de desempeño; contradicciones preservadas. |
| [Medicina estado](../../gameplay/medical/medical_state_model.json), [capacidad](../../../mundo/lore/medicine/medical_capability_contract.json) | Diagnóstico no certeza, aptitud, aislamiento, disponibilidad/medios, privacidad; Medicina decide clínica. |
| [Objetos únicos](../../gameplay/inventory/persistent_unique_object_contract.json), [S18 decisión](../../gameplay/access_control/s18_access_decision_contract_v0.1.json) | Identidad, ubicación, custodia, transferencia e historial únicos; identidad, permiso, apertura física y movimiento independientes. S18 no runtime acreditado. |
| [SEG-01](./SEG-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [SEG-02](./SEG-02_SEGURIDAD_INTERIOR_PATRULLAS_VIGILANCIA.md), [SEG-03](./SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md), [F04-P03](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md), [norma](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md) | Cadena de mando, autoridad vigente, recursos exclusivos, relevos, diseño secuencial. |

CoreRPG conserva estado, órdenes, decisiones autorizadas, identidad, consecuencias y persistencia. S05 configura política y tareas de Seguridad; F04/F11 y dominio legal competente gobiernan nombramientos, disciplina y decisiones; HOST transporta, UE materializa. No crear un almacén independiente de incidentes en S05: el expediente es una vista/objeto de dominio futuro referenciado por eventos Core, no una copia de WorldState. No se afirma que exista esquema de caso/custodia implementado. Inventario acotado al repositorio Star Trek consultado, sin auditoría integral de código CoreRPG.

## 3. Modelo de atención de incidentes

Clasificaciones funcionales de trabajo (rótulos de diseño, no catálogo nuevo de delitos ni severidades runtime):

| Familia | Respuesta de servicio |
|---|---|
| Consulta, discrepancia o conflicto interpersonal | Atención, mediación voluntaria cuando proceda, derivación al superior/servicio correspondiente; no abrir investigación formal por cualquier discusión. |
| Pérdida de objeto, queja, daño o incumplimiento alegado | Registrar aviso como versión, verificar necesidad de asistencia y competencia; investigar si hay fundamento y autoridad. |
| Riesgo para personas, urgencia médica o técnica | Asistencia y coordinación inmediata con Medicina/ING y mando competente; preservar continuidad, no retrasar atención vital por trámites. |
| Incidente de acceso/visitante | SEG-03 conserva verificación y atención, deriva cuando hay indicios legítimos; denegación S18 no equivale a ilícito. |
| Suceso grave, concurrencia o peligro persistente | Elevar a SGd-01/MANDO y dominios competentes, SEG-05 futuro si precisa intervención; no inventar capacidad ni tácticas. |
| Solicitud de investigación o revisión de autoridad externa | Verificar emisor, ámbito, jurisdicción, finalidad y permiso de datos; coordinar entrega legítima, no extender autoridad de Enterprise fuera de su ámbito. |

Flujo conceptual (sin nuevas API/enums): aviso recibido → evaluación de necesidad/competencia → asignación y atención inicial → hechos y versiones registrados → derivación o apertura legítima de investigación → tareas autorizadas y revisión de evidencia → informe con incertidumbre → decisión por autoridad competente → ejecución/seguimiento/entrega → cierre revisable y conservación. Un aviso puede terminar como orientación, asunto médico, problema técnico, conflicto resuelto, investigación sin fundamento suficiente o procedimiento formal; no todo llega a detención. Una reapertura legítima agrega evento y referencia, no reescribe historial. Prioridad por necesidades y riesgo conocido, no rango de denunciante ni afinidad. SGd-03 conserva recepción general y deriva a rama SEG-04, que gestiona seguimiento del caso; no duplicar colas o expediente.

## 4. Investigación y evidencia

### 4.1 Conocimiento parcial, expediente y roles

Conservar separadas verdad autoritativa (Core), hechos observados por fuente válida, declaraciones de parte, datos técnicos/medicina autorizados, inferencias, rumores, conclusiones provisionales, decisión competente y resultado efectivo. El jugador y los NPC no conocen automáticamente el autor de un suceso ni ven el log completo. Una declaración puede ser sincera e incorrecta; dos versiones contradictorias coexisten. No generar testigo, imagen, objeto, informe, confesión ni prueba retrospectivamente para hacer cuadrar narrativa.

Contenido conceptual del expediente (no contrato): referencia a suceso/aviso, responsable y ámbito, autoridad de apertura, estado y prioridad, referencias de fuentes/eventos, versiones y contradicciones, tareas autorizadas, personas afectadas y permisos de consulta, referencias a objetos, decisiones/revisión con causa y tiempo, entrega/cierre. Utilizar identificadores existentes cuando existan; campos nuevos requieren contrato futuro aprobado. No copiar datos íntimos a informe general o ficha de portal.

### 4.2 Entrevistas y revisión

Conversaciones de atención y entrevistas ficticias deben identificar qué conoce realmente cada interlocutor; preservar versión, contexto y procedencia, permitir aclaraciones/correcciones y discrepancia. Trato digno, no coerción ni presunción de culpa, no «minijuego de obtener confesión» que altere verdad. Persona puede aportar, no saber o discrepar; no inventar obligación procesal universal si normativa no definida. Si investigador es parte, tiene conflicto de interés o no dispone de permiso, declarar limitación y elevar para reasignación/revisión por autoridad legítima. Rango, especie, parentesco, reputación o relación con jugador no son prueba. No automatizar decisión por modelo lingüístico ni sustituir revisión humana/institucional simulada.

### 4.3 Registro e integridad

Reutilizar log: event_id, occurred_at/recorded_at, actor_refs, subject_refs, scope, provenance, causal_refs, visibility, outcome cuando corresponda. REPORT_MADE/REPORT_CORRECTED, ACTION_STARTED/COMPLETED/FAILED, RESULT_CREATED/REVIEWED, EVENT_CORRECTED/ANNOTATED y órdenes son tipos existentes; mapear solo cuando semántica real coincide, no crear DETENTION_STARTED u otros nuevos IDs en este documento. No registrar una alegación como hecho consumado: hecho verificable es que se recibió determinada declaración. Corrección con correction_of_event_id/supersedes_event_id según contrato; nunca borrar falsamente el evento anterior. Vista de investigador investigation_authorized y permisos adicionales para información médica, clasificada, personal; need-to-know y auditoría de consultas autorizadas. Vista de capitán/portal por permiso, no lectura irrestricta de toda vida privada ni duplicado de expediente de servicio.

Objeto relacionado: usar object_id persistente y ubicación/condición/custodia/historial reales; transferencia requiere autoridad, recepción y confirmación; posesión temporal no cambia automáticamente propiedad. Si stock agregado necesita individualización, Core/S15 concilia cantidad, no duplica. Si evidencia no accesible, falta, se deteriora o contradice otra fuente, registrar estado y limitación; no inventar resultado técnico, no instrucción de recogida forense real ni técnicas de interrogatorio. Medicina/Ciencias/ING analizan dentro de competencia y disponibilidad; Seguridad recibe resultado permitido, no copia registro clínico o datos brutos ajenos.

## 5. Detención, custodia y garantías

### 5.1 Decisión y estados distintos

| Situación | Condición / responsable |
|---|---|
| Atención o entrevista voluntaria | No restricción implícita de libertad; persona puede solicitar asistencia/aclaración. |
| Restricción temporal de protección/seguridad | Autoridad, base y alcance legítimos, circunstancia y revisión; distinguir de aislamiento médico y sanción. |
| Detención legítima provisional | Requiere base normativa/contextual, competencia, hecho/causa representada, decisión autorizada y registro; no por sospecha desnuda, IA o etiqueta de incidente. |
| Custodia temporal a bordo | Responsabilidad sobre persona real con fundamento vigente, estado, ubicación, disponibilidad y bienestar, revisión y entrega. No nueva identidad ni estado médico inventado. |
| Sanción de confinamiento (brig_confinement) | Solo medida disciplinaria formal conforme revisión y autoridad competente; no resultado automático de detención. |
| Consejo de guerra / traslado judicial | Autoridad competente y procedimiento aplicable, recepción efectiva; no juicio delegado al jefe de patrulla. |
| Liberación, cese o entrega | Cuando se resuelva base/expire autorización según reglas vigentes, revisar y ejecutar cese/entrega legítimos; no prolongar por conveniencia, falta de personal o temporizador reiniciado. |

No fijar plazos legales, código de delitos, sanciones automáticas ni privilegios universales sin aprobación del marco de Flota. Si falta base, competencia o procedimiento representado, no elevar facultades; solicitar autoridad/revisión, aplicar solo contingencias legítimas vigentes para proteger vida. Detención no es culpabilidad; sanción exige procedimiento distinto. Cualquier decisión de detención o continuación de custodia debe ser trazable al decisor competente, norma/causa, persona, alcance, tiempo y condiciones de revisión/cese. No imponer duración infinita por defecto. Un superior investigado no controla automáticamente su expediente ni recibe privilegios por grado; escalar conflicto a autoridad independiente competente.

### 5.2 Custodia como servicio profesional

Responsabilidad de custodia continua cuando hay ocupación, no necesariamente presencia fija innecesaria cuando no la hay. Condiciones de habitabilidad, alimentación, hidratación, descanso, higiene, atención sanitaria y comunicación/solicitud de revisión conforme derechos/procedimientos aplicables. No castigo corporal, coerción, privación deliberada o mecánica de sufrimiento. Persona conserva identidad, historial, relaciones, estado clínico, pertenencias y conocimiento legítimo; restricción afecta solo facultades/ubicación autorizadas. Acceso de personal, visitantes y asistencia por S18 y autorización aplicable. Medicina determina atención, aptitud, aislamiento y necesidades clínicas; custodia no es tratamiento médico ni encierro disciplinario automático. Incompatibilidad clínica o de instalación requiere alternativa legítima y coordinación, no negar atención vital. No describir técnicas reales de inmovilización, registro, vigilancia intrusiva, diseño de encierro o evasión: modelar estados, autoridad, cuidado y recursos.

Ingreso: confirmar identidad real y fundamento/autoridad, disponibilidad y aptitud de instalación, estado de persona, necesidades, pertenencias si transferencia autorizada, responsabilidad y registro; no admitir por mera aparición física. Estancia: mantener cuidado, peticiones, revisiones y cambios legítimos; informar limitaciones. Traslado/entrega: origen y destino, autorización, ruta/medio viable, receptor efectivo y continuidad de responsabilidad; quien entrega conserva responsabilidad hasta aceptación legítima, registrar fallo o alternativa. Liberación: resolución autorizada, restitución/entrega de pertenencias conforme estado real, cierre o continuación de investigación independiente. El traslado no equivale a condena ni extiende fundamento. Guardado/carga conserva persona, causa, tiempo/revisión, ubicación, casos y pertenencias.

### 5.3 Instalaciones funcionales pendientes

Programa funcional, no plano: atención/entrevista con privacidad; espacio de trabajo de investigación y consulta autorizada; custodia temporal (brig), condiciones de cuidado y acceso clínico; custodia de objetos/evidencias con titularidad; entrega/recepción y registros. No fijar cubierta, número de celdas, capacidad, características constructivas, rutas o medios. S12 y SEG-06 determinan geometría, capacidades y activos; Medicina condiciones; S18 política de acceso; S15 inventario. Si no hay instalación apta o capacidad legal/segura, declarar no disponible, elevar a mando competente y coordinar alternativa o entrega autorizada; no improvisar confinamiento en camarote, sala médica u holocubierta. Capacidad de personal no prueba capacidad de instalaciones. No contar calabozos de PED/Marines ni instalaciones externas como disponibles sin verificación.

## 6. Organización y dimensionamiento

Brixon (C, SG/agenda) → SGd-01 (TC guardia SEG-02) → responsable de incidentes/custodia T de guardia → oficial de registro/seguimiento TJ, binomio de atención inicial, dos binomios de custodia. Investigadores SG dependen orgánicamente de Brixon, coordinación operativa de casos por responsable T y SGd-01, con referente de equipo T; no otra jefatura institucional. SGd-02 mantiene coordinación global de campo; SGd-03 recepción general; responsable SEG-03 conserva accesos. SEG-04 no absorbe binomios previos como capacidad propia.

| Función rotatoria | Por guardia | 6 turnos | Mínimo |
|---|---:|---:|---|
| Responsable incidentes y custodia | 1 | 6 | T |
| Oficial de expedientes/seguimiento | 1 | 6 | TJ |
| Binomio de atención inicial especializada | 2 | 12 | TJ+A |
| Binomio custodia C1 | 2 | 12 | TJ+A |
| Binomio custodia C2 | 2 | 12 | TJ+A |
| **Total rotatorio** | **8** | **48** | **6 T/24 TJ/18 A** |

Dos binomios de custodia por guardia: continuidad cuando hay personas bajo custodia y capacidad separada de recepción, cuidado, atención clínica/traslado/entrega cuando necesarios, pausas y relevo; no dos tareas simultáneas por pareja ni vigilancia estática sin ocupación. Una pareja no garantiza supervisión continua y acompañamiento concurrente; dos tampoco garantizan ocupaciones múltiples, condiciones especiales o bajas. Con brig vacío, actividad compatible de revisión de disponibilidad, registros, formación, asistencia autorizada y preparación, sin comprometer retorno legítimo ni contarlos como reserva libre. Atención inicial independiente evita paralizar custodia con cada incidente. No número de detenidos por pareja: depende de necesidades, reglas, instalación y personal. Si una persona precisa atención continua, no descontar esa carga por falta de demanda prevista.

| SG especializado en investigación | Equipos | Personas | Régimen / grado |
|---|---:|---:|---|
| Alpha 08–16 | 3 binomios | 6 | Cada equipo T+TJ, SG fijo 5×8 escalonado |
| Beta 16–00 | 3 binomios | 6 | Cada equipo T+TJ, SG fijo 5×8 escalonado |
| Gamma 00–08 | 0 SG programado | 0 | Atención inicial rotatoria y continuidad de casos, urgencia escalada |
| **Total SG** | **6** | **12** | **6 T/6 TJ** |

Investigación formal, entrevistas programadas, revisión de fuentes, análisis autorizado, coordinación técnica y elaboración de informes en Alpha/Beta. Tres equipos por franja con días libres L/M, X/J, V/S (D1 lunes) → 2 equipos programados por día/franja excepto domingo 3; 4–6 investigadores, no disponibilidad garantizada. No exigir dos personas para toda tarea: fixture conservador de actividad conjunta, trabajo individual solo si permitido; una persona no es pareja ni puede ejecutar dos tareas. Gamma mantiene recepción, investigación inicial y tareas que requieren continuidad y competencia del binomio rotatorio; análisis especializado diferible se entrega a SG siguiente. **No se garantiza revisión especializada inmediata de madrugada**. Si necesidad nocturna sostenida o plazos no diferibles, SEG-07 evalúa SG Gamma o reserva habilitada, no convocar libre por rutina. No inventar investigador titular de guardia permanente. T de equipo dirige actividad propia, no adjudica sanción. Formación F11 y evidencia pertinente: autoridad, juicio, privacidad, atención, investigación, revisión y custodia, aptitud y habilitación por función, no IDs ni plazos inventados. Mostaza #BF952F, negro #242424, pips según rango, protección por actividad; validar activos después.

### 6.1 Autoridad y continuidad

Responsable T de guardia asigna, mantiene prioridades, solicita asistencia y escala dentro de facultades; no sanciona por su cargo. TJ de registro no decide restricción ni sustituye titular pleno por operar interfaz. Si T falta, SGd-01 conserva dirección de Seguridad, solo relevo cualificado y origen protegido; no contar a SGd-01 como operador dedicado. Si Brixon asume mando institucional, SGd-01 dirige guardia, rama conserva autoridad vigente, interinidad departamental según SEG-01. Si investigador T es parte afectada, reasignar por autoridad legítima. Relevos con referencia de caso, autoridad, necesidades de persona, custodia, plazo/revisión, estado/ubicación, pendientes y aceptación; no divulgar información innecesaria. No perder responsabilidad en un cambio de guardia, no interrumpir cuidado para completar informe.

## 7. Alternativas y carga de trabajo

| Variante | Rotatorios por guardia / netos | SG | Total neto | Evaluación |
|---|---:|---:|---:|---|
| A0 reutilizar SEG-02/03 | 0/0 | 0 | 0 | No recomendable: absorbe rondas/accesos, sin continuidad de custodia ni investigación. |
| A1 2 coordinación+1 inicial+1 custodia (parejas) | 6/36 | 0 | 36 | Una pareja custodia no puede conservar responsabilidad presencial y realizar otra tarea incompatible; investigación prolongada satura atención inicial. |
| A2 2 coordinación+1 inicial+2 custodia | 8/48 | 6 (3 parejas repartidas A/B) | 54 | Menos capacidad SG; no asegura dos equipos programados por franja/día, especialmente si una pareja por franja. |
| **A3 recomendada** | **8/48** | **12** | **60** | Dos capacidades de custodia, atención inicial, 2–3 equipos SG A/B, registro y dirección diferenciados. |
| A4 A3+3 parejas SG Gamma | 8/48 | 18 | 66 | Considerar si trabajo especializado nocturno no diferible lo justifica; no aprobar ahora. |
| A5 A3+1 pareja custodia rotatoria | 10/60 | 12 | 72 | Considerar si demanda/capacidad de instalaciones, atención concurrente y pausas muestran carencia persistente. |

Hipótesis, no medición: guardia 480 min, 20 coordinación/entrega, 35 pausas/persona; 425 min-persona o 390 min-pareja conjuntos (70 min de pausas separadas para tareas de dos). Para custodia con necesidad continua, no convertir saldo de minutos en permiso de abandonar responsabilidad; relevo real antes de pausa y continuidad tras guardia. Modelar una función continua como demanda de 480 min y probar cobertura combinada; 390 no basta por sí sola. C1/C2 combinadas 780 min-pareja teóricos antes de bajas, pueden sostener responsabilidad continua más actividad concurrente limitada **si disponibilidad y relevo coinciden**, no 780 min de presencia garantizada. Ejemplo de 480 min responsabilidad continua + 150 min tareas adicionales Alpha =630, saldo 150; si tareas adicionales +260→740 saldo 40; si dos responsabilidades independientes de 480 simultáneas →960>780, déficit 180 min antes de otras tareas. No número de ocupantes ni supuesto de supervisión continua universal. Si una pareja falta, 390<480: déficit de 90 aun sin adicionales, registrar y pedir relevo, no dejar persona sin cuidado ni prolongar custodia por carga. Sin ocupación, demanda de responsabilidad continua 0, replanificar tareas ordinarias.

| Carga hipotética por franja | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Responsable T, min-persona | 320 | 300 | 260 |
| Registro TJ, min-persona | 350 | 330 | 280 |
| Atención inicial, min-pareja | 310 | 320 | 220 |
| Custodia continua (fixture 1 responsabilidad activa) | 480 | 480 | 480 |
| Custodia tareas adicionales | 150 | 180 | 100 |
| Custodia total / capacidad | 630/780 | 660/780 | 580/780 |
| Investigación SG, min-pareja | 660 | 610 | 0 programados |

SG capacidad 2×390=780 días ordinarios o 3×390=1170 domingo, margen 120/170 con dos; +20% Alpha 792 supera 780 por 12, +30% Beta 793 supera por 13. Una baja de equipo deja 390, déficit 270/220 si día de 2; no cubrir investigación con custodia comprometida. Registro +30% Alpha 455>425 por 30; atención inicial +30% Beta 416>390 por 26; custodia Beta +30% solo adicionales 234+480=714, saldo66, pero no capacidad de dos responsabilidades continuas. Estos números son fixture para justificar alternativas, no tasas de incidentes/detenciones ni objetivo de llenado del brig. Medir carga por hechos reales, ubicación, tiempo, atención, necesidades y plazos de revisión. No generar detenidos o delitos para justificar empleo.

Turnos 3×3 rotatorios: 8×126=1008 jornadas-persona y 8064 h/42 días. SG 5×8: 12×30=360 jornadas-persona, 2880 h; **10944 h nominales SEG-04**. 43 rotatorios conjuntos SEG-02/03/04 por guardia, 258 R, 12 SG más Brixon. 258×168=43344 h R +2880 SG=46224 h nominales de Seguridad sin agenda Brixon. Alpha/Beta 47–49 programados, Gamma 43, antes de ausencias, no actores simultáneos. Solape hipotético 10min×1008/60=168h adicionales R de SEG-04 si universal, no incluidas; medir continuidad de custodia. Anexo reproduce cuadrante y pruebas. SEG-07 audita toda Seguridad; no garantía de suficiencia efectiva/N-2.

## 8. Actividad autónoma e integración jugable

| Rol | Agenda/actividad y resultado |
|---|---|
| Responsable T | Recibe casos, asigna atención/investigación, valida ámbito y disponibilidad, solicita decisiones competentes, revisa pendientes y entrega; no resuelve culpabilidad por criterio narrativo. |
| Registro TJ | Mantiene referencias de avisos y evidencias, cambios y revisiones, prepara informes/redacciones y entrega, comprueba consistencia; no crea hecho ausente. |
| Atención inicial | Acude a solicitud real, presta asistencia, registra observaciones legítimas y transfiere competencia; si no hay caso, tareas de preparación/seguimiento autorizadas. |
| Custodia C1/C2 | Mantienen responsabilidad, cuidado, peticiones, recepción/entrega, coordinación Medicina, revisión y medios; descansos con relevo real, no actividad coercitiva simulada. |
| Investigadores SG | Revisan evidencia disponible, entrevistan y contrastan fuentes, solicitan análisis autorizado, formulan hipótesis y límites, elaboran informe para revisión; no acceso universal. |
| Brixon | Supervisa calidad, carga, conflictos y asuntos elevados, informa a división/mando; no dirige cada entrevista ni sustituye autoridad judicial. |

Ejemplo de gameplay: tripulante comunica desaparición de PADD. SEG-02 atiende; si requiere investigación, SEG-04 consulta hechos/objeto autorizado, contrasta versiones y estado disponible. Un NPC visto cerca no es culpable; si se localiza el objeto con causa inocente, cerrar con evidencia y devolverlo conforme reglas. Si no hay prueba suficiente, informe inconcluso o revisión legítima, no crear infractor. Jugador puede ser informante, testigo, afectado, investigador habilitado o sujeto del caso; mismas garantías y autoridad. Un conflicto entre NPC puede resolverse sin jugador; no convertir relación S06 en variable de culpabilidad. Si existe decisión disciplinaria legítima, Core aplica consecuencias y F11 genera registro profesional curado, no copiar denuncia a historial como sanción. El juego continúa tras investigación, resolución o liberación; no game over automático por custodia. S07 puede integrar misiones con estado real y conocimiento parcial, no crear finales que alteren hechos por guion.

## 9. Interfaces, límites y censo

| Dominio | Dueño y frontera |
|---|---|
| CoreRPG | Identidad, eventos, verdad/estado, autoridad, custodia, decisiones y consecuencias persistentes. No motor nuevo. |
| F04/F11 y disciplina | Competencia, nombramiento, evaluación, decisión formal según norma; no universalizar medida ni procedimiento. |
| S18/S12/S02 | Acceso y privacidad, tránsito físico/estado, interfaz; no permiso por voz ni traslado por animación. |
| S15/GDO | Objeto único y logística/transferencia autorizada; custodio material distinto de operador transporte. |
| Medicina/Ciencias/ING | Aptitud, cuidado y análisis técnico en competencias; no revelar toda verdad ni datos clínicos. |
| S06/S07/S16 | Conocimiento, relaciones, misiones y necesidades; no estigma automático ni NPC omniscientes. |
| SEG-02/03/05/PED | Patrullas y accesos mantienen funciones; intervención posterior, Marines separados, apoyo solo disponible y legítimo. |
| HOST/UE | Proyección de actores, navegación, interacción, animación; no decisión autoritativa, no duplicación por materialización. |

| Concepto | Base SEG-03 aceptada para continuación | SEG-04 condicionado |
|---|---:|---:|
| Brixon | 1 | 1 |
| SEG-02 | 162 | 162 |
| SEG-03 | 48 | 48 |
| SEG-04 rotatorio | 0 | 48 |
| SEG-04 SG | 0 | 12 |
| **Seguridad** | **211** | **271** |
| C/TC/T/TJ/A | 1/6/12/102/90 | 1/6/24/132/108 |
| **Unión parcial** | **764** | **824** |

824=48 puente+342 ING fuera+145 GDO fuera+18 reserva Mando+1 Brixon+162 SEG-02+48 SEG-03+60 SEG-04. No duplicar seis TÁCTICA, otras reservas, PED, personal prestado, Riker/Data, actores ni interinos. Censo SEG-04 propuesto, no ratificado; no plantilla final. Hasta confirmación de conciliación SEG-03 por Maestro, conservar trazabilidad del último dictamen formal y base anterior 716, sin ocultar autorización directa del propietario.

Pendientes: marco normativo aplicable y competencias exactas de detención, revisión y adjudicación, contrato Core para expedientes/custodia y su integración (no asumir vacío total ni implementación), licencias F11, disponibilidad nocturna especializada, pausas/relevos, demanda, capacidad clínica y de instalaciones, tiempos, medios, privacidad y retención/auditoría, integración S18, S12, S15 y QA. SEG-05 equipos de intervención no dimensionados; SEG-06 espacios/medios/formación; SEG-07 suficiencia integral. [Anexo](./SEG-04_ANEXO_COBERTURA_EXPEDIENTES_CUSTODIA.md). SEG-05 no iniciado, requiere dictamen y autorización expresa. Sin Codex, MSI, contratos/workflows, runtime, CoreRPG, fusión o #274.

### Ratificación formal conjunta SEG-03 y SEG-04 — 12/12/2026
[Dictamen final de Control Maestro y ratificación expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7649659695). **SEG-03 y SEG-04 CERRADAS EN DISEÑO.** SEG-03 A3 +48 R, 8/guardia, Seguridad 211, parcial 764. SEG-04 A3 +60: 48 R (8/guardia) y 12 SG de investigación (6 binomios T+TJ, tres por franja Alpha/Beta, 5×8, 2–3 programados, sin Gamma especializada). **Seguridad 271 (258 R, 12 SG, Brixon 1 agenda; mínimos 1 C/6 TC/24 T/132 TJ/108 A), unión parcial ratificada 824.** 43 R por guardia; Alpha/Beta 47–49 nominales, Gamma 43, Brixon aparte; 46224 h-persona nominales/42 días sin Brixon. Se resuelve la conciliación formal de SEG-03 y se conservan históricos 716/764. Prevalece esta resolución sobre los estados de propuesta/espera anteriores. Sin duplicidades, sin alternativas adicionales ratificadas, sin certificar suficiencia efectiva ni runtime. Custodia continua, relevos, instalaciones, investigación nocturna, demanda y cobertura pendientes SEG-06/07; autoridad y normativa sustantiva a desarrollar fuera de S05 (recuperar LORE-04D04 y modelo disciplinario; decisión y planificación específica pendientes). S05 no crea leyes ni segundo motor. SEG-05 siguiente, pendiente de autorización expresa. Solo #288; sin modificación #274, workflows, contratos, runtime, CoreRPG, fusión, MSI/Codex.


### Consumo normativo ratificado LEG/S22 — 12/12/2026
[Ratificación LEG-01–06 #320](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7652591142) (contenido sustantivo 50f0ac468d6927ee4c68af56a861bb903374067d; registro 67a5c6d2d633860f675800cbf5a7fd2d810e1941) y [ratificación S22 #321](https://github.com/robdor80/Videojuego_StarTrek/pull/321#issuecomment-7652601942) (registro 688563e8c8dbf755a20d5f6fb26548ac021050e1). Ramas independientes aún abiertas; referencias fijadas a SHA, sin fusión ni copia de normativa. Las reservas jurídicas de SEG-04 quedan cubiertas en **diseño documental**, no runtime. LEG-04/05 rigen protección, detención, revisión y cese: protección de acceso/movimiento revisar antes de 8h ficticias; detención urgente sin ratificación <=2h desde privación efectiva, revisión antes de cada 8h, máximo inicial 24h, continuación expresa competente con término/revisión cada 24h; excepción enlace caído estrictamente LEG-05, no reinicio. S22 un expediente y competencia/imparcialidad, justicia independiente; SEG-04 investiga/custodia/ejecuta, SEG-05 protege y entrega bajo autoridad legítima. Rourke apoyo/seguridad dentro de mandato, no juez. No modificar normativa ni reabrir bloques/censo, no inferir integración o capacidad de brig. [SEG-05](./SEG-05_EQUIPOS_INTERVENCION_EMERGENCIAS_DEFENSA_INTERIOR.md) entregado para evaluación, sin avanzar SEG-06.
