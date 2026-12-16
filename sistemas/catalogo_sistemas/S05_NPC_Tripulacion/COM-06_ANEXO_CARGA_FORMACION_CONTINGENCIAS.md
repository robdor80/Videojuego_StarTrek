# S05 — COM-06 anexo B: carga humana residual, formación y contingencias

13/12/2026 | [Expediente](./COM-06_AUDITORIA_INTEGRAL_SUFICIENCIA_DIMENSIONAMIENTO.md), [calendario](./COM-06_ANEXO_CUADRANTE_Y_ALTERNATIVAS.md) | base `b01dfbf03fbaf4798faea90a81e8330b8ef102e4`. Hipótesis trazables, no simulación runtime, tasas, objetivos de latencia ni agenda aprobada.

## A. Carga única y sensibilidad

Base COM-04 ratificada: A/B/G110/155/85min por guardia,245h/42 días=126+70+49. No volver a sumar COM-02/03 ni clasificar una acción dos veces. Tráfico automático0min manual por mensaje, no capacidad técnica ilimitada. Supervisión disponible no segunda tarea, espera no intervención, tiempo de otros departamentos no COM. Carga tranquila hipotética15min (COM-02), ordinaria base, puntas e incidencias separadas. Neto415min por jornada (480−45 necesidades−20 preparación/entrega, fixture). 
| Magnitud | A0 | A2 |
|---|---:|---:|
| Horas R nominales |1008|1008|
| Horas SG RT nominales |0|480|
| Horas netas aritméticas R |871,5|871,5|
| Horas netas aritméticas RT |0|415|
| Neto combinado |871,5|1286,5|
| Carga ordinaria hipotética |245|245|
| Neto menos carga (no disponibilidad efectiva) |626,5|1041,5|

No sumar jefe240h nominales. COM-05 anterior7 participantes y28h retirada R se sustituye por testigo9; no añadir sus agendas. Tras formación, R843,5h, RT406h (2×270min retirados), neto1249,5h, saldo1004,5h; **no** contar como libre la atención de RT mientras sustituye ni la ocupación de estación crítica. Si las seis ventanas de cobertura se reservan totalmente para estación sin tarea compatible, descontar 28h de potencial RT adicional (no doble cómputo alumno), saldo976,5h antes de pausas de relevo y otros compromisos. Esto es sensibilidad agregada, no demanda suficiente para toda guardia. Si además se reserva 63min de pausas del titular en cada una de seis sesiones (6,3h), saldo970,2h; no restar esas mismas pausas del R otra vez. No convertir margen en tareas. Frontera adicional10min por126 R =21h y por60 SG =10h si distintos y necesarios, fuera de turno requiere agenda legítima; dentro del neto da405min/jornada, nuevo total1255,5h antes de formación, no descontar doble si incluidos20. Tránsito y entrega reales pendientes; pausas no duración universal.

| Inyección independiente | Resultado si solo titular | Con RT realmente libre y competente |
|---|---|---|
| Tranquila15min / A110 B155 G85 | Cabe aritméticamente415 | No crear actividad por saldo. |
| Punta495 | Déficit80min si no diferible | 495≤830 solo si tareas distribuibles y ventanas viables. |
| Punta465 | Déficit50min | 465≤830 condicionado. |
| Tres guardias465 sin recuperación, sin RT | Cola150min si diferible, si no déficit50 cada | En guardias con RT puede recuperarse si plazo/agenda permiten; no sumar escenarios. |
| Ventana25 con tres tareas20+25+15 | Déficit mínimo35 | Capacidad50, déficit mínimo10; no dividir tarea indivisible ni afirmar solución total. |
| Ventana20 con dos tareas20+20 | Déficit20 | Dos actores distintos, habilitados y disponibles pueden atender, no certificado. |
| Ausencia completa A, sin RT |110 min hipotéticos pendientes/déficit según plazo y criticidad | Sustituto pleno cubre estación nominal, no garantiza relevo de sus pausas. |
| RT ocupado como interino/mentor/curso |No sumar415 | Solo disponibilidad restante demostrada; si no, mismo resultado que sin RT. |

En ventana real y tarea incompatible con supervisión, escalar y registrar déficit aunque agregado positivo. Automatización no suple decisiones reservadas; no trasladar micromanejo al jugador. Demanda/criticidad inciertas; revisar después con evidencia de plazos, horas, conflictos, ausencias, aptitud y recursos, sin fijar tasa artificial.

## B. Formación integrada y testigo

Nueve plazas propuestas:9×4=36h actividad,9×0,5=4,5h tránsito,40,5h agenda. Dos grupos teóricos máximo6 (6+3),9h sala/10h mentor; alternativa conservadora9 individuales40,5h sala/45h mentor, no sumar ambas ni testigo anterior. Holocubierta compartida, ubicación/aforo/programa/permiso/mentor reales sin acreditar; S14/F11 aislamiento REAL/HOLÓGRAFO y evidencia, no licencia automática. Mismos cuatro segmentos COM-05, no añadir curso por relevista más allá de misma formación individual. RT candidatos plenos deben estar habilitados antes de cubrir, formación no crea habilitación. D1 lunes08, Gamma día civil siguiente. Participante y sala ventana100–370, mentor85–385; curso R retiro95–375=280, RT retiro270 si no estaba sustituyendo; mentor distinto de alumno y operador necesario, propio origen protegido. 
| Día | Franja | Alumno | Origen de cobertura nominal |
|---:|---|---|---|
|1|A|T1|R1 RT pleno condicionado|
|14|G|T2|R2 RT pleno condicionado|
|17|A|T3|R2 RT pleno condicionado|
|22|A|T4|R1 RT pleno condicionado|
|29|B|R1|T4 titular permanece; RT no requerido|
|31|G|R2|T3 titular permanece; RT no requerido|
|35|G|T5|R2 RT pleno condicionado|
|38|A|T6|R2 RT pleno condicionado|
|39|A|J|T5 titular permanece; agenda jefe protegida|

JS comprobó nueve alumnos únicos, guardias de los seis titulares y de los dos RT coinciden con el cuadrante, seis sesiones R con RT distinto en A/G, ventanas no solapadas incluyendo mentor, jefe D39 jueves agenda hipotética; no acreditar disponibilidad real ni identidad de mentor. Si RT alumno o mentor fuera necesario en emergencia, posponer o interrumpir conforme estado; no usar libres ni cubrir doble. No SENSORES para280min. Si alumno es titular crítico, no sale hasta transferencia efectiva a RT pleno; si crítico durante sesión, reevaluar cobertura, tránsito/retorno real, déficit si falta candidato.

### Testigo de intervalos en sesión R Alpha (Gamma demanda85 es menor)

Ventanas abstractas minutos0–480, no horarios fisiológicos definitivos, frontera ni tránsito medidos. Alumno R: propios0–20,25–35,55–75,400–415 (65); transferencias22–25,35–38,52–55,75–78,397–400,415–418 (18); liberación95–375 (280 incluye10 transferencia formativa); tareas residuales20–22,38–52,78–95,375–397,418–473 (110); margen7. RT: cobertura22–38,52–78,95–375,397–418 (343=280+63, pausas del titular45+18 transferencias), propios0–20,38–52,78–95,418–432 (65); saldo72. Intervalos propios/transferencia/curso/tareas del titular sin solape; RT cobertura y propios sin solape, JS verificó sumas y orden. Durante cobertura no acreditar otra tarea incompatible del RT. R ocupa estación fuera de sus ventanas de liberación/pausas, excepto frontera pendiente; trabajos residuales en momentos compatibles con estación (hipótesis). Si requieren salir o atención inmediata incompatible, no se acredita solución, redistribuir o diferir según plazo y autoridad. RT preparación, tránsito y entrega supuestos; no dos actores en consola obligatoria ni instante de relevo garantizado. +10 frontera dentro de guardia reduce margen R7 a−3, déficit/replanificación si no se absorbe legítimamente; no contar frontera gratis. Una tarea exclusiva crítica adicional durante curso puede no caber en ninguna ventana aunque RT tenga72min, especialmente si protege estación. No garantía efectiva.

## C. Criterios de elección

A0 conserva automatización y reorganización; A1 tiene un candidato pleno pero cobertura y apoyo desaparecen al ocuparlo toda guardia/interinidad. A2 permite dos agendas independientes, repartir ausencias conocidas y formación sin obligar segunda presencia 24/7; carga ordinaria no justifica más por sí sola. A3 añade30 guardias nominales, A4 añade66 respecto a A2; no hay evidencia de necesidad de esos incrementos, mantener como alternativas si se demuestra déficit relevante persistente. No afirmar óptimo matemático ni suficiencia anual. Dos T mínimos permiten aspirar a interinidad con competencia y nombramiento, no autoridad automática. Jefe 27h/sem vs35h25, curso+mentor nuevos36h30 déficit1h05, pico37h déficit1h35, +40%37h48 déficit2h23. Apoyo divisional real, sin horas gratuitas. Reasignar y preservar pendientes.

## D. 38 casos documentales

| Caso | Inyección abstracta | Criterio de diseño |
|---|---|---|
| C01 | Cinco CSV originales | PASS documental1071−18=1053; jefe1 y +2 condicionales, no duplicar. |
| C02 | 42 días patrón R | PASS calendario126,21/titular,24h descanso. |
| C03 | A2 SG | PASS30 jornadas cada,10/franja,16h mínimo; 60 con RT. |
| C04 | A0 sin RT |126 inyecciones de ausencia crítica sin candidato propio; no tasa. |
| C05 | A1 único RT |96 sin RT nominal; no 24h. |
| C06 | A3 +3 |36 sin RT, no necesidad demostrada de tercero. |
| C07 | A4 espejo |0 sin RT nominal, no N-1 ante pérdida del único apoyo. |
| C08 | 1000 mensajes ordinarios |0min manual por mensaje, no trabajo artificial. |
| C09 | Tranquila15min |No rellenar jornada. |
| C10 | Ordinaria110/155/85 |245h fixture, no tasa. |
| C11 | Punta495 sin RT |Déficit80 o cola legítima. |
| C12 | Punta495 con RT libre |Capacidad830 condicionada a ventanas y competencias. |
| C13 | Tres puntas465 |Cola150 o déficit50 por guardia. |
| C14 | Ventana60/25 |Déficit mínimo35 con1,10 con2. |
| C15 | Ventana40/20 |Déficit20 con1, posible cobertura con2. |
| C16 | D1 A T1 baja |R1 nominal, hueco hasta transferencia real si crítica. |
| C17 | D3 G T1 baja |Sin RT, contingencia MANDO, déficit si crítico. |
| C18 | D1 A T1+R1 incapaces |Sin candidato propio nominal, no garantía N-1. |
| C19 | T1 D1–14 |8 guardias, A2 fijo2 cubiertas nominales; reasignar legítimamente. |
| C20 | T1/T2 D1–14 |16 afectadas, fijo4, espejo temporal ambos condicionado; sin apoyo restante independiente. |
| C21 | Baja inesperada en borde de turno |No teletransporte ni llamada a libre; gestionar hueco. |
| C22 | Permiso/vacaciones/aptitud |Planificar con agenda y política real; no política anual inventada. |
| C23 | Jefe ausente semana1 |R1 interino si nombrado, pierde5 apoyos; R2 mantiene5. |
| C24 | Candidato A a interinidad T |No ascender ni conceder mando por necesidad; escalar. |
| C25 | SENSORES ocupado TAC |No doble actor, no suplencia plena por breve. |
| C26 | COM requerido CONN |Habilitación real y origen protegido, no licencia complementaria. |
| C27 | Crítica durante pausa |Registrar intervalo, cobertura efectiva o contingencia. |
| C28 | +10 frontera |21h R+10h SG si distintos, no doble cómputo. |
| C29 | Nueve alumnos |40,5h agenda,9 sesiones testigo, no agenda aprobada. |
| C30 | Sesión R con RT |Intervalos de B sin solapes, condicionado a compatibilidad/entrega. |
| C31 | RT alumno y titular crítico |Cancelar/reprogramar si requiere reserva no disponible. |
| C32 | Mentor es RT de cobertura |No doble actividad; buscar candidato válido. |
| C33 | Holocubierta ocupada/no instalada |Reprogramar, no instancia ficticia. |
| C34 | Jefe curso+mentoría nueva |Déficit1h05, no autoevaluación. |
| C35 | Relevo/carga partida |Estado y pendientes Core, no reiniciar enlace ni traducción. |
| C36 | Señal de socorro y restricción real |Automatismo avisa, autoridad competente decide; no minijuego. |
| C37 | Ayudante ING-07 ocupado |No reserva COM ni préstamo automático. |
| C38 | Demanda futura persistente diferente |Revisar con Maestro, no techo ni ampliación automática. |

## E. 18 criterios futuros de aceptación — todos NOT_RUN

1. Censo único, seis plazas compartidas exactas, rango real separado del mínimo y CSV COM-07 solo ratificado.
2. Asignación y cualificación plena de RT, jefe/interino nombrado y aptitud, no ID inventado.
3. Cuadrante R/SG, día civil Gamma, descanso y ausencia de solapes.
4. Frontera, preparación, tránsito, pausas y entrega efectiva, no disponibilidad por mero horario.
5. Servicio automático durante ausencia/pausa/relevo, sin micromanejo o interrupción artificial.
6. Criticidad variable y hueco profesional diferenciado del estado técnico.
7. Bajas súbitas, permisos, vacaciones y reasignación conocida sin sumar agendas.
8. Ausencias múltiples, RT indisponible, interinidad y origen protegido, sin N-1/N-2 ficticio.
9. Conflictos SENSORES/TAC/CONN y préstamo legítimo sin duplicar plazas.
10. Carga residual única, evidencia causal, tráfico automático no manual, supervisión no segunda jornada.
11. Ventanas, plazos, cola, puntas y recuperación, no ocultar déficit con agregado.
12. Formación de nueve, sala/mentor/agenda y cobertura real, S14/F11, no licencia automática.
13. Jefatura, mentoría y apoyo ING-07 según disponibilidad sin duplicar.
14. Medios/privacidad/autenticidad/traducción/alertas y competencias COM-01–05 preservadas.
15. NPC autónomos y persistencia, no actividades ficticias; Core autoritativo, HOST/UE proyección.
16. Medición futura de atención efectiva y demanda real, no inventar SLA ni tasas.
17. Comparar alternativas y revisar con Maestro si evidencia cambia, sin techo arbitrario.
18. Dictamen independiente COM-06, después COM-07 y conciliación; no implementación ni avance automático.

Conservar todos los oráculos previos. PASS solo aritmética/calendario/intervalos, casos condicionados o déficit según hipótesis. A2 +2 propuesta, no ratificación propia. Sin suficiencia efectiva, N-1/N-2, implementación, contratos ni otros sistemas.


### Ratificación formal COM-06 — 13/12/2026
[Acta oficial del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672623966). **COM-06 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 6/7 bloques ratificados.** HEAD auditado `6439643ee59a8478a65b79f230fc2b3aeb13be19` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49109920693)). A2 exclusivamente: +2 oficiales polivalentes de relevo pleno y apoyo profesional, ambos teniente mínimo, Operaciones/Comunicaciones, SG5×8 flexible planificado, sin localización permanente, llamada a libres ni horas extra implícitas. Reasignación temporal a patrón R para baja conocida solo con autorización, agenda sustituida y bordes/descansos válidos; no sumar calendarios. **9 plazas COM (6 BR-Tn-05 alférez mínimo ya en puente,1 jefe T agenda propia,2 RT T), 1056 plazas únicas parciales ratificadas**, 3 netas sobre1053 de cinco CSV, intactos1071−18=1053. Táctica22/SEG484/ING348/GDO151/puente48+18 reservas Mando intactos. Se aprueba el rango T por candidatura a interinidad, no nombramiento ni licencia automática; cargo y cualificaciones técnicas pendientes. Servicio automático permanente y funcional, sin manejo técnico ni tareas artificiales; la necesidad es relevo profesional, no volumen de mensajes ni segunda guardia. Auditoría independiente reproducida:42 filas,126 R/1008h,21/titular,7/franja,descanso24h; R1/R2 30 jornadas cada,10/franja,descanso16h nominal cíclico,60 SG/480h,20 por franja. Alternativas +0/+1/+2/+3/+6 cubren0/30/60/90/126 guardias con RT nominal y dejan126/96/66/36/0 sin candidato propio ante titular ausente crítico. A2 66 sin RT no equivale a corte automático ni tasa real; no N-1/N-2. T1 D1–14 ocho guardias, fijo2, espejo21 jornadas en vez de30; T1/T2 16 afectadas fijo4, dos espejos nominalmente cubren16 sin SG restante; validar transición, competencia y presencia. Interino R1 semana1 retira5 SG; R2 conserva5. Carga245h hipotética, neto1286,5h; formación9×4h/40,5h agenda, testigo9 sesiones40,5h sala/45h mentor; nueve alumnos distintos, seis titulares con RT nominal, dos RT y jefe en jornada, sin solapes. Se retiran37h, neto1249,5h/saldo1004,5h antes de cobertura exclusiva; sensibilidad 970,2h tras28h+6,3h de cobertura, no capacidad garantizada. Intervalos R65 propios+18 transferencia+280 liberación+110 tareas=473min, RT343 cobertura+65 propios=408min, sin solapes; frontera +10 puede producir déficit3min R. Preservar déficits de ventana, punta, ausencias, recursos, mentoría y jefatura; 38 casos/18 oráculos NOT_RUN. Sin centro, segunda consola, adjunto, instructor ni especialista nuevo; no suficiencia efectiva ni implementación. COM-07 requiere CSV18 campos, nueve plazas, seis BR literales, tres nuevas ratificadas, unión1056, jerarquía sin ciclos/huérfanos y grados reales separados; no inventar identidades, historial o retratos. COM-07 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.
