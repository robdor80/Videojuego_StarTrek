# S05 — COM-01: organización, autoridad y jefatura departamental de Comunicaciones

**13/12/2026 | ALTA | Ratificada y cerrada en diseño por Control Maestro el 13/12/2026.** Orden expresa de apertura en conversación. [Ratificación Táctica](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7670700308), base `c9acb653f722f3bfec825353ad737fa2163099ff`. 1053 plazas únicas ratificadas, 22 Táctica cerrada. [Hoja de ruta](./HOJA_RUTA_COMUNICACIONES_COM01_COM07.md), [anexo de censo, autoridad y escenarios](./COM-01_ANEXO_AUTORIDAD_CENSO_Y_CASOS.md). Exclusivo #288, sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.

## 1. Propósito y fuentes existentes

Comunicaciones sostiene los enlaces de la nave, facilita intercambio de información autorizada y comprensión, y garantiza seguimiento profesional de incidencias, señales de socorro y comunicaciones oficiales. Opera servicios existentes; no representa diplomáticamente por cargo, no controla el contenido de conversaciones privadas, no sustituye sensores ni repara sistemas. Su titular ordinario de puente ya existe.

| Fuente leída o recuperada de diseño ratificado | Reutilización y límites |
|---|---|
| [PUESTO_05](./PUESTO_05_COMUNICACIONES.md), [política puente](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), [auditoría puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md) | Seis titulares, mínimo alférez Operaciones, habilitación Comunicaciones; criticidad variable, cobertura condicionada, CONN no universal. No reabrir ficha. |
| [Departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json), [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json) | operations/communications y communications_officer existen; no aparece un cargo técnico de jefe de Comunicaciones en positions.json. No inventar chief_communications_officer ni reutilizar el de Táctica. |
| [Modelos de enlace](../../gameplay/communications/communications_model.json), [subespacio](../../gameplay/communications/subspace_communication_contract.json), [bucle](../../gameplay/communications/README.md), [consola](../../gameplay/ship_operations/consoles/communications/README.md) | Canales, estados de enlace, interferencia, latencia, relés, acceso, traducción y registro; Valhalla conserva estación independiente aunque otras naves integren funciones. No nuevo motor, ni declarar implementada consola. |
| [Lenguas](../../gameplay/languages/language_runtime_model.json), [traductor](../../gameplay/first_contact/universal_translator_bootstrap_v0.1.json), [LORE05E](../../../mundo/lore/languages/LORE05E_TRADUCCION_Y_COMUNICACION_20261113.md), [primer contacto](../../gameplay/first_contact/starfleet_first_contact_operational_protocol_v0.1.json) | Matriz persistente, evidencia, literal/parcial/confianza, diversidad cultural, negativa válida, autoridad de primer contacto y Primera Directriz. No crear idioma o modelo nuevo. |
| [Autoridad capitán](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), F04/F05 y [S18](../S18_Identidad_Accesos/CONTROL.md) | Autoridad, órdenes/delegación/revocación, identidad y acceso separados; seguridad y confidencialidad. |
| [ING-07](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md), [GDO-08](./GDO-08_CONSOLIDACION_CIERRE_GESTION_OPERACIONES.md), [SEG-08](./SEG-08_CONSOLIDACION_CIERRE_SEGURIDAD.md), [TAC-07](./TAC-07_CONSOLIDACION_CIERRE_TACTICA.md) | División Operaciones, apoyo divisional compartido, límites y censos cerrados. No duplicar ayudantes ni reservas. |
| [Currículo OPR](../../gameplay/careers/academy_path/curriculum/branches/operations/branch_curriculum_v1_0.json), F11, S14 | Recursos, coordinación, misión, evidencia, mentoría y práctica lógica; no se presume currículo especializado completo ni nueva licencia. |
| [Norma suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [catálogos](./CATALOGOS_PLAZAS_WEB_CONTROL.md) | Auditoría obligatoria, 42 días, ausencias, pausas, formación y carga; CSV final 18 campos. |

Se han contrastado los documentos de puesto, política, modelos de enlace/idioma, cargos, currículo y cierre anterior; referencias transversales F04/F05/F11/S18/S09/S14 se reutilizan según diseño existente, no se certifica código o integración runtime.

## 2. Organización y propuesta de jefatura

```text
Capitán / CO institucional efectivo
 ├─ Primer Oficial: dirección ejecutiva transversal
 └─ Jefe de Ingeniería / jefe de división Operaciones (C)
     ├─ Ingeniería
     ├─ Gestión de Operaciones
     ├─ Seguridad
     ├─ Táctica
     └─ Comunicaciones
         ├─ Jefe de Comunicaciones (1 propuesto, mínimo T, agenda propia)
         └─ Seis titulares COMUNICACIONES (A mínimo, R3×3; uno/guardia)
```

**A2 recomendada: +1 plaza de Jefe de Comunicaciones, teniente mínimo, Operaciones/Comunicaciones, Servicio General de agenda propia, titular Por asignar.** Es una jefatura profesional de alcance departamental, no nuevo rango ni identificador de cargo runtime. Reutilizar perfil communications_officer como base profesional; designación organizativa de dirección y nombramiento legítimo, no afirmar que dicho ID represente ya una jefatura ni asignarle permisos globales. La conciliación técnica del cargo/competencias queda pendiente de Dirección Técnica; no modificar positions.json. No fijar género, nombre, retrato o historial. Rango superior, incluido TC, elegible con competencia. El mínimo T ofrece progresión profesional desde titulares A, separa experiencia/directiva de un requisito de piloto, y resulta proporcionado a la responsabilidad inicial, no exige mando de nave. Si el dimensionamiento posterior demuestra dirección de varios servicios de mayor complejidad, revisar mínimo con Maestro, no ascender automáticamente. No copiar rango TC de GDO/Táctica por simetría; decisión propuesta, no ratificada.

| Alternativa | Plazas netas | Ventajas y límite |
|---|---:|---|
| A0 dirección divisional directa |0| Reutiliza jefatura y apoyo ING-07, pero concentra preparación, agenda, evaluación e incidencias de cinco departamentos en una autoridad ya ocupada; no garantiza horas propias de Comunicaciones. |
| A1 acumular jefatura en un titular R |0| Ahorra plaza, pero solo está programado21 de42 días, 168h de estación; tarea directiva no es compatible automáticamente con guardia elevada a crítica y no debe ocupar descansos. Un título no proporciona tiempo adicional. |
| **A2 jefatura propia T** |**+1**| Separa función institucional y vigilancia de estación, facilita agenda, preparación, prioridades, evaluación y continuidad. No certifica suficiencia, ni cubre guardias por defecto. |
| A3 jefe + adjunto o estructura de centros |+2 o más| No demostrado por demanda o interinidad; evaluar COM-02–06 si hay necesidad real, no crear por organigrama. |

Jefatura responde al jefe divisional, colabora con Primer Oficial y MANDO. Competencia profesional Comunicaciones vigente, familiarización Valhalla, gestión de guardias y recursos solicitados, seguridad de información, juicio, dirección y evaluación acreditada F11, aptitud/disponibilidad y nombramiento. Competencia lingüística conforme necesidades, no exigir dominio de todas las lenguas. No requisito automático de CONN o mando temporal; para cubrir CONN sí habilitación efectiva, para asumir MANDO requisitos F04. El puesto institucional no se contabiliza como titular de guardia.

Interinidad: por ausencia prevista o baja del jefe, autoridad competente designa profesional de Comunicaciones mínimo teniente, competente para dirección, con entrega, vigencia y origen protegido. No se garantiza candidato T en los seis puestos cuyo mínimo es A; no elevar grado ni contar un RT aún inexistente. Si no hay candidato válido, elevar al jefe divisional para gestionar continuidad bajo su competencia y delegar tareas permitidas, sin inventar interino ni doble cobertura; pendientes urgentes no esperan al jefe de oficina. Si interino proviene de guardia, descontar su agenda incompatible y exigir cobertura real. Jefatura no entra automáticamente en sucesión del CO.

## 3. Titulares y autoridad de guardia

Conservar íntegramente BR-T1-05…BR-T6-05, mínimo Alférez de Operaciones y cualificación Comunicaciones efectiva, uno por guardia, R3×3. El titular responde a MANDO efectivo durante guardia y al jefe en asuntos profesionales/organización. Rango, cargo, destino, asignación, aptitud, competencia, permiso y autoridad son distintos. No exigir habilitación CONN a todos; formación complementaria recomendada, sustitución real CONN solo con habilitación vuelo/navegación y origen COM protegido. No se amplía ni se reduce el puente.

Criticidad variable aprobada: ausencia breve de consola solo si MANDO autoriza y automatismos válidos/estado permiten continuidad; no equivale a apagar servicio ni abandonar una estación elevada a crítica. Si precisa atención, SENSORES habilitado, suficiente y liberable puede relevar técnicamente. SENSORES también es opción breve de TÁCTICA; si ocupado, crítico o no habilitado, no duplicarlo. MANDO resuelve conflicto por situación, competencias y disponibilidad, no regla universal de prioridad. Ausencia prolongada requiere sustitución plena cualificada por agenda y origen real, no contar a Ciencias, Táctica, Mando o Seguridad como plantilla propia. Jefe podría relevar excepcionalmente solo si habilitado, asignado y origen protegido; no se presupone. COM-02/06 estudian reservas y relevo; no garantizar N-1/N-2. Incapacidad súbita puede producir hueco real hasta aceptación; informar y gestionar con MANDO/Medicina, no mantener a incapaz.

## 4. Autoridad profesional y familias de servicio

| Familia | Autonomía dentro de competencia | Límite |
|---|---|---|
| Interna | Gestionar canales, avisos autorizados, incidencias y seguimiento; ajustar rutas permitidas | Comunicador privado/rutinario automático si procede; no leer contenido privado por operar red |
| Externa | Recibir llamadas, solicitar identificación rutinaria permitida, abrir/enrutar canal autorizado e informar resultado | No obliga respuesta, no inicia primer contacto fuera de mandato, no representa ni promete por cargo |
| Subespacial | Seleccionar enlace disponible y autorizado, seguimiento de calidad/retraso/relés, informar limitaciones | No crea energía, relé, alcance, conexión o entrega por orden; ING/OPS conservan dominios |
| Traducción | Analizar señal, emplear traductor, identificar incertidumbre y solicitar muestras/apoyo autorizado | No confundir literalidad con intención, no desbloquear cultura/lengua por especie, no crear traducción perfecta |
| Seguridad transmisiones | Aplicar permisos, verificar origen/autenticidad según evidencia, gestionar canales clasificados autorizados y reportar anomalías | Acceso, cifrado, traducción y autenticidad independientes; no permiso de descifrado por consola ni investigación propia |
| Emergencias | Recibir, analizar, priorizar y comunicar socorro, sostener canales y avisos permitidos | MANDO decide rescate, rendición, evacuación y respuesta según autoridad; no aceptar compromisos |
| Jefatura | Preparación, disponibilidad profesional, distribución de tareas, formación, calidad, agenda y coordinación | No cambia política del buque, permisos, alerta, estado técnico ni consecuencias por firma |

El modelo de enlace declara channel_types internal/direct_subspace/relay_subspace/tight_beam/broadcast/distress y possible_states connecting/open/degraded/blocked/jammed/lost/closed; contrato subespacial tiene vocabulario propio (not_attempted/acquiring/connected/degraded/delayed/store_and_forward/blocked/jammed/lost/recipient_refused). No mezclar sus enumeraciones ni crear una tercera; conciliación de consumidores pendiente de implementación. Distancia y rutas, medio emisor/receptor, relés, energía, interferencia, acceso y traducción determinan disponibilidad. Distinguir intento, enlace abierto, contenido enviado, recepción efectiva, respuesta y autoridad de contenido. Solo contenido realmente recibido y permitido modifica conocimiento; no generar diálogo interlocutor por petición de abrir canal. Registro persistente autorizado, correcciones por referencias sin borrar hechos, no nueva cola/log. Comunicación en castellano de interfaz no garantiza habla diegética común.

## 5. Fronteras interdepartamentales

| Dominio | Responsabilidad propia | Relación COM |
|---|---|---|
| SENSORES | Detectar/localizar/seguir fuentes y fenómenos; observación | COM interpreta señal en cuanto mensaje/enlace y solicita datos; no rastrea por su cuenta verdad oculta. Relevo breve condicionado. |
| CIENCIA | Interpretación científica, cultural/lingüística especializada según competencia | COM utiliza traductor y solicita análisis; no crea departamento lingüístico duplicado. DEC-0021 preserva identificación/análisis inmediato de contactos ordinarios detectables; incertidumbre lingüística no degrada sensores artificialmente. |
| TÁCTICA/S09 | Preparación defensiva, asesoramiento táctico, combate y efectos | COM mantiene canales autorizados; no altera ROE ni resuelve resultados; no usar RT Táctica como reserva COM. |
| Ingeniería | Estado técnico, diagnóstico, reparación, instalación y certificación | COM informa anomalía y comprueba utilidad de enlace bajo estado real; no repara ni inventa disponibilidad. |
| OPS/GDO | Recursos, energía, coordinación general y logística/megahangar | COM solicita y facilita comunicaciones; no asigna energía, tráfico, carga o plaza por abrir canal. |
| CONN/Mando vuelo | Navegación, control de vuelo, autorizaciones de tráfico en su ámbito | COM transmite autorizaciones reales, no pilota ni concede aterrizaje por mensaje; cobertura cruzada solo habilitada. |
| Seguridad/S18/LEG/S22 | Protección interior, acceso, investigación y autoridad normativa/judicial | COM reporta anomalías, conserva confidencialidad y evidencia autorizada; no detiene, investiga o sanciona por su cargo. |
| MANDO/CO | Decisiones, órdenes, criticidad, diplomacia y respuesta a emergencia | COM asesora, opera canal y ejecuta alcance autorizado; no crea permiso por recepción, cargo o alerta. |
| Medicina | Aptitud y urgencia clínica | COM transmite avisos autorizados, no diagnósticos; privacidad. |
| PED/Marines | Mandos y tareas propios, despliegue por autoridad competente | Enlace legítimo con Defiant/unidad; no dirección orgánica ni censo, no reserva ordinaria. |

## 6. Actividad profesional autónoma de NPC

La guardia recibe enlaces activos, órdenes, restricciones, calidad y transmisiones pendientes, acepta transferencia y revisa estado disponible. En jornada tranquila supervisa novedades y atiende solicitudes legítimas, deja transcurrir tiempo sin crear conversaciones de relleno; el sistema existente puede cursar comunicaciones rutinarias automáticamente. Ante solicitud de enlace identifica destino/ambigüedad, consulta capacidad y permisos, intenta conexión, informa respuesta/negativa/retraso real y transfiere al interlocutor autorizado; no fuerza aceptación. Ante mensaje incierto, separa origen probable, autenticidad y traducción, solicita aclaración/apoyo según autorización, transmite solo lo permitido y conserva pendiente. Ante socorro, prioriza informe al mando, incluso sin jugador, no decide rescate. Al cierre entrega estado conocido, enlaces, autorizaciones/revocaciones, limitaciones, cola, tareas y plazos, receptor acepta. No exigir presencia constante delante de pantalla en estación liberable; tránsito y ubicación reales, no desaparición visible ni teletransporte.

Jefe revisa preparación, cualificaciones, incidencias de continuidad y carga; planifica agendas y formación, coordina peticiones y evalúa evidencias F11; no opera como segundo titular, no supervisión física 24/7. Los tres ayudantes divisionales ING-07 pueden prestar apoyo compatible con su agenda y competencia, no 120h gratuitas de COM. Si un NPC trabaja fuera de cámara, misma lógica/estado/autoridad y consecuencias Core, HOST/UE proyectan según relevancia, S02/visualización audiovisual presentan canal/contenido autorizado. IA interlocutora solo con comunicación y conocimiento habilitados. No generar hechos por cámara, idioma de interfaz o necesidad dramática. No diseño de animaciones, rutas, nuevos eventos ni implementación.

## 7. Agenda inicial, formación y censo

Fixture 42 días: seis titulares existentes, D1 lunes08, A08–16, B16–00, G00–08 civil siguiente, patrón 3×3 seis fases. 126 guardias,21 por titular (7 por franja),168h cada uno/1008h nominales, descanso nominal cíclico mínimo24h; no acredita fronteras, pausas o competencia efectiva. Agenda jefe 5×8 hipotética 240h/42 días (30 jornadas), fuera de rotación y sin reserva; carga ilustrativa semanal 8h preparación/revisión, 6h agenda/cualificaciones, 6h coordinación/división, 4h incidencias/seguimiento, 3h evaluación/formación =27h. Con 55min propios diarios hipotéticos quedan35h25 netas; saldo8h25; +10h de pico: **27+10=37h, déficit1h35**. No dato medido ni norma de descanso; no sumar cargas anteriores/mentoría repetida. A1: guardia crítica concurrente bloquea dirección, y turnos saliente/libre no son tiempo institucional gratuito. A2: agenda propia separa tareas, no prueba suficiencia de jefe ni servicio. COM-05/06 revisan demanda, interinidad, ayudante y reserva solo si necesario. No nuevos puestos de traducción, seguridad de enlace, técnicos, operadores subespaciales, instructor o adjunto en COM-01.

Uniforme reglamentario Operaciones mostaza, PIP por grado real. Formación profesional reutiliza OPR (recursos/coordinación/misión), PUESTO_05, F11, mentoría y S14; práctica ficticia de continuidad, interpretación, comunicación, permisos y emergencias, no nueva Academia ni licencia automática. Fixture inicial para siete plazas propuestas: una actividad4h/persona =28h aprendizaje, con tránsito ilustrativo0,5h/persona=31,5h agenda. Agrupación hipotética de hasta6: mínimo teórico2 sesiones, 9h sala (4+0,5 cada),10h instructor (5 por sesión); no agenda demostrada, no asumir aforo, instructor ni horas obligatorias. Titular solo forma si origen puede liberarse válidamente o se cubre; jefe necesita agenda propia, mentor no doble tarea. Si cambios de plantilla, recalcular una sola vez. Holocubierta real compartida con otros usos, interrupción y evidencia persistentes; no mutar estado operativo por simulación. Global al cierre S05. Inventario histórico no acredita centro de comunicaciones independiente; COM-05 evaluará puente y espacios disponibles antes de proponer instalación.

| Censo | Aprobado | Propuesto A2 |
|---|---:|---:|
| Titulares BR-Tn-05 (ya en puente) |6|6|
| Jefe propio |0|1|
| Total COM identificado |6|7|
| Unión parcial Enterprise |1053|1054|

Comprobación de cinco CSV publicados: 66+348+151+484+22=1071 filas, 18 coincidencias exactas,1053 únicas. Las seis BR-Tn-05 se conservan literalmente; rango mínimo A, sin modificar rango personal ni nombres. A2 +1 neta; ningún CSV nuevo en COM-01, export final COM-07 conforme 18 campos, seis compartidas, restantes plazas únicamente ratificadas. No modificar web ni censos previos. PED excluido. No cifra final del buque.

## 8. Dictamen solicitado y pendientes

Ratificar hoja de ruta COM-01–07 y A2 +1 jefe T mínimo, 7 COM/1054 parciales condicionadas; conservar 1053 y seis COM ratificados hasta decisión. [Anexo](./COM-01_ANEXO_AUTORIDAD_CENSO_Y_CASOS.md) reproduce censo, agenda y 30 casos con 14 oráculos futuros NOT_RUN. Pendientes: identificación técnica de jefatura/cualificación, habilitaciones, cobertura plena, pausas/frontera/tránsito, automatismos realmente disponibles, demanda y simultaneidad, agenda y relevo, medios y formación, QA e integración global S05. No certificar suficiencia ni garantizar disponibilidad por rango. CoreRPG autoritativo, HOST/UE proyección, sin contratos/runtime. COM-02 no iniciado, requiere dictamen y autorización.


### Ratificación formal COM-01 — 13/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671628811). **COM-01 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; hoja de ruta COM-01–07 ratificada.** HEAD auditado `8da3d4c4a6b40101998aa5eb28b6a69906492c8c` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49101162214)). A2 exclusivamente: +1 jefe Comunicaciones, teniente mínimo, Operaciones/Comunicaciones, SG agenda propia, titular por asignar; grado superior elegible. `communications_officer` existente es perfil profesional; conciliación técnica del cargo/competencias y permisos pendiente, sin inventar ID runtime. Interinidad desde T con competencia, nombramiento y origen protegido; si no hay candidato válido, escalado divisional. Se conservan seis BR-Tn-05, mínimo alférez y cualificación vigente, R3×3; CONN complementaria no universal, suplencia real requiere habilitación y origen cubierto; criticidad variable, liberación breve solo autorizada, SENSORES técnico condicionado sin duplicar Táctica. **7 plazas COM identificadas, incremento neto +1, unión parcial ratificada 1054=1053+1**, Táctica22 y cinco CSV previos intactos. Verificación independiente:1071 filas−18 compartidas exactas=1053; seis COM ya en puente;126 guardias,21/titular,7/franja,1008h y descanso nominal mínimo24h; agenda jefe hipotética27h/sem frente35h25 netas, pico37h déficit1h35. Ratificadas competencias, autonomía NPC, privacidad, traducción e incertidumbre, enlaces y recepción efectiva, separación autoridad/contenido, DEC-0021, vestuario mostaza, formación lógica y CSV final COM-07. Fixture inicial7×4h,31,5h agenda, mínimo teórico2 sesiones/9h sala/10h mentor, no agenda aprobada. Sin reserva, adjunto, instructor ni centro anticipados; COM-02–06 justifican necesidades. 30 casos y14 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. COM-02 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni otros sistemas/portal.
