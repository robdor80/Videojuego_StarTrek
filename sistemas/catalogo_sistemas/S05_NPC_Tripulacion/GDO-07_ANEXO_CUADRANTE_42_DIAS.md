# GDO-07 — Anexo A: cuadrante reproducible de 42 días

**Estado:** fixture documental; calendario relativo hipotético, no fecha de campaña ni agenda real. D1 lunes civil, 08:00; D42 domingo, Gamma termina lunes civil D43 08:00. El tramo Gamma del lunes D1 00–08 pertenece a D0, fuera de ventana. [Cuadrante aprobado](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [GDO-03](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md), [GDO-05](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md). No crear turnos independientes por servicio.

## A1. Reglas y reproducción

Día operativo D: Alpha 08–16 D, Beta 16–00 D+1, Gamma 00–08 D+1. Los seis turnos transversales siguen tabla aprobada T1/T2/T3, T6/T1/T2, T5/T6/T1, T4/T5/T6, T3/T4/T5, T2/T3/T4. Cada turno aporta OPS + H01–03 + TR01–04 + AL01–02 =10; resto saliente/libre, no reserva. Cada franja fija tiene sus propios equipos SG (p.ej. A-tierra-1 distinto de G-tierra-1); para cada **día civil de inicio**, tierra 1 descansa L/M, 2 X/J, 3 V/S; distribución 1 trabaja L–V, 2 X–D. Los días de Gamma son los del día civil siguiente, también en cruces de semana. Cuatro jefaturas agenda excluidas.

Pseudocódigo reproducible:
```text
for D = 1..42:
  R = tabla_turnos[(D-1) mod 6]
  for f = 0..2:
    w = (D-1 + (1 if f == 2 else 0)) mod 7
    G = [1,2,3] except teams resting on w
    L = [1 if w<=4, 2 if w>=2] (omit false)
    nominal = 10 + 6*len(G) + 3*len(L)
    record D, f, R[f], G, L, nominal
    assert each role has one planned rota holder
```
Celdas: turno activo / IDs equipos tierra / IDs equipos distribución / personas programadas nominales. IDs locales al servicio y franja, no NPC ni identificadores runtime.

| D | Civil D/D+1 | Alpha | Beta | Gamma |
|---:|---|---|---|---|
| 1 | L/M | T1 / 23 / 1 / 25 | T2 / 23 / 1 / 25 | T3 / 23 / 1 / 25 |
| 2 | M/X | T6 / 23 / 1 / 25 | T1 / 23 / 1 / 25 | T2 / 13 / 12 / 28 |
| 3 | X/J | T5 / 13 / 12 / 28 | T6 / 13 / 12 / 28 | T1 / 13 / 12 / 28 |
| 4 | J/V | T4 / 13 / 12 / 28 | T5 / 13 / 12 / 28 | T6 / 12 / 12 / 28 |
| 5 | V/S | T3 / 12 / 12 / 28 | T4 / 12 / 12 / 28 | T5 / 12 / 2 / 25 |
| 6 | S/D | T2 / 12 / 2 / 25 | T3 / 12 / 2 / 25 | T4 / 123 / 2 / 31 |
| 7 | D/L | T1 / 123 / 2 / 31 | T2 / 123 / 2 / 31 | T3 / 23 / 1 / 25 |
| 8 | L/M | T6 / 23 / 1 / 25 | T1 / 23 / 1 / 25 | T2 / 23 / 1 / 25 |
| 9 | M/X | T5 / 23 / 1 / 25 | T6 / 23 / 1 / 25 | T1 / 13 / 12 / 28 |
| 10 | X/J | T4 / 13 / 12 / 28 | T5 / 13 / 12 / 28 | T6 / 13 / 12 / 28 |
| 11 | J/V | T3 / 13 / 12 / 28 | T4 / 13 / 12 / 28 | T5 / 12 / 12 / 28 |
| 12 | V/S | T2 / 12 / 12 / 28 | T3 / 12 / 12 / 28 | T4 / 12 / 2 / 25 |
| 13 | S/D | T1 / 12 / 2 / 25 | T2 / 12 / 2 / 25 | T3 / 123 / 2 / 31 |
| 14 | D/L | T6 / 123 / 2 / 31 | T1 / 123 / 2 / 31 | T2 / 23 / 1 / 25 |
| 15 | L/M | T5 / 23 / 1 / 25 | T6 / 23 / 1 / 25 | T1 / 23 / 1 / 25 |
| 16 | M/X | T4 / 23 / 1 / 25 | T5 / 23 / 1 / 25 | T6 / 13 / 12 / 28 |
| 17 | X/J | T3 / 13 / 12 / 28 | T4 / 13 / 12 / 28 | T5 / 13 / 12 / 28 |
| 18 | J/V | T2 / 13 / 12 / 28 | T3 / 13 / 12 / 28 | T4 / 12 / 12 / 28 |
| 19 | V/S | T1 / 12 / 12 / 28 | T2 / 12 / 12 / 28 | T3 / 12 / 2 / 25 |
| 20 | S/D | T6 / 12 / 2 / 25 | T1 / 12 / 2 / 25 | T2 / 123 / 2 / 31 |
| 21 | D/L | T5 / 123 / 2 / 31 | T6 / 123 / 2 / 31 | T1 / 23 / 1 / 25 |
| 22 | L/M | T4 / 23 / 1 / 25 | T5 / 23 / 1 / 25 | T6 / 23 / 1 / 25 |
| 23 | M/X | T3 / 23 / 1 / 25 | T4 / 23 / 1 / 25 | T5 / 13 / 12 / 28 |
| 24 | X/J | T2 / 13 / 12 / 28 | T3 / 13 / 12 / 28 | T4 / 13 / 12 / 28 |
| 25 | J/V | T1 / 13 / 12 / 28 | T2 / 13 / 12 / 28 | T3 / 12 / 12 / 28 |
| 26 | V/S | T6 / 12 / 12 / 28 | T1 / 12 / 12 / 28 | T2 / 12 / 2 / 25 |
| 27 | S/D | T5 / 12 / 2 / 25 | T6 / 12 / 2 / 25 | T1 / 123 / 2 / 31 |
| 28 | D/L | T4 / 123 / 2 / 31 | T5 / 123 / 2 / 31 | T6 / 23 / 1 / 25 |
| 29 | L/M | T3 / 23 / 1 / 25 | T4 / 23 / 1 / 25 | T5 / 23 / 1 / 25 |
| 30 | M/X | T2 / 23 / 1 / 25 | T3 / 23 / 1 / 25 | T4 / 13 / 12 / 28 |
| 31 | X/J | T1 / 13 / 12 / 28 | T2 / 13 / 12 / 28 | T3 / 13 / 12 / 28 |
| 32 | J/V | T6 / 13 / 12 / 28 | T1 / 13 / 12 / 28 | T2 / 12 / 12 / 28 |
| 33 | V/S | T5 / 12 / 12 / 28 | T6 / 12 / 12 / 28 | T1 / 12 / 2 / 25 |
| 34 | S/D | T4 / 12 / 2 / 25 | T5 / 12 / 2 / 25 | T6 / 123 / 2 / 31 |
| 35 | D/L | T3 / 123 / 2 / 31 | T4 / 123 / 2 / 31 | T5 / 23 / 1 / 25 |
| 36 | L/M | T2 / 23 / 1 / 25 | T3 / 23 / 1 / 25 | T4 / 23 / 1 / 25 |
| 37 | M/X | T1 / 23 / 1 / 25 | T2 / 23 / 1 / 25 | T3 / 13 / 12 / 28 |
| 38 | X/J | T6 / 13 / 12 / 28 | T1 / 13 / 12 / 28 | T2 / 13 / 12 / 28 |
| 39 | J/V | T5 / 13 / 12 / 28 | T6 / 13 / 12 / 28 | T1 / 12 / 12 / 28 |
| 40 | V/S | T4 / 12 / 12 / 28 | T5 / 12 / 12 / 28 | T6 / 12 / 2 / 25 |
| 41 | S/D | T3 / 12 / 2 / 25 | T4 / 12 / 2 / 25 | T5 / 123 / 2 / 31 |
| 42 | D/L | T2 / 123 / 2 / 31 | T3 / 123 / 2 / 31 | T4 / 23 / 1 / 25 |

## A2. Resultados calculados

- 42 días ×3 =126 guardias; 10 plazas ×126 =1260 jornadas-persona rotatorias, 10080 h. Cada turno aparece 7 veces en cada franja, 21 guardias/42 días por persona =168 h; 21 fases S/L/L, sin guardia ordinaria. Descanso nominal 24h M→T, 24h T→N, 72h N→M; no tiempo de formación añadido.
- Tierra: 9 equipos ×30 jornadas ×6 personas ×8 h =12960 h-persona; 15 jornadas-equipo/semana/franja frente a 14 para dos diarios; 90 jornadas-equipo por franja en 42 días. Cada equipo tiene 30 días de trabajo y 12 de descanso. Margen 6 jornadas-equipo/franja/42 días, concentradas en domingo civil; no trasladable de forma automática. Distribución: 6×30×3×8 =4320 h-persona; 10 jornadas-equipo/semana/franja frente a 7 para uno diario; 60 jornadas-equipo/franja, margen 18 por 42 días, concentrado X/J/V. Cada uno 30 jornadas, 12 descansos.
- **Total 27360 h-persona** (10080+12960+4320), 4560 h/semana nominales, excluidas agendas. No horas útiles ni disponibles.
- Distribución nominal por guardia: 25 personas: 54 guardias; 28 personas: 54 guardias; 31 personas: 18 guardias. Cada franja suma 9120 h-persona nominales; máximo de diseño 34 no alcanzado en este fixture concreto (domingo tierra 3 equipos y distribución 1; X/J/V tierra 2 y distribución 2). 25–34 sigue envolvente potencial al cambiar descansos; aquí 25–31.
- Relevo 16/00/08 no tiene solape nominal: verificar entrega efectiva antes de liberar titular, llegada/preparación y entrega. Si necesita solape, programar dentro de agenda autorizada, contabilizar tiempo adicional y descanso. Si relevo no llega, mantener cobertura segura solo si aptitud/autoridad permiten, escalar y registrar déficit; no prolongación ilimitada.

## A3. Ausencias explícitas sobre calendario (base sin reserva nueva)

| Caso | Inyección y guardias | Efecto real y solución documental |
|---|---|---|
| Vacaciones ejemplo de titular OPS T1 durante D1–D7 | D1 A, D2 B, D3 G (civil D4), D7 A; 4 guardias, 32h; no asignación D4–D6 | 4 vacantes críticas, no 7; sin SG plenamente habilitado confirmado hay déficit. Cobertura técnica de minutos no sustituye titular. |
| Baja inesperada TR02 T2 | D8 Gamma T2 (civil D9), supuesto desde 02:00 hasta 08:00 | 6h sin operador TR02; TR03 personas solo si habilitado; segunda operación se difiere, urgencia primero. |
| Formación H02 T5 | D3 Alpha T5, 10–12 hipotético | H02 no disponible 2h, programar formación fuera de asignación crítica o relevo habilitado; H01 no abandona dirección, suspender reserva de plazas incompatible. |
| Jefe institucional y equipo tierra ausentes | D9 Alpha martes civil: equipos 2 y 3; equipo 2 falta y jefe megahangar no disponible | Queda equipo 3 (6), H01 dirige guardia, no interinidad automática. Dos trabajos de 6 incompatibles: serializar, déficit del objetivo de 2 equipos. |
| Dos ausencias entre especialidades | D15 Gamma (civil martes): turno T1, tierra 2/3 y distribución 1; TR01 y operador distribución 1 ausentes | Falta dirección T y equipo distribución incompleto (2); una suplencia no resuelve ambas. No habilitación por rango. |
| Vacaciones equipo tierra 1 semana civil completa | Por franja 5 jornadas perdidas: 10 frente a 14, déficit mínimo 4 jornadas-equipo aun redistribuyendo descansos de restantes | X/J y V/S queda uno, D dos; aplazar o refuerzo real. |
| Vacaciones equipo distribución 1 semana completa | Restan 5 frente a 7, déficit dos días L/M; X/J/V se pierde solape, S/D sin cambio | No se resuelve con promedio; registro no equivale a equipo físico. |
| Ausencia simultánea nocturna y relevo | D21 Gamma civil lunes D22 T1, D22 Alpha T4; falta AL01 de T1 y H01 de T4; disponibilidad de jefe no acreditada | Dos huecos secuenciales; no prolongar al mismo sustituto automáticamente. |

**Sensibilidad**, no política de vacaciones: indisponibilidad no cubierta de 5/10/15% de 1260 jornadas rotatorias =63/126/189 jornadas-persona (504/1008/1512 h), distribución desconocida. Tierra 1620 jornadas-persona, pérdidas 81/162/243; distribución 540, pérdidas 27/54/81. No equivale a cobertura perdida uniforme ni a reserva necesaria idéntica. Una ausencia de OPS de una guardia ya es crítica; una ausencia de operador diferible puede no serlo. Aplicar a identidades/roles concretos, no redondear 6×0,95 a equipo válido. No política anual ni legislación terrestre.

## A4. Fixture de reserva ratificada en diseño, condicionado a disponibilidad efectiva

Dos perfiles distintos ratificados por Maestro: RO (OPS titular) y RL (dirección local). Para cada perfil y franja, dos tenientes SG fijos: uno trabaja L–V, otro X–D (idéntico calendario a distribución, distinto personal). 6 por perfil, 12 en total. Cada perfil aporta 1–2 programados/franja, 30 jornadas/persona, 1440 h por perfil en 42 días; +2880 h totales, 30240 h-persona base+reserva, fuera agendas. Mínimo calendario conjunto dos personas por guardia; tres días civiles de solape de ambos perfiles, 4 días sin solape. No equivalencia de licencias; si uno está ausente, faltará perfil en los cuatro días de cobertura simple que le afecten. No usar libres. En D21 G y D22 A hay RL distintos; D1 A/D2 B/D3 G/D7 A tienen RO distintos o de su misma franja según calendario. Vacación OPS T1 de A3: cuatro guardias cubribles si RO apto, autorizado, disponible y presente a relevo; se planifica llegada anticipada. Una baja imprevista no elimina tránsito. Si simultáneamente falta RO de servicio y OPS, no cobertura garantizada. No considerar este fixture una agenda real. Base histórica 136 más reserva ratificada 12 =148; la disponibilidad efectiva sigue condicionada.


### Conciliación aprobada GDO-07

[Dictamen](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630147997): 148 ratificados. A4: 54 guardias de 27, 54 de 32, 18 de 33; total 30240 h-persona/42 días excluidas agendas, 5040 h/semana. En cada franja 18/18/6 guardias respectivamente; potencial 27–38 no máximo del fixture. No suficiencia efectiva certificada.
