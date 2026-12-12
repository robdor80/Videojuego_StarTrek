# S05 — SEG-05: anexo de cobertura, coordinación y garantías

12/12/2026. [Expediente SEG-05](./SEG-05_EQUIPOS_INTERVENCION_EMERGENCIAS_DEFENSA_INTERIOR.md). Fixture documental de gestión de capacidad y autoridad, no auditoría integral SEG-07 ni pruebas runtime, sin tácticas, armas, rutas o instrucciones reales de intervención. PASS documental=coherencia de regla/aritmética; CONDICIONADO=autoridad/medio/cobertura por acreditar; DÉFICIT=falta capacidad o competencia; todos los oráculos funcionales NOT_RUN. LEG/S22 ratificados, no motor implementado.

## A. Cuadrante reproducible 42 días

D1 lunes, Gamma civil siguiente; 14 R SEG-05 y 57 R Seguridad conjunta por guardia. Cada turno posee 14 identidades nuevas distintas, 3 equipos de cuatro y 2 coordinación. Brixon agenda aparte. SG investigación SEG-04 sigue 4 por franja Alpha/Beta L–S y 6 domingo; Gamma sin SG. Última columna programados nominales Seguridad A/B/G, no actores simultáneos.

| Día | Civil D/D+1 | Alpha | Beta | Gamma | Jornadas SEG-05 | Seguridad A/B/G |
|---:|---|---|---|---|---:|---|
| 1 | L/M | T1 | T2 | T3 | 42 | 61/61/57 |
| 2 | M/X | T6 | T1 | T2 | 42 | 61/61/57 |
| 3 | X/J | T5 | T6 | T1 | 42 | 61/61/57 |
| 4 | J/V | T4 | T5 | T6 | 42 | 61/61/57 |
| 5 | V/S | T3 | T4 | T5 | 42 | 61/61/57 |
| 6 | S/D | T2 | T3 | T4 | 42 | 61/61/57 |
| 7 | D/L | T1 | T2 | T3 | 42 | 63/63/57 |
| 8 | L/M | T6 | T1 | T2 | 42 | 61/61/57 |
| 9 | M/X | T5 | T6 | T1 | 42 | 61/61/57 |
| 10 | X/J | T4 | T5 | T6 | 42 | 61/61/57 |
| 11 | J/V | T3 | T4 | T5 | 42 | 61/61/57 |
| 12 | V/S | T2 | T3 | T4 | 42 | 61/61/57 |
| 13 | S/D | T1 | T2 | T3 | 42 | 61/61/57 |
| 14 | D/L | T6 | T1 | T2 | 42 | 63/63/57 |
| 15 | L/M | T5 | T6 | T1 | 42 | 61/61/57 |
| 16 | M/X | T4 | T5 | T6 | 42 | 61/61/57 |
| 17 | X/J | T3 | T4 | T5 | 42 | 61/61/57 |
| 18 | J/V | T2 | T3 | T4 | 42 | 61/61/57 |
| 19 | V/S | T1 | T2 | T3 | 42 | 61/61/57 |
| 20 | S/D | T6 | T1 | T2 | 42 | 61/61/57 |
| 21 | D/L | T5 | T6 | T1 | 42 | 63/63/57 |
| 22 | L/M | T4 | T5 | T6 | 42 | 61/61/57 |
| 23 | M/X | T3 | T4 | T5 | 42 | 61/61/57 |
| 24 | X/J | T2 | T3 | T4 | 42 | 61/61/57 |
| 25 | J/V | T1 | T2 | T3 | 42 | 61/61/57 |
| 26 | V/S | T6 | T1 | T2 | 42 | 61/61/57 |
| 27 | S/D | T5 | T6 | T1 | 42 | 61/61/57 |
| 28 | D/L | T4 | T5 | T6 | 42 | 63/63/57 |
| 29 | L/M | T3 | T4 | T5 | 42 | 61/61/57 |
| 30 | M/X | T2 | T3 | T4 | 42 | 61/61/57 |
| 31 | X/J | T1 | T2 | T3 | 42 | 61/61/57 |
| 32 | J/V | T6 | T1 | T2 | 42 | 61/61/57 |
| 33 | V/S | T5 | T6 | T1 | 42 | 61/61/57 |
| 34 | S/D | T4 | T5 | T6 | 42 | 61/61/57 |
| 35 | D/L | T3 | T4 | T5 | 42 | 63/63/57 |
| 36 | L/M | T2 | T3 | T4 | 42 | 61/61/57 |
| 37 | M/X | T1 | T2 | T3 | 42 | 61/61/57 |
| 38 | X/J | T6 | T1 | T2 | 42 | 61/61/57 |
| 39 | J/V | T5 | T6 | T1 | 42 | 61/61/57 |
| 40 | V/S | T4 | T5 | T6 | 42 | 61/61/57 |
| 41 | S/D | T3 | T4 | T5 | 42 | 61/61/57 |
| 42 | D/L | T2 | T3 | T4 | 42 | 63/63/57 |

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
for d=1..42:
 w=(d-1)%7
 for f=0..2:
  t=turnos[(d-1)%6][f]
  record_R(d,f,t,14,57)
  sg=(6 if w==6 else 4) if f<2 else 0
  record_programmed(d,f,57+sg)
assert each_turn_each_shift==7
assert guardias==126
assert jornadas_SEG05==1764
assert horas_SEG05==14112
assert jornadas_SG_SEG04==360
assert horas_Seguridad_sin_Brixon==60336
```

| Componente | Jornadas-persona | h-persona nominales |
|---|---:|---:|
| Responsable T + coordinación TJ | 252 | 2016 |
| 3 equipos ×4 | 1512 | 12096 |
| **SEG-05** | **1764** | **14112** |
| SEG-02/03/04 R | 5418 | 43344 |
| **Seguridad R** | **7182** | **57456** |
| SEG-04 SG | 360 | 2880 |
| **R+SG sin Brixon** | **7542** | **60336** |

Cada R 21 guardias/168h en 42 días, 24h M→T y T→N, 72h N→M nominal, saliente/libres no reserva. 72 guardias Alpha/Beta con 61 programados, 12 con 63, 42 Gamma con 57; Brixon no incluido. 342 R,12 SG,1 agenda =355 condicionados. 84 nuevos, 908 parcial, 824 vigente. Solape hipotético universal 10min×1764/60=294 h adicionales no incluidas; medir por función, no objetivo de hueco. Seis turnos no seis equipos simultáneos de cada tipo. No asignar SG de investigación a respuesta de forma ordinaria.

## B. Capacidad, sensibilidad y concurrencia

Fixture de tarea conjunta: 480−20−4×35=320 min-equipo, 3×126×320/60=2016 h-equipo teóricas (8064 h-persona de actividad conjunta); 2×126×425/60=1785 h-persona coordinación. Carga ilustrativa de 42 días 42×(650+690+500)/60=1288 h-equipo; saldo agregado 728, no garantía temporal. A2 capacidad 640, déficit 10/50 en Alpha/Beta con carga supuesta; A3 960, saldos 310/270/460. +20% 780/828/600, +40% Beta 966, déficit6. Una pérdida de equipo deja 640, dos 320. Si un integrante falta, solo equipo completo si relevo real de perfil; si proviene de otro equipo, origen deja de contar completo. 5/10/15% indisponibilidad no cubierta de 1764 jornadas ≈88/176/265 jornadas (704/1408/2120h redondeadas), no predicción ni suficiencia. Coordinación TJ Beta +30%=455>425, déficit30. No medir intervención por número de acciones de combate ni resultado coercitivo; evaluar disponibilidad, responsabilidad, ayuda y cierre real.

Caso continuo abstracto de necesidad protectora: 480 min de responsabilidad durante guardia, otras necesidades 180 y 160 min, total 820<960. El saldo agregado no demuestra continuidad: una sola capacidad de 320 no sostiene 480, requiere relevo real antes de pausa y entrega; si los otros equipos están comprometidos en tareas incompatibles cuando hace falta relevo, carencia aunque haya saldo al final del día. No normalizar retraso ni cancelar descanso rutinariamente. Caso de concurrencia tres tareas de servicio simultáneas y compatibles con tres equipos completos: asignar si habilitados/disponibles, cuarta necesidad exige repriorizar, apoyo legítimo o déficit; no usar personal de custodia o ING como comodín. Si solo dos equipos disponibles, una necesidad no puede asumirse simultáneamente. Sin acceso/medio/autoridad legítima, más personas no resuelven imposibilidad. Los minutos son cargas de jornada hipotéticas, no tiempos de respuesta, itinerarios ni procedimientos de actuación ante ataque.

## C. Casos documentales

| Caso | Inyección y respuesta esperada | Resultado |
|---|---|---|
| A | D1 Alpha T1, 14 R nuevos, 57 R Seguridad y 4 SG investigación=61 nominales; Brixon separado, tres equipos distintos. | PASS calendario |
| B | D7 domingo Alpha T1, 63 nominales con SG; Gamma 57. SG no reserva automática. | PASS calendario |
| C | Aviso ordinario de tripulante; SEG-02 atiende, SEG-05 solo si necesidad especializada. | PASS regla |
| D | Incidente técnico: ING-02 determina condición física, Seguridad protege personas, Medicina atiende clínica. | CONDICIONADO |
| E | Solicitud de acceso ALLOW, puerta no transitable; no anular interlock, S12/ING verifican alternativa. | PASS regla; medio condicionado |
| F | Varias personas necesitan ayuda y Medicina no tiene capacidad acreditada; elevar carencia, no inventar camas ni diagnóstico. | DÉFICIT medio |
| G | Dos necesidades y tercera capacidad nominal; comprobar equipos completos y agenda, no disponibilidad por horario solo. | CONDICIONADO |
| H | Tres equipos comprometidos, cuarta demanda; autoridad reprioriza y escala si urgente, no doble asignación. | DÉFICIT |
| I | D2 Alpha T6, un equipo ausente, 640 frente a 650; tareas diferibles replanificadas, no cubrir con patrulla automática. | DÉFICIT carga |
| J | D3 Beta T6, miembro de equipo de baja, préstamo de otro; origen pierde capacidad completa. | DÉFICIT si no relevo |
| K | D4 Gamma T6 civil viernes, coordinador TJ necesita pausa; solo relevo habilitado y compatible, no dos puestos por actor. | CONDICIONADO |
| L | Responsable T indisponible; SGd-01 mantiene dirección, relevo legítimo; no convertir TJ en titular pleno por defecto. | CONDICIONADO/DÉFICIT |
| M | Brixon asume mando institucional válido, SGd-01 mantiene Seguridad, rama no obtiene otros permisos. | PASS regla |
| N | Brixon toma solo MANDO de guardia, no puede autorizar despliegue Defiant por ello. | PASS regla PED |
| O | Marines presentes con orden válida, apoyo temporal y autoridad propia, censo ordinario intacto. | CONDICIONADO |
| P | Marines fuera de Enterprise: capacidad de apoyo interior cero; no clonar fuerza ni presuponer Defiant disponible. | PASS regla |
| Q | TÁCTICA crítica requiere relevo simultáneo; no retirar titular ni contar SEG como reserva automática. | CONDICIONADO/DÉFICIT |
| R | ING-02 pierde un equipo una semana, cuatro programados antes de otras ausencias; Seguridad no reemplaza competencias técnicas. | PASS frontera; capacidad condicionada |
| S | Orden manifiestamente ilegítima o autoridad dudosa, no ejecutarla por rango; solicitar verificación/elevar según LEG/F04, protección legítima si necesaria. | PASS regla |
| T | Protección de acceso/movimiento por incidente, revisar antes de 8h ficticias y cesar si falta causa; no confundir con sanción. | PASS LEG-04 |
| U | Detención urgente sin ratificación: reloj desde restricción real, <=2h; SEG-04 entrega/revisión, no reinicio por guardia/traslado. | CONDICIONADO LEG-05 |
| V | Custodia con ratificación, revisar antes de cada 8h y máximo inicial 24h; continuación solo autoridad facultada, revisión cada 24h y término. | CONDICIONADO |
| W | Comunicaciones caídas, peligro grave actual: solo contingencia protectora conforme LEG-05, revisión <=8h, buscar contacto, cese al desaparecer riesgo, revisión externa. | CONDICIONADO |
| X | Comunicaciones caídas sin riesgo concreto, no justificar detención por falta de enlace. | PASS regla |
| Y | Urgencia médica durante protección; Medicina determina asistencia y aptitud, no aislamiento como arresto. | CONDICIONADO |
| Z | Restricción expira o causa cesa, estado real y autorización revisados, liberar/cesar legítimamente; no renovar por falta de personal. | PASS regla; ejecución pendiente |
| AA | Denuncia de intervención abusiva, Brixon implicado: SEG-04/S22, autoridad imparcial y garantías, no resolver asunto propio. | PASS regla |
| AB | Rourke recibe solicitud de apoyo excediendo medios locales; verifica mandato/recursos; no condena ni aprobación por texto. | CONDICIONADO S22 |
| AC | CO tiene facultad ordinaria, no solicitud externa artificial ni doble firma universal. | PASS S22 |
| AD | Visitante civil o evento fuera de territorio, no disciplina universal ni detención por mero rango. | PASS LEG-01/03 |
| AE | Guardar/cargar con medida protectora, tarea y custodia pendientes: persistencia, reloj y referencias, sin duplicación ni reinicio. | PASS regla; QA |
| AF | Ausencia de jugador/actor UE: estado lógico y conocimiento por fuente, no desaparecer personas ni inventar observaciones. | PASS regla; QA |
| AG | D1–D7 vacaciones de titular R T1: cuatro guardias D1 A,D2 B,D3 G,D7 A=32h no cubiertas sin sustituto; saliente/libre no reserva. | DÉFICIT si no relevo |
| AH | Formación y recuperación ocupan tiempo, no equipo disponible hasta retorno real; SEG-06/07 evalúan perfiles y carga. | CONDICIONADO |
| AI | Informe de incidente no sanción F11; preservar hechos/versión, decisión competente y ejecutabilidad LEG/S22 antes de efecto. | PASS regla |
| AJ | Necesidad continuada excede capacidad, no planificar relevo con saldo agregado ficticio; escalar y registrar déficit. | DÉFICIT |

## D. Criterios de aceptación futura — todos NOT_RUN

1. 84 plazas únicas R, 14/guardia, 355 Seguridad y 908 parcial condicionados; base 271/824 intacta.
2. 126 guardias/42 días, 14112h SEG-05 y 60336h conjunto sin Brixon, descanso efectivo.
3. Estado, agenda, competencia, ubicación y autoridad de actor/equipo; no doble uso.
4. Respuesta especializada ficticia y protección, no scripts de combate ni duplicación de Táctica/PED.
5. Dirección SGd-01 y rama T separadas de mando institucional; sucesión y relevo legítimos.
6. Ingeniería/Medicina/GDO/S18/S12 mantienen competencias, recursos y estado real.
7. Marines presentes solo apoyo legítimo, ausentes cero; despliegue Defiant reservado.
8. Legalidad, necesidad, proporcionalidad, órdenes, límites y cese LEG-01/03; no discriminación por identidad/rango.
9. Protección, detención y sanción separadas; 2/8/24h y revisión excepcional según LEG-04/05, sin reinicio.
10. SEG-04/S22 expediente único, justicia independiente, Rourke no juez, escalada legítima.
11. Privacidad, conocimiento parcial, registros append-only y evidencias; no sanción automática F11.
12. Fallo de autoridad, medio, acceso, capacidad o enlace no concede permiso; déficit y contingencia legítima.
13. Cuidado, descanso, transferencia y recuperación reales; no presencia permanente o reserva libre ficticia.
14. Reloj, estados, órdenes y consecuencias autoritativos Core, HOST/UE representación; save/load idempotente.
15. SEG-06 medios/licencias/instalaciones y SEG-07 suficiencia pendientes, no implementación ni avance por esta entrega.

### Ratificación formal SEG-05 y autorización SEG-06 — 12/12/2026
[Acta oficial de ratificación del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7652816000). El propietario ratifica expresamente SEG-05, auditado en `1603be321b108874eb40cd46ce4fc08203bca1a9` (validación documental [PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48981811923)). **SEG-05 CERRADA EN DISEÑO.** Se aprueba exclusivamente A3: +84 rotatorios, 14 por guardia en seis turnos 3×3, 6 T/24 TJ/54 A, responsable T, coordinación TJ y tres equipos de cuatro (TJ+3 A). **Seguridad 355 efectivos ratificados de diseño: 342 R, 12 SG de investigación y Brixon 1 agenda; mínimos 1 C/6 TC/30 T/156 TJ/162 A; unión parcial Enterprise 908** (no censo total). 57 R por guardia, Alpha/Beta 61–63 nominales, Gamma 57; Brixon aparte. 42 días/126 guardias, 14112 h-persona SEG-05, 60336 h-persona Seguridad sin Brixon. Se ratifican competencias, coordinación con dominios existentes, independencia de Marines y Táctica, referencias LEG/S22 y actividad autónoma. No se aprueban otras alternativas ni plazas nuevas fuera de A3. Cargas ilustrativas, 36 escenarios documentales y 15 oráculos NOT_RUN: no garantía de suficiencia efectiva, N-2 ni implementación. SEG-06 debe desarrollar formación, perfiles, medios e instalaciones y comprobar dependencias reales, sin inventar activos, geometría o disponibilidad. SEG-07 auditará pausas, bajas, vacaciones, relevos, continuidad, cargas, concurrencia, reservas y déficit residual de toda Seguridad conforme a la norma de suficiencia; no usar Marines, custodia, patrullas ni otros departamentos como reserva automática. **LUZ VERDE A SEG-06 — Formación, medios, instalaciones y apoyo, profundidad MUY ALTA**, en exclusiva #288, conforme a hoja de ruta. No avanzar a SEG-07 sin nueva autorización. Sin Codex, MSI, implementación, contratos, workflows, fusión, #274, #320, #321 ni CoreRPG.
Esta resolución prevalece sobre estados históricos de propuesta o espera de autorización. Se conserva el contenido auditado y las cifras históricas de SEG-01–04.
