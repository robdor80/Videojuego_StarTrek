# CIE-06 — Anexo B: escenarios de suficiencia, ausencias, recursos y QA

[Expediente](./CIE-06_AUDITORIA_INTEGRAL_SUFICIENCIA_CIENTIFICA.md) | [Cuadrante](./CIE-06_ANEXO_CUADRANTE_OPTIMIZADO_Y_FORMACION.md) | No demanda medida, tasas, SLA, certificación N-1/N-2 ni implementación.

## 1. Barridos aritméticos reproducibles

CIE-02 por perfil y franja: SG neto425, pausas titular crítico83, apoyo ordinario RS160/200/100 y RCI180/220/120, punta doble; titular ausente exige538+apoyo (480+10 frontera+48 transferencias/tránsito), no sumar83 otra vez. Testigo relevo de dos SG CIE-02 permanece válido sólo con llegada previa, competencia, medio y ventanas; carencia desde pérdida súbita hasta transferencia. No confundir apoyo diferible con atención crítica. En pérdida simultánea SG usar q−1 o q−2, no tomar otro perfil sin habilitación. Inyecciones independientes por 252 perfil-guardias (no frecuencia ni todas simultáneas), contador de déficit si capacidad neta menor que demanda.

| Inyección | Casos | Déficits aritméticos |
|---|---:|---:|
|Normal, titular presente|252|0|
|Pérdida de un SG, titular presente|252|0|
|Titular ausente, reservas nominales|252|0|
|Pérdida de dos SG, titular presente|252|216|
|Titular y un SG ausentes|252|216|
|Punta doble con titular presente|252|0|
|Punta doble y titular ausente|252|144|

En guardia con 2 SG y pérdida titular+SG queda425, frente538 sólo estación/transferencia déficit113 (mínimo55 frente480); ordinario B RCI758−425=333, RS738−425=313. Déficit crítico no se resuelve aplazando ciencia. Dos SG perdidos con titular presente: si estación crítica, no cobertura de pausas; si liberable, automatización autorizada sólo por contexto y competencia, no sustitución garantizada. Dos titulares ausentes en perfiles distintos, ambos necesitan2 SG cada uno, cuatro distintos; no prometer N-2. Pérdida de dos titulares de mismo perfil en turnos distintos, no sumar como misma estación, reconstruir cada guardia.

Especialistas: 415min neto; carga de equipo A260/B230, punta480/440. 420 equipo-franjas A/B, 240 de1 y180 de2,210 Gamma sin especialista. 
| Inyección | Déficit /420 |
|---|---:|
|Normal|0|
|Pérdida uno|240|
|Pérdida de hasta dos programados (retirar todos si sólo1)|420|
|Punta|240|
|Punta y pérdida uno|420|

Competencia exacta puede faltar aunque saldo aritmético positivo; 14 jornadas de T por equipo requerirían más de un T, no objetivo aprobado. Caso punta sostenida durante siete días: por cada equipo, 8 franjas de1 (4 por franja) generan 4×65+4×25=360min no atendidos si toda carga no diferible; 36h en seis semanas por equipo bajo inyección continua, no predicción ni cola acumulable automáticamente. Si tareas tienen plazo posterior legítimo, usar ventanas con2, reordenar antes de vencimiento y mantener origen; si no, declarar déficit. Operativos en punta con titular ausente y dos SG: déficit A RS8/RCI48, B RS88/RCI128, G caben aritméticamente; ejemplo pérdida persistente de titular + SG durante tres B con sólo uno disponible: RCI 978−425=553min por guardia,1659min total hipotético, incluye carencia crítica; no compensar por promedio ni prolongar jornada. No forzar que toda punta sea no diferible.

## 2. Permisos/vacaciones, casos D8–14 inclusivos

Se retira cada plaza de forma independiente en su calendario optimizado, no política anual. Para Gamma se usa día operativo a efectos de testigo; vacaciones civiles reales requieren cortar a frontera legítima y revalidar. Se cuentan sólo jornadas que habría trabajado; columna déficit ordinario de equipo/perfil con baja única (jefatura: falta titular, no sustituto acreditado); última sensibilidad: BR+SG, SG+BR o especialista+punta según caso, no se interpreta como tasa ni N-1/N-2.

| Plaza ausente | Jornadas retiradas | Déficit ordinario/ausencia jefatura | Déficit crítico aritmético operativo | Sensibilidad adicional (casos) | Día/franja y candidatos restantes (BR: SG) |
|---|---:|---:|---:|---:|---|
|RS-A1|5|0|0|4|10A:1, 11A:1, 12A:1, 13A:1, 14A:2|
|RCI-G2|5|0|0|4|8G:1, 11G:1, 12G:1, 13G:2, 14G:1|
|AST-3|5|2|0|5|8A:0, 9A:0, 10A:1, 11A:1, 12A:1|
|FIS-1|5|2|0|5|8A:0, 9A:0, 10A:1, 11A:1, 12A:1|
|CIE-J|5|5|0|0|8A:sin jefe, 9A:sin jefe, 10A:sin jefe, 11A:sin jefe, 12A:sin jefe|
|BR-T1-06|4|0|0|3|8B:2, 9G:2, 13A:2, 14B:3|

Cada SG fijo3 por perfil/franja tiene15 jornadas/semana; pérdida de uno deja10, frente14 para2 diarios. Mantener al menos1 nominal con descansos disjuntos; sólo tres días pueden tener2 si todos siete tienen1. Redistribuir descansos de restantes alrededor de baja titular conocida sólo si calendario completo (incl borde y 2 libres, descanso, autoridad) se verifica; si se requieren4 dobles guardias en semana, mínimo1 sin doble aun con redistribución ideal. No se acredita solución universal por «mover turnos». Si falta uno de 2 especialistas de franja, queda5 jornadas/semana para7; mínimo2 sin especialista de equipo por franja si no se replanifica, redistribución no inventa competencia ni cubre toda A/B (tres personas restantes15 jornadas frente14 pero patrón fijo 2+1 deja hueco de dos). Si pérdida de especialidad única, otro equipo/Flota sólo con credencial/agenda real; mantener información y trabajo diferible pendiente. Jefe ausente cinco jornadas: continuidad administrativa por jefe Rama dentro de competencia y elevar déficit técnico a CO, interinidad TC sólo elegible real; no dar cargo por rango mínimo T.

## 3. Pruebas de ventana y recursos

| Contraste | Resultado documental |
|---|---|
|D3 Beta expedición alternativa y trabajo ordinario|CONDICIONADO: tres compañeros nominales con415 frente230, no competencia exacta, revisión T o medios garantizados. No usar actor simultáneo I+D/curso.|
|D3 Beta expediente exige revisión T del equipo expedicionario|DÉFICIT de autoridad/competencia si ningún revisor real disponible; aplazar/elevar, no cambiar resultado.|
|D8 revisión M4/F4, FIS-1 ausente|DÉFICIT de actor/revisor; conservar evidencia y reprogramar, no aprobación por jefe.|
|D38 jefe curso y350min ordinarios|DÉFICIT205; redistribución 55/50/50/50 condicionada a vencimientos, si no, cancelar.|
|Curso BR B con pérdida SG|Hasta583>425,158 déficit; no retirar titular si condición conocida; si súbita, relevo/retorno efectivo y declarar carencia.|
|Curso SG con mentor de reserva restante|125 netos mentor no sustituye plaza; revalidar, usar mentor acreditado externo con origen protegido o posponer.|
|Dos tareas científicas exclusivas 180+240 en ventana240 con1 actor|DÉFICIT180 aunque otra franja tenga saldo; con2 sólo si competencia/medios compatibles.|
|Tránsito aumenta5min por trayecto de tres pausas|+30min en presupuesto; B titular ausente RCI ordinario758+30=788≤850 sólo aritmético; ventana de tránsito puede abrir hueco, revalidar.|
|Cinco solicitudes compatibles para4 terminales|Una pendiente; con uno averiado dos; falta de medio no justifica nuevo científico.|
|Dos ensayos incompatibles y única capacidad aislable|Una espera legítima o deriva, no duplicar instrumental/energía.|
|ING-03 y CIE-04 solicitan banco|Reserva única, prioridad/seguridad reales, si no disponible aplazar M7 sin borrar evidencia.|
|Holocubierta ocupada o mentor no habilitado|No ejecutar ni acreditar curso, replanificar global S05/S14; no sumar ventanas hipotéticas como reserva.|
|Ausencia prolongada con tareas no diferibles|Elevar déficit y alternativas de apoyo o plazas específicas; no llamar libres, no trasladar a otro crítico.|
|Sin tarea legítima ni observación nueva|Descanso, estudio autorizado o espera; no inventar descubrimiento ni avería.|
|Jugador entra/sale de sala o guardado/carga|Misma agenda/identidad/recursos/consecuencias, no LOD causal ni repetir resultado.|

## 4. Alternativas de plantilla comparadas después de optimizar

RS/RCI fijos con 3/4/5 por franja y perfil, descansos L/M,X/J,V/S y añadir D/L,M/X como en CIE-02. 126 guardias, distribución por perfil; 252 inyecciones. Los +6/+12 son incrementos sobre51, no sobre censo previo CIE-02.

| SG por perfil/franja | Delta | Ciencia | Enterprise parcial | q:guardias | Titular+SG ausencia ordinaria déficit | Ídem sólo538 | Titular ausente+punta | Ídem con pérdida SG |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
|3|0|51|1185|2:108 / 3:18|216|216|144|240|
|4|6|57|1191|2:18 / 3:108|36|36|24|180|
|5|12|63|1197|3:54 / 4:72|0|0|0|72|

+6 (57 Ciencia,1191 parcial) cuatro por perfil/franja,20 jornadas/semana<21 para3 diarios; no garantía ante titular+SG en todas guardias. +12 (63 Ciencia,1197) cinco por perfil/franja,25≥21 permite3 diarios; ordinario bajo hipótesis mejora, todavía72/252 punta con pérdida SG. Sólo si Maestro fija requisito de cobertura permanente o evidencia demanda/criticidad sostenida. Rangos y perfiles mismos CIE-02, no contratación genérica. +10 especialistas (61 Ciencia,1195 parcial), tres por equipo/franja con descansos disjuntos L/M,X/J,V/S: dos diarios, cero déficit aritmético punta sin pérdida, con una pérdida la punta sigue fallando cuando queda1, competencia/T/medio no garantizados; no justificar por un testigo. +1 adjunto o instructor no comparado como cobertura universal: resolvería únicamente función y competencia específica si evidencia y autoridad lo justifican, no mezclar con RS/RCI. No techo de población, no ratio inventado. A0 prioritaria; si requisito crítico no negociable no se acredita, solicitar decisión de refuerzo, no declarar aprobado por preferencia del propietario.

## 5. 48 criterios futuros (NOT_RUN)

| Caso | Oráculo |
|---|---|
|01|8 CSV de censo ratificado 1170−24=1146,12 BR y seis ING exactos comprobados.|
|02|51 Ciencia/1185 parcial, +0 propuesta,39 nuevas filas sólo CIE-07.|
|03|42d/51 agendas/1422 jornadas/11376h, descanso nominal 24/16h.|
|04|Tres intercambios de horario completos, no cambio rango/especialidad.|
|05|84/84 A/B con T especialista programado, no T de cada disciplina.|
|06|T por perfil no equivale a cualificación de revisor.|
|07|Interinidad TC real o déficit, no promoción automática.|
|08|SG y R puente intactos, Gamma civil correcto.|
|09|Titulares y reservas reales, no doble asignación.|
|10|Pausas, relevo y entrega efectivos; frontera no gratis.|
|11|Pérdida súbita: hueco hasta transferencia.|
|12|Normal crítico+apoyo, presupuesto y ventanas.|
|13|Baja titular planificada, dos SG y transición válida.|
|14|Baja un SG, titular presente, revalidar criticidad.|
|15|Baja titular+SG: déficit crítico explícito.|
|16|Baja dos SG: no cobertura de pausas ficticia.|
|17|Dos titulares distintos, cuatro reservas independientes.|
|18|Punta sostenida y déficit, cola sólo diferible.|
|19|Vacaciones SG7d, 10 jornadas vs14, replanificar descansos.|
|20|Vacaciones especialista, competencia exacta y hueco.|
|21|Vacaciones jefe, autoridad y continuidad limitadas.|
|22|Sin llamada a libres ni horas extra implícitas.|
|23|16 sesiones/51 alumnos únicos y agenda optimizada.|
|24|BR curso con dos SG restantes, no salida si déficit.|
|25|SG curso y pérdida adicional, suspender según estado.|
|26|Especialista curso y compañero, no sustituir competencia.|
|27|Mentor real, no alumno o reserva imprescindible.|
|28|Jefe curso déficit205 y vencimientos, replanificar.|
|29|72h medio/80h mentor/229h30 alumnos/56h cobertura, no doble cuenta.|
|30|PED/I+D fechas excluidas, global formación pendiente.|
|31|T en curso, revisión técnica válida o aplazada.|
|32|14 pasos I+D y expediente de evidencia intactos.|
|33|Expedición alternativa D3B, perfiles y autoridad reales.|
|34|Expedición retorno tardío, ubicación/agenda real.|
|35|Colisión medio: reserva única y prioridad.|
|36|Avería/aislamiento/energía reducen capacidad.|
|37|Tránsito efectivo y frontera, no teletransporte.|
|38|F06/DEC-0021 y relevos técnicos/plenos intactos.|
|39|Ciencia rutinaria no bloqueada por B06.|
|40|I+D, doble autorización y astillero intactos.|
|41|No descubrimiento/actividad artificial para ocupar personal.|
|42|Vida cotidiana, pausa y descanso compatibles con servicio.|
|43|Comparación +0/+6/+12 operativos y +10 especialistas sin altas automáticas.|
|44|Distinguir medio, competencia, permiso y déficit humano.|
|45|Core autoritativo; persistencia, agenda y recursos sin duplicar.|
|46|HOST/UE proyección, sin LOD causal ni actor duplicado.|
|47|QA no runtime; N-1/N-2 y suficiencia efectiva pendientes.|
|48|Ratificación Maestro, CIE-07/CSV sólo con autorización.|

Ejecución documental: lectura de fuentes y dos CSV de BR/ING, censo global ratificado CIE-05, comprobación 42 filas de cada cuadrante, dos calendarios de51 agendas, barridos perfil/guardia y equipo/franja, permisos testigo, formación ajustada, intervalos I+D/expedición y exclusividad de actor. No pruebas runtime ni de medios/competencia, demanda medida o certificación.
