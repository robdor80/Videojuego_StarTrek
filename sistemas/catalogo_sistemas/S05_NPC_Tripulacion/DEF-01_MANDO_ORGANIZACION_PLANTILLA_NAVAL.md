# S05 — DEF-01: mando, organización y plantilla naval provisional de la Defiant

**14/12/2026 | Profundidad ALTA | Entrega para dictamen de diseño.** Orden expresa del propietario: iniciar DEF-01 y publicar en PR #288. [PED-01 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7689294868), [hoja de ruta](./HOJA_RUTA_PROYECTO_ESPECIAL_DEFIANT_MARINES.md), base `5bf0f4a55c53a722e01668d9a6aed714ddad748c`. [Anexo de perfiles y cobertura](./DEF-01_ANEXO_PERFILES_DOTACION_Y_COBERTURA.md). **Propuesta B: 38 plazas navales de base embarcable, sin incluir dotación de sala en Enterprise, todavía por determinar DEF-02.** No es mínimo seguro, manifiesto real ni total naval definitivo. 1056 ordinarias intactas, +0; Infantería Estelar separada, sin cifra ni plantilla anticipada. DEF-02 requiere dictamen y autorización.

## 1. Fuentes, decisiones y propósito

| Fuente contrastada | Reutilización |
|---|---|
| [PED-01](./PED-01_MARCO_INSTITUCIONAL_AUTORIDAD_JUGABILIDAD.md), [antecedentes](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md) | Dos comandantes independientes de rango comandante, CO Enterprise reserva despliegue y misión; seis departamentos, sala parte naval, sin cuarta división. |
| [DEC-0017–0019](../../../proyecto/docs/decisions/valhalla_proyecto_defiant_hijos_de_odin_doctrina_2387.md) | Referencia histórica **40 navales y60 Infantería, expresamente no ratificada numéricamente**. No adoptar como plantilla ni sumar a los antiguos 1800/400; prevalecen las decisiones posteriores de censo separado. Apodo Hijos de Odín informal exclusivamente. |
| [Requisitos de tripulación](../../gameplay/ship_operations/crew_requirement_model.json), [manifiesto](../../gameplay/ship_operations/crew_manifest_model.json) | Requerimientos según misión, sistemas, automatización, seguridad y guardias; referencia de clase no es manifiesto, puesto vacante permanece vacante, pasajeros no son tripulación. |
| [Rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json), [asignación](../../gameplay/duty_system/duty_assignment_model.json), [relevo](../../gameplay/duty_system/watch_handoff_model.json) | Reutilizar rangos existentes; cargo, grado, habilitación, asignación, alcance y presencia separados. No inventar IDs técnicos ni adscripción ordinaria. |
| [PUESTO_03](./PUESTO_03_CONN.md), [PUESTO_04](./PUESTO_04_TACTICA.md), [PUESTO_05](./PUESTO_05_COMUNICACIONES.md), [PUESTO_06](./PUESTO_06_SENSORES.md), [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md), [COM-07](./COM-07_CONSOLIDACION_CIERRE_COMUNICACIONES.md) | Referencias de competencias y límites, no copiar mínimos, puestos, reservas o rotación Enterprise. |
| [Orden](../../gameplay/orders/starship_order_contract.json), [misiones](../../gameplay/missions/emergent_mission_from_world_state_contract.json), [autoridad](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), S09/F04/F05 | Orden válida, capacidades, ejecución NPC y consecuencias; CO conserva decisiones reservadas; no motor de combate ni técnicas reales. |
| [Evidencia](../../gameplay/careers/starfleet_service/professional_evidence_model.json), [mentoría](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json), S14/S15/S18/S12, [vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md) | Formación lógica, medios/custodia y permisos, representación, evidencia y carrera. |
| [Defiant 001](../../../assets/naves/starfleet/defiant/defiant_001/metadata.json), [Defiant 002](../../../assets/naves/starfleet/defiant/defiant_002/metadata.json), [distribución D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | Dos referencias inventariadas, taxonomía/escala/licencia/UE5 no verificadas. Recinto exclusivo bajo deflector, 100–110m referencia autoral; no aforo, modelo o instalaciones acreditados. |

Nave NPC especializada, no segunda Enterprise jugable. Debe operar autónomamente dentro de misión válida, con personal persistente preparado para funciones propias, descanso y recuperación. El jugador permanece en Enterprise y recibe voz/informes autorizados sin cámara exterior ni micromanejo. CoreRPG autoritativo en estado, orden, personal, tiempo, competencias, recursos y resultados; HOST/UE proyectan. No crear nueva máquina de estados, catálogo, contrato, motor, puesto runtime ni simulador real. La nomenclatura oficial Infantería Estelar y el apodo no oficial Hijos de Odín permanecen ratificados.

## 2. Organización y autoridad

```text
CO institucional efectivo de Enterprise
 ├─ Comandante de la Defiant (C)
 │   ├─ Mando (incluye continuidad y apoyo sanitario)
 │   ├─ CONN
 │   ├─ Planificación y Control de Misiones
 │   │   ├─ coordinación embarcable
 │   │   └─ sala en Enterprise (DEF-02, efectivos pendientes)
 │   ├─ Ingeniería
 │   ├─ Táctica (incluye sensores)
 │   └─ Comunicaciones
 └─ Comandante de Infantería Estelar (hermano, no subordinado)
```

Solo CO institucional efectivo Enterprise autoriza despliegue/asigna o cambia misión reservada. Comandante Defiant dirige su nave, personal, preparación y ejecución dentro de mandato; no autoriza salida por cuenta propia ni sustituye CO Enterprise. Un segundo al mando naval (propuesto TC mínimo) mantiene continuidad y agenda, candidato de sustitución por designación/aptitud/habilitación; no es jefe PED adicional ni Primer Oficial Enterprise. Tres oficiales de guardia naval propuestos T mínimo con competencia efectiva de mando de guardia en esta nave, no mando institucional automático ni rebaja del requisito de MANDO Enterprise. En ausencia CO naval, candidato legítimo asume ámbito naval conforme F04, sin ascenso permanente ni nuevo mandato; si no hay, registrar déficit y elevar a CO Enterprise según enlace. Sala mantiene responsable local por determinar y no se atribuye al comandante embarcado presencia física doble. Si pérdida de contacto, criterio ratificado PED-01: continuidad solo dentro de mandato vigente y actuación profesional de seguridad/recuperación según atribuciones y límites, no nuevo objetivo ni automatismo universal de aborto/continuación.

## 3. Propuesta de efectivos embarcables

| Departamento | Plazas base | Justificación funcional |
|---|---:|---|
| Mando | 7 | 1 comandante, 1 segundo, 3 guardia, 2 apoyo sanitario; dirección y atención separadas. |
| CONN | 6 | 3 pilotos y 3 oficiales de navegación/apoyo; exclusividad en postura exigente. |
| Planificación y Control de Misiones | 2 | 2 coordinadores embarcables; sala adicional pendiente, no duplicada. |
| Ingeniería | 13 | 1 jefe, 3 oficiales de guardia, 6 técnicos y 3 especialistas; operación frente a reparación y preparación. |
| Táctica | 7 | 1 responsable, 3 oficiales tácticos, 3 de sensores; conocimiento separado de decisión. |
| Comunicaciones | 3 | 3 oficiales polivalentes de supervisión/excepciones; servicio automático sin segunda consola permanente. |
| **Total base** | **38** | **Bolsa naval embarcable provisional, sin sala ni Infantería Estelar.** |

Rangos mínimos propuestos: 1 Comandante; 2 Teniente comandante; 10 Teniente; 22 Alférez; 3 Teniente júnior. Son mínimos de perfiles, no grados personales. Se propone usar escalafón de oficiales ya catalogado como referencia de diseño, sin asumir que todos los técnicos deban ser oficiales en implementación; revisar alternativas de suboficiales/tripulación si se ratifican escalafones y competencias pertinentes, no inventarlos. No seis jefes departamentales obligatorios: coordinación profesional según asignación; Mando, Ingeniería y Táctica tienen perfiles de dirección expresos, CONN/Comunicaciones/Planificación pueden tener responsable designado entre sus miembros si compatible. Jefe médico técnico no se da por creado; médico y asistencia sanitaria dependen administrativamente de Mando naval, con autoridad clínica propia y cooperación Medicina Enterprise, sin séptimo departamento. Su rango no acredita licencia, médico único no garantiza continuidad clínica permanente. Verificar instalaciones, equipos y habilitación en DEF-03; si no bastan, adaptar misión o proponer refuerzo. Dos coordinadores embarcables no son dos operadores de sala ni guardia continua; DEF-02 evalúa si sobran, faltan o se redistribuyen sin contar doble. La cifra 38 procede de funciones y contraste de cobertura, no de tomar 40 histórico como objetivo ni aforo.

## 4. Cometidos, actividad y límites de cada departamento

### Mando
CO y segundo: revisar disponibilidad, preparación, órdenes, decisiones reservadas y seguimiento de misión, agenda, evidencias F11 y coordinación. Oficiales de guardia: aceptar relevo con estado conocido, ordenar tareas de su competencia y escalar conflictos. Sin duplicar puesto de CO ni exigir que permanezca siempre en puente. Apoyo sanitario: prevención y atención clínica de juego, aptitud y derivación según estado, confidencialidad, no inventar curaciones ni sustituir medicina por técnico. Mientras alojada, agenda de preparación, formación y descanso; salud y recursos reales limitan salida. Interinidad no cuenta como cobertura simultánea de otra tarea incompatible.

### CONN
Pilotos habilitados operan navegación autónoma según órdenes y estado real, preparan y verifican disponibilidad y notifican límites. Oficiales de navegación/apoyo contrastan rutas e información permitida, preparan alternativas y seguimiento, no mueven nave por animación. Pueden relevar pilotaje solo con habilitación efectiva, aptitud y asignación; no asumir dualidad automática ni que cada consola física necesita un operador. Navegación no crea permiso de despliegue, misión o acceso. Si falta piloto legítimo en ventana crítica, contingencia conforme mandato, no teletransporte ni Infantería a timón.

### Planificación y Control de Misiones
Dos perfiles embarcables como hipótesis de reparto entre preparación, coordinación, estado conocido, informes y seguimiento de pendientes. Mando toma decisiones, CONN navegación, COM enlace automático, Táctica evalúa sus sistemas, sala coordina desde Enterprise; no duplicar autoría ni estado de misión. Apoyo compatible con descanso y agenda, sin guardia 24h impuesta. No asumir personal o capacidad de sala: DEF-02 estudia responsable local, turnos y recursos, conciliación con estos dos perfiles. Si un coordinador se queda en sala, no se computa embarcado; reasignación explícita y origen protegido. No transmitir datos no conocidos ni narrar resultados prefijados.

### Ingeniería
Jefe organiza preparación, supervisa condiciones, prioridades y solicitudes; guardia dirige atención profesional dentro de habilitación; técnicos operan y mantienen sistemas; especialistas energía, propulsión, auxiliares apoyan tareas que requieran su competencia. No afirmar sistemas particulares instalados (incluido camuflaje), repuestos, capacidad, tiempos de reparación o disponibilidad por nombre. Confirmar con configuración Core y recursos S15. Separar operación continua de trabajo de reparación exclusivo, ausencia de técnico y degradación real. Apoyo de Ingeniería/GDO Enterprise autorizado durante alojamiento o enlace viable, no técnico a distancia por simple petición, no préstamo contado en dos censos. Priorizar reutilización de instalaciones y medios; no construir talleres por simetría. DEF-03 verifica mantenimiento, logística, alojamiento y atención.

### Táctica
Responsable prepara disponibilidad y asesora a Mando, oficiales tácticos supervisan capacidades de juego y ejecutan acciones abstractas autorizadas según S09/Core, sensores identifican y analizan información realmente conocida y notifican incertidumbre (DEC-0021 según condiciones aplicables). Perfiles separados porque analizar una observación y atender otra tarea exclusiva pueden coincidir; no nueva rama de Ciencia ni licencia universal. La función sensora de Defiant no sustituye la de Enterprise; no crear capacidad de detectar por rango, ni armamento/medios de ficción instalados no acreditados. Cualquier relevo exige competencia y origen protegido. No diseñar técnicas de empleo de armas ni tácticas reales.

### Comunicaciones
Servicio automático interno/externo conforme COM-01–07: solicitud, canal, recepción, traducción y seguridad según capacidades y permisos. Tres oficiales como hipótesis de supervisión y atención de excepciones por franjas; no trabajo por mensaje, estación crítica solo cuando autoridad/reglas lo exigen, no consola obligatoria ni segundo centro. Un responsable profesional puede designarse entre ellos sin sumar plaza. Coordinación con sala e interlocutores, no acceso universal a mensajes, no nueva cola ni flujo duplicado. Si falta oficial, servicio ordinario continúa si técnicamente viable; déficit profesional crítico se registra aparte, no corte artificial. Formación cruzada o suplencia desde otro perfil solo con competencia y origen protegido; no apropiarse de COM Enterprise.

## 5. Dimensionamiento y alternativas

[Anexo](./DEF-01_ANEXO_PERFILES_DOTACION_Y_COBERTURA.md) construye testigo documental de tres franjas de8h para **72h de misión hipotética**, no política de guardias ni requisito de misión. En postura alta ocho tareas simultáneas de referencia: mando guardia1, CONN2, Ingeniería3, Táctica/sensores2. Tres grupos de8 =24 personas distintas; 3 COM pueden programarse uno por franja si hace falta atención profesional; 11 restantes (CO/segundo,2 sanitario,2 coordinación,4 Ingeniería,1 táctico) no son reserva universal ni están garantizados despiertos. Postura ordinaria hipotética cuatro funciones críticas (mando, piloto, ingeniería guardia y un técnico según sistemas), otras según demanda; atención clínica y COM no se suponen continuas. En 72h ocho funciones ×72=576h; 24 titulares×24=576h: **sin margen nominal de sustitución en esa postura** antes de pausas/frontera. Descanso nominal16h entre jornadas repetidas, no política anual. COM 3×24=72h si programados; no convertir automatización en trabajo de consola permanente. No extrapolar a misiones largas ni certificar seguridad. DEF-03 estudia rotación, pausas, apoyo, límites de misión, relevo y capacidad habitable; PED-03 auditoría integral.

| Alternativa | Base embarcable, sin sala | Diferencia y límite |
|---|---:|---|
| A compacta |32|Quitar3 navegación/apoyo y3 técnicos; quedan 6 tareas simultáneas en postura alta si se renuncia a apoyo CONN y segundo técnico. Déficit de2 actores/franja si ocho realmente requeridas. No seleccionar sin validar configuración/demanda. |
| **B equilibrada** |**38**|Conserva8 tareas potencialmente simultáneas, atención sanitaria propia limitada y preparación técnica; todavía sin reserva completa para postura alta. Recomendada como base provisional. |
| C reforzada |44|+1 mando de guardia, +1 piloto, +2 técnicos, +1 táctico/sensores (doble competencia real), +1 sanitario. Mayor posibilidad de cobertura, no garantiza relevos de todos los roles ni disponibilidad por franja; no añadir sin prueba. |

La propuesta B no certifica que ocho tareas sean siempre necesarias, que 38 quepan en nave o que 32 sean inviables en toda misión. Si configuración/automatización y evidencia permiten menos, reorganizar antes de ampliar; si misiones prolongadas, bajas, atención médica, reparación concurrente o descanso exigen más, revisar. Los tres diseños excluyen personal sala pendiente de DEF-02; no comparar 38 con total naval histórico de40 como equivalencia. La sala permanece dentro del departamento Planificación y Control de Misiones, no tercer cuerpo; **total naval provisional =38 embarcables + plazas propias de sala que se justifiquen (menos cualquier redistribución, nunca duplicar)**. Censo combinado del juego pendiente.

## 6. Medios, vida cotidiana e integración

Uniforme específico naval UE5 indicado por propietario, no uniforme de Infantería Estelar ni de división ordinaria; inspección pendiente de paquete/licencia, compatibilidad MetaHuman, materiales, insignias, LOD, anclajes y persistencia. PIP por grado real, no mínimo. Recinto exclusivo visitable en casco secundario bajo deflector, eslora100–110m referencia, no megahangar; interior, cama/aforo, enfermería, sala de máquinas, puente, espacios de trabajo y evacuación sujetos a diseño y validación DEF-03. No asumir que metadata de dos assets acredita escala. Cinemática salida/regreso representa transición Core; no efecto de animación ni doble despliegue. Actividad NPC visible alojada: preparación, turnos justificados, mantenimiento, formación S14/F11, descanso, ocio y coordinación; fuera de cámara la misma identidad y agenda, no actor 3D permanente. No fabricar incidencias o tareas para llenar jornada. Entrenamiento no concede competencia automática; evidencia individual, mentor/medio/agenda reales, no efectos de simulación al mundo real. F11/LEG/S22 conservan evaluación y garantías; S18 acceso, S15 equipo, S12 ubicación, COM recepción efectiva, S09 resolución de juego; no nuevo contrato ni motor. Conciliación de cargos técnicos y cualificaciones PED pendiente Dirección Técnica; reutilizar perfiles existentes solo cuando alcance válido. No asignar ID técnico de división ordinaria a PED.

## 7. Entrega y puerta de control

Seis CSV ordinarios leídos:66+348+151+484+22+9=1080 filas−24 compartidas exactas=1056 únicas; intactos. Propuesta de38 plazas base por18 familias de perfiles, no alta ratificada ni CSV, 0 delta ordinario; dos comandantes de PED ya previstos, comandante naval incluido una sola vez, comandante Infantería no incluido. Anexo reproduce recuento y testigo, 28 escenarios y16 criterios futuros NOT_RUN. Pendientes: ratificación de B provisional, perfiles/rangos/adscripción técnica, sala, disponibilidad/competencias/medicina, instalación/aforo, guardias/pausas/transición, autonomía y auditoría PED-03. **DEF-01 ENTREGADA para dictamen; DEF-02 pendiente autorización.** Sin Codex/MSI, runtime, contratos, workflows, portal, fusión ni otros sistemas.
