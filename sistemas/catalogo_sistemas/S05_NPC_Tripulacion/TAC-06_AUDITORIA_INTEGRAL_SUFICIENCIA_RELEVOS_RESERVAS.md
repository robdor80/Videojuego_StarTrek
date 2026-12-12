# S05 — TAC-06: auditoría integral de suficiencia, relevos, reservas y dimensionamiento

12/12/2026 | Profundidad MUY ALTA | Entrega para dictamen de Control Maestro, no ratificación propia. Autorización expresa del propietario en conversación. Base fijada a `31cd4a1c46483f40a69b86356481e417c78d6d87`, [ratificación TAC-03/04/05](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7657020351), [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [hoja de ruta](./HOJA_RUTA_TACTICA_TAC01_TAC07.md). Exclusivamente PR #288.

## 1. Dictamen propuesto y delimitación

**A2 recomendada: +6 tenientes de Operaciones, RT de sustitución plena y apoyo compatible, SG 5×8 fijo, dos adicionales por franja Alpha/Beta/Gamma.** No segunda guardia de puente, nueva consola, sala, ayudante ni instructor permanente. 15 RT en total (5 por franja), 3–4 programados. Se conservan 6 R titulares y 1 jefe TC agenda propia. **22 plazas Táctica propuestas: 6 compartidas, 16 fuera de puente, 21 mínimo T y 1 mínimo TC; unión parcial 1053 condicionada.** Censo aprobado hasta dictamen: 16 Táctica, 1047 unión parcial. SEG484, ING348, GDO151, puente48 +18 reservas Mando intactos. PED excluido. No cifra final del buque.

A2 resuelve el déficit estructural de reserva nominal ante ausencia titular y una indisponibilidad de RT (quedan al menos dos RT programados antes de otros compromisos), permite absorber carga ordinaria y preservar segunda respuesta compatible. No asegura presencia inmediata, N-2 ni concurrencia ilimitada. Se propone por necesidad de agenda, no por una frecuencia observada de bajas ni para rellenar consolas.

## 2. Censo, evidencia y competencia

Se han leído directamente los cuatro CSV de #288 en el HEAD fijado y comparado sus claves de plaza y filas repetidas: 66+348+151+484=1049 filas,12 repetidas idénticas,1037 únicas. Los seis BR-T1-04…BR-T6-04 existen una sola vez en la unión de origen, mínimo T, Operaciones/Táctica, R3×3. No duplicar ni modificar sus filas. TAC-01 añade 1 jefe, TAC-02 añade 9 RT. TAC-03–05 +0 ratificados. En A2: 1037+1+9+6=1053. Futura unión con CSV TAC-07: 66+348+151+484+22−18=1053; las 18 coincidencias serían las 12 previas y las seis TÁCTICA. No publicar catálogo nuevo antes de dictamen.

| Perfil | Ratificado | A2 propuesto | Función y requisito |
|---|---:|---:|---|
| BR-Tn-04 | 6 | 6 | Titular T Operaciones, Táctica+Seguridad, guardia rotatoria |
| RT-A/B/G | 9 | 15 | T Operaciones, habilitación plena Táctica+Seguridad, familiarización Valhalla, aptitud y permiso efectivos; suplencia y apoyo diferible |
| chief_tactical_officer | 1 | 1 | TC mínimo, agenda propia, jefatura orgánica; interino T mínimo competente por nombramiento formal |
| Total | 16 | 22 | Seis ya contabilizadas en puente |

Puestos son persistentes; no son personas inventadas ni actores 3D simultáneos. Uniforme Operaciones mostaza, PIP por rango real. SENSORES solo relevo técnico breve habilitado, origen liberado, alcance permitido, no suplente pleno por defecto. Brixon, jefe, personal ING-07, Seguridad, Marines, reservas de otros servicios, salientes y libres no computan como RT disponible. El jefe podría ejercer cobertura excepcional solo con asignación, habilitación, entrega y origen protegido; no se presupone.

## 3. Modelo de disponibilidad y cargas

Reutilizar [TAC-02](./TAC-02_ANEXO_CUADRANTE_RELEVOS_Y_CASOS.md), [TAC-04](./TAC-04_ANEXO_ESCENARIOS_AGENDA_Y_AUTORIDAD.md) y [TAC-05](./TAC-05_ANEXO_FORMACION_AGENDA_Y_CAPACIDAD.md). Carga profesional integrada 260/300/180 min-persona A/B/G, 518h/42 días; sustituye 392h TAC-03, no se suman. 83min de cobertura de pausas titular (35 pausa+18 entrega+30 tránsito) por guardia; 55min propios de cada RT para preparación/pausas; 425min netos hipotéticos. Ausencia titular completa: 480min plaza +10min entrega interna de testigo =490; sustituye los83 de titular presente. Se puede diferir apoyo solo cuando su ventana/autoridad lo permite; distinguir carga crítica de cola y vencimiento. No convertir tiempos de diseño en SLA, disponibilidad médica, permiso o duración universal.

| Estado por guardia (min-persona de RT) | A | B | G |
|---|---:|---:|---:|
| Titular presente, apoyo normal |343|383|263|
| Titular presente, apoyo doble |603|683|443|
| Titular ausente, apoyo normal |750|790|670|
| Titular ausente, apoyo doble |1010|1090|850|
| Titular en curso, 280 de cobertura +83 conservadores + apoyo normal |623|663|543|

Capacidad =425×RT efectivamente liberables, restando ausencias, formación, mentoría, interinidad, tareas no transferibles y ventanas de traslado que no estén ya presupuestadas. No descontar dos veces pausa/traslado incluido. Las ventanas no son fungibles: una desigualdad de horas favorable es necesaria pero no suficiente; comprobar asignación individual, simultaneidad, origen, frontera, entrega y aceptación. Con 1 RT, incluso 480 sin transferencia excede 425 en55. Con dos, testigo TAC-04 cubre 490+300=790≤850, saldo60; si apoyo doble1090, déficit240. Con tres,1090≤1275 saldo185. No afirmar que dos puestos críticos completos puedan cubrirse con dos RT (960>850); no se ha aprobado segundo puesto.

## 4. Calendario y alternativas

[Anexo A](./TAC-06_ANEXO_CUADRANTE_42_DIAS.md) reproduce las 42 filas y 126 guardias de TAC-02, con ampliaciones separadas. [Anexo B](./TAC-06_ANEXO_ESCENARIOS_Y_FORMACION.md) prueba casos, ventanas, formación y jefatura. Cálculo ejecutado con JS: coincidencia con todas las 42 filas previas; sin solape individual, 21 guardias por R y30 por RT, descanso nominal cíclico mínimo R24h/SG16h. Jefe excluido de la capacidad RT.

| Alternativa | RT/franja (totales) | RT programados (guardias) | h RT/42d | Unión cond. | Titular ausente +1 RT no disponible: guardias con déficit crítico | Titular ausente + apoyo doble sin pérdida RT: guardias déficit | Ídem + pérdida 1 RT |
|---|---|---|---:|---:|---:|---:|---:|
| A0 +0 |3 (9)|2:108 / 3:18|2160|1047|108|72|120|
| A1 +3 |4 (12)|2:18 / 3:108|2880|1050|18|12|90|
| A2 +6 |5 (15)|3:54 / 4:72|3600|1053|0|0|36|
| A3 +9 |6 (18)|4:90 / 5:36|4320|1056|0|0|0|

Los conteos son barrido de inyección hipotética de cada condición en cada guardia, no tasa de incidentes, simultaneidad observada ni certificación; se compara capacidad aritmética. Con titular ausente y dos RT perdidos, guardias con déficit crítico (capacidad <480): A0 126, A1 126, A2 54, A3 0. Pico doble +2 RT perdidos:126/126/102/60. Los márgenes a igualdad de capacidad no incluyen costes adicionales no medidos. A2, 450 jornadas RT y126 R =576 jornadas-persona/4608h nominales sin jefe; RT netas3187,5h; nominal +1440h frente A0. Con 240h de agenda hipotética jefe:4848h nominales, no reserva.

**Justificación de mínimos:** tres RT programados por guardia, 21 jornadas RT por franja/semana. Tres integrantes aportan15; cuatro aportan20, insuficientes incluso reorganizando el 5×8 fijo; cinco aportan25 y permiten mínimo tres. Seis aportan30 y permiten mínimo cuatro (28 necesarias). No suponer que un único RT flotante cubra huecos simultáneos A/B/G, ni extender jornada, obligar a libres, reducir pausas o recortar formación. Reorganización y escalonamiento de tareas necesarios incluso en A2; habilitación cruzada solo tras acreditación y protección del origen, no libera automáticamente a SENSORES. Automatización existente reduce tareas repetitivas pero no elimina autoridad humana, asignación, entrega o comprobación de recursos. A1 mejora pero deja 18 guardias con déficit crítico bajo la inyección. A3 añade margen para dos pérdidas de RT, pero no se justifica todavía como obligatorio sin medir si el apoyo doble residual es indivisible/urgente, licencias, rutas o carga recurrente. Reconsiderar A3 u otra organización si se demuestra que A2 no cubre ventanas críticas reales, interinidades prolongadas, picos no diferibles o dos indisponibilidades frecuentes. No limitar plantilla por presupuesto visual.

## 5. Frontera, pausas, ausencias y continuidad

La cobertura nominal no prueba relevo continuo. La plaza titular permanece hasta transferencia aceptada o contingencia legítima; si incapacidad súbita, Core refleja hueco real hasta llegada y habilitación del sustituto, no se inventa actor ni se ordena permanecer a un enfermo. Preparar disponibilidad/localización de relevistas próximos cuando la agenda lo permita, solicitar sustitución con antelación para ausencias previsibles, entregar órdenes vigentes/revocadas, conocimiento autorizado, estado, limitaciones, pendientes y prioridad; confirmar recepción y autoridad. En límite A→B→G→A, las franjas no solapan por diseño. Medir tránsito S12 y transferencia en cada frontera. Un solape universal hipotético de10min adicional sería 21h R y75h RT A2 (450×10/60), no incluidas, no sumar automáticamente al testigo interno490 ni imponérselo a todos. Reprogramar dentro de agenda legítima si viable, verificar cobertura y descanso; si no, elevar necesidad de ajuste. Medir tanto salida/llegada como retorno de pausas y relevo nocturno civil.

Una ausencia titular planificada se cubre con RT plenos por ventanas; conservar descanso propio y margen de segunda respuesta. Vacaciones/licencia, indisponibilidad médica, entrenamiento y tareas concurrentes no son intercambiables ni actor disponible por organigrama. Si falta RT y titular en A2 hay dos RT como mínimo programados después de esa pérdida; pico con dos puede dejar déficit de apoyo, prioridad titular y tareas imprescindibles, aplazar solo lo legítimamente diferible; registrar cola, responsable y límite, escalar al mando. Si dos RT faltan y solo queda uno, déficit mínimo55 antes de entrega/tránsito, no ocultarlo. Sin política anual aprobada no se fija número de días de permiso; escenarios concretos son inyecciones, no turnos obligatorios.

## 6. Jefatura y formación

Agenda jefe TAC-05:27h ordinarias/semana frente35h25 netas hipótesis; curso propio4h30 deja3h55; mentoría adicional5h produce déficit1h05, +40% ordinario produce déficit2h23. Priorizar tareas, diferir administrativas autorizadas, separar evaluación de ejecución y solicitar apoyo compatible divisional sin contabilizarlo, no inventar adjunto. Designar candidatos T de RT con competencia de dirección demostrada y nombramiento, sin cambiar rango o identidad; interinidad por ausencia prolongada con traspaso de autoridad y origen: descontar RT durante la agenda incompatible, recalcular todo el ciclo afectado, no titular simultáneo. Reprogramar formación cuando coincide con interinidad. Si jefatura se vuelve recurrentemente insuficiente pese a medidas, elevar nueva auditoría de dirección; no se propone plaza exclusiva de adjunto.

S14/F11: mantener fixture por persona de4h actividad+30min tránsito,22 participantes en A2 (88h actividad,99h agenda). Cuatro sesiones teóricas de hasta6 implicarían18h sala y20h mentor, no agenda demostrada. Testigo conservador: 12 sesiones (las nueve TAC-05 + tres pares nuevos),54h sala/60h instructor, no sumar ambos escenarios ni reservar capacidad por documento. Mentor, permiso, sala/medio disponible, tránsito y origen efectivos son condiciones, no plaza nueva. Instructor externo al conjunto de participantes/relevos comprometidos en cada sesión, no candidato inventado. Si falta, reprogramar. Lógica offscreen conserva tiempo, evidencia individual y colectiva, interrupción y aprendizaje; no XP/licencia/ascenso automático, no cambia estado operativo. Dimensionamiento global holocubiertas al cierre S05. Centro Táctico de Control apoyo compartido, envolvente histórica 5,71×11,69×3,95m, sin aforo/cubierta/activo/acceso acreditados; no segunda guardia ni nuevo puesto.

## 7. Interfaces y aceptación

CoreRPG mantiene identidad, agenda, competencia, autoridad, ubicación, decisiones, conocimiento y consecuencias; HOST/UE proyectan relevancia/LOD sin duplicar, teletransportar ni perder hechos. S09 resuelve resultados de combate ficticio; S05 no crea motor ni autoridad alternativa. MANDO autoriza; ING confirma estado técnico y repara; GDO recursos, OPS coordinación, Seguridad interior/expedientes y LEG/S22, SENSORES y Ciencias conocimiento conforme DEC-0021, Comunicaciones canales; PED y Marines independientes. No tomar prestada reserva sin permiso, competencia, agenda y origen cubierto; en verificación global S05 cruzar todas las solicitudes concurrentes. Sin nuevos contratos, workflows, runtime, portal, MSI/Codex ni cambios de otros sistemas.

PASS de comprobación documental: CSV base conciliados, calendario y alternativas aritméticas reproducidas, 12 sesiones testigo sin duplicar participantes ni solape de sala en el fixture. CONDICIONADO: disponibilidad efectiva, habilitación/mentor, solape frontera, geometría, capacidad de sala, política anual, demanda real, apoyo simultáneo y agenda jefe; DÉFICIT explícito en casos de anexo B. Todos los oráculos funcionales siguen NOT_RUN. **A2 +6 es propuesta, no ratificada. TAC-07 pendiente de dictamen y autorización específica.** En TAC-07 se requiere CSV de18 campos, seis BR exactas, rango personal e historial solo confirmados, jerarquía, referencias y validación independiente de unión; no iniciar Comunicaciones sin ratificar cierre Táctica.
