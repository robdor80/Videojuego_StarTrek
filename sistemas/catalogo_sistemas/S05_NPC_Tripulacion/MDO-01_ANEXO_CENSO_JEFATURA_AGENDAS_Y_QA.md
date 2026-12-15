# MDO-01 — Anexo: censo, alternativas de jefatura, agendas y QA
[Expediente](./MDO-01_ORGANIZACION_JEFATURA_INSTITUCIONAL_MANDO.md) | Diseño documental.
## 1. Censo y conciliación de identidades
Diez CSV re-leídos:1267 filas,36 coincidencias exactas,1231 únicas, Mando30/Operaciones1014/Ciencias97/PED90. 30 filas Mando intactas, 15 TC y15 A mínimos. Riker/Data no figuran en esas filas ni en las demás por nombre; portal real registra personId riker/data y roles institucionales fuera del censo; Brixon en clave JEFE. Propuesta de etiquetas de exportación, sujetas a MDO-06 y no runtime:
| Plaza propuesta | Cargo | Rango mínimo/referencia | Titular inicial de diseño | Vínculo de portal existente | Dependencia |
|---|---|---|---|---|---|
| MDO-CO | Capitán de Enterprise | Capitán ordinario; excepción Riker | William T. Riker, Vicealmirante | personId riker, cargo-capitan | Flota/nombramiento competente |
| MDO-XO | Primer Oficial y Jefe Rama/departamento Mando | Comandante mínimo | Data, Comandante | personId data, cargo-primer-oficial, alias-data | MDO-CO |
| MDO-JCV | Jefe de Control de Vuelo y Navegación | Teniente comandante mínimo | Por asignar | Sin identidad existente confirmada | MDO-XO |
No crear segunda persona por CSV. Brixon (personId brixon, JEFE, cargo-segundo-oficial) una sola plaza Seguridad y dos vistas. Mando15 TC+15 A previos, JCV1 TC, XO1 C mínimo, CO1 referencia Capitán con Vicealmirante designado; total33, no confundir referencia de grado y grado real. Propuesta jerárquica de futura exportación: 15 MANDO/ RM bajo XO y15 CONN/RC bajo JCV, CO raíz institucional, XO bajo CO, JCV bajo XO, conservar filas BR literales mediante equivalencia orgánica si procede, no duplicar persona. Reconciliar otros enlaces CO de PED/Medicina/Seguridad por orden y equivalencia, no modificar CSV ratificados sin autorización. Portal fuera alcance. 
## 2. Agendas y reservas existentes
D1 lunes08, A/B/G, Gamma civil siguiente, 12 rotatorios y18 SG fijos desde CSV, cuadrante Puente fuente. Celda turno/RM índices/RC índices/jefaturas testigo (CO/XO/JCV A L–V). Los tres superiores tienen agenda propia real, fixture sólo para cálculo, no imponer jornada fija ni disponibilidad permanente. 
| Día | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|1/23/23/3|2/23/23/0|3/23/23/0|
|2|6/23/23/3|1/23/23/0|2/13/13/0|
|3|5/13/13/3|6/13/13/0|1/13/13/0|
|4|4/13/13/3|5/13/13/0|6/12/12/0|
|5|3/12/12/3|4/12/12/0|5/12/12/0|
|6|2/12/12/0|3/12/12/0|4/123/123/0|
|7|1/123/123/0|2/123/123/0|3/23/23/0|
|8|6/23/23/3|1/23/23/0|2/23/23/0|
|9|5/23/23/3|6/23/23/0|1/13/13/0|
|10|4/13/13/3|5/13/13/0|6/13/13/0|
|11|3/13/13/3|4/13/13/0|5/12/12/0|
|12|2/12/12/3|3/12/12/0|4/12/12/0|
|13|1/12/12/0|2/12/12/0|3/123/123/0|
|14|6/123/123/0|1/123/123/0|2/23/23/0|
|15|5/23/23/3|6/23/23/0|1/23/23/0|
|16|4/23/23/3|5/23/23/0|6/13/13/0|
|17|3/13/13/3|4/13/13/0|5/13/13/0|
|18|2/13/13/3|3/13/13/0|4/12/12/0|
|19|1/12/12/3|2/12/12/0|3/12/12/0|
|20|6/12/12/0|1/12/12/0|2/123/123/0|
|21|5/123/123/0|6/123/123/0|1/23/23/0|
|22|4/23/23/3|5/23/23/0|6/23/23/0|
|23|3/23/23/3|4/23/23/0|5/13/13/0|
|24|2/13/13/3|3/13/13/0|4/13/13/0|
|25|1/13/13/3|2/13/13/0|3/12/12/0|
|26|6/12/12/3|1/12/12/0|2/12/12/0|
|27|5/12/12/0|6/12/12/0|1/123/123/0|
|28|4/123/123/0|5/123/123/0|6/23/23/0|
|29|3/23/23/3|4/23/23/0|5/23/23/0|
|30|2/23/23/3|3/23/23/0|4/13/13/0|
|31|1/13/13/3|2/13/13/0|3/13/13/0|
|32|6/13/13/3|1/13/13/0|2/12/12/0|
|33|5/12/12/3|6/12/12/0|1/12/12/0|
|34|4/12/12/0|5/12/12/0|6/123/123/0|
|35|3/123/123/0|4/123/123/0|5/23/23/0|
|36|2/23/23/3|3/23/23/0|4/23/23/0|
|37|1/23/23/3|2/23/23/0|3/13/13/0|
|38|6/13/13/3|1/13/13/0|2/13/13/0|
|39|5/13/13/3|6/13/13/0|1/12/12/0|
|40|4/12/12/3|5/12/12/0|6/12/12/0|
|41|3/12/12/0|4/12/12/0|5/123/123/0|
|42|2/123/123/0|3/123/123/0|4/23/23/0|
Relectura JS de126 celdas, 30 agendas/792 jornadas/6336h previas; propuesta33 agendas/882 jornadas/7056h, tres jefaturas240h cada una. Rotatorios21 jornadas, SG/jefes30, min24h R/16h resto, max72h R/64h fijos. RM y RC 108 guardias de2 candidatos y18 de3 cada perfil. No reserva libre: pausas, competencia, origen, disponibilidad y tránsito. Pérdida titular + una reserva en108 celdas con2 programadas deja sólo una alternativa nominal; tras cubrir titular ninguna otra, no garantía inmediata. Si una reserva se retira permanentemente del rol para jefatura, análisis por persona:
| RC retirado | Guardias de su agenda | Guardias con menos de2 RC tras retirada | Guardias sin RC tras otra pérdida |
|---|---:|---:|---:|
|BR-RC-Alpha-1|30|24|24|
|BR-RC-Alpha-2|30|24|24|
|BR-RC-Alpha-3|30|24|24|
|BR-RC-Beta-1|30|24|24|
|BR-RC-Beta-2|30|24|24|
|BR-RC-Beta-3|30|24|24|
|BR-RC-Gamma-1|30|24|24|
|BR-RC-Gamma-2|30|24|24|
|BR-RC-Gamma-3|30|24|24|
No significa que todas sean aptas para jefatura; TC no demostrado. RM retirada análoga por mismos patrones pero cualificación de mando distinta. Ausencia de una semana D8–14 de RC Alpha1 retira 5 jornadas (10A, 11A, 12A, 13A, 14A); margen cae, nunca llamar libre por rutina. JCV ausente cinco jornadas testigo, sin interino TC acreditado, mantener responsables de tarea y escalar jefatura; si se presta reserva sólo con habilitación, origen protegido y descuento explícito.
## 3. Alternativas de jefatura y cargas testigo
Cada agenda480−45 pausas−20 preparación=415min netos hipotéticos, tránsito adicional resta. Cargas no medidas, no tareas obligatorias, no extrapolar; preparación y actos indivisibles incluidos en ventanas sólo si compatibles. 
| Función de XO | Tranquila | Ordinaria | Punta |
|---|---:|---:|---:|
| Dirección/planificación cotidiana y guardias |50|100|140|
| Coordinación departamentos y prioridades autorizadas |60|100|160|
| Informes, asesoría y comunicación CO |35|65|100|
| Formación/evaluación/disciplinaria dentro de competencia |25|45|70|
| Enlace y seguimiento vuelo (ya incluido) |25|45|65|
| Total |195|355|535|
| Saldo frente415 |220|60|−120|
| Función JCV | Tranquila | Ordinaria | Punta |
|---|---:|---:|---:|
| Agenda/guardias y reservas de vuelo |45|80|120|
| Cualificaciones y revisión profesional |35|65|90|
| Planificación/seguimiento tráfico y vuelos auxiliares |35|80|145|
| Coordinación GDO/ING/CONN y enlace XO |30|45|75|
| Incidencias, informes y preparación |15|20|60|
| Total |160|290|490|
| Saldo frente415 |255|125|−75|
45min de coordinación común ordinaria incluidos en ambos si reunión compartida, dos agendas, una actividad, no añadir de nuevo. Si XO asume todo JCV sin reunión consigo mismo, contraste ordinario355+290−45=600, déficit185. Tranquilo195+160−25=330, cabe en agregado, no prueba de compatibilidad; punta535+490−65=960, déficit545. No reclamar esas cargas como demanda real ni cobertura total. CO agenda propia testigo, sin inferir tareas de Flota/rutina; no usar saldo no medido como reserva. JCV +1 conserva RC/RM, 240h nominales; +2 no justificada. Comparar de nuevo en MDO-05 después de dimensionar tráfico/pilotos. 
Testigo de ventanas ordinarias: reunión XO/JCV 60–105 (45); agenda JCV 105–185 (80), descanso 185–200, cualificaciones 200–265 (65), tránsito y pausa 265–280, planificación 280–360 (80), informes 360–380 (20); 20min preparación0–20, pausas adicionales 40–55, 15+15+15=45; no solapes, JCV290min de trabajo, 125min netos no comprometidos. XO debe poder acudir 60–105; no afirmar empaquetado completo XO ni tiempos reales. Incidente adicional JCV150min no diferible >125 margen por25; dos tareas indivisibles40+50 en ventana60 no caben aun con saldo. Curso270 deja145 frente290, déficit145; mentor300 deja115, déficit175. XO curso270 deja145 frente355, déficit210. Ausencia JCV no resuelta por rango; interino real con tarea previa descontada. Si XO asume CO, no usar dos agendas superpuestas, autoridad no equivale a tiempo. En punta priorizar, diferir sólo si permitido, elevar apoyo legítimo, no auto alta. 
## 4. 32 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|1231 únicas base,36 coincidencias exactas|
|02|Mando30 anteriores intactas|
|03|CO y XO fuera de censo CSV, personId portal existentes|
|04|Vínculo riker/cargo-capitan sin duplicar identidad|
|05|Vínculo data/cargo-primer-oficial/alias-data sin duplicar|
|06|Brixon JEFE una plaza SEG y Segundo Oficial|
|07|M1+3 sólo propuesta33/1234, CSV1231|
|08|CO cargo y rango separados, Riker Vicealmirante|
|09|Valhalla2383 en reconstrucción, no destino efectivo inventado|
|10|Jugador releva una plaza CO, no segundo titular|
|11|Data traslado Mando y grado C, no OPS automático|
|12|XO dirige rama y Mando sin jefe adicional|
|13|Dos departamentos existentes, tres funciones vuelo|
|14|Consejero personal0/1 C mínimo, no clínico ni sucesión|
|15|JCV TC mínimo, perfil y competencia reales|
|16|No nueva consola ni mando por jefatura|
|17|JCV agenda propia, no reserva de controlador/piloto|
|18|15 MANDO y15 CONN intactas y origen protegido|
|19|126 celdas y33 agendas/7056h nominales|
|20|RM/RC 108 de2/18 de3, no excedente libre|
|21|Comparación XO absorbe/RM-RC reasignado/JCV/adjunto|
|22|Ausencias y cursos consumen agenda|
|23|Interino TC habilitado y nombrado, no por grado|
|24|Sucesión CO/XO/Brixon válida y continuidad origen|
|25|OPS segundo guardia no Segundo Oficial|
|26|Autoridad PED exclusiva CO efectivo|
|27|CONN crítico aun automatismo|
|28|GDO/ING/SEG/COM límites, no duplicación|
|29|Core autoridad única, HOST/UE proyección|
|30|Portal preservar expedientes y mapear identidades explícitamente|
|31|Sin suficiencia clínica/operativa, integración ni prueba runtime|
|32|Control Maestro ratifica; MDO-02 sólo autorización posterior|
Ejecución documental: unión de CSV, conciliación con registros portal, reconstrucción de guardias y descansos y comparación de retirada de reservas. Cargas y ventanas hipotéticas; no acreditación de competencias, recursos, nombramientos efectivos, cobertura24h, integración, importador o rendimiento.