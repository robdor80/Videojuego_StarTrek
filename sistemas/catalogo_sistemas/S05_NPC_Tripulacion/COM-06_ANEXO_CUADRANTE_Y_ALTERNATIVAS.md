# S05 — COM-06 anexo A: cuadrante de 42 días y alternativas

13/12/2026 | [Expediente](./COM-06_AUDITORIA_INTEGRAL_SUFICIENCIA_DIMENSIONAMIENTO.md) | base `b01dfbf03fbaf4798faea90a81e8330b8ef102e4`. Fixture reproducido documentalmente; no agenda real ni certificación.

## A. Censo, fórmula y franjas

Cinco CSV fuente con cabecera común18 campos, claves únicas por archivo,18 duplicados literales; 1071−18=1053. Seis BR-Tn-05 existentes, mínimo Alférez Operaciones; jefe1 ratificado sin export,1054. A2 +2 propuestos,1056. No CSV modificado. D1 lunes08, A08–16/B16–00/G00–08 civil siguiente; D42 Gamma acaba lunes D43 08. Titular n=1+mod(f−d+1,6), f=0/1/2, d=1…42; inicio relativo=((d−1)×3+f)×480. Semana w=floor((d−1)/7), día operativo q=mod(d−1,7). R1 SG trabaja q0…4, franja mod(w,3); R2 q2…6, franja mod(w+1,3). A3 contrafactual R3 q0…4, franja mod(w+2,3). A1 solo R1, A0 ninguno, A4 seis relevistas R espejo T1…T6, uno programado cada guardia. Son propuestas de horario planificado, no turno de localización; Gamma se etiqueta por día operativo, revisar día civil al exportar. No forzar que horario de referencia se repita si descanso/transición real no válida.

Cada celda titular/RT propio programado A2; — ningún RT. No cuenta jefe, salientes/libres, SENSORES ni reservas ajenas. 
| D | A | B | G |
|---:|---|---|---|
|1|T1/R1|T2/—|T3/—|
|2|T6/R1|T1/—|T2/—|
|3|T5/R1|T6/R2|T1/—|
|4|T4/R1|T5/R2|T6/—|
|5|T3/R1|T4/R2|T5/—|
|6|T2/—|T3/R2|T4/—|
|7|T1/—|T2/R2|T3/—|
|8|T6/—|T1/R1|T2/—|
|9|T5/—|T6/R1|T1/—|
|10|T4/—|T5/R1|T6/R2|
|11|T3/—|T4/R1|T5/R2|
|12|T2/—|T3/R1|T4/R2|
|13|T1/—|T2/—|T3/R2|
|14|T6/—|T1/—|T2/R2|
|15|T5/—|T6/—|T1/R1|
|16|T4/—|T5/—|T6/R1|
|17|T3/R2|T4/—|T5/R1|
|18|T2/R2|T3/—|T4/R1|
|19|T1/R2|T2/—|T3/R1|
|20|T6/R2|T1/—|T2/—|
|21|T5/R2|T6/—|T1/—|
|22|T4/R1|T5/—|T6/—|
|23|T3/R1|T4/—|T5/—|
|24|T2/R1|T3/R2|T4/—|
|25|T1/R1|T2/R2|T3/—|
|26|T6/R1|T1/R2|T2/—|
|27|T5/—|T6/R2|T1/—|
|28|T4/—|T5/R2|T6/—|
|29|T3/—|T4/R1|T5/—|
|30|T2/—|T3/R1|T4/—|
|31|T1/—|T2/R1|T3/R2|
|32|T6/—|T1/R1|T2/R2|
|33|T5/—|T6/R1|T1/R2|
|34|T4/—|T5/—|T6/R2|
|35|T3/—|T4/—|T5/R2|
|36|T2/—|T3/—|T4/R1|
|37|T1/—|T2/—|T3/R1|
|38|T6/R2|T1/—|T2/R1|
|39|T5/R2|T6/—|T1/R1|
|40|T4/R2|T5/—|T6/R1|
|41|T3/R2|T4/—|T5/—|
|42|T2/R2|T3/—|T4/—|

**Comprobación JS ejecutada:** 42 filas titulares coinciden íntegramente con COM-02;126 guardias,21/titular y7/franja, descanso mínimo cíclico24h, sin solapes. R1/R2/R3 contrafactual:30 jornadas por actor,10 por franja,240h nominales, descanso mínimo16h incluyendo borde cíclico; no dos RT simultáneos en patrón base. A2 60 jornadas SG (20/franja),66 sin RT (22/franja),60 con2 actores nominales incluyendo titular y66 con1. A4 126 con2. Jefe agenda 30 jornadas hipotéticas/240h aparte. R1/R2 no están disponibles en todas las guardias, no inferir presencia en puente de mera agenda. 

## B. Comparación reproducida, inyecciones independientes

En cada guardia se ensaya titular ausente, estación crítica, ningún relevo ajeno válido, RT nominal disponible si programado y plenamente cualificado. Número de guardias con déficit nominal de candidato, no minutos reales de corte ni probabilidad. El servicio automático sigue si viable. Ensayo de pérdida de RT único programado deja sin RT a todas las alternativas con un único apoyo nominal por guardia; no N-1/N-2. 
| Alternativa | Jornadas RT | Con RT A/B/G | Sin RT | T1 cubiertas en42 | T1 cubiertas D1–14 |
|---|---:|---|---:|---:|---:|
|A0 +0|0|0/0/0|126|0/21|0/8|
|A1 +1|30|10/10/10|96|6/21|2/8|
|A2 +2|60|20/20/20|66|9/21|2/8|
|A3 +3|90|30/30/30|36|12/21|3/8|
|A4 +6|126|42/42/42|0|21/21|8/8|

Para dos tareas distintas de20min exclusivas dentro de ventana20, cada guardia con RT plenamente disponible podría cubrir ambas, sin RT déficit20min en esa inyección; para demanda de60min en25, aun con2 actores hay déficit mínimo10min (capacidad50), con1 déficit35; indivisibilidad puede aumentar déficit. No sumar inyecciones como sucesos. Comparación no prueba óptimo de todos los cuadrantes posibles; A3 cubre más, A4 segunda persona nominal permanente, ninguno demuestra necesidad de coste adicional para servicio automático.

## C. Ausencia planificada y conflictos

T1 D1–14: D1A, D2B, D3G, D7A, D8B, D9G, D13A, D14B. T2 D1–14: D1B, D2G, D6A, D7B, D8G, D12A, D13B, D14G. Dos ausencias afectan 16 guardias distintas; con A2 fijo hay 4 con RT y 12 sin. 

Testigo de reasignación autorizada previa: sustituir *todo* calendario R1 de30 SG por patrón T1 de21 R; si T1 ausente D1–14, R1 asignado a su estación en8 guardias afectadas, otras13 de apoyo según necesidad y compatibilidad. R2 conserva30 SG. R1 no trabaja SG además de R, total51 jornadas de los dos (408h nominales), R2 coincide en 3 de las21 guardias de patrón T1, no se afirma disponible. Para dos ausencias, reemplazar también calendario R2 por T2 de21 R, total42 jornadas/336h; en las 16 afectadas existe candidato pleno nominal, pero fuera de ellas apoyo según estado y prioridad, no obligación de segundo asiento. Ambos patrones descanso cíclico24h y sin solapes individuales, comprobados por JS. No obliga a reasignación completa en cada baja: testigo conservador de alternativa posible, no calendario óptimo, se compara con agenda flexible real en su momento. Borde antes/después, política de descansos, permisos, aptitud y mandato requieren validación previa. No prometer que ausencia súbita pueda cubrirse desde inicio. No trabajar saliente/libre. Con A1 asignando único refuerzo a T1 espejo, 8 guardias T2 siguen sin candidato; no asumir que es la única reprogramación posible. Con A2 ambos ocupados no queda SG independiente; durante criticidad, pausas y formación exigen nuevo examen, no certificación de continuidad humana plena.

Semana1 interino R1: retira5 jornadas R1 del apoyo, R2 mantiene5 jornadas programadas B (miércoles–domingo operativos); quedan5/21 guardias con RT nominal vs10/21 base; A1 queda0/21 en esa hipótesis. Jefe no se suma, no interinidad por simple grado. Semana1 D3 Gamma T1 ausente: ningún RT A2, condición de déficit humano si crítica, no interrupción automática por definición. D1 Alpha T1 ausente, R1 programado, posible sustitución plena tras tránsito/aceptación. D1 Alpha R1 incapaz además del titular: déficit aun A2; R2 no programado. Días de Gamma, ausencia prolongada y borde civil explícitos. SENSORES/TAC/CONN y préstamo interdepartamental solo por competencia, permiso y origen protegido; no se incluyen en cifras.

Pendiente de Maestro: A2 +2, 9 COM/1056 parciales. No CSV, contrato ni implementación; COM-07 no iniciada.


### Ratificación formal COM-06 — 13/12/2026
[Acta oficial del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672623966). **COM-06 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 6/7 bloques ratificados.** HEAD auditado `6439643ee59a8478a65b79f230fc2b3aeb13be19` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49109920693)). A2 exclusivamente: +2 oficiales polivalentes de relevo pleno y apoyo profesional, ambos teniente mínimo, Operaciones/Comunicaciones, SG5×8 flexible planificado, sin localización permanente, llamada a libres ni horas extra implícitas. Reasignación temporal a patrón R para baja conocida solo con autorización, agenda sustituida y bordes/descansos válidos; no sumar calendarios. **9 plazas COM (6 BR-Tn-05 alférez mínimo ya en puente,1 jefe T agenda propia,2 RT T), 1056 plazas únicas parciales ratificadas**, 3 netas sobre1053 de cinco CSV, intactos1071−18=1053. Táctica22/SEG484/ING348/GDO151/puente48+18 reservas Mando intactos. Se aprueba el rango T por candidatura a interinidad, no nombramiento ni licencia automática; cargo y cualificaciones técnicas pendientes. Servicio automático permanente y funcional, sin manejo técnico ni tareas artificiales; la necesidad es relevo profesional, no volumen de mensajes ni segunda guardia. Auditoría independiente reproducida:42 filas,126 R/1008h,21/titular,7/franja,descanso24h; R1/R2 30 jornadas cada,10/franja,descanso16h nominal cíclico,60 SG/480h,20 por franja. Alternativas +0/+1/+2/+3/+6 cubren0/30/60/90/126 guardias con RT nominal y dejan126/96/66/36/0 sin candidato propio ante titular ausente crítico. A2 66 sin RT no equivale a corte automático ni tasa real; no N-1/N-2. T1 D1–14 ocho guardias, fijo2, espejo21 jornadas en vez de30; T1/T2 16 afectadas fijo4, dos espejos nominalmente cubren16 sin SG restante; validar transición, competencia y presencia. Interino R1 semana1 retira5 SG; R2 conserva5. Carga245h hipotética, neto1286,5h; formación9×4h/40,5h agenda, testigo9 sesiones40,5h sala/45h mentor; nueve alumnos distintos, seis titulares con RT nominal, dos RT y jefe en jornada, sin solapes. Se retiran37h, neto1249,5h/saldo1004,5h antes de cobertura exclusiva; sensibilidad 970,2h tras28h+6,3h de cobertura, no capacidad garantizada. Intervalos R65 propios+18 transferencia+280 liberación+110 tareas=473min, RT343 cobertura+65 propios=408min, sin solapes; frontera +10 puede producir déficit3min R. Preservar déficits de ventana, punta, ausencias, recursos, mentoría y jefatura; 38 casos/18 oráculos NOT_RUN. Sin centro, segunda consola, adjunto, instructor ni especialista nuevo; no suficiencia efectiva ni implementación. COM-07 requiere CSV18 campos, nueve plazas, seis BR literales, tres nuevas ratificadas, unión1056, jerarquía sin ciclos/huérfanos y grados reales separados; no inventar identidades, historial o retratos. COM-07 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.
