# S05 — INF-02 anexo B: autonomía, interfaces, presencia y QA

14/12/2026 | [Expediente](./INF-02_UNIDADES_PERFILES_Y_DISPONIBILIDAD.md), [cuadrante](./INF-02_ANEXO_PLANTILLA_DISPONIBILIDAD_Y_COBERTURA.md) | base `98d4d9731c8d0becf08d15bf2ede300ab88fc727`. Diseño funcional abstracto de Star Trek Legends; sin técnicas de intervención reales, procedimientos de armas o inteligencia real.

## 1. Proyección de misión y límites

Necesidad justificada por estado/orden válida → propuesta de unidad elegible por perfil, competencia, disponibilidad, presencia y recursos → decisión reservada CO efectivo → asignación efectiva y recepción → ejecución autónoma abstracta Core → consecuencias persistentes → informes de lo conocido y autorizado → recuperación y evidencia. Reutiliza contratos de misión/órdenes/manifiesto/asignación, no nuevo estado ni pipeline técnico. Propuesta no asignación; orden no éxito. No bajar requisitos de misión artificialmente para encajar plantilla. Responsable INF y naval mantienen ámbitos; sala/Planificación informan, no autorizan despliegue o cambio de misión. Si falta enlace, continuidad legítima dentro de mandato, actuación profesional de seguridad/recuperación según atribuciones, no objetivo nuevo. Nunca deducir resultado de silencio, cámara o animación. 
| Dominio | Dependencia | No duplicar |
|---|---|---|
| F04/F05/Core | Identidad, competencia, órdenes, mandato, agenda, presencia | Autoridad por rango, IA que concede permiso, segundo estado |
| S09/misión | Resolución abstracta de objetivo y consecuencias | Control directo, métodos reales, éxito por diálogo |
| DEF/sala/COM/S19/S02 | Transporte autorizado, enlace y voz, informes recibidos, decisión pertinente | Manifiesto ficticio, PM-E como INF, vídeo exterior o audio omnisciente |
| SEG | Colaboración de presentes en emergencia según autoridad | Patrulla/accesos/custodia/investigación ordinaria |
| Conocimiento/S18 | Información observada/recibida, fuente, acceso, privacidad | Inteligencia por grado, registro completo como conocimiento |
| Medicina/ING/GDO/S15/S12 | Aptitud, recursos y capacidad reales, apoyos con origen protegido | Equipo, clínica, cama o reserva por etiqueta |
| F11/S14/LEG/S22 | Selección, competencia, evaluación, formación, garantías | XP, licencia o sanción automática, sistema paralelo |
| HOST/UE | NPC visibles según agenda y relevancia, cinemáticas, voz | Actor 3D como requisito de existencia, duplicación de estado |

Presencia: alojada (Enterprise, recinto/zonas autorizadas y vida cotidiana), preparación (persona asignada y recurso reservado real), embarcada (manifiesto y ubicación), misión fuera (sólo personas efectivamente asignadas), retorno (transición real, no cinemática autoritativa), recuperación, formación/baja/descanso (no disponibilidad automática). Sin enum nuevo. Sala naval 5 permanece Enterprise; de 43 embarcables navales sólo los realmente presentes cuentan. Testigos INF7/14 no manifiestos ni tamaño obligatorio. Si suma aritmética50/57 con todos43 navales no acredita aforo, alimentación, camas, clínica, seguridad o medios. INF-03/PED-02/03 resuelven necesidades; no técnica de transporte o despliegue real.

Ejemplo ficticio de juego: solicitud de asistencia a una instalación científica, unidad autorizada con especialistas según necesidad real. Si llega informe parcial, «Capitán, sólo hemos recibido confirmación de una parte del objetivo; el resto no está confirmado». El CO puede pedir aclaración o decidir alcance legítimo; no elegir acciones individuales, no ver vídeo ni conocer hechos no transmitidos. Si otra unidad permanece Enterprise, su actividad y descanso continúan; sólo colabora si mandato, competencia y presencia lo permiten. No guion fijo, ninguna garantía de resultado, sin detalle de violencia. Nombre oficial en orden/informe, apodo sólo conversación informal.

## 2. 32 casos documentales

| Caso | Inyección | Resultado esperado |
|---|---|---|
|C01|Nombre/apodo|Infantería Estelar oficial; Hijos de Odín informal.|
|C02|Censo ordinario/naval|1056 y48 intactos, rango naval vigente.|
|C03|Base INF|37 etiquetas únicas, 7 responsabilidades incluidas, no CSV.|
|C04|Rango TJ|Especialista veterano elegible sólo con condiciones ratificadas.|
|C05|Vacante|No materializar novato ni ascender automáticamente.|
|C06|Unidad de seis|Agrupación lógica de juego, no doctrina real.|
|C07|Responsable TC|No duplicar responsable de unidad ni reserva universal.|
|C08|Grupo de cuatro|Déficit bajo hipótesis cuatro trabajos y responsable.|
|C09|Cuatro destinos|B permite separación nominal; no disponibilidad garantizada.|
|C10|U1 misión I|7 INF hipotéticos, resto Enterprise no todos disponibles.|
|C11|U2/U3 misión II|14 INF hipotéticos, capacidad no certificada.|
|C12|Infantería parcial|No despliegue de todos por defecto.|
|C13|Identidad simultánea|Un actor no ocupa dos ubicaciones incompatibles.|
|C14|Baja un especialista|Margen de relevo perdido.|
|C15|Dos bajas|Déficit bajo hipótesis cuatro trabajos.|
|C16|Responsable ausente|Designación y mínimo T, no mando TJ automático.|
|C17|Pausa crítica|Relevo efectivo o contingencia, no descanso ocupado.|
|C18|Permiso previsto|Replanificar, origen protegido.|
|C19|Recuperación|No disponibilidad automática por regreso.|
|C20|Demanda nocturna|Déficit en testigo, no cobertura24h.|
|C21|Dos trabajos simultáneos|Ventanas/competencia, déficit20 si un actor.|
|C22|Informe contradictorio|Fuente, incertidumbre y revisión legítima.|
|C23|Información oculta|No World Truth ni vigilancia omnisciente.|
|C24|Sala solicita orden|No mando INF o reserva CO por cargo.|
|C25|Colaboración SEG|Sólo presentes autorizados; no patrulla ordinaria.|
|C26|Mando naval|No mando cruzado por grado.|
|C27|Enlace perdido|Mandato vigente y contingencia ratificada, incertidumbre.|
|C28|Jugador ausente|Autonomía, voz autorizada posterior.|
|C29|Aforo/medicina|Revalidar manifiesto/recursos, no capacidad por número.|
|C30|Formación|Agenda y medio reales; F11/S14, no licencia automática.|
|C31|SAVE/LOAD|No repetir identidad, orden, consecuencia ni recepción.|
|C32|Equipamiento/formación|Apoyos y clínica pendientes INF-03, no cierre.|

## 3. 18 criterios futuros — NOT_RUN

1. Censo único, 37 provisional, siete responsabilidades sin duplicados, 48 navales y1056 ordinarias intactas.
2. Nombre oficial/apodo informal, ninguna cuarta división.
3. Rango mínimo y real, selección y competencia diferenciados.
4. Responsables y sucesión válida, CO reserva despliegue/misión.
5. Agrupaciones persistentes y asignaciones parciales, no materialización por plantilla.
6. Cobertura por ventanas y necesidades reales, no mandato de despliegue completo.
7. Agenda y descanso, pausas, tránsito, relevos efectivos y contingencias.
8. Ausencias previstas/súbitas, vacantes, déficit y recuperación explícitos.
9. Carga exclusiva y prioridades, sin minutos por mensaje ni doble trabajo.
10. Reconocimiento e información con incertidumbre y conocimiento autorizado.
11. Separación de personal naval/sala/SEG e INF, origen protegido.
12. Misión autónoma Core, resultado abstracto y consecuencias, sin técnicas reales.
13. Voz/informes permitidos, continuidad aunque jugador ausente, sin vídeo.
14. Capacidad, recursos, clínica, aptitud, ubicación y acceso reales.
15. Formación y mentoría/evidencia F11/S14, garantías LEG/S22.
16. Persistencia y presentación HOST/UE sin doble hecho.
17. INF-03 dimensiona apoyos, clínica, instalaciones, medios y formación sin anticipo.
18. Dictámenes independientes y auditoría PED-03, dos CSV, no integración anticipada.

PASS documental sólo recuentos y agendas bajo supuestos; no pruebas funcionales, aforo, plantilla definitiva, suficiencia, medios ni credenciales. INF-03 no iniciada.
