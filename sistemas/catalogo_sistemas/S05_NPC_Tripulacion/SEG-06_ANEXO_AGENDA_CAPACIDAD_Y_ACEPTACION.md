# S05 — SEG-06: anexo de agenda, capacidad y aceptación

12/12/2026. [Expediente](./SEG-06_PREPARACION_MEDIOS_INSTALACIONES_APOYO.md). Fixture documental, no auditoría SEG-07, no pruebas runtime. D1 lunes, Gamma civil siguiente. R 57/guardia (342 identidades); investigación SG A/B 4 L–S y 6 domingo; Brixon aparte. Cuatro perfiles SG distintos: TC Alpha libre S/D; Med Alpha libre L/M; Prep Beta libre X/J; Ag Beta libre S/D. 5×8 fijo de referencia, sin cobertura nocturna ni de cada función diaria garantizada. Días libres y desplazamiento no reserva. Alpha 08–16, Beta 16–00, Gamma 00–08. Calendario ilustrativo no campaña.

| Día | Civil D/D+1 | Turnos A/B/G | Apoyo Alpha | Apoyo Beta | Seguridad A/B/G |
|---:|---|---|---|---|---|
| 1 | L/M | T1/T2/T3 | TC | Prep, Ag | 62/63/57 |
| 2 | M/X | T6/T1/T2 | TC | Prep, Ag | 62/63/57 |
| 3 | X/J | T5/T6/T1 | TC, Med | Ag | 63/62/57 |
| 4 | J/V | T4/T5/T6 | TC, Med | Ag | 63/62/57 |
| 5 | V/S | T3/T4/T5 | TC, Med | Prep, Ag | 63/63/57 |
| 6 | S/D | T2/T3/T4 | Med | Prep | 62/62/57 |
| 7 | D/L | T1/T2/T3 | Med | Prep | 64/64/57 |
| 8 | L/M | T6/T1/T2 | TC | Prep, Ag | 62/63/57 |
| 9 | M/X | T5/T6/T1 | TC | Prep, Ag | 62/63/57 |
| 10 | X/J | T4/T5/T6 | TC, Med | Ag | 63/62/57 |
| 11 | J/V | T3/T4/T5 | TC, Med | Ag | 63/62/57 |
| 12 | V/S | T2/T3/T4 | TC, Med | Prep, Ag | 63/63/57 |
| 13 | S/D | T1/T2/T3 | Med | Prep | 62/62/57 |
| 14 | D/L | T6/T1/T2 | Med | Prep | 64/64/57 |
| 15 | L/M | T5/T6/T1 | TC | Prep, Ag | 62/63/57 |
| 16 | M/X | T4/T5/T6 | TC | Prep, Ag | 62/63/57 |
| 17 | X/J | T3/T4/T5 | TC, Med | Ag | 63/62/57 |
| 18 | J/V | T2/T3/T4 | TC, Med | Ag | 63/62/57 |
| 19 | V/S | T1/T2/T3 | TC, Med | Prep, Ag | 63/63/57 |
| 20 | S/D | T6/T1/T2 | Med | Prep | 62/62/57 |
| 21 | D/L | T5/T6/T1 | Med | Prep | 64/64/57 |
| 22 | L/M | T4/T5/T6 | TC | Prep, Ag | 62/63/57 |
| 23 | M/X | T3/T4/T5 | TC | Prep, Ag | 62/63/57 |
| 24 | X/J | T2/T3/T4 | TC, Med | Ag | 63/62/57 |
| 25 | J/V | T1/T2/T3 | TC, Med | Ag | 63/62/57 |
| 26 | V/S | T6/T1/T2 | TC, Med | Prep, Ag | 63/63/57 |
| 27 | S/D | T5/T6/T1 | Med | Prep | 62/62/57 |
| 28 | D/L | T4/T5/T6 | Med | Prep | 64/64/57 |
| 29 | L/M | T3/T4/T5 | TC | Prep, Ag | 62/63/57 |
| 30 | M/X | T2/T3/T4 | TC | Prep, Ag | 62/63/57 |
| 31 | X/J | T1/T2/T3 | TC, Med | Ag | 63/62/57 |
| 32 | J/V | T6/T1/T2 | TC, Med | Ag | 63/62/57 |
| 33 | V/S | T5/T6/T1 | TC, Med | Prep, Ag | 63/63/57 |
| 34 | S/D | T4/T5/T6 | Med | Prep | 62/62/57 |
| 35 | D/L | T3/T4/T5 | Med | Prep | 64/64/57 |
| 36 | L/M | T2/T3/T4 | TC | Prep, Ag | 62/63/57 |
| 37 | M/X | T1/T2/T3 | TC | Prep, Ag | 62/63/57 |
| 38 | X/J | T6/T1/T2 | TC, Med | Ag | 63/62/57 |
| 39 | J/V | T5/T6/T1 | TC, Med | Ag | 63/62/57 |
| 40 | V/S | T4/T5/T6 | TC, Med | Prep, Ag | 63/63/57 |
| 41 | S/D | T3/T4/T5 | Med | Prep | 62/62/57 |
| 42 | D/L | T2/T3/T4 | Med | Prep | 64/64/57 |

```text
off=[[5,6],[0,1],[2,3],[5,6]]
franja=[A,A,B,B]
for d=1..42:
 w=(d-1)%7
 for i=0..3:
  if w not in off[i]: record_SG(d,franja[i],i)
assert each_support_workdays==30
assert jornadas_apoyo==120
assert horas_apoyo==960
assert horas_Seguridad_sin_Brixon==61296
```

| Componente | Jornadas-persona/42 días | h nominales |
|---|---:|---:|
| R SEG-02–05 | 7182 | 57456 |
| SG investigación | 360 | 2880 |
| SG apoyo | 120 | 960 |
| **Total sin Brixon** | **7662** | **61296** |

Distribución de guardias con personal programado total sin Brixon: 42 de 57; 36 de 62; 36 de 63; 12 de 64; 126 guardias. No simultaneidad de 359. TC y Ag libres S/D, Med libre L/M, Prep X/J; no cubrir automáticamente perfil por otro. Domingo 6 investigadores/franja pero TC/Ag libres; Med Alpha y Prep Beta programados. Gamma 57 sin SG. SGd-01 y responsables mantienen atención legítima. R 21 guardias/168h por persona; apoyo 30 jornadas/240h. No añadir solapes sin medición.

## B. Carga, formación y dependencia

Fixture 425 min-persona/guardia individual (480−20−35); apoyo 120×425/60=850 h teóricas/42 días. Carga hipotética semanal 27+29+25+24=105h, 630h en seis semanas; saldo agregado 220h antes de bajas, formación propia, interrupciones, trayecto y cambios. Un perfil combinado Med+Ag exige 49h vs 35h25, déficit 13h35 sin redistribución; +30% Prep=37h42, déficit2h17. TC una semana interino pierde 27h trabajo propio, no cuenta doble; si no hay interinidad habilitada, déficit jefatura prolongada, SGd-01 mantiene guardia ordinaria. Permiso semanal TC resta cinco jornadas (40h nominales), no siete, sin sustituto automático. 5/10/15% indisponibilidad no cubierta de 120 jornadas ≈6/12/18 jornadas (48/96/144h), no pronóstico.

Formación: 342 R+12 SG investigación=354 participantes, 4h/42 días ilustrativas =1416h-participante. 59 grupos hipotéticos de 6, 236h-instructor antes de preparación, traslado, evaluación y formación de apoyo. Un responsable T de 240h nominales no puede instruir todo y cumplir agenda: mentores cualificados existentes, módulos individuales permitidos, reserva real y reprogramación. Ningún participante, mentor ni recurso cuenta como disponible a la vez para tarea incompatible. Una sesión de seis rotatorios en guardia consume 24h-persona de cobertura durante esas cuatro horas, no significa que seis perfiles puedan liberarse sin relevo. SG-04 pierde capacidad investigación mientras participa. Si S14 no disponible, alternativa formativa válida no inmersiva cuando competencia lo permita, de otro modo pendiente; no fingir simulación. No calendario obligatorio hasta SEG-07 y datos de licencias.

## C. Casos documentales

| Caso | Inyección y respuesta esperada | Resultado |
|---|---|---|
| A | D1 Alpha T1, TC programado, Med libre; 62 nominales; Beta Prep y Ag, 63; Gamma57. Brixon aparte. | PASS calendario |
| B | D7 domingo, Med/Prep programados, TC/Ag libres, 64 A/B con 6 investigadores, Gamma57. | PASS calendario |
| C | Brixon asume mando institucional, TC disponible y nombrado interino profesional; SGd-01 continúa guardia; TC no hereda segundo oficial automáticamente. | CONDICIONADO |
| D | TC libre o no apto, Brixon ausente prolongado; no interinidad automática, autoridad competente asigna o registra déficit; guardia mantiene ámbito. | DÉFICIT potencial |
| E | TC interino 5 jornadas, 27h propias aplazadas/reasignadas; no doble disponibilidad. | CONDICIONADO |
| F | Ayudante agenda recibe solicitud privada de expediente sin permiso; redactar/derivar, no revelar datos por cargo. | PASS LEG/S18/S22 |
| G | ING-07 prepara informe agregado divisional, no cuenta como empleado Seguridad ni escalón obligatorio de órdenes. | PASS frontera |
| H | 6 participantes ×4h, mentor disponible y reserva S14 válida; verificar cobertura origen y medio antes de confirmar. | CONDICIONADO |
| I | Participante en guardia crítica sin relevo; no liberar por curso ni contar aprendiz como titular; reprogramar. | DÉFICIT si no relevo |
| J | Instructor no apto, no sustituir por superior sin habilitación. | CONDICIONADO |
| K | S14 concepto aprobado pero runtime/sala no acreditada; alternativa legítima o pendiente; no materializar curso por orden. | DÉFICIT medio |
| L | Curso SEC completado, falta evaluación/experiencia, no conceder cualificación automáticamente. | PASS F11 |
| M | Mentor amigo del alumno, evaluación con evidencia y revisión, no licencia por afinidad. | PASS |
| N | Traslado a Valhalla: cualificación general vigente no elimina familiarización específica. | CONDICIONADO |
| O | Simulación de caso, resultado no hecho real ni sanción de campaña; evidencia didáctica separada. | PASS |
| P | Med recibe solicitud, recurso reservado/no apto; estado Core, GDO reposición, ING certificación; no inventar stock. | CONDICIONADO |
| Q | Objeto de evidencia tiene custodio autorizado SEG-04; oficial medios no adquiere permiso ni propiedad por inventariarlo. | PASS S15/S18 |
| R | Recurso devuelto, condición dañada, mantener identidad/estado, solicitar reparación, no duplicar ni contar disponible. | CONDICIONADO |
| S | Noche, medio no disponible y apoyo SG fuera; responsable guardia consulta estado autorizado, escala, no convocar libre por rutina. | CONDICIONADO |
| T | Centro coordinación demanda nueve funciones de rama, alguna en tránsito; no nueve consolas obligatorias ni inventar ocupación. | PASS diseño |
| U | Brig no acreditado o carece de capacidad clínica, no ingreso ficticio, coordinación legítima y déficit. | DÉFICIT medio |
| V | Armería tipo existente, reparto con Táctica pendiente; no asumir activo/stock/permiso ni crear puesto automático. | PASS límite |
| W | Sala entrevista usada para atención privada, separar de oficina pública y acceso no autorizado; no tribunal. | CONDICIONADO |
| X | Centro Táctico de Control figura en inventario, no reasignar sin validar expediente Táctica y arquitectura. | PASS |
| Y | Holodeck Voyager sin escala validada, no convertir a metros ni fijar plano; QA futuro. | PASS |
| Z | Uniforme reglamentario mostaza, protección necesaria no acreditada; no considerar listo por apariencia. | CONDICIONADO |
| AA | Permiso TC, cinco jornadas perdidas en semana, no computar suplencia automática ni guardia duplicada. | DÉFICIT potencial |
| AB | Carga Prep +30%, 37h42>35h25; ajustar tareas/relevo legítimo, no horas libres obligatorias. | DÉFICIT |
| AC | Actor UE ausente, agenda y disponibilidad persisten, aparición no clona personaje ni crea medio. | PASS regla; QA |
| AD | Guardar/cargar con formación, reserva o caso pendiente: mismo reloj/identidad/estado, no reiniciar LEG ni duplicar evidencias. | PASS regla; QA |

## D. Criterios de aceptación futura — todos NOT_RUN

1. +4 SG únicos, 359 Seguridad y 912 parcial condicionados; base 355/908 ratificada intacta.
2. 342 R y 57/guardia intactos, 120 jornadas y 960h apoyo, 61296h sin Brixon; descanso efectivo.
3. TC interinidad formal, no segundo oficial automático, SGd-01 autoridad guardia; no doble asignación.
4. Cuatro apoyos separados de ING-07 y reservas, sin autoridad por cargo de ayudante.
5. Ciclo F11 y mentoría/evidencias reutilizados; rango, curso y permiso no equivalentes.
6. Carga formación incluye participante, mentor, medio, tiempo y cobertura origen; no S14 presumido.
7. Simulación separada de hechos de campaña, evaluación no sanción por defecto.
8. Programa espacios funcional, no plano ni construcción; capacidad física y humana independientes.
9. Brig, cuidado, entrega, privacidad y LEG/S22 conforme capacidad y autoridad.
10. Inventario Core/S15/GDO, custodia objetos y mantenimiento ING; no duplicación.
11. Vestuario aprobado y protección real según tarea, QA MetaHuman/UE pendiente.
12. Estado lógico, permisos y medios autoritativos, HOST/UE proyección; no motor paralelo.
13. Carga/pausas/ausencias, medios, investigación nocturna y relevo para SEG-07.
14. No compra, código, nuevo contrato, cambio sistema, tácticas reales ni SEG-07/08 iniciados.

### Ratificación formal SEG-06 y autorización SEG-07 — 12/12/2026
[Acta oficial de ratificación y orden de Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314). El propietario autoriza pasar al siguiente bloque tras el dictamen favorable de SEG-06. **SEG-06 CERRADA EN DISEÑO.** Se ratifica A3, +4 SG 5×8: 1 TC segundo jefe profesional de Seguridad/candidato a interinidad formal (no Segundo Oficial institucional automático), 1 T preparación profesional, 1 TJ medios y 1 TJ agenda. **359 efectivos de Seguridad ratificados en diseño (342 R+16 SG+1 Brixon; 1 C/7 TC/31 T/158 TJ/162 A), unión parcial Enterprise 912**, no censo total. 57 R por guardia; 960h nominales nuevas/42 días, 61296h Seguridad sin Brixon. Se ratifican programa funcional de instalaciones, formación, medios, vestuario y fronteras de responsabilidad, no geometría, número de celdas, compras ni capacidad física comprobada. Auditoría del HEAD `0bcd40eb1b0f57076fc6128d3aa48a811bbe6fcf`; [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48983375763). 30 escenarios documentales y 14 oráculos NOT_RUN; sin garantía de suficiencia efectiva ni runtime.

**Decisión adicional del propietario — holocubiertas y preparación profesional:** establecer reservas de tiempo para prácticas de Seguridad en holocubiertas compartidas, con agenda, participantes, instructores cuando proceda, disponibilidad real del recurso, desplazamiento y cobertura de origen. Admitir realización lógica simulada sin representar físicamente el programa holográfico en UE: el NPC emplea tiempo ficticio de servicio y la actividad produce resultados y evidencias de aprendizaje persistentes, con mejoras profesionales individuales y, cuando corresponda, coordinación colectiva, evaluadas por capacidad, experiencia, preparación y contexto; no licencia, ascenso, XP ni mejora automática por reservar horas. Reutilizar F11/mentoría y CoreRPG; trasladar este mecanismo general de formación a futura coordinación con S14, aplicable a toda la tripulación, sin modificar S14 ni abrir implementación en esta PR. El propietario confirma que dispone del modelo 3D de holocubierta de la Enterprise-D; no se ha inspeccionado ni validado en MSI. Reutilización de instancias independientes, agendas compartidas, prioridades ajustables por mando y ocio; no fijar cuatro unidades ni otra cifra definitiva. SEG-07 debe dimensionar horas de Seguridad (incluidas ocupación de sala, preparación, instructores, relevos, tránsito y formación propia), contrastar la hipótesis 1416h-participante/236h-instructor por 42 días y declarar carencias, sin convertir esos valores en obligación definitiva. No confundir sala disponible con equipo o participantes disponibles. Dimensionado global de holocubiertas al completar S05.

**LUZ VERDE A SEG-07 — Auditoría integral de suficiencia de Seguridad, profundidad MUY ALTA.** Auditar las 359 plazas como base, ciclo reproducible 42 días, cobertura por perfil, pausas, bajas, vacaciones, formación y holocubiertas, interinidad, relevos, noches de investigación, concurrencia, custodia, medios, N-2 y déficit residual. Proponer redistribución, cualificación, reservas o plazas adicionales según necesidad, sin límite artificial ni doble cómputo; distinguir hipótesis de capacidad demostrada. Publicar exclusivamente en #288. No avanzar a SEG-08 sin nueva autorización. Sin Codex, MSI, implementación, contratos, workflows, fusión, #274/#320/#321, S14 ni CoreRPG.
Esta resolución prevalece sobre estados históricos de propuesta o espera de autorización. Conserva el contenido auditado y las cifras históricas.


### Auditoría SEG-07 — 12/12/2026
### SEG-07 — auditoría integral de suficiencia, relevos, reservas y dimensionamiento: entrega (12/12/2026)
[Dictamen SEG-06 y autorización SEG-07/holocubiertas](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314); base 359 Seguridad/912 parcial ratificada. [Expediente SEG-07](./SEG-07_AUDITORIA_SUFICIENCIA_RELEVOS_RESERVAS.md), [anexo A calendario](./SEG-07_ANEXO_CUADRANTE_42_DIAS.md), [anexo B escenarios](./SEG-07_ANEXO_ESCENARIOS_SUFICIENCIA_Y_FORMACION.md), MUY ALTA. **A3 +125 SG 5×8 propuestos**: 111 reservas (RG9 TC, RD9 T, RC9 TJ, RP30=15 parejas, RI18=9 parejas, RE36=9 equipos de4) y +14 investigación (8 refuerzo A/B, 6 Gamma; total26 investigadores); rangos netos 9 TC/16 T/49 TJ/51 A. **484 Seguridad condicionados (342 R+141 SG+1 Brixon; 1 C/16 TC/47 T/207 TJ/213 A), unión parcial 1037**, base359/912 intacta hasta dictamen. 57 titulares R/guardia intactos; reservas 24–35 programadas, INV A/B6–8 y G4–6, apoyo 0–2, Brixon aparte; rangos nominales A 88–101, B 88–101, G 85–98. 42 días/126 guardias, 484 etiquetas de plaza únicas y verificación JS de jornadas/descanso nominal, 30000h nuevas y 91296h Seguridad sin Brixon. 48 escenarios y 15 oráculos NOT_RUN; testigos abstractos de relevo y exclusividad, déficit N-2, medios, interinidad y tiempos reales; no suficiencia certificada. Formación lógica S14/F11 conforme propietario, 484×4h=1936h actividad, 81 sesiones, 364,5h sala/2178h participante con tránsito/405h instructor con preparación/tránsito (hipótesis 42 días); no número global de holocubiertas ni agenda íntegra acreditada. A0/A1+87/A2+113/A3+125/A4+143 comparadas; no otras alternativas aprobadas. SEG-06 fila conciliada con dictamen. **SEG-08 no iniciado**, exige ratificación y autorización. Solo #288; #274/#320/#321/S14 intactos; sin Codex/MSI, workflows, contratos, runtime, CoreRPG ni fusión.
La decisión autoral de formación lógica y reserva de holocubiertas se dimensiona en SEG-07, sin cambiar el programa funcional aprobado de SEG-06; los 4 SG apoyo siguen ratificados. No se modifica S14 ni se aprueba número de holocubiertas.
