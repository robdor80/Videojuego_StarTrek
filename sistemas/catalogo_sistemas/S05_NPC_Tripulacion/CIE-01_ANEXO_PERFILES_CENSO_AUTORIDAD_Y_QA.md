# CIE-01 — Anexo: perfiles, censo, autoridad y QA

14/12/2026 | [Expediente](./CIE-01_ORGANIZACION_AUTORIDAD_JEFATURA_CIENTIFICA.md) | Diseño documental, no implementación, agenda real ni nombramientos.

## A. Conciliación de censo

Lectura completa de ocho CSV en base `174a972c440ecc0fdfa12ee67af75a7ba7dcaead`, parser de comillas/escapes, 18 campos comunes, claves únicas por archivo, duplicados sólo exactos. 1170 filas, 24 compartidas exactas, 1146 únicas. Ocho catálogos intactos.
| Fuente | Filas | Blob base |
|---|---:|---|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|66|0c0f4ccdbbcf9ba5b94c5a92a9fb06b2afbaa16b|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|348|c603f5b609e0278fa74cad240bc90143906866a1|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|151|24f128c3359c77cb19b6cb942e0e00324b66ad8c|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|484|e119835b9b3c3b294d2227a2083bbe3267f87ac3|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|22|bb43cd7a380816568188ee9a463a6c12f54be65a|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|9|f99f449363b6d8a7117902b413c4c2bc36707e89|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|48|0a66b1a5dc8159c00bb8cb3825c2c712ebd76e04|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|42|7cb8df3ea38c2622cf00004909ff1d953804bdc5|
| Unión |1146|1056 ordinarias +90 especiales|

| Plaza puente existente | Puesto | Rango mínimo | Adscripción profesional de diseño |
|---|---|---|---|
|BR-T1-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T1-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|
|BR-T2-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T2-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|
|BR-T3-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T3-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|
|BR-T4-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T4-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|
|BR-T5-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T5-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|
|BR-T6-06|SENSORES|Alférez|Ciencia, sin modificar fila original|
|BR-T6-07|CIENCIA|Teniente|Ciencia, sin modificar fila original|

Seis titulares de cada estación, 12 claves únicas. Los rótulos históricos Ciencias en filas BR se mantienen exactos; vista departamento Ciencia mapea a science existente. No alterar responsable_ref vacío ni inventar ID de cargo; futuro CIE-07 documentará relación orgánica externa o mapa según control CSV, preservando filas idénticas. Jefe Científico: una etiqueta documental CIE-J propuesta, no ID runtime/CSV; dependencia Jefe Rama cargo existente, no persona fija. Jefe Médico dual reservado para MED-01, no computado en CIE-01. No nombre, rango real o historial inventados.

| Concepto | Actual publicado | Propuesta condicionada |
|---|---:|---:|
| Titulares científicos puente |12|12|
| Jefe Científico propio |0|1|
| Subtotal Ciencia identificado |12|13|
| Ordinarias únicas |1056|1057|
| Especiales PED |90|90|
| Unión parcial |1146|1147|

+1 exclusivamente si ratifica Maestro, no alta ni CSV hasta cierre. No sumar 12 de nuevo ni contar dos veces cargos duales o apoyos PED. CIE-02/03/04 dimensionan resto; 13 no total final.

## B. Cualificación y responsabilidades

| Perfil | Rango mínimo/exacto | Requisitos | Agenda |
|---|---|---|---|
| Jefe Científico | Comandante obligatorio | Cualificación científica vigente, experiencia operativa relevante, capacidad dirección, evidencia F11 y nombramiento | Propia SG flexible; no rotación ni reserva gratis |
| Interino científico | TC mínimo propuesto | Idoneidad científica/directiva, designación legítima, ámbito y vigencia; no plaza nueva | Sólo con origen protegido |
| Responsable funcional | T mínimo propuesto | Competencia específica, organización, evaluación pertinente y designación | Según carga, no disponibilidad universal |
| SENSORES | Alférez mínimo ratificado | Habilitación real, puesto asignado; formación complementaria no doble licencia automática | 3×3 existente |
| CIENCIA | Teniente mínimo ratificado | Cualificación, experiencia pertinente y evaluación F11 favorable, no antigüedad fija | 3×3 existente |
| Investigador joven/especialista | Pendiente de fase | Competencia y función, no requisito de titular CIENCIA por analogía | Pendiente |
| Médico/Jefe Rama | Comandante obligatorio por propietario | Perfil clínico/directivo a desarrollar MED-01; independencia clínica | No alta aquí |

Distinción: autoridad orgánica de rama, decisión profesional científica, decisión médica, orden operacional y sucesión de nave. Interino no nuevo nombramiento definitivo; no ascenso automático ni interinidad ilimitada. Un oficial brillante puede investigar sin ser titular CIENCIA; un jefe no es omnisciente. F11 evidencia existente, no XP ni sistema nuevo.

## C. Testigo de carga y agenda

Supuesto exclusivamente ilustrativo: jefe SG 0–480min D1–5,8–12,15–19,22–26,29–33,36–40; D6/7,13/14,20/21,27/28,34/35,41/42 sin agenda. 30×480=14400min=240h nominales/42d; mínimo16h entre jornadas consecutivas, 64h tras dos libres, también borde cíclico. No llamada permanente ni trabajo en libre. 45min pausas y20min preparación/entrega ilustrativas, 415min netos diarios si ambas separadas; tránsito adicional resta tiempo, no teletransporte. 12450min=207h30 netos hipotéticos. No extrapolar semana o norma laboral; la agenda de jefe real puede variar, y descanso/entrega se revalidan.

| Actividad exclusiva ilustrativa | Tranquila min | Ordinaria min | Punta min |
|---|---:|---:|---:|
| Personal, disponibilidad, planificación y evaluación |45|80|110|
| Coordinación científica y revisión de proyectos |45|105|145|
| Reuniones/asesoramiento de mando |30|70|110|
| Revisión profesional de evidencia e informes |30|55|85|
| Inspección/consulta de medios y preparación |20|40|70|
| Total |170|350|520|
| Saldo frente415 |245|65|−105|

No tasas medidas, no obligación de ocupar esos minutos; cada acto tiene causa, destinatario y recurso. Saldo no equivale a reserva. Si punta y trabajos no diferibles, déficit105; delegar sólo tarea permitida y con actor realmente disponible, diferir rutina sin alterar hecho/recepción, o elevar necesidad. No asignar a un titular crítico de puente por pertenecer a Ciencia. Si se programa refresco de 4h+30min tránsito (270min) dentro de SG, 145min netos restantes; frente350 ordinarios independientes déficit205, no aumentar horas ni doble contar formación. Mentor/evidencia/medio real CIE-05/06.

| Inyección | Resultado documental |
|---|---|
| Dos revisiones exclusivas 25+30 min en ventana común30 | Déficit25min con un único jefe; delegación sólo si permitido y competencia, no compensar con saldo de otro día. |
| D3 reunión jefe 120min y petición urgente científica | Titular informa directamente al mando efectivo, no retraso por jerarquía; jefe revisa cuando posible, decisión reservada sigue autoridad. |
| D8 jefe no apto toda jornada | Interino TC habilitado y asignado sólo si origen protegido; de otro modo coordinación administrativa Jefe Rama y elevar déficit técnico. |
| D8 jefe e interino propuesto ausentes | Sin cobertura de jefatura acreditada; no nombrar titular T automáticamente ni atribuir conocimiento universal al Jefe Médico. |
| D10 jefe cubre CIENCIA de guardia | Revalidar competencia, destino, descanso, autoridad y agenda; no contar simultáneamente dirección; otro actor legítimo o déficit. |
| D11 responsable de laboratorio en misión | Ubicación real, obligaciones y origen protegido; no dirección presencial ficticia. |
| D12 noche/Gamma requiere resolución científica | Titular CIENCIA dentro de ámbito; jefe no en agenda por defecto; elevar por mando válido si decisión reservada. |
| D15 permiso/ausencia prevista antes de estudio | Reprogramar y entregar tareas/estado, no usar libres. |
| D22 reunión y formación coincidentes | Reprogramar, no doble agenda ni licencia por asistir. |
| D30 dos proyectos solicitan mismo medio | Reserva exclusiva según dominio, prioridad válida; no asignar por nombre. |

Alternativa B+1 separa jefatura de guardia; no demuestra suficiencia ni N-1/N-2. C+2 o D+5 sólo ante evidencia de déficit sostenido y función propia; no convertir responsable funcional en plaza antes de contrastar servicios. Revisión CIE-06 con 42 días integrados, turnos, pausas, tránsito, relevos, cargas, bajas, vacaciones, formación, medios y escenarios de concurrencia; conservar limitaciones de puente y PED. 

## D. 26 casos y oráculos futuros — NOT_RUN

| Caso | Inyección | Resultado esperado |
|---|---|---|
|01|Rama|Exactamente Ciencia y Medicina; sin Consejería independiente.|
|02|Dos jefes|Dos comandantes, jefe Medicina dual una vez.|
|03|Censo|1146 publicado; +1 condicionado, 1147 proyección; no alta Médico aquí.|
|04|Puente|12 claves BR exactas, seis A/SENSORES y seis T/CIENCIA.|
|05|Candidato jefe rango T|No titular C por competencia sola; no ascenso automático.|
|06|Comandante sin cualificación científica|No nombramiento por rango.|
|07|Evaluación sin evidencia|No historial fabricado; pendiente/no apto según reglas existentes.|
|08|Investigador alférez competente|Puede investigar dentro de ámbito sin titularidad CIENCIA.|
|09|Interino TC sin agenda|No designación efectiva por rango; replanificar origen.|
|10|Ausencia Jefe Rama|No sucesión médica o de nave automática del científico.|
|11|Jefe Médico propone conclusión científica|Debe fundarse en profesional/evidencia; no autoridad cognitiva por jerarquía.|
|12|Jefe Científico solicita historial clínico|Permisos y pertinencia; sin acceso general por grado.|
|13|Jefe entra en puente|No transfiere MANDO ni ocupa CIENCIA sin asignación.|
|14|Jefe ocupa CIENCIA legítimamente|No doble agenda ni séptima plaza.|
|15|Titular detecta urgencia|Informe a mando efectivo sin escalón obligatorio.|
|16|Ciencia solicita potencia|OPS decide dentro de autoridad, no asignación por petición.|
|17|Misión científica exterior|Autorización reservada y recursos reales, no salida por interés.|
|18|Hallazgo incompleto|Distinguir observación/hipótesis y revisar, no verdad oculta.|
|19|I+D propone mejora|ING viabilidad, doble autorización Capitán/Flota y astillero vigente.|
|20|Dos tareas simultáneas|Actor y medio únicos, déficit explícito.|
|21|Descanso/permiso|No reserva automática, origen protegido.|
|22|Formación|Agenda, medio, mentor/evidencia, no competencia automática.|
|23|Jugador ausente|Actividad NPC legítima, no esperar ni inventar hallazgos.|
|24|SAVE/LOAD|Identidad, cargo, obligaciones y hechos no duplicados.|
|25|HOST/UE|Proyección, no estado autoritativo ni plantilla por GPU.|
|26|Control|Dictamen independiente, no CIE-02 ni CSV sin autorización.|

PASS documental limitado a censo y aritmética. Los 26 casos no ejecutados en runtime; no integración, suficiencia, disponibilidad, habilitación o medios certificados.
