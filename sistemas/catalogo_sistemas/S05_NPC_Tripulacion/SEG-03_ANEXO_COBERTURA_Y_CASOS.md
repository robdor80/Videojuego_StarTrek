# S05 — SEG-03: anexo de cobertura, carga y casos de acceso

11/12/2026. [Expediente](./SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md). Fixture documental, no auditoría integral SEG-07 ni pruebas runtime. Los casos existentes [S18-01–24](../../gameplay/access_control/s18_acceptance_cases_v0.1.json) se conservan; aquí se añaden escenarios de personal/autoridad/interfaz, no se reescribe suite. PASS documental=regla/aritmética consistente, CONDICIONADO=depende de cobertura/permiso/medio, DÉFICIT=carencia explícita. No itinerarios ni procedimientos de elusión o combate.

## A. Cuadrante de 42 días

D1 lunes, Gamma civil siguiente, 8 SEG-03 y 35 Seguridad rotatorios (27 SEG-02+8) por guardia. Cada turno posee identidades distintas, no duplicadas. Últimas columnas jornadas-persona diarias, no presencia simultánea.

| Día | Civil D/D+1 | Alpha | Beta | Gamma | SEG-03 | SEG-02+03 |
|---:|---|---|---|---|---:|---:|
| 1 | L/M | T1 | T2 | T3 | 24 | 105 |
| 2 | M/X | T6 | T1 | T2 | 24 | 105 |
| 3 | X/J | T5 | T6 | T1 | 24 | 105 |
| 4 | J/V | T4 | T5 | T6 | 24 | 105 |
| 5 | V/S | T3 | T4 | T5 | 24 | 105 |
| 6 | S/D | T2 | T3 | T4 | 24 | 105 |
| 7 | D/L | T1 | T2 | T3 | 24 | 105 |
| 8 | L/M | T6 | T1 | T2 | 24 | 105 |
| 9 | M/X | T5 | T6 | T1 | 24 | 105 |
| 10 | X/J | T4 | T5 | T6 | 24 | 105 |
| 11 | J/V | T3 | T4 | T5 | 24 | 105 |
| 12 | V/S | T2 | T3 | T4 | 24 | 105 |
| 13 | S/D | T1 | T2 | T3 | 24 | 105 |
| 14 | D/L | T6 | T1 | T2 | 24 | 105 |
| 15 | L/M | T5 | T6 | T1 | 24 | 105 |
| 16 | M/X | T4 | T5 | T6 | 24 | 105 |
| 17 | X/J | T3 | T4 | T5 | 24 | 105 |
| 18 | J/V | T2 | T3 | T4 | 24 | 105 |
| 19 | V/S | T1 | T2 | T3 | 24 | 105 |
| 20 | S/D | T6 | T1 | T2 | 24 | 105 |
| 21 | D/L | T5 | T6 | T1 | 24 | 105 |
| 22 | L/M | T4 | T5 | T6 | 24 | 105 |
| 23 | M/X | T3 | T4 | T5 | 24 | 105 |
| 24 | X/J | T2 | T3 | T4 | 24 | 105 |
| 25 | J/V | T1 | T2 | T3 | 24 | 105 |
| 26 | V/S | T6 | T1 | T2 | 24 | 105 |
| 27 | S/D | T5 | T6 | T1 | 24 | 105 |
| 28 | D/L | T4 | T5 | T6 | 24 | 105 |
| 29 | L/M | T3 | T4 | T5 | 24 | 105 |
| 30 | M/X | T2 | T3 | T4 | 24 | 105 |
| 31 | X/J | T1 | T2 | T3 | 24 | 105 |
| 32 | J/V | T6 | T1 | T2 | 24 | 105 |
| 33 | V/S | T5 | T6 | T1 | 24 | 105 |
| 34 | S/D | T4 | T5 | T6 | 24 | 105 |
| 35 | D/L | T3 | T4 | T5 | 24 | 105 |
| 36 | L/M | T2 | T3 | T4 | 24 | 105 |
| 37 | M/X | T1 | T2 | T3 | 24 | 105 |
| 38 | X/J | T6 | T1 | T2 | 24 | 105 |
| 39 | J/V | T5 | T6 | T1 | 24 | 105 |
| 40 | V/S | T4 | T5 | T6 | 24 | 105 |
| 41 | S/D | T3 | T4 | T5 | 24 | 105 |
| 42 | D/L | T2 | T3 | T4 | 24 | 105 |

```text
turnos=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]]
for d=1..42:
 for f=0..2:
  w=(d-1+(f==2))%7
  t=turnos[(d-1)%6][f]
  record(d,w,f,t,8,35)
assert each_turn_each_shift==7
assert total_guardias==126
assert jornadas_SEG03==1008
assert horas_SEG03==8064
assert jornadas_SEG02_03==4410
assert horas_SEG02_03==35280
```

| Componente | Jornadas-persona | h-persona nominales |
|---|---:|---:|
| Responsable T | 126 | 1008 |
| Atención TJ | 126 | 1008 |
| Tres parejas (6 personas) | 756 | 6048 |
| **SEG-03** | **1008** | **8064** |
| SEG-02 | 3402 | 27216 |
| **Seguridad rotatoria conjunta** | **4410** | **35280** |

48 personas de SEG-03, cada una 21 guardias/168 h; 210 conjuntas. Descanso nominal 24h M→T, 24h T→N, 72h N→M; saliente/libre no reserva. Brixon 1 agenda no incluido, 211 censo condicionado. Solape hipotético 10min×1008/60=168h adicionales no incluidas, medir por función. 

## B. Capacidad y sensibilidad

Capacidad ilustrativa 390 min-pareja por guardia, tres parejas×126×390/60=2457 h-pareja (4914 h-persona conjunta); dos coordinación×425×126/60=1785 h-persona. Total de carga territorial específica 42×(800+730+460)/60=1393 h-pareja (no SEG-02), carga coordinación 42×(300+280+230+340+320+220)/60=1183 h-persona. El saldo teórico no es presencia, permiso ni capacidad simultánea. +20% atención TJ Alpha 408 min, saldo 17; +30% 442, déficit 17. Recepción Alpha +30%=377, saldo13; +40%=406, déficit16. No tasas de llegada ni demanda medida. 5/10/15% indisponibilidad no cubierta de 1008 jornadas ≈50/101/151 jornadas (400/808/1208 h redondeadas), no pronóstico; pérdida individual puede descompletar pareja. Si una pareja falta toda una guardia quedan dos, y su carga no se transfiere instantáneamente. Si falta T, atención TJ no titular pleno automáticamente; registrar déficit.

Microcaso de carga: tres solicitudes ficticias de atención con necesidad de dos personas coinciden a las 10:00. Cada una ocupa 90 min hipotéticos (15 tránsito, 60 atención, 15 entrega/registro). Asignar tres parejas distintas si permisos y medios válidos; a 10:30 una cuarta solicitud no dispone de pareja libre hasta 11:30 en este ejemplo (espera 60 min si diferible). Si urgente, autoridad reprioriza/escala y registra déficit, sin inventar capacidad. Si una pareja requiere pausa durante tarea, transferir o reprogramar compatible; no cancelar descansos rutinariamente. Tiempos supuestos no SLA, no ubicación concreta. A2 (2 parejas) no puede atender tres simultáneamente; A3 tampoco garantiza cuarta. Si un operador de GDO debe estar disponible para una tarea, su agenda se verifica independientemente, no se cuenta como pareja SEG. Si falta permiso/medio/receptor, más personas no resuelven automáticamente el bloqueo. 

## C. Casos documentales

| Caso | Inyección y respuesta esperada | Resultado |
|---|---|---|
| A | D1 Alpha T1, 8 SEG-03 y 27 SEG-02 programados; Brixon separado. Tres parejas independientes, coordinación de rama subordinada a SGd-01. | PASS calendario |
| B | Puerta pública con condición física segura; S18 política pública/S12, no oficial requerido ni autenticación innecesaria. | PASS regla S18-11 |
| C | Residente y visitante desconocido en puerta privada; autorización individual, timbre sin divulgar ocupación. | PASS regla S18-01/02/03/23 |
| D | Invitación vigente, después revocada/caducada; reevaluar siguiente acción, facilitar salida segura, no extender por guardado/carga. | PASS regla S18-04/05/06/20 |
| E | Oficial superior solicita acceso privado sin causa; no llave universal, no registrar infracción por mera denegación. | PASS regla S18-13 |
| F | Identidad alegada por texto/uniforme o comunicador prestado; S18 verifica y requiere refuerzo si procede; Seguridad no eleva privilegios por apariencia. | PASS regla S18-08/09/10 |
| G | GDO registra visitante en manifiesto, acceso específico no autorizado; recepción coordina con emisor legítimo y mantiene atención, no autorizar por manifiesto. | CONDICIONADO |
| H | Visitante autorizado puede circular por ruta permitida sin escolta si política no exige; no consumir pareja por defecto. | PASS regla |
| I | Acompañamiento requerido, receptor no disponible; mantener tarea y alternativa válida, no declarar entrega ficticia ni inventar permiso de destino. | CONDICIONADO |
| J | Traslado por transportador autorizado, fallo físico; GDO y Core registran resultado real, Seguridad conserva atención, no mover entidad por decisión de acceso. | CONDICIONADO |
| K | ALLOW y puerta sin energía/sellada; S12/ING resultado independiente, no anular protección física. | PASS regla S18-18/24 |
| L | Emergencia clínica con causa y autoridad válidas; Medicina decide necesidad, Seguridad facilita, Ingeniería comprueba condición física; registrar alcance y cese. | CONDICIONADO S18-14 |
| M | Texto «emergencia» sin hecho verificado; no concede permiso, solicitar evidencia/atención competente, no divulgar información privada. | PASS regla S18-15 |
| N | Salida privada sin comunicador; política de salida segura y condición física, no encierro por credencial. | PASS regla S18-16/17 |
| O | D2 Alpha T6, tres atenciones concurrentes; tres parejas distintas si disponibles; cuarta solicitud queda sin capacidad inmediata, no retirar patrulla por defecto. | CONDICIONADO/DÉFICIT |
| P | D3 Beta T6, integrante de pareja ausente, otra pareja presta miembro; origen deja de contar completa; no computar tres parejas. | DÉFICIT residual |
| Q | D4 Gamma T6 civil viernes, responsable T enferma; SGd-01 autoridad general, TJ no titular T automático, suplencia legítima o déficit. | CONDICIONADO/DÉFICIT |
| R | D5 Alpha T3, atención TJ en formación y cola simultánea, instructor también ocupa tiempo; relevo real o reprogramar. | CONDICIONADO |
| S | D7 Alpha T1, Brixon asume mando institucional; SGd-01 dirige Seguridad y T de accesos conserva función; no nuevos permisos ni duplicar cargo. | PASS regla; cobertura condicionada |
| T | D8 Beta T1, asistencia en almacén restringido; dueño de custodia mantiene objeto único y autorización de transferencia, Seguridad protege, no duplica inventario. | CONDICIONADO |
| U | Solicitud de acceso a recinto PED; coordinación bajo titular y autoridades propias, no adscribir guardias/Marines ni desplegar por cargo. | PASS regla |
| V | D9 Alpha T5, ausencia de actor UE: petición NPC vinculada a identidad real, permiso y tránsito persistentes; materializar por relevancia, no clonar. | PASS regla S18-21; QA |
| W | Dos peticiones repetidas del mismo evento, fallo IA; decisión idempotente y determinista, no doble tarea/permiso. | PASS regla S18-19/22 |
| X | D10 Beta T5, relevo con visita pendiente; transferir estado y autoridad, no duplicar caso ni empezar caducidad de nuevo. | CONDICIONADO |
| Y | D1–D7 vacaciones titular T1: D1 A, D2 B, D3 G, D7 A=32h, no cobertura por salientes/libres. Sin sustituto acreditado, déficit. | DÉFICIT si no relevo |
| Z | Pico +30% atención TJ Alpha, cola 17 min-persona nominal; repriorizar, medir repetición, evaluar refuerzo SEG-07, no inventar capacidad. | DÉFICIT carga |

## D. Oráculos de aceptación futura

1. 48 nuevas plazas, 211 Seguridad condicionada, 764 unión parcial, 716 vigente hasta dictamen.
2. 8/35 por guardia, 126 guardias y 8064/35280h nominales; descanso real.
3. Identidad y autorización distintas; S18 no duplicado, voz/IA/uniforme no autorizan.
4. Permiso, estado físico, tránsito y operación separados; no declarar efecto por animación.
5. Privacidad, vigencia, revocación, salida segura, emergencia auditada y mínima divulgación.
6. Visita/manifiesto/escorta/recepción no equivalentes; GDO conserva logística.
7. Pareja y actor exclusivos, tránsito y entrega; no duplicar SEG-02 ni otros departamentos.
8. Autoridad de rama subordinada a SGd-01, sucesión de Brixon no concede permisos universales.
9. Custodia material y estado real de Core/S15, sin inventario duplicado.
10. No contar PED/Marines, TÁCTICA o reservas ajenas como cobertura.
11. Pausas, bajas, vacaciones, licencias, medios, colas, demanda y tránsito para SEG-07.
12. Core autoritativo, HOST/UE representación; no runtime certificado.
13. SEG-04/05/06/07/08 no desarrollados ni dimensionados en este bloque.


### Autorización del propietario para continuar — 12/12/2026
El propietario da luz verde expresa a SEG-04 y ordena registrar en PR. Conforme secuencia, se interpreta como aceptación de SEG-03 para continuación: +48 rotatorios (8/guardia), Seguridad 211, parcial 764. No consta dictamen independiente posterior en comentarios #288 a la base 01021cc13ed2ad5baea7759111e0f71b14323086; dejar la conciliación a Control Maestro y conservar histórico 716. No certifica suficiencia ni runtime. [SEG-04](./SEG-04_INCIDENTES_INVESTIGACION_DETENCION_CUSTODIA.md) entregado para evaluación; SEG-05 no iniciado.
