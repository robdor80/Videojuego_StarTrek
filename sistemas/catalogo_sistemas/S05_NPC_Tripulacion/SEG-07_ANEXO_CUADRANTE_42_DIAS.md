# S05 — SEG-07: anexo A — cuadrante reproducible de 42 días por plaza y habilitación

12/12/2026. [Expediente](./SEG-07_AUDITORIA_SUFICIENCIA_RELEVOS_RESERVAS.md). Fixture documental de identidades de plaza, **no IDs de NPC ni calendario de campaña**. A3 propuesta 484, base 359 ratificada. Reutilizar seis turnos transversales. D1 lunes, Alpha/Beta civil D, Gamma civil D+1. Cada franja SG Gamma se programa según su día civil real (no el día de inicio del ciclo R). 42 ciclos desde D1 08:00 a D43 08:00, 126 guardias, sin solapes; no inferir cobertura efectiva en cambio de guardia. Brixon agenda aparte. 

## A1. Plantilla R por plaza

Para cada T1…T6, instanciar una copia de cada plaza siguiente con prefijo R<t>- (342 únicas), no personas compartidas. Etiquetas 02…05 de rama, J TJ, A alférez. 04-E1 atención inicial, E2/E3 custodia; 03-E1 recepción, E2 transporte, E3 instalaciones; 05-E1–3 respuesta. 02 A–H ámbitos provisionales, M1/M2 móviles (no rutas ni ubicaciones operativas). D/S responsables y seguimiento. Identidad de plaza no implica NPC habilitado o nombrado. Rangos {"C":0,"TC":1,"T":4,"TJ":25,"A":27} por turno.

| Plaza | Mínimo | Función |
|---|---|---|
| 02-D1 | TC | dirección |
| 02-D2 | T | coordinación campo |
| 02-D3 | TJ | avisos |
| 02-A-J | TJ | patrulla |
| 02-A-A | A | patrulla |
| 02-B-J | TJ | patrulla |
| 02-B-A | A | patrulla |
| 02-C-J | TJ | patrulla |
| 02-C-A | A | patrulla |
| 02-D1-J | TJ | patrulla |
| 02-D1-A | A | patrulla |
| 02-D2-J | TJ | patrulla |
| 02-D2-A | A | patrulla |
| 02-E1-J | TJ | patrulla |
| 02-E1-A | A | patrulla |
| 02-E2-J | TJ | patrulla |
| 02-E2-A | A | patrulla |
| 02-F-J | TJ | patrulla |
| 02-F-A | A | patrulla |
| 02-G-J | TJ | patrulla |
| 02-G-A | A | patrulla |
| 02-H-J | TJ | patrulla |
| 02-H-A | A | patrulla |
| 02-M1-J | TJ | patrulla |
| 02-M1-A | A | patrulla |
| 02-M2-J | TJ | patrulla |
| 02-M2-A | A | patrulla |
| 03-D | T | dirección rama |
| 03-S | TJ | seguimiento rama |
| 03-E1-J | TJ | accesos |
| 03-E1-A1 | A | accesos |
| 03-E2-J | TJ | accesos |
| 03-E2-A1 | A | accesos |
| 03-E3-J | TJ | accesos |
| 03-E3-A1 | A | accesos |
| 04-D | T | dirección rama |
| 04-S | TJ | seguimiento rama |
| 04-E1-J | TJ | incidentes/custodia |
| 04-E1-A1 | A | incidentes/custodia |
| 04-E2-J | TJ | incidentes/custodia |
| 04-E2-A1 | A | incidentes/custodia |
| 04-E3-J | TJ | incidentes/custodia |
| 04-E3-A1 | A | incidentes/custodia |
| 05-D | T | dirección rama |
| 05-S | TJ | seguimiento rama |
| 05-E1-J | TJ | respuesta |
| 05-E1-A1 | A | respuesta |
| 05-E1-A2 | A | respuesta |
| 05-E1-A3 | A | respuesta |
| 05-E2-J | TJ | respuesta |
| 05-E2-A1 | A | respuesta |
| 05-E2-A2 | A | respuesta |
| 05-E2-A3 | A | respuesta |
| 05-E3-J | TJ | respuesta |
| 05-E3-A1 | A | respuesta |
| 05-E3-A2 | A | respuesta |
| 05-E3-A3 | A | respuesta |

## A2. Plantilla SG y agenda

Cada perfil fijo separado A/B/G, equipo numerado e integrante con sufijo 1…n de la secuencia de rangos. SGD de investigación existentes A/B I1–3 se conservan; se agregan I4/5, Gamma I1–3. No trasladar a nadie entre franjas por defecto. Matriz de licencia objetivo de §5 expediente; si no acredita una función, no computar suplencia. 

| Perfil | Equipos o personas por franja A/B/G | Rango por unidad | Régimen / libres |
|---|---|---|---|
| RG | 3/3/3 individuos | TC | 5×8; patrón P3 |
| RD | 3/3/3 individuos | T | 5×8; P3 |
| RC | 3/3/3 individuos | TJ | 5×8; P3 |
| RP | 5/5/5 parejas | TJ+A | 5×8; P5 |
| RI | 3/3/3 parejas | TJ+A | 5×8; P3 |
| RE | 3/3/3 equipos | TJ+A+A+A | 5×8; P3 |
| INV | 5/5/3 parejas | T+TJ | 5×8; P5 A/B, P3 G |
| AP-TC | 1/0/0 | TC | S/D libres |
| AP-MAT | 1/0/0 | TJ | L/M libres |
| AP-PREP | 0/1/0 | T | X/J libres |
| AP-AG | 0/1/0 | TJ | S/D libres |
| JEFE | Agenda | C | No sumar horas; referencia de agenda SEG-01/06 |

P3: unidad1 libre L/M, 2 X/J, 3 V/S. P5: P3 más unidad4 libre D/L, 5 M/X. Cada unidad trabaja 5 jornadas por semana, 30 por 42 días; pareja/equipo comparte jornada pero cada integrante identidad distinta. P3 2 unidades L–S y 3 domingo; P5 3 L/M/X, 4 J/V/S/D. No sustituir por libre. Gamma usa civil siguiente. Base SG apoyo patrón SEG-06 intacto. Acreditaciones: RG dirección, RD dirección campo/rama, RC aviso/seguimiento, RP 02/03, RI 04, RE 05, INV investigación; no equivalencia por rango. 

## A3. Tabla completa

Cada celda = turno R : unidades RG/RD/RC/RP/RI/RE : parejas INV : apoyo AP personas : total nominal Seguridad de esa franja. Unidades de RP/RI/INV cuentan dos personas y RE cuatro; RG/RD/RC una. No son todos disponibles ni actores UE. Por ejemplo T1:2/2/2/3/2/2:3:1:88 significa 57 R+6 coordinación reserva+6 RP+4 RI+8 RE+6 INV+1 AP=88.

| Día de ciclo | Civil D/D+1 | Alpha | Beta | Gamma |
|---:|---|---|---|---|
| 1 | L/M | 1:2/2/2/3/2/2:3:1:88 | 2:2/2/2/3/2/2:3:2:89 | 3:2/2/2/3/2/2:2:0:85 |
| 2 | M/X | 6:2/2/2/3/2/2:3:1:88 | 1:2/2/2/3/2/2:3:2:89 | 2:2/2/2/3/2/2:2:0:85 |
| 3 | X/J | 5:2/2/2/3/2/2:3:2:89 | 6:2/2/2/3/2/2:3:1:88 | 1:2/2/2/4/2/2:2:0:87 |
| 4 | J/V | 4:2/2/2/4/2/2:4:2:93 | 5:2/2/2/4/2/2:4:1:92 | 6:2/2/2/4/2/2:2:0:87 |
| 5 | V/S | 3:2/2/2/4/2/2:4:2:93 | 4:2/2/2/4/2/2:4:2:93 | 5:2/2/2/4/2/2:2:0:87 |
| 6 | S/D | 2:2/2/2/4/2/2:4:1:92 | 3:2/2/2/4/2/2:4:1:92 | 4:3/3/3/4/3/3:3:0:98 |
| 7 | D/L | 1:3/3/3/4/3/3:4:1:101 | 2:3/3/3/4/3/3:4:1:101 | 3:2/2/2/3/2/2:2:0:85 |
| 8 | L/M | 6:2/2/2/3/2/2:3:1:88 | 1:2/2/2/3/2/2:3:2:89 | 2:2/2/2/3/2/2:2:0:85 |
| 9 | M/X | 5:2/2/2/3/2/2:3:1:88 | 6:2/2/2/3/2/2:3:2:89 | 1:2/2/2/3/2/2:2:0:85 |
| 10 | X/J | 4:2/2/2/3/2/2:3:2:89 | 5:2/2/2/3/2/2:3:1:88 | 6:2/2/2/4/2/2:2:0:87 |
| 11 | J/V | 3:2/2/2/4/2/2:4:2:93 | 4:2/2/2/4/2/2:4:1:92 | 5:2/2/2/4/2/2:2:0:87 |
| 12 | V/S | 2:2/2/2/4/2/2:4:2:93 | 3:2/2/2/4/2/2:4:2:93 | 4:2/2/2/4/2/2:2:0:87 |
| 13 | S/D | 1:2/2/2/4/2/2:4:1:92 | 2:2/2/2/4/2/2:4:1:92 | 3:3/3/3/4/3/3:3:0:98 |
| 14 | D/L | 6:3/3/3/4/3/3:4:1:101 | 1:3/3/3/4/3/3:4:1:101 | 2:2/2/2/3/2/2:2:0:85 |
| 15 | L/M | 5:2/2/2/3/2/2:3:1:88 | 6:2/2/2/3/2/2:3:2:89 | 1:2/2/2/3/2/2:2:0:85 |
| 16 | M/X | 4:2/2/2/3/2/2:3:1:88 | 5:2/2/2/3/2/2:3:2:89 | 6:2/2/2/3/2/2:2:0:85 |
| 17 | X/J | 3:2/2/2/3/2/2:3:2:89 | 4:2/2/2/3/2/2:3:1:88 | 5:2/2/2/4/2/2:2:0:87 |
| 18 | J/V | 2:2/2/2/4/2/2:4:2:93 | 3:2/2/2/4/2/2:4:1:92 | 4:2/2/2/4/2/2:2:0:87 |
| 19 | V/S | 1:2/2/2/4/2/2:4:2:93 | 2:2/2/2/4/2/2:4:2:93 | 3:2/2/2/4/2/2:2:0:87 |
| 20 | S/D | 6:2/2/2/4/2/2:4:1:92 | 1:2/2/2/4/2/2:4:1:92 | 2:3/3/3/4/3/3:3:0:98 |
| 21 | D/L | 5:3/3/3/4/3/3:4:1:101 | 6:3/3/3/4/3/3:4:1:101 | 1:2/2/2/3/2/2:2:0:85 |
| 22 | L/M | 4:2/2/2/3/2/2:3:1:88 | 5:2/2/2/3/2/2:3:2:89 | 6:2/2/2/3/2/2:2:0:85 |
| 23 | M/X | 3:2/2/2/3/2/2:3:1:88 | 4:2/2/2/3/2/2:3:2:89 | 5:2/2/2/3/2/2:2:0:85 |
| 24 | X/J | 2:2/2/2/3/2/2:3:2:89 | 3:2/2/2/3/2/2:3:1:88 | 4:2/2/2/4/2/2:2:0:87 |
| 25 | J/V | 1:2/2/2/4/2/2:4:2:93 | 2:2/2/2/4/2/2:4:1:92 | 3:2/2/2/4/2/2:2:0:87 |
| 26 | V/S | 6:2/2/2/4/2/2:4:2:93 | 1:2/2/2/4/2/2:4:2:93 | 2:2/2/2/4/2/2:2:0:87 |
| 27 | S/D | 5:2/2/2/4/2/2:4:1:92 | 6:2/2/2/4/2/2:4:1:92 | 1:3/3/3/4/3/3:3:0:98 |
| 28 | D/L | 4:3/3/3/4/3/3:4:1:101 | 5:3/3/3/4/3/3:4:1:101 | 6:2/2/2/3/2/2:2:0:85 |
| 29 | L/M | 3:2/2/2/3/2/2:3:1:88 | 4:2/2/2/3/2/2:3:2:89 | 5:2/2/2/3/2/2:2:0:85 |
| 30 | M/X | 2:2/2/2/3/2/2:3:1:88 | 3:2/2/2/3/2/2:3:2:89 | 4:2/2/2/3/2/2:2:0:85 |
| 31 | X/J | 1:2/2/2/3/2/2:3:2:89 | 2:2/2/2/3/2/2:3:1:88 | 3:2/2/2/4/2/2:2:0:87 |
| 32 | J/V | 6:2/2/2/4/2/2:4:2:93 | 1:2/2/2/4/2/2:4:1:92 | 2:2/2/2/4/2/2:2:0:87 |
| 33 | V/S | 5:2/2/2/4/2/2:4:2:93 | 6:2/2/2/4/2/2:4:2:93 | 1:2/2/2/4/2/2:2:0:87 |
| 34 | S/D | 4:2/2/2/4/2/2:4:1:92 | 5:2/2/2/4/2/2:4:1:92 | 6:3/3/3/4/3/3:3:0:98 |
| 35 | D/L | 3:3/3/3/4/3/3:4:1:101 | 4:3/3/3/4/3/3:4:1:101 | 5:2/2/2/3/2/2:2:0:85 |
| 36 | L/M | 2:2/2/2/3/2/2:3:1:88 | 3:2/2/2/3/2/2:3:2:89 | 4:2/2/2/3/2/2:2:0:85 |
| 37 | M/X | 1:2/2/2/3/2/2:3:1:88 | 2:2/2/2/3/2/2:3:2:89 | 3:2/2/2/3/2/2:2:0:85 |
| 38 | X/J | 6:2/2/2/3/2/2:3:2:89 | 1:2/2/2/3/2/2:3:1:88 | 2:2/2/2/4/2/2:2:0:87 |
| 39 | J/V | 5:2/2/2/4/2/2:4:2:93 | 6:2/2/2/4/2/2:4:1:92 | 1:2/2/2/4/2/2:2:0:87 |
| 40 | V/S | 4:2/2/2/4/2/2:4:2:93 | 5:2/2/2/4/2/2:4:2:93 | 6:2/2/2/4/2/2:2:0:87 |
| 41 | S/D | 3:2/2/2/4/2/2:4:1:92 | 4:2/2/2/4/2/2:4:1:92 | 5:3/3/3/4/3/3:3:0:98 |
| 42 | D/L | 2:3/3/3/4/3/3:4:1:101 | 3:3/3/3/4/3/3:4:1:101 | 4:2/2/2/3/2/2:2:0:85 |

## A4. Algoritmo y comprobaciones ejecutadas documentalmente

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
P3=[[0,1],[2,3],[4,5]]
P5=P3+[[6,0],[1,2]]
for d=0..41:
 for f=0..2:
  w=(d+(f==2))%7
  start=d*1440+[480,960,1440][f]
  t=turnos[d%6][f]
  active = R(t) + SG(f, w not in off)
  assert unique(active.id)
  for actor in active:
   assert previous_end(actor)<=start if previous_end exists
   record(actor,start,start+480)
  assert count(R(t))==57
  assert RG,RD,RC,RI,RE>=2
  assert RP>=3
  assert INV >= (2 if f==2 else 3)
assert each_R_workdays==21; each_turn_each_shift==7
assert each_SG_workdays==30
assert unique_roster==484
assert new_roster==125
assert total_hours_excluding_JEFE==91296
```

Comprobación JS del fixture en esta entrega: 484 etiquetas únicas (342 R, 141 SG, 1 agenda), 125 nuevas; rangos base {"C":1,"TC":7,"T":31,"TJ":158,"A":162}, nuevos {"C":0,"TC":9,"T":16,"TJ":49,"A":51}, total {"C":1,"TC":16,"T":47,"TJ":207,"A":213}. Cada R 21 jornadas, 7 por franja/turno, cada SG 30 jornadas; mínimo descanso entre jornadas R 24h, SG 16h (sin solape dentro del horizonte), 72h nominal N→M de ciclo R. No medir disponibilidad, fatiga clínica, tiempos de traslado ni solape efectivo. Horas y jornadas:

| Grupo | Personas | Jornadas-persona/42 días | h nominales |
|---|---:|---:|---:|
| R SEG-02–05 | 342 | 7182 | 57456 |
| SG apoyo previo | 4 | 120 | 960 |
| SG investigación previo | 12 | 360 | 2880 |
| RG reserva | 9 | 270 | 2160 |
| RD reserva | 9 | 270 | 2160 |
| RC reserva | 9 | 270 | 2160 |
| RP reserva | 30 | 900 | 7200 |
| RI reserva | 18 | 540 | 4320 |
| RE reserva | 36 | 1080 | 8640 |
| SG investigación nuevo | 14 | 420 | 3360 |
| **Total sin Brixon** | **483** | **11412** | **91296** |
| Brixon | 1 | Agenda | Excluidas |

Histograma 126 guardias programadas (sin Brixon): 18 de 85; 18 de 87; 18 de 88; 18 de 89; 18 de 92; 18 de 93; 6 de 98; 12 de 101. Rangos A 88–101, B 88–101, G 85–98; reserva por franja 24–35 personas. Ejemplo mínimo: D1 G, T3, civil M, 85 programados. No confundir suma diaria de guardias con simultáneos. Antes de ausencias, no garante. Una hora de mentoría o curso en agenda desplaza capacidad del perfil, no añade personas. 

## A5. Relevo de frontera y sensibilidades

Si se exige solape universal hipotético 10min extra para todos los R, 7182×10/60=1197h/42 días; si también todos SG (4230 jornadas) +705h, total +1902h (no incluido, no objetivo). Seleccionar solo funciones que requieren entrega efectiva, probar agenda y descanso; si no se puede añadir dentro de límites, escalonar/reprogramar o déficit. En el anexo B solapes internos de relevistas están dentro de 480min, no prueba de entrega entre turnos. No admitir un hueco crítico como SLA. Para A3 5/10/15% indisponibilidad sin cubrir de 11412 jornadas ≈571/1141/1712 (4568/9128/13696h redondeadas); por perfil importan coincidencias, no promedio ni tasa observada. Salientes/libres no reserva. Brixon y apoyo no acreditan interinidad sin autoridad, aptitud y cobertura.

### Ratificación formal SEG-07 y autorización SEG-08 — 12/12/2026
[Acta oficial de ratificación del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653549255). El propietario ratifica expresamente SEG-07 tras el dictamen favorable de la auditoría del HEAD `4110b958faa0d39d8cf6a62e30a0cac082894c09` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48985517066)). **SEG-07 CERRADA EN DISEÑO.** Se aprueba exclusivamente A3: +125 SG 5×8 de franja fija, 111 reservas por competencia (RG 9 TC, RD 9 T, RC 9 TJ, RP 30 = 15 parejas, RI 18 = 9 parejas, RE 36 = 9 equipos de cuatro) y 14 investigadores (8 refuerzo Alpha/Beta y 6 Gamma, 26 investigación total). Incremento por rango 9 TC/16 T/49 TJ/51 A. **Seguridad 484 efectivos ratificados en diseño (342 R +141 SG +1 Brixon; 1 C/16 TC/47 T/207 TJ/213 A), unión parcial Enterprise 1037**, no censo total. 57 R por guardia intactos; reservas 24–35, investigación A/B 6–8, Gamma 4–6, apoyo A/B 0–2; A/B 88–101 y Gamma 85–98 programados nominalmente, Brixon aparte. 42 días/126 guardias, 30.000 h-persona nuevas, 91.296 h-persona nominales Seguridad sin Brixon. Se ratifican el diagnóstico, alternativas comparadas, perfiles, calendario, escenarios y pruebas documentales bajo hipótesis, no las otras variantes ni una garantía N-1/N-2. 48 escenarios documentales y 15 oráculos NOT_RUN. Quedan condicionadas la suficiencia efectiva, cualificaciones, desplazamientos y entregas físicas, pausas, concurrencia, bajas múltiples/sostenidas, interinidad prolongada, capacidad de brig/medios y coordinación con Táctica. A4 no aprobada; nuevos incrementos solo con evidencia. No utilizar personal libre, otros departamentos, Táctica ni Marines como reserva automática.

**Formación en holocubiertas:** ratificada la aplicación de la decisión autoral de SEG-06: prácticas lógicas con reservas de sala, agenda, participantes/instructores, cobertura del servicio, evaluación y mejoras individuales/colectivas persistentes, sin ejecución 3D obligatoria ni ascenso/licencia/beneficio automático. Se conserva como fixture ilustrativo, no obligación ni reserva confirmada: 484 participantes ×4h/42 días = 1936h actividad, 81 sesiones, 364,5h ocupación sala (60h45 por semana), 2178h participante con tránsito y 405h instructor con preparación/tránsito. No se ha acreditado agenda completa ni número de holocubiertas. Dimensionado global al cierre S05, futura coordinación S14/F11/CoreRPG sin modificar esos sistemas ahora.

**LUZ VERDE A SEG-08 — Consolidación y cierre del Departamento de Seguridad, profundidad MUY ALTA.** Consolidar SEG-01–07 ratificados, organigrama completo, 484 plazas únicas con rango mínimo, régimen/franja, adscripción, responsabilidades, cualificaciones objetivo, funciones y actividades NPC, cadena de mando, interinidad, vestuario, programa de instalaciones, interfaces, reservas y formación. Preparar datos exportables para la web de Enterprise con nombres confirmados (Brixon) y restantes por asignar; no inventar identidades, historial, retratos o recursos. Conciliar unión parcial 1037 sin duplicar puente/Táctica/Marines/ING/GDO/Mando; preservar históricos. Registrar requisitos pendientes de medición, pruebas y dependencias, sin declarar suficiencia efectiva ni implementación. Remitir cierre documental para dictamen de Control Maestro, sin avanzar a Táctica hasta nueva autorización. Publicar exclusivamente en #288. Sin Codex, MSI, implementación, contratos, workflows, fusión ni modificación #274/#320/#321/S14/CoreRPG.
Esta resolución prevalece sobre estados históricos de propuesta o espera de autorización. Conserva el contenido auditado y las cifras históricas SEG-01–06.
