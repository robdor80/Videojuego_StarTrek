# S05 — Ingeniería: anexo A, cuadrante reproducible de 42 días

Fixture hipotético, no calendario de campaña ni agendas reales. D1 lunes 08:00; D42 Gamma acaba lunes civil D43 08:00. Alpha 08–16, Beta 16–00, Gamma 00–08 día civil siguiente. Turnos transversales aprobados, seis equipos, 18 rotatorios ING cada guardia (incluido ingeniero del puente). Referencias [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md), [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md), [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md), [ING-06](./ING-06_SERVICIO_GENERAL_REFUERZOS_CONTINGENCIAS.md). Escenario A3 propuesto, no ratificado.

## A1. Tabla calculada

Cada celda: turno / base (IDs equipos daños, IDs coordinadores, IDs mantenimiento, número reserva) / A3 (IDs equipos daños, IDs programados **por cada uno de siete perfiles independientes** de reserva) / total base→A3. Coordinadores y mantenimiento no cambian. Identidades por franja y servicio distintas. Excluye 3 ayudantes y 10 agendas; no sumar personal de otras ramas.

| D | civil D/D+1 | Alpha | Beta | Gamma |
|---:|---|---|---|---|
| 1 | L/M | T1 / 2345-2-235-5 / 23456-23 / 60→75 | T2 / 2345-2-23-5 / 23456-23 / 56→71 | T3 / 3456-2-—-6 / 34567-23 / 49→63 |
| 2 | M/X | T6 / 3456-2-234-6 / 34567-23 / 61→75 | T1 / 3456-2-23-6 / 34567-23 / 57→71 | T2 / 1456-12-—-6 / 14567-13 / 50→64 |
| 3 | X/J | T5 / 1456-12-134-6 / 14567-13 / 62→76 | T6 / 1456-12-13-6 / 14567-13 / 58→72 | T1 / 1256-1-—-6 / 12567-13 / 49→63 |
| 4 | J/V | T4 / 1256-1-1345-6 / 12567-13 / 65→79 | T5 / 1256-1-13-6 / 12567-13 / 57→71 | T6 / 1236-1-—-5 / 12367-12 / 48→63 |
| 5 | V/S | T3 / 1236-1-1245-5 / 12367-12 / 64→79 | T4 / 1236-1-12-5 / 12367-12 / 56→71 | T5 / 12346-12-—-6 / 12347-12 / 56→64 |
| 6 | S/D | T2 / 12346-12-1245-6 / 12347-12 / 72→80 | T3 / 12346-12-12-6 / 12347-12 / 64→72 | T4 / 12345-12-—-6 / 12345-123 / 56→71 |
| 7 | D/L | T1 / 12345-12-1235-6 / 12345-123 / 72→87 | T2 / 12345-12-123-6 / 12345-123 / 68→83 | T3 / 2345-2-—-5 / 23456-23 / 48→63 |
| 8 | L/M | T6 / 2345-2-235-5 / 23456-23 / 60→75 | T1 / 2345-2-23-5 / 23456-23 / 56→71 | T2 / 3456-2-—-6 / 34567-23 / 49→63 |
| 9 | M/X | T5 / 3456-2-234-6 / 34567-23 / 61→75 | T6 / 3456-2-23-6 / 34567-23 / 57→71 | T1 / 1456-12-—-6 / 14567-13 / 50→64 |
| 10 | X/J | T4 / 1456-12-134-6 / 14567-13 / 62→76 | T5 / 1456-12-13-6 / 14567-13 / 58→72 | T6 / 1256-1-—-6 / 12567-13 / 49→63 |
| 11 | J/V | T3 / 1256-1-1345-6 / 12567-13 / 65→79 | T4 / 1256-1-13-6 / 12567-13 / 57→71 | T5 / 1236-1-—-5 / 12367-12 / 48→63 |
| 12 | V/S | T2 / 1236-1-1245-5 / 12367-12 / 64→79 | T3 / 1236-1-12-5 / 12367-12 / 56→71 | T4 / 12346-12-—-6 / 12347-12 / 56→64 |
| 13 | S/D | T1 / 12346-12-1245-6 / 12347-12 / 72→80 | T2 / 12346-12-12-6 / 12347-12 / 64→72 | T3 / 12345-12-—-6 / 12345-123 / 56→71 |
| 14 | D/L | T6 / 12345-12-1235-6 / 12345-123 / 72→87 | T1 / 12345-12-123-6 / 12345-123 / 68→83 | T2 / 2345-2-—-5 / 23456-23 / 48→63 |
| 15 | L/M | T5 / 2345-2-235-5 / 23456-23 / 60→75 | T6 / 2345-2-23-5 / 23456-23 / 56→71 | T1 / 3456-2-—-6 / 34567-23 / 49→63 |
| 16 | M/X | T4 / 3456-2-234-6 / 34567-23 / 61→75 | T5 / 3456-2-23-6 / 34567-23 / 57→71 | T6 / 1456-12-—-6 / 14567-13 / 50→64 |
| 17 | X/J | T3 / 1456-12-134-6 / 14567-13 / 62→76 | T4 / 1456-12-13-6 / 14567-13 / 58→72 | T5 / 1256-1-—-6 / 12567-13 / 49→63 |
| 18 | J/V | T2 / 1256-1-1345-6 / 12567-13 / 65→79 | T3 / 1256-1-13-6 / 12567-13 / 57→71 | T4 / 1236-1-—-5 / 12367-12 / 48→63 |
| 19 | V/S | T1 / 1236-1-1245-5 / 12367-12 / 64→79 | T2 / 1236-1-12-5 / 12367-12 / 56→71 | T3 / 12346-12-—-6 / 12347-12 / 56→64 |
| 20 | S/D | T6 / 12346-12-1245-6 / 12347-12 / 72→80 | T1 / 12346-12-12-6 / 12347-12 / 64→72 | T2 / 12345-12-—-6 / 12345-123 / 56→71 |
| 21 | D/L | T5 / 12345-12-1235-6 / 12345-123 / 72→87 | T6 / 12345-12-123-6 / 12345-123 / 68→83 | T1 / 2345-2-—-5 / 23456-23 / 48→63 |
| 22 | L/M | T4 / 2345-2-235-5 / 23456-23 / 60→75 | T5 / 2345-2-23-5 / 23456-23 / 56→71 | T6 / 3456-2-—-6 / 34567-23 / 49→63 |
| 23 | M/X | T3 / 3456-2-234-6 / 34567-23 / 61→75 | T4 / 3456-2-23-6 / 34567-23 / 57→71 | T5 / 1456-12-—-6 / 14567-13 / 50→64 |
| 24 | X/J | T2 / 1456-12-134-6 / 14567-13 / 62→76 | T3 / 1456-12-13-6 / 14567-13 / 58→72 | T4 / 1256-1-—-6 / 12567-13 / 49→63 |
| 25 | J/V | T1 / 1256-1-1345-6 / 12567-13 / 65→79 | T2 / 1256-1-13-6 / 12567-13 / 57→71 | T3 / 1236-1-—-5 / 12367-12 / 48→63 |
| 26 | V/S | T6 / 1236-1-1245-5 / 12367-12 / 64→79 | T1 / 1236-1-12-5 / 12367-12 / 56→71 | T2 / 12346-12-—-6 / 12347-12 / 56→64 |
| 27 | S/D | T5 / 12346-12-1245-6 / 12347-12 / 72→80 | T6 / 12346-12-12-6 / 12347-12 / 64→72 | T1 / 12345-12-—-6 / 12345-123 / 56→71 |
| 28 | D/L | T4 / 12345-12-1235-6 / 12345-123 / 72→87 | T5 / 12345-12-123-6 / 12345-123 / 68→83 | T6 / 2345-2-—-5 / 23456-23 / 48→63 |
| 29 | L/M | T3 / 2345-2-235-5 / 23456-23 / 60→75 | T4 / 2345-2-23-5 / 23456-23 / 56→71 | T5 / 3456-2-—-6 / 34567-23 / 49→63 |
| 30 | M/X | T2 / 3456-2-234-6 / 34567-23 / 61→75 | T3 / 3456-2-23-6 / 34567-23 / 57→71 | T4 / 1456-12-—-6 / 14567-13 / 50→64 |
| 31 | X/J | T1 / 1456-12-134-6 / 14567-13 / 62→76 | T2 / 1456-12-13-6 / 14567-13 / 58→72 | T3 / 1256-1-—-6 / 12567-13 / 49→63 |
| 32 | J/V | T6 / 1256-1-1345-6 / 12567-13 / 65→79 | T1 / 1256-1-13-6 / 12567-13 / 57→71 | T2 / 1236-1-—-5 / 12367-12 / 48→63 |
| 33 | V/S | T5 / 1236-1-1245-5 / 12367-12 / 64→79 | T6 / 1236-1-12-5 / 12367-12 / 56→71 | T1 / 12346-12-—-6 / 12347-12 / 56→64 |
| 34 | S/D | T4 / 12346-12-1245-6 / 12347-12 / 72→80 | T5 / 12346-12-12-6 / 12347-12 / 64→72 | T6 / 12345-12-—-6 / 12345-123 / 56→71 |
| 35 | D/L | T3 / 12345-12-1235-6 / 12345-123 / 72→87 | T4 / 12345-12-123-6 / 12345-123 / 68→83 | T5 / 2345-2-—-5 / 23456-23 / 48→63 |
| 36 | L/M | T2 / 2345-2-235-5 / 23456-23 / 60→75 | T3 / 2345-2-23-5 / 23456-23 / 56→71 | T4 / 3456-2-—-6 / 34567-23 / 49→63 |
| 37 | M/X | T1 / 3456-2-234-6 / 34567-23 / 61→75 | T2 / 3456-2-23-6 / 34567-23 / 57→71 | T3 / 1456-12-—-6 / 14567-13 / 50→64 |
| 38 | X/J | T6 / 1456-12-134-6 / 14567-13 / 62→76 | T1 / 1456-12-13-6 / 14567-13 / 58→72 | T2 / 1256-1-—-6 / 12567-13 / 49→63 |
| 39 | J/V | T5 / 1256-1-1345-6 / 12567-13 / 65→79 | T6 / 1256-1-13-6 / 12567-13 / 57→71 | T1 / 1236-1-—-5 / 12367-12 / 48→63 |
| 40 | V/S | T4 / 1236-1-1245-5 / 12367-12 / 64→79 | T5 / 1236-1-12-5 / 12367-12 / 56→71 | T6 / 12346-12-—-6 / 12347-12 / 56→64 |
| 41 | S/D | T3 / 12346-12-1245-6 / 12347-12 / 72→80 | T4 / 12346-12-12-6 / 12347-12 / 64→72 | T5 / 12345-12-—-6 / 12345-123 / 56→71 |
| 42 | D/L | T2 / 12345-12-1235-6 / 12345-123 / 72→87 | T3 / 12345-12-123-6 / 12345-123 / 68→83 | T4 / 2345-2-—-5 / 23456-23 / 48→63 |

## A2. Algoritmo y datos de entrada

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
# L=0 ... D=6; listas de pares de descanso, índice+1=ID
Dbase=[[0,1],[1,2],[2,3],[3,4],[4,5],[6,0]]
C=[[0,1],[3,4]]
MA=[[0,1],[2,3],[4,5],[6,0],[1,2]]
MB=[[0,1],[2,3],[4,5]]
Rbase=[[0,1],[3,4],[0,2],[4,5],[1,3],[5,6],[2,4],[6,0]]
Dnuevo=[[i,(i+1)%7] for i=0..6]
Rnuevo=[[0,1],[2,3],[4,5]]
act(rest,w)=[i+1 for i in indices(rest) if w not in rest[i]]
for d=1..42:
 for f=0..2:
  w=(d-1+(f==2))%7
  t=turnos[(d-1)%6][f]
  m=act([MA,MB,[]][f],w)
  b=18+6*len(act(Dbase,w))+len(act(C,w))+4*len(m)+len(act(Rbase,w))
  n=18+6*len(act(Dnuevo,w))+len(act(C,w))+4*len(m)+7*len(act(Rnuevo,w))
  record t,b,n
```

Dbase y Rbase recuperados de ING-02/06. Rbase orden R1a,b R2a,b R3a,b R4a,b. Rnuevo 3 personas por perfil y franja (R1/R2R/R2P/R3E/R3V/R4/RB), 7 perfiles diferentes; el mismo índice en dos perfiles no es una misma persona. Dnuevo modifica descansos del conjunto de siete equipos por franja, no amplía duración individual; equipos 1–6 existentes, 7 nuevo, cambio sujeto a autorización. Cinco equipos cada día, dos descansan. Conservar 3×3 sin cambio.

## A3. Resultados calculados y verificados

| Componente | Base 42 días, h-persona | A3, h-persona |
|---|---:|---:|
| 108 rotatorios (21 guardias cada uno) | 18144 | 18144 |
| Daños 108→126 +6 coordinadores | 27360 | 31680 |
| Mantenimiento 32 técnicos | 7680 | 7680 |
| Reservas 24→63 | 5760 | 15120 |
| Total sin ayudantes/agendas | 58944 | 72624 |
| Ayudantes SG (3×30 jornadas, ejemplo) | 720 | 720 |
| Total sin diez agendas restantes | 59664 | 73344 |

126 guardias, cada turno 7 veces en cada franja, 21 guardias/168 h por rotatorio; 2268 jornadas-persona rotatorias, descanso nominal 24h M→T, 24h T→N, 72h N→M. SG 30 jornadas/240 h cada uno, 12 descansos en 42 días y 16h entre jornadas consecutivas de franja antes de solape. No incorporar salientes/libres como reserva; no reducir descanso por formación. Incremento neto 13680 h nominales (1710 jornadas), no horas de reparación. Rango fixture por franja (base→propuesta): Alpha 60–72 → 75–87, Beta 56–68 → 71–83, Gamma 48–56 → 63–71. Distribución A3 de 126 guardias: 24 de 63, 12 de 64, 30 de 71, 12 de 72, 12 de 75, 6 de 76, 12 de 79, 6 de 80, 6 de 83, 6 de 87. No actores visibles ni presencia efectiva. Restar uno al contar fuera del puente. Ayudantes 1/1/2/2/2/1/1 Alpha, 1/1/0/0/1/1/1 Beta, no titulares ni reserva técnica. Diez agendas: jefe 1, dirección/planificación M 3, I+D 6, sin sumar horas hipotéticas.

- Daños: base 30 jornadas-equipo/franja/semana, mínimo 28 para 4 diarios; con un equipo ausente semana quedan 25, déficit 3; A3 35, cinco diarios, con un equipo perdido quedan 30, cuatro diarios en los cinco días que le tocaban y cinco los otros dos. Cada equipo completo tiene seis perfiles; no vale sumar seis personas incompatibles. Segunda ausencia de equipo puede bajar a tres; ausencia de un miembro puede descompletarlo. Coordinadores siguen 10 jornadas/franja/semana, 1–2 programados; R1 protege dirección sin duplicar 01.
- Reserva base: cada perfil 10 jornadas/franja/semana, 1–2/día, no dos continuos (faltan 4 jornadas para dos diarios). A3 siete perfiles ×15 jornadas/franja/semana; cada uno 2–3 programados (108 guardias de 2 y 18 de 3), con una semana perdida quedan 10, objetivo dos diarios ya no se alcanza (4 jornadas de déficit). Puede sostener uno diario solo con calendario y licencias reales. Reasignar descansos antes de permiso cuando legal y compatible; no prometer N-2.
- Mantenimiento 25/15 jornadas-equipo frente a 21/14 de objetivo nominal; una semana perdida deja 20/10, déficit 1/4 jornadas respecto a objetivo. Es carga diferible según criticidad, no cuatro puestos críticos nocturnos; registrar backlog y ventanas, activar alternativa +8 si carga o repetición justifica. Una segunda ausencia no está garantizada.
- Sensibilidad: 5/10/15% indisponibilidad no cubierta de 2268 jornadas rotatorias ≈113/227/340 (904/1816/2720 h redondeadas); de 3780 jornadas de daños A3 (126 técnicos×30) ≈189/378/567, de 1890 jornadas de reserva A3 ≈95/189/284. No distribuciones ni predicción anual. Una licencia única perdida puede causar déficit aunque porcentaje bajo.
- Solape supuesto entrante 5 min preparación y 5 entrega: 2268×10 min=378 h adicionales de rotatorios, no incluidas; más agenda propia de SG y relevos de trabajo activo. Medir rutas, preparación, transferencia y descanso; si relevo tardío no hay cobertura ficticia.

### Resolución final de Control Maestro — 11/12/2026

[Dictamen oficial ratificado por el propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7632581755). **Ingeniería CERRADA EN DISEÑO (ING-01–08 y auditoría complementaria); A3 ratificada +57 efectivos netos.** Censo vigente **348 Ingeniería (342 fuera del puente), 108 rotatorios +240 SG/agenda; mínimos 1 C/23 TC/105 T/71 TJ/148 A.** Reservas 63: R1 9, R2R 9, R2P 9, R3E 9, R3V 9, R4 9, RB 9; tres por perfil/franja SG fijo 5×8. ING-02 132 (21 equipos de seis y 6 coordinadores), cinco equipos nominales por franja/día, cuatro tras pérdida semanal de uno antes de otras ausencias. Unión parcial vigente **553 = 48 titulares puente +342 ING fuera puente +145 GDO fuera puente +18 reserva Mando**; GDO151 intacto. A4 (+8 mantenimiento) no ratificada, revisar solo si carga/ventanas lo justifican. Los censos, propuestas y estados anteriores se conservan como evidencia histórica y quedan supersedidos por este dictamen en lo relativo a dotación y cierre. Sin subsanaciones documentales pendientes de Ingeniería; permanecen pendientes habilitaciones, medios, ubicación, tiempos, carga y QA efectiva, no garantía N-2. Próximo expediente Seguridad, previa autorización específica; rango de jefe Seguridad pendiente. Sin implementación, fusión ni cambio de workflows.
