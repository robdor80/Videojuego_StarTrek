# MDO-02 — Cuadrante, carga y relevos
[Expediente](./MDO-02_CONTROL_PROFESIONAL_VUELO_TRAFICO_MEGAHANGAR.md). Fixture documental, no roster de personas ni política laboral definitiva.
## A. Reconstrucción reproducible 42 días
D1 lunes08:00; Alfa08–16, Beta16–24, Gamma00–08 del día civil siguiente. Seis grupos 3×3 del patrón de puente, T=1+((6−(d−1) mod6+f) mod6), f=0/1/2. CV01 T, CV02/03 TJ por grupo. RV1 libra lunes/martes, RV2 miércoles/jueves, RV3 viernes/sábado civiles; tres por franja SG5×8, domingos coinciden los tres. Gamma aplica día civil siguiente, D42→D43 lunes. Etiquetas sólo documentales, no ID runtime. Rotatorios 24–72h de descanso entre fin/inicio, SG 16–64h, incluida costura cíclica; cada CV21 jornadas, RV30. Celdas T/índices RV/total:
| Día | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|T1/23/5|T2/23/5|T3/23/5|
|2|T6/23/5|T1/23/5|T2/13/5|
|3|T5/13/5|T6/13/5|T1/13/5|
|4|T4/13/5|T5/13/5|T6/12/5|
|5|T3/12/5|T4/12/5|T5/12/5|
|6|T2/12/5|T3/12/5|T4/123/6|
|7|T1/123/6|T2/123/6|T3/23/5|
|8|T6/23/5|T1/23/5|T2/23/5|
|9|T5/23/5|T6/23/5|T1/13/5|
|10|T4/13/5|T5/13/5|T6/13/5|
|11|T3/13/5|T4/13/5|T5/12/5|
|12|T2/12/5|T3/12/5|T4/12/5|
|13|T1/12/5|T2/12/5|T3/123/6|
|14|T6/123/6|T1/123/6|T2/23/5|
|15|T5/23/5|T6/23/5|T1/23/5|
|16|T4/23/5|T5/23/5|T6/13/5|
|17|T3/13/5|T4/13/5|T5/13/5|
|18|T2/13/5|T3/13/5|T4/12/5|
|19|T1/12/5|T2/12/5|T3/12/5|
|20|T6/12/5|T1/12/5|T2/123/6|
|21|T5/123/6|T6/123/6|T1/23/5|
|22|T4/23/5|T5/23/5|T6/23/5|
|23|T3/23/5|T4/23/5|T5/13/5|
|24|T2/13/5|T3/13/5|T4/13/5|
|25|T1/13/5|T2/13/5|T3/12/5|
|26|T6/12/5|T1/12/5|T2/12/5|
|27|T5/12/5|T6/12/5|T1/123/6|
|28|T4/123/6|T5/123/6|T6/23/5|
|29|T3/23/5|T4/23/5|T5/23/5|
|30|T2/23/5|T3/23/5|T4/13/5|
|31|T1/13/5|T2/13/5|T3/13/5|
|32|T6/13/5|T1/13/5|T2/12/5|
|33|T5/12/5|T6/12/5|T1/12/5|
|34|T4/12/5|T5/12/5|T6/123/6|
|35|T3/123/6|T4/123/6|T5/23/5|
|36|T2/23/5|T3/23/5|T4/23/5|
|37|T1/23/5|T2/23/5|T3/13/5|
|38|T6/13/5|T1/13/5|T2/13/5|
|39|T5/13/5|T6/13/5|T1/12/5|
|40|T4/12/5|T5/12/5|T6/12/5|
|41|T3/12/5|T4/12/5|T5/123/6|
|42|T2/123/6|T3/123/6|T4/23/5|
Enumeración JS verificada de126 celdas,27 agendas únicas,18×21+9×30=648 jornadas,5184h (3024 R+2160 SG),108 celdas de5 y18 de6;3–4 T y2 TJ nominales cada guardia. MDO-01 fixture33/882/7056h +27/648/5184h=60/1530/12240h. Dos funciones críticas continuas 126×2×8=2016h de atención, no utilización certificada de activos. No sumar JCV ni RC.
## B. Comparación de alternativas y justificación marginal
A1: 12 R,252 jornadas/2016h,2 personas, un T; cero margen de pausa si dos roles. A2:18 R,378/3024h,3 personas, único T; cualquier pausa/ausencia CV01 exige director externo no acreditado. B:18 R+6 SG,558/4464h; RV1 libra martes/miércoles, RV2 jueves/viernes por civil; 72 celdas de4 con2 T,54 de5 con3 T. En las72 de4, una pérdida T deja3 actores y único T, sin relevo de dirección en pausas. C:27,648/5184h; 108 de5 con3 T,18 de6 con4 T. Después de cualquier pérdida individual de agenda conserva4–5 actores y al menos2 T en todas126 celdas, bajo competencia/aptitud/presencia nominal. Incremento C frente B:3 plazas,90 jornadas/720h por42d, elimina el hueco nominal de relevo de dirección por una baja única. No implica disponibilidad efectiva N-1 ni N-2, ni obligación de ocupar todos los puestos. C es preferible por función crítica continua, no por una cifra estética ni demanda ficticia.
## C. Carga, pausas, ventanas y frontera
Cada agenda testigo480min menos45 pausas y20 preparación/reporte=415 disponibles; tránsito/entrega adicionales descuentan. 960min/celda para dos funciones críticas atendidas por personas distintas, incluida vigilancia aunque no haya maniobra. No contar trabajo ya incluido en control activo una segunda vez. Tercera función y apoyos sólo en ventanas libres de responsabilidad crítica. Holgura aritmética2 personas−130,3 +285,4 +700,5 +1115,6 +1530min antes de tránsito/relevo adicional. Dos no sostienen pausas indefinidamente, tres con único T no resuelven pausa de dirección. Pausas testigo3×15min por actor, escalonadas, RV T releva CV01, CV03/RV a CV02; durante pausa CV03 se difiere tarea no crítica; preparación20 por actor escalonada. No abandonar roles críticos para curso o tránsito.
Ventana ordinaria testigo60min: CV01 y CV02 permanecen críticos; CV03 registra plan20, verifica restricciones15, coordina relevo10; RV1 atiende transferencia adicional15 y revisión20; RV2 disponible para relevo dirección/apoyo, si elegibles y medios presentes. Ventana pico: tres tareas adicionales indivisibles40/35/30 simultáneas durante40min, con4 sólo dos actores fuera de roles críticos: no caben pese a105<700; con5 podrían caber si tres medios compatibles y competencias válidas; si un actor está en pausa no asumir disponibilidad. Emergencia prolongada: dos críticos+dos tareas exclusivas150min coincidentes; con3 no caben, diferir ordinarias.
| Trabajo adicional min-persona (no solapado con dos roles) | Tranquilo | Ordinario | Punta | Contingencia prolongada |
|---|---:|---:|---:|---:|
| Preparación próxima y revisión de planes fuera de vigilancia |45|120|180|90|
| Control de sector adicional cuando habilitado |0|120|300|300|
| Coordinación recuperación/transferencia adicional |20|60|180|300|
| Registro, revisión incidentes y preparación fuera de roles críticos |40|80|120|150|
| Total |105|380|780|840|
| Saldo con6 (1530) |1425|1150|750|690|
| Saldo con5 (1115) |1010|735|335|275|
| Saldo con4 (700) |595|320|−80|−140|
| Saldo con3 (285) |180|−95|−495|−555|
Tranquilo puede caber con3 (si T); ordinario nominal con4–6 en agregado, no garantía temporal. Punta/contingencia con4 déficit aun agregado; con5/6 condicionado a ventanas, medios, competencia, pausas y tránsito. Duraciones hipotéticas, no SLA, medición de flujo, tasa de vuelos ni aforo. Demandas ordinarias diferibles con cola explícita y efecto sobre misiones. Frontera: dos traspasos hipotéticos10min×2×126=42h-persona adicionales si exigen extensión fuera de jornada; no incluidos en5184h ni presume solape automático. Probar cobertura entrante, transferencia segura, pausas/tránsito; si no hay relevista disponible, limitar nuevas maniobras y elevar déficit, no retener saliente indefinidamente. Descansos no se degradan sin autorización y registro.
## D. Ausencias concretas y sensibilidad
- RV-A1 ausente D8–14: 10A, 11A, 12A, 13A, 14A (5 jornadas); 4 celdas quedan4 y 1 queda5; al menos2 T en todas, una baja no elimina relevo nominal. Punta con4 déficit80/contingencia140. La ausencia no crea sustituto.
- CV01 de T1 baja los42d de fixture: 21 guardias afectadas; 18 quedan4 y dos T; 3 quedan5 y tres T. En todas, director RV y otro T nominal para pausas; si coinciden dos bajas T en guardia de5, queda único T, sin relevo ordinario. Tres bajas T pueden dejar cero T en guardia de5; no nuevas maniobras.
- D1A T1 con RV-A2/A3 (5): falta CV01, RV-A2 dirige, RV-A3 puede relevar; quedan4 y dos T. Si falta también RV-A3 quedan3 y único T, no relevo de dirección ordinario. D1A pérdida CV02: CV03 releva, RV-A2/A3 mantienen relevo dirección si disponibles; quedan4, carga ordinaria hipotética margen320. D7A T1 con tres RV (6): dos bajas TJ dejan4 T, dos roles posibles si competencia vigente, no punta plena. D1A tres bajas T dejan2 TJ sin director: no nuevas maniobras, sin compensar mediante media semanal.
- D7A curso testigo RV-A1 270min (curso+traslado300): seis programados, cinco presentes durante ventana; RV-A2/A3 conservan relevo de dirección si no otra incidencia. D1A curso CV01 y otro T a la vez deja un único T, sin relevo de dirección; bloquear coincidencia. Formación CV02/03 escalonada, no mentor y alumno simultáneos en posiciones críticas; mentor/medio no acreditados, MDO-04/05.
- Emergencia D1A con un TJ ausente y tráfico simultáneo, un director y un controlador críticos, dos actores adicionales nominales; dos tareas adicionales simultáneas podrían caber sólo si elegibles y no pausas; punta/contingencia deficitarias en agregado con4. Si otra baja reduce a3, dos tareas no caben; diferir ordinarias, pedir apoyo específico, no usar RC/CONN ni H01. D7A emergencia con seis sólo condicionada a recursos y ventanas. Vacaciones, aptitud, baja, pausa, tránsito, curso y medios pueden coincidir; no reserva de libre o saliente.
## E. Dictamen documental
PASS: aritmética y cuadrante, comparación de dotaciones. CONDICIONADO: dos roles nominales 24h, conservación de dos T tras pérdida individual de agenda, pausas y relevos; N-1 de presencia/roles sólo nominal y supuesto, no suficiencia efectiva. Dos pérdidas T, picos/contingencia con4 y fronteras dejan déficits explícitos; validar MDO-04/05 (credenciales, demanda, puestos/medios, rutas, carga, coordinación GDO/CONN, curso y tránsito). No N-1/N-2 efectivo, tiempos, aforo ni implementación certificados.
