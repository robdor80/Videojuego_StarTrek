# S05 — SEG-04: anexo de cobertura, expedientes y custodia

12/12/2026. [Expediente](./SEG-04_INCIDENTES_INVESTIGACION_DETENCION_CUSTODIA.md). Fixture documental, no auditoría integral SEG-07 ni pruebas runtime, no procedimientos reales de detención/intervención ni planos. PASS = coherencia de regla/aritmética; CONDICIONADO = evidencia/autoridad/medio/relevo por acreditar; DÉFICIT = falta recurso o autoridad, no generar capacidad. C1/C2, I1–I3 son etiquetas de equipos, no identidades runtime. Cada franja SG tiene equipos propios distintos.

## A. Cuadrante reproducible 42 días

D1 lunes, Gamma civil siguiente; 8 R SEG-04 por guardia y 43 R de Seguridad conjunta. SG A/B cada una 3 parejas distintas I1 (L/M libres), I2 (X/J), I3 (V/S), 5×8. Columna equipos indica patrón común por franja, no mismos actores en A/B. Gamma sin SG. Brixon fuera de cuadrante. Última columna jornadas-persona SEG-04 por día, no simultáneos.

| Día | Civil D/D+1 | Alpha R | Beta R | Gamma R | Equipos SG en cada A/B | Personas SG por franja | Jornadas SEG-04 |
|---:|---|---|---|---|---|---:|---:|
| 1 | L/M | T1 | T2 | T3 | I2, I3 | 4 | 32 |
| 2 | M/X | T6 | T1 | T2 | I2, I3 | 4 | 32 |
| 3 | X/J | T5 | T6 | T1 | I1, I3 | 4 | 32 |
| 4 | J/V | T4 | T5 | T6 | I1, I3 | 4 | 32 |
| 5 | V/S | T3 | T4 | T5 | I1, I2 | 4 | 32 |
| 6 | S/D | T2 | T3 | T4 | I1, I2 | 4 | 32 |
| 7 | D/L | T1 | T2 | T3 | I1, I2, I3 | 6 | 36 |
| 8 | L/M | T6 | T1 | T2 | I2, I3 | 4 | 32 |
| 9 | M/X | T5 | T6 | T1 | I2, I3 | 4 | 32 |
| 10 | X/J | T4 | T5 | T6 | I1, I3 | 4 | 32 |
| 11 | J/V | T3 | T4 | T5 | I1, I3 | 4 | 32 |
| 12 | V/S | T2 | T3 | T4 | I1, I2 | 4 | 32 |
| 13 | S/D | T1 | T2 | T3 | I1, I2 | 4 | 32 |
| 14 | D/L | T6 | T1 | T2 | I1, I2, I3 | 6 | 36 |
| 15 | L/M | T5 | T6 | T1 | I2, I3 | 4 | 32 |
| 16 | M/X | T4 | T5 | T6 | I2, I3 | 4 | 32 |
| 17 | X/J | T3 | T4 | T5 | I1, I3 | 4 | 32 |
| 18 | J/V | T2 | T3 | T4 | I1, I3 | 4 | 32 |
| 19 | V/S | T1 | T2 | T3 | I1, I2 | 4 | 32 |
| 20 | S/D | T6 | T1 | T2 | I1, I2 | 4 | 32 |
| 21 | D/L | T5 | T6 | T1 | I1, I2, I3 | 6 | 36 |
| 22 | L/M | T4 | T5 | T6 | I2, I3 | 4 | 32 |
| 23 | M/X | T3 | T4 | T5 | I2, I3 | 4 | 32 |
| 24 | X/J | T2 | T3 | T4 | I1, I3 | 4 | 32 |
| 25 | J/V | T1 | T2 | T3 | I1, I3 | 4 | 32 |
| 26 | V/S | T6 | T1 | T2 | I1, I2 | 4 | 32 |
| 27 | S/D | T5 | T6 | T1 | I1, I2 | 4 | 32 |
| 28 | D/L | T4 | T5 | T6 | I1, I2, I3 | 6 | 36 |
| 29 | L/M | T3 | T4 | T5 | I2, I3 | 4 | 32 |
| 30 | M/X | T2 | T3 | T4 | I2, I3 | 4 | 32 |
| 31 | X/J | T1 | T2 | T3 | I1, I3 | 4 | 32 |
| 32 | J/V | T6 | T1 | T2 | I1, I3 | 4 | 32 |
| 33 | V/S | T5 | T6 | T1 | I1, I2 | 4 | 32 |
| 34 | S/D | T4 | T5 | T6 | I1, I2 | 4 | 32 |
| 35 | D/L | T3 | T4 | T5 | I1, I2, I3 | 6 | 36 |
| 36 | L/M | T2 | T3 | T4 | I2, I3 | 4 | 32 |
| 37 | M/X | T1 | T2 | T3 | I2, I3 | 4 | 32 |
| 38 | X/J | T6 | T1 | T2 | I1, I3 | 4 | 32 |
| 39 | J/V | T5 | T6 | T1 | I1, I3 | 4 | 32 |
| 40 | V/S | T4 | T5 | T6 | I1, I2 | 4 | 32 |
| 41 | S/D | T3 | T4 | T5 | I1, I2 | 4 | 32 |
| 42 | D/L | T2 | T3 | T4 | I1, I2, I3 | 6 | 36 |

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
for d=1..42:
 w=(d-1)%7
 for f=0..2:
  t=turnos[(d-1)%6][f]
  record_R(d,f,t,8)
 for f=0..1:
  for i=0..2:
   if w not in [2*i,2*i+1]: record_SG(d,f,i,2)
assert each_turn_each_shift==7
assert each_SG_team_workdays==30
assert jornadas_R==1008
assert jornadas_SG==360
assert hours_total==10944
```

| Componente | Jornadas-persona | h-persona nominales |
|---|---:|---:|
| Dirección/registro R (2) | 252 | 2016 |
| Atención inicial R (2) | 252 | 2016 |
| Custodia R (4) | 504 | 4032 |
| **SEG-04 R** | **1008** | **8064** |
| SG 6 parejas/12 personas | 360 | 2880 |
| **SEG-04 total** | **1368** | **10944** |
| SEG-02/03 R | 4410 | 35280 |
| **Seguridad R+SG sin Brixon** | **5778** | **46224** |

R: 48×21×8=8064h, descanso nominal 24h M→T, 24h T→N, 72h N→M; libres/saliente no reserva. SG: 12×30×8=2880h; 36 días con 2 equipos por franja y 6 domingos con 3; 90 jornadas-pareja por franja, 180 total; cada persona 12 libres, 30 jornadas. 72 guardias A/B con 47 totales de Seguridad, 12 con 49, 42 Gamma con 43; 126 total. No contar agenda Brixon; 271 censo condicionado, 824 unión parcial. Solape R supuesto 10min×1008/60=168h, no incluido, medir. SG puede continuar expediente entre jornadas mediante transferencia legítima, sin obligar presencia fuera de horario.

## B. Capacidad, dependencia y sensibilidad

Capacidad ilustrativa 390 min-pareja/guardia y 425 min-persona; R atención inicial 126×390/60=819 h-pareja, custodia 2×126×390/60=1638 h-pareja; coordinación 2×126×425/60=1785 h-persona; SG 180×390/60=1170 h-pareja (2340 h-persona conjunta). Carga ilustrativa de custodia si una responsabilidad continua en cada guardia: 126×480/60=1008 h-pareja más 42×(150+180+100)/60=301 h-pareja adicionales, total 1309 frente a 1638. No afirma ocupación real durante 42 días. Saldo 329 agregado no fungible en el tiempo. Dos responsabilidades continuas simultáneas en una guardia: 960>780, déficit180 min-pareja; una pareja ausente: 390<480, déficit90 antes de tareas extra. Si no hay ocupación, no imputar 480, usar tareas compatibles. Una persona no constituye pareja. Un caso que requiere cuidado continuo no se abandona para pausa; programar relevo legítimo, carencia registrada y escalada, no negar descanso rutinario. Ejemplo de 10min solape/35min pausas, supuestos, no SLA.

Carga SG 42×(660+610)/60=889 h-pareja vs 1170; +20% Alpha 792>780 días de dos equipos, +30% Beta 793>780. Si una pareja falta siete días pierde 5 jornadas-pareja; día con dos baja a una (390 min), déficit 270/220; domingo con tres baja a dos, antes de otras ausencias. SG Gamma no programado, caso urgente requiere autoridad y competencia real; sin candidato declarar déficit especializado, no exigir espera si hay necesidad vital (Medicina/guardia atienden en su ámbito). A4 6 SG Gamma adicionales =30 jornadas por pareja/90 jornadas-pareja/585 h-pareja teóricas en 42 días si tres parejas, solo evaluar con necesidad. Sensibilidad R 5/10/15% indisponibilidad no cubierta de 1008 jornadas ≈50/101/151 (400/808/1208 h redondeadas); SG 360 jornadas ≈18/36/54 (144/288/432h), no pronóstico ni garantía.

Microcaso de continuidad: D1 Alpha T1, una responsabilidad de custodia activa 08–16. C1 y C2 solo pueden alternar funciones si están completas, habilitadas, localizadas y entregan responsabilidad realmente. Una atención adicional requiere 90 min ilustrativos (incluye tránsito/entrega); si C2 disponible puede asumirla mientras C1 mantiene continuidad; si C1 requiere pausa durante esa tarea, otro relevo efectivo o replanificar tarea compatible, no contar a C2 simultáneamente. A las 16:00 T2 Beta recibe estado y autoridad; si no hay receptor efectivo, activar contingencia y déficit, no liberar responsabilidad por cambio de calendario. No inferir itinerario ni método físico. Atención inicial y SG siguen casos propios, no son reserva ilimitada.

## C. Casos documentales

| Caso | Inyección y respuesta esperada | Resultado |
|---|---|---|
| A | D1 Alpha T1, 8 R SEG-04+4 SG Alpha programados; 43 R Seguridad+4 SG, Brixon separado. C1/C2 distintos de SEG-02/03. | PASS calendario |
| B | D7 domingo Alpha T1, 3 equipos SG Alpha y 3 Beta distintos; 49 programados por A/B, 43 Gamma; no compartir identidades. | PASS |
| C | Aviso por objeto extraviado, versión de denunciante no prueba autoría; registrar declaración, consultar fuentes permitidas, cerrar si hecho inocente acreditado. | PASS regla |
| D | Dos testigos discrepan; preservar versiones, fuente, confianza y hora, no promediar en verdad ni inventar testigo. | PASS |
| E | Investigador conoce rumor y Core tiene verdad oculta; no proyectar autor desconocido, solo canales autorizados. | PASS |
| F | Persona de alto rango pide acceso a expediente privado sin base; S18/visibilidad deniegan o limitan, no revelar presencia/diagnóstico. | PASS |
| G | Investigador es parte del asunto; escalar conflicto y reasignar legítimamente, no permitir autoexculpación ni declarar automáticamente culpable. | CONDICIONADO |
| H | Informe inicial contiene error, nuevo evento corrige y referencia sin reescribir historial. | PASS log |
| I | Objeto único transferido a custodia legítima; conservar object_id, ubicación y condición, no nuevo propietario automático ni duplicado. | CONDICIONADO S15/Core |
| J | Acceso denegado S18 por permiso caducado; atención SEG-03, no delito ni detención por sí sola. | PASS |
| K | NPC acusa al jugador, sin base suficiente ni autoridad para restringir; no detención, registrar versión/revisión conforme procedimiento. | PASS |
| L | Custodia provisional autorizada; no aplicar brig_confinement disciplinario ni anotación negativa por detención; registrar fundamento y revisión. | CONDICIONADO |
| M | Decisión de sanción formal requiere competencia y procedimiento; modelo disciplinario considera intención/contexto y evidencia, no tabla rígida. | PASS regla; adjudicación pendiente |
| N | Persona bajo custodia necesita atención clínica; Medicina decide y coordina, Seguridad mantiene responsabilidad legítima sin acceso a datos innecesarios. | CONDICIONADO |
| O | Instalación no apta o capacidad desconocida; no ingreso ficticio ni camarote improvisado, informar y coordinar alternativa legítima. | DÉFICIT medio |
| P | D2 Alpha T6, una responsabilidad continua y segunda tarea de custodia; dos parejas disponibles pueden cubrirlas, no garantizado ante pausas. | CONDICIONADO |
| Q | D3 Beta T6, un integrante C1 ausente, C2 completa: una pareja 390<480; solicitar relevo real y registrar déficit. | DÉFICIT |
| R | D4 Gamma T6 civil viernes, necesidad de revisión especializada urgente; R atiende en competencia, SG no programado, escalar sin inventar libre. | CONDICIONADO/DÉFICIT |
| S | D5 Alpha T3 viernes, equipos I1/I2 programados, I2 ausente, 390 min vs carga660; reprogramar diferible y evaluar refuerzo. | DÉFICIT |
| T | D6 Beta T3, registro TJ pide comida y hay entrega activa; no dejar caso sin responsable, relevo habilitado o replanificación compatible. | CONDICIONADO |
| U | D8 Beta T1, Brixon ejerce mando institucional; SGd-01 mantiene guardia, responsable T casos; no dos cargos efectivos por identidad. | PASS regla |
| V | D1–D7 vacaciones de titular R T1: D1 A, D2 B, D3 G, D7 A=32h; ausencia no cubierta, no usar saliente/libre automático. | DÉFICIT si no relevo |
| W | SG Alpha I1 de permiso una semana: 5 guardias de pareja, no siete; si compañero queda, solo tareas individuales autorizadas. | DÉFICIT capacidad conjunta |
| X | Traslado autorizado y receptor ausente/fallo medio; no declarar entrega, conservar responsabilidad y coordinar alternativa válida. | CONDICIONADO |
| Y | Cesa fundamento de custodia según resolución competente; liberar/entregar conforme estado real, no prolongar por informe pendiente o falta de personal. | CONDICIONADO |
| Z | Guardado/carga durante custodia; reloj, autorización, revisión, ubicación y pertenencias persisten; no reiniciar plazo ni clonar persona. | PASS regla; QA |
| AA | Caso cruza territorio/jurisdicción, autoridad de Enterprise no universal; validar mandato y receptor externo. | CONDICIONADO |
| AB | Suceso ficticio grave supera atención inicial, SEG-05 aún no dimensionado; escalar a mando y dominios disponibles, no contar Marines ausentes. | DÉFICIT residual |
| AC | Usuario/NPC sin actor UE visible, hecho y tarea persisten, conocimiento por fuente; no duplicación al materializar. | PASS regla; QA |
| AD | Denuncia retirada o investigación inconclusa; conservar hechos y decisión válida, no borrar historial ni crear sanción por cierre. | PASS regla |

## D. Criterios de aceptación futura

1. +48 R/+12 SG sin duplicar, 271 Seguridad y 824 parcial condicionados; trazabilidad autorización SEG-03.
2. 8 R por guardia, SG 4–6 A/B, 43 R conjunta, 126 guardias, 10944 h nominales del bloque, descanso real.
3. Aviso, hecho, versión, inferencia, informe y decisión diferentes; no omnisciencia.
4. Log append-only con corrección referenciada y acceso por permiso; no enums nuevos sin contrato.
5. Objeto único y custodia/propiedad/ubicación separadas, sin duplicados.
6. Atención, restricción, detención provisional, custodia, sanción y adjudicación distintas.
7. Autoridad/causa/ámbito/revisión/cese representados; falta de base no eleva privilegios.
8. Bienestar, atención médica, privacidad y salida/entrega legítimas; no castigo ni sufrimiento automático.
9. Responsabilidad continua si ocupación; relevo y receptor efectivos, capacidad física y humana separadas.
10. No contar parejas incompletas, personal prestado, reservas ajenas, PED o TÁCTICA como cobertura.
11. Investigación SG diferida y Gamma especializada no garantizada; escalar carencias, no ocultar déficit.
12. F11 historial profesional solo evaluación/medida competente, no copiar rumor/denuncia a sanción.
13. Core autoritativo, HOST/UE proyección, persistencia y conocimiento legítimo; QA pendiente.
14. No predimensionar intervención SEG-05, medios SEG-06 ni reservas SEG-07; no certificación de runtime.
