# MDO-03 — Cuadrante, misiones y suficiencia
[Expediente](./MDO-03_PILOTOS_OPERACION_NAVES_AUXILIARES.md). Fixture nominal de 42 días, no política anual ni horarios impuestos a personas.
## A. Cálculo reproducible
D1 lunes08, A08–16/B16–24/G00–08 día civil siguiente. T=1+((6−(d−1) mod6+f) mod6) f0/1/2, mismos grupos puente/CV pero personas distintas. Cada T tiene PL01 T y PL02 TJ. PA1 libra lunes/martes, PA2 miércoles/jueves, PA3 viernes/sábado civiles; tres por franja SG5×8, domingos tres; Gamma D42→D43 lunes. Etiquetas documentales. Celdas T/índice PA/total:
| Día | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|T1/23/4|T2/23/4|T3/23/4|
|2|T6/23/4|T1/23/4|T2/13/4|
|3|T5/13/4|T6/13/4|T1/13/4|
|4|T4/13/4|T5/13/4|T6/12/4|
|5|T3/12/4|T4/12/4|T5/12/4|
|6|T2/12/4|T3/12/4|T4/123/5|
|7|T1/123/5|T2/123/5|T3/23/4|
|8|T6/23/4|T1/23/4|T2/23/4|
|9|T5/23/4|T6/23/4|T1/13/4|
|10|T4/13/4|T5/13/4|T6/13/4|
|11|T3/13/4|T4/13/4|T5/12/4|
|12|T2/12/4|T3/12/4|T4/12/4|
|13|T1/12/4|T2/12/4|T3/123/5|
|14|T6/123/5|T1/123/5|T2/23/4|
|15|T5/23/4|T6/23/4|T1/23/4|
|16|T4/23/4|T5/23/4|T6/13/4|
|17|T3/13/4|T4/13/4|T5/13/4|
|18|T2/13/4|T3/13/4|T4/12/4|
|19|T1/12/4|T2/12/4|T3/12/4|
|20|T6/12/4|T1/12/4|T2/123/5|
|21|T5/123/5|T6/123/5|T1/23/4|
|22|T4/23/4|T5/23/4|T6/23/4|
|23|T3/23/4|T4/23/4|T5/13/4|
|24|T2/13/4|T3/13/4|T4/13/4|
|25|T1/13/4|T2/13/4|T3/12/4|
|26|T6/12/4|T1/12/4|T2/12/4|
|27|T5/12/4|T6/12/4|T1/123/5|
|28|T4/123/5|T5/123/5|T6/23/4|
|29|T3/23/4|T4/23/4|T5/23/4|
|30|T2/23/4|T3/23/4|T4/13/4|
|31|T1/13/4|T2/13/4|T3/13/4|
|32|T6/13/4|T1/13/4|T2/12/4|
|33|T5/12/4|T6/12/4|T1/12/4|
|34|T4/12/4|T5/12/4|T6/123/5|
|35|T3/123/5|T4/123/5|T5/23/4|
|36|T2/23/4|T3/23/4|T4/23/4|
|37|T1/23/4|T2/23/4|T3/13/4|
|38|T6/13/4|T1/13/4|T2/13/4|
|39|T5/13/4|T6/13/4|T1/12/4|
|40|T4/12/4|T5/12/4|T6/12/4|
|41|T3/12/4|T4/12/4|T5/123/5|
|42|T2/123/5|T3/123/5|T4/23/4|
Enumeración JS verificada:21 agendas,12×21+9×30=522 jornadas,4176h (2016 R+2160 SG),108 de4 y18 de5, descanso R24–72h/SG16–64h incluida costura. Doble perfil nominal3–4 (PL02 y PA). 522 inyecciones de pérdida de actor-guardia, mínimo remanente3 actores y2 doble perfil, cero incumplimiento del mínimo3/2 nominal. No inferir disponibilidad real. Mando60/1530/12240h +21/522/4176h =81/2052/16416h; no sumar como horas vuelo. P2 (2R+2 SG/franja, PA1 libra martes/miércoles, PA2 jueves/viernes)72 de3/54 de4,432 jornadas/3456h; tras pérdida en72 queda2 y par protegido consume ambos, cero ordinaria. P1 252/2016h; P4 648/5184h,5–6, incremento6 R/1008h. P3 mínimo aritmético 9 PA para 42 jornadas SG semanales. No optimización universal.
## B. Disponibilidad y cargas de prueba
Dos candidatos lanzadera en base protegidos (hipótesis), no en vuelo o tarea no interrumpible; pausa, preparación, tránsito, aptitud y medio afectan disponibilidad instantánea. Con 4/5 quedan2/3 nominales para misiones ordinarias; con3/4 tras baja queda1/2; con2 ninguna; con1 no par. Candidato de guardia puede descansar, realizar tarea interrumpible o preparación según estado, no contar como piloto inmediatamente listo por estar en nómina. Si urgencia sale, pareja deja reserva; reconstituir o informar déficit y restringir ordinarias. Una pareja no equivale a dos salidas urgentes. Una salida de dos pilotos reduce dos, no uno.
| Escenario de ventana coincidente | Pilotos ordinarios necesarios además de par | Con4 | Con5 | Con3 tras ausencia |
|---|---:|---|---|---|
| Tranquila: preparación diferible |0|condicionado|condicionado|condicionado|
| Lanzadera 1 piloto |1|cabe nominal|cabe nominal|cabe nominal sin margen|
| Lanzadera 1+Workbee 1 |2|cabe nominal|cabe nominal|déficit1|
| Lanzadera 2 pilotos+Workbee 1 |3|déficit1|cabe nominal|déficit2|
| Dos lanzaderas de2 pilotos |4|déficit2|déficit1|déficit3|
| Urgencia dos pilotos con dos ordinarios ya fuera |2 urgentes, no reserva restante|pueden salir si medios; queda0 en base|queda1 en base|conflicto anterior: no despachar segundo ordinario|
Cifras no tripulación certificada; si vehículo exige técnico/copiloto, debe estar realmente disponible y se añade a carga de su unidad. Dos candidatos protegidos no son necesariamente dos pilotos presentes en mismo vehículo, ni licencia para misión de dos pilotos sin coordinación. Si PL01 y PA salen, otro elegible coordina, no cargo por grado. 
Testigo horario 480min menos45 pausa y20 preparación/reporte=415 disponibles; tránsito/traspaso adicional resta. Si dos roles de disponibilidad protegida requieren permanencia no interrumpible, 960min-persona de cobertura; con3 holgura285,4=700,5=1115 antes de tránsito/relevo. Si dos candidatos deben estar físicamente listos en todo momento, se escalonan pausas y se descuenta cada no disponible; no asegurar concurrencia por saldo. Ejemplos adicionales hipotéticos (incluyen preparación/misión/retorno/entrega, no tiempos de vuelo): vuelo sencillo150min, Workbee120min, vuelo dos pilotos180×2=360min, incidencia/replanificación80min. Tranquila30+40=70, ordinaria150+120+60=330, punta360+120+150+80=710, prolongada360+240+150+120=870. Con4 ordinaria cabe agregado (370 saldo), punta déficit10 y prolongada170; con3 ordinaria déficit45 aun si cada ventana individual cupiese; con5 punta/prolongada caben agregado sólo condicionadas. No sumar preparación dos veces: 20 fijo es briefing/reporte de guardia, bloques misión incluyen preparación específica. Ventana coincidente 60min: vuelo dos pilotos durante toda ventana y Workbee40 requiere3 fuera de par, con4 no cabe aunque saldo de jornada; serializar/diferir. D1A cuatro, proteger PA-A2/A3; PL01 misión lanzadera y PL02 Workbee si vehículo/habilitación, ambos fuera 150/120; no otros disponibles; una ausencia antes de salida obliga reducir a una. Pausa de protegido requiere sustitución previa; si ambos ordinarios fuera no hay relevo, planificar no coincidencia o restringir operación. No validar cobertura minuto a minuto por este testigo. Frontera 2 candidatos×10min×126=42h-persona adicionales hipotéticas si extensión fuera de jornada; no incluidas, no solape gratuito, relevo por estado real.
## C. Ausencias concretas
PA-A1 ausente D8–14 afecta 10A, 11A, 12A, 13A, 14A (5), 4 guardias quedan3 y 1 queda4. PL01 T1 baja toda ventana: 21 guardias, 18 quedan3 y 3 quedan4; todos restantes doble perfil objetivo; no exigir T para PIC, sólo delegado y habilitado. D1A T1/PA2,3: baja PL02 deja3 y2 doble; pérdida adicional PA2 deja2, no tarea ordinaria. Dos ausencias en guardia4 reducen a2; tres a1, par no viable. D7A cinco, curso PA1 270+30min, quedan4 durante curso, no contar mentor si pertenece a mismo equipo; mentor adicional reduciría3, carga ordinaria puede no caber. Si curso coincide con PA2 ausente, quedan3 sin margen de dos ordinarias; diferir curso, no convocar libre. Afección simultánea CV/GDO/ING/MED puede impedir salida aunque piloto exista. 
## D. Misiones que cruzan guardias y descanso (testigos, no alcance de Danube)
- D1A PL-T1-01 sale 10h desde D1 08 a18 (incluye preparación y recuperación; 2h cruzan Beta). No figura como Beta disponible, resta su jornada A; próxima guardia D2B 16, descanso22h frente mínimo24h nominal del patrón: bloquear D2B o replanificar con actor real, no imponer 24h como ley universal. D2B T1/PA-B2,3 queda3 si bloquea, par nominal+una ordinaria, no dos. Si misión se autoriza exige prever coste y descanso antes de despacho.
- D1A PL-T1-01 y PL-T1-02 reservados para misión de 48h hasta D3 08. D1A quedan sólo PA-A2/A3 (2), D2B se pierden ambos (2 restantes), D3G T1 empieza D4 00 (16h tras retorno, menor a24 nominal), bloquear ambos si aplicar descanso24; quedan PA de esa Gamma, sin ordinarias. Esto demuestra déficit recurrente potencial por misión multiguardia: no autorizar con criterio ordinario si no existe relevo, ajuste real de agenda o reducción de servicio expresamente aceptada. No asumir que dos pilotos cubren 48h: alojamiento, autonomía, tareas, sueño y relevos a bordo deben acreditarse; escenario sólo prueba de exclusión de agendas. D3G usa civil jueves, PA-G1/G3 disponibles. 
- D1A PA-A2 misión 48h hasta D3 08: D1A y D2A comprometidas, D3/D4 descanso SG ya previsto, siguiente D5A 08 (48h desde retorno); no sumar PA como reserva durante misión, D1/D2 quedan3 y déficit ordinario agregado. Si retorno se retrasa hasta D5 00, sólo8h antes D5A, bloquear esa agenda frente descanso16 nominal, actualizar recuperación. 
- Misión urgente que consume ambos candidatos protegidos: si dos pilotos ordinarios fuera, ningún candidato en base en guardia4; informar mando/OPS, reprogramar, recuperar piloto/vehículo sólo si real, no llamar saliente, no contar transporte instantáneo ni pilotos PED. Si requiere tripulación médica o técnica, reservar origen y destino, no duplicar persona; retorno a Enterprise móvil condicionado a ventana CONN/CV y autonomía/recursos. Si contingencia exige permanecer fuera, persistir ubicación y restricciones.
## E. Dictamen documental
PASS aritmética y enumeración de pérdida individual. CONDICIONADO objetivo par protegido + una ordinaria individual nominal tras una ausencia, no presencia ni respuesta garantizada; N-1 nominal de candidatos no equivale N-1 efectivo de servicio. Déficits: pausas con dos salidas ordinarias, punta con4 y ordinaria con3 según fixture agregado, pérdida múltiple, urgencia consume reserva, misiones prolongadas quitan agendas y descanso, curso y medios. P4 +6 sólo alternativa si MDO-05 confirma necesidad recurrente, antes optimizar agenda, cualificaciones, escalonar vuelos, considerar medios/autonomía sin inventar. No N-1/N-2 efectivo, tiempos, flota, tripulación mínima, aforo ni integración certificados.
