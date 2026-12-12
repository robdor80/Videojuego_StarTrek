# S05 — SEG-02: anexo de cuadrante, carga y escenarios de vigilancia

11/12/2026. [Expediente principal](./SEG-02_SEGURIDAD_INTERIOR_PATRULLAS_VIGILANCIA.md), [norma de suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md). Fixture documental de diseño parcial, no auditoría integral SEG-07 ni calendario de campaña. D1 lunes, Alpha/Beta mismo civil; Gamma siguiente civil. Seis turnos 3×3 aprobados. Cada turno 27 personas: 1 TC, 1 T, 13 TJ, 12 A; tres coordinación, diez binomios territoriales y dos móviles. Brixon fuera del cuadrante. No otros efectivos.

## A. Cuadrante reproducible de 42 días

Cada celda de guardia indica el turno de 27 oficiales; las identidades de cada turno no se repiten simultáneamente. Total diario 81 jornadas-persona (no simultáneos).

| Día | Civil D/D+1 | Alpha 08–16 | Beta 16–00 | Gamma 00–08 | Jornadas-persona |
|---:|---|---|---|---|---:|
| 1 | L/M | T1 | T2 | T3 | 81 |
| 2 | M/X | T6 | T1 | T2 | 81 |
| 3 | X/J | T5 | T6 | T1 | 81 |
| 4 | J/V | T4 | T5 | T6 | 81 |
| 5 | V/S | T3 | T4 | T5 | 81 |
| 6 | S/D | T2 | T3 | T4 | 81 |
| 7 | D/L | T1 | T2 | T3 | 81 |
| 8 | L/M | T6 | T1 | T2 | 81 |
| 9 | M/X | T5 | T6 | T1 | 81 |
| 10 | X/J | T4 | T5 | T6 | 81 |
| 11 | J/V | T3 | T4 | T5 | 81 |
| 12 | V/S | T2 | T3 | T4 | 81 |
| 13 | S/D | T1 | T2 | T3 | 81 |
| 14 | D/L | T6 | T1 | T2 | 81 |
| 15 | L/M | T5 | T6 | T1 | 81 |
| 16 | M/X | T4 | T5 | T6 | 81 |
| 17 | X/J | T3 | T4 | T5 | 81 |
| 18 | J/V | T2 | T3 | T4 | 81 |
| 19 | V/S | T1 | T2 | T3 | 81 |
| 20 | S/D | T6 | T1 | T2 | 81 |
| 21 | D/L | T5 | T6 | T1 | 81 |
| 22 | L/M | T4 | T5 | T6 | 81 |
| 23 | M/X | T3 | T4 | T5 | 81 |
| 24 | X/J | T2 | T3 | T4 | 81 |
| 25 | J/V | T1 | T2 | T3 | 81 |
| 26 | V/S | T6 | T1 | T2 | 81 |
| 27 | S/D | T5 | T6 | T1 | 81 |
| 28 | D/L | T4 | T5 | T6 | 81 |
| 29 | L/M | T3 | T4 | T5 | 81 |
| 30 | M/X | T2 | T3 | T4 | 81 |
| 31 | X/J | T1 | T2 | T3 | 81 |
| 32 | J/V | T6 | T1 | T2 | 81 |
| 33 | V/S | T5 | T6 | T1 | 81 |
| 34 | S/D | T4 | T5 | T6 | 81 |
| 35 | D/L | T3 | T4 | T5 | 81 |
| 36 | L/M | T2 | T3 | T4 | 81 |
| 37 | M/X | T1 | T2 | T3 | 81 |
| 38 | X/J | T6 | T1 | T2 | 81 |
| 39 | J/V | T5 | T6 | T1 | 81 |
| 40 | V/S | T4 | T5 | T6 | 81 |
| 41 | S/D | T3 | T4 | T5 | 81 |
| 42 | D/L | T2 | T3 | T4 | 81 |

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
for d=1..42:
 for f=0..2:
  w=(d-1+(f==2))%7
  t=turnos[(d-1)%6][f]
  record(d,w,f,t,27)
assert each_turn_each_shift == 7
assert total_guardias == 126
assert total_jornadas_persona == 3402
assert total_horas_persona == 27216
```

| Componente | Guardias-persona /42 días | h-persona nominales |
|---|---:|---:|
| Dirección/coord. (3 por guardia) | 378 | 3024 |
| Territoriales (20) | 2520 | 20160 |
| Móviles (4) | 504 | 4032 |
| **Total** | **3402** | **27216** |

162 personas ×21 guardias ×8h=27216. Cada turno siete Alpha, siete Beta, siete Gamma; descansos nominales 24h M→T, 24h T→N, 72h N→M, sin saliente/libre asignado. 21 días sin guardia nominal por 42 contando saliente. No horas netas de patrulla ni capacidad de reserva. SG Brixon no sumado: ejemplo 5×8, 30 jornadas/240h si agenda así, nunca garantiza disponibilidad.

## B. Capacidad y sensibilidad

Capacidad ilustrativa 390 min-pareja/guardia =480-20 coordinación-70 pausas de dos personas; 12 parejas×126×390/60=9828 h-pareja teóricas en 42 días (10 territoriales 8190; 2 móviles 1638), equivalentes a 19656 h-persona de actividad conjunta si ambas personas ocupadas; no incluir actividad individual ni 3 coordinación. 3×425 min×126/60=2677,5 h-persona teóricas de coordinación tras 20+35 min por persona; no cobertura de cada función asegurada. Saldo territorial por franja 1215/1160/2075 min-pareja, no fungible sin tiempo ni autorización; móvil 780 min-pareja por guardia antes de avisos. Totales de carga territorial 42 días = 42×(2685+2740+1825)/60=5075 h-pareja ilustrativas. Carga +20%: D1 Beta 384, D2 Beta 372, E1 Beta 378, C Alpha 372, G Alpha 360; D1 solo 6 min de saldo, un aviso de 30 min desborda. +30% D1 Beta 416 >390, déficit 26; E1 Beta 409,5 >390, déficit 19,5. Reprogramar tareas compatibles, usar apoyo real y medir persistencia, no inventar capacidad. 5/10/15% indisponibilidad no cubierta de 3402 jornadas ≈170/340/510 jornadas (1360/2720/4080h redondeadas), no pronóstico; pérdida de un perfil puede causar déficit con porcentaje menor. Una ausencia de una persona en un binomio elimina capacidad de tareas a dos hasta relevo; no declarar un individuo pareja. Un móvil comprometido para completar binomio pierde independencia si su segundo no tiene trabajo compatible. Si se cubre baja con actor de otro equipo, registrar origen descompletado.

## C. Escenarios documentales de consistencia

Supuestos ilustrativos: aviso ordinario 15 min tránsito+60 atención+15 entrega=90 min, tránsito local 5–15 min según ruta supuesta, relevo 10 min, pausa 10/20/5, tiempos sin medición. No rutas concretas ni instrucciones reales de intervención. PASS solo aritmética/regla, CONDICIONADO disponibilidad/licencias/medio, DÉFICIT carencia real. No certificar runtime.

| ID | Inyección y respuesta esperada | Resultado |
|---|---|---|
| A | D1 Alpha T1, 27 programados; Brixon en despacho, 01 dirección, 02 campo, 03 avisos. Doce pares identificados, sin duplicar TÁCTICA. | PASS calendario |
| B | D1 Beta T2, D1 y D2 atienden tareas simultáneas; 320+310=630 min-pareja >390 de un solo par. A3 divide carga; si una pareja ausente, la otra no absorbe todo. | CONDICIONADO |
| C | D2 Alpha T6, dos avisos de 90 min coinciden; M1/M2 distintos aceptan, cada uno en ubicación real; un tercer aviso requiere disponibilidad/cola. A2 solo un móvil, déficit de concurrencia inmediata. | CONDICIONADO |
| D | D3 Gamma T1 civil jueves, H necesita enlace al puente de batalla; no ruta inventada, solo transición válida. Si no disponible, reportar bloqueo y alternativa, no aparición instantánea. | CONDICIONADO/DÉFICIT |
| E | D3 Alpha T5, patrullero C pide aseo 10 min, su pareja realiza tarea individual compatible o se pausa trabajo conjunto; M1 puede apoyar si realmente disponible. No afirmar pareja completa sin dos. | CONDICIONADO |
| F | D4 Beta T5, baja imprevista de integrante D1, móvil M1 presta miembro cualificado; M1 pierde capacidad de pareja. Si M2 ocupado, tercer aviso espera o escala. | CONDICIONADO/DÉFICIT |
| G | D5 Gamma T5 civil sábado, 01 enferma y 02 asume guardia por delegación válida si apto; 02 no sigue coordinando campo automáticamente, 03 conserva avisos; falta relevo acreditado de campo, escalar. | DÉFICIT de cobertura completa |
| H | D6 Alpha T2, 03 precisa comida, 02 recibe avisos solo si habilitado y actividad de campo protegida; de no ser posible relevo real, registrar pausa aplazada y necesidad SEG-07. No negar descanso rutinario. | CONDICIONADO/DÉFICIT |
| I | D7 Alpha T1, Brixon asume mando institucional legítimo. 01 dirige guardia de Seguridad; para ausencia prolongada, interinidad TC distinta o relevo del origen. No usar a 01 en dos trabajos simultáneos. | CONDICIONADO |
| J | D8 Beta T1, D1 y E1 tienen avisos, M1 en tránsito, M2 en pausa; no teletransportar ni cancelar pausa por rutina, 02 reprioriza/escala si urgencia real. | CONDICIONADO/DÉFICIT |
| K | D9 Alpha T5, 09:00 solicitud de acceso privado, persona afirma ser oficial superior; S18 autentica/autoriza, no abrir por rango, no revelar presencia. SEG-03 desarrolla función dedicada si necesaria. | PASS regla |
| L | D10 Beta T5, incidente técnico/médico: ING/Medicina autoridad profesional, Seguridad protege y asiste; GDO opera transporte, no duplica funciones. | PASS regla; capacidad condicionada |
| M | D11 Gamma T5 civil viernes (D11 jueves operativo): Aviso persistente con cambio a Alpha D12; entregar estado, actor/medio, pendiente y evidencia sin reinicio. | CONDICIONADO |
| N | Titular A de T1 tiene permiso D1–D7; cubre D1 Alpha/D2 Beta/D3 Gamma/D7 Alpha (32h), no siete días enteros. Sin reserva acreditada, cuatro guardias pierden capacidad conjunta de A; replanificar legítimamente. | DÉFICIT si no relevo |
| O | Curso 4h coincide guardia y pausa; aprendiz no sustituye titular, mentor también consume tiempo; reprogramar si falta relevo. | CONDICIONADO |
| P | Alertas simultáneas exceden atención inicial; activar autoridad/servicio competente cuando exista, no declarar equipos especializados de SEG-05 ya disponibles, Marines ausentes no cuentan. | DÉFICIT residual |
| Q | Actor UE no visible: patrulla lógica mantiene agenda y ubicación, observaciones solo por fuente real; al materializar respeta continuidad, no duplicado. | PASS regla; QA pendiente |
| R | H de baja actividad durante semanas; evaluar A5 con demanda, rutas y tiempo reales; reasignar trabajo compatible antes de reducir, no afirmar cobertura de dos ámbitos a la vez. | CONDICIONADO |
| S | D1 Beta ejemplo pico +30% D1/E1, déficits 26 y 19,5 min-pareja; M1/M2 ya atendiendo, registrar cola, reprogramar diferible y evaluar persistencia en SEG-07. | DÉFICIT carga |
| T | Aviso y descanso, un equipo llega tarde al relevo; preservar autoridad vigente y evidencia, no inventar relevo instantáneo, extensión excepcional apta/autorizada y recuperación. | CONDICIONADO |

Caso micro de exclusividad, D2 Alpha: M1 y M2 reciben a 10:00 dos avisos ficticios, cada uno 10:00–10:15 tránsito, 10:15–11:15 atención, 11:15–11:30 entrega/registro. A 10:20 nueva solicitud territorial de 30 min, no contar móvil libre hasta 11:30; si diferible, espera 70 min hipotéticos o actor territorial realmente apto y libre. Si urgente, autoridad reprioriza y entrega de forma segura o escala déficit. Pausa 10:30 de un territorial no se considera cubierta por móviles ocupados. No SLA ni itinerario real. No atribuir resultado exitoso por completar temporizador.

## D. Criterios de validación futura

1. Censo 162 nuevos rotatorios, 163 Seguridad con Brixon, 716 parcial condicionado, 554 vigente.
2. 27 por guardia, 126 guardias/42 días, horas verificables, descanso real.
3. Identidad, destino, cualificación, aptitud y autoridad válidos; no más de una asignación incompatible por persona.
4. Patrulla territorial no equivale a cobertura total de anillo, no crear presencia en cada puerta.
5. Dos pares móviles no son reserva permanente; reasignación y déficits registrados.
6. Dirección 01 única, 02 y 03 no absorben dos funciones incompatibles; suplencia legítima.
7. Brixon sucesión e interinidad departamental separadas.
8. S18 autoriza, S12 resuelve tránsito, privacidad y evidencia; no omnisciencia.
9. ING/GDO/Medicina/Táctica/PED no duplicados; apoyo solo legítimo y disponible.
10. Agenda y observación autónoma, ausencia del jugador, actores UE por relevancia, Core autoritativo.
11. Pausas, bajas, vacaciones, formación, tránsito, medios, recuperación, carga real y simultaneidad a auditar SEG-07.
12. No aprobación de SEG-03–08 ni implementación por este anexo.


### Ratificación del propietario y autorización SEG-03 — 11/12/2026
El propietario en conversación S05 recomienda aprobar SEG-02 y autorizar SEG-03 y ordena desarrollar. Se registra aprobación de diseño SEG-02: **+162 rotatorios**, 27 por guardia, 3 coordinación+10 binomios territoriales+2 móviles, 6 TC/6 T/78 TJ/72 A. Seguridad 163 incluyendo Brixon, unión parcial **716**. No certifica suficiencia, conservar pendientes SEG-07. [SEG-03](./SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md) entregado para evaluación, sin iniciar SEG-04.
