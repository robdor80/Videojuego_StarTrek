# S05 — TAC-01: anexo de autoridad, censo y escenarios

12/12/2026. [Expediente](./TAC-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [hoja de ruta](./HOJA_RUTA_TACTICA_TAC01_TAC07.md), [orden](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653989851). Comprobaciones diseño, no simulación funcional, ningún oráculo runtime ejecutado.

## A. Reconciliación seis titulares existentes
Fuente [CSV puente](./PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv) en 80091da5048882572f8af93f0c2d98fd20c1da7b. Seis filas verificadas: rango mínimo Teniente, Operaciones/Táctica, puesto TÁCTICA, Rotatorio 3×3, Variable A/B/G, referencia BR-4, nombre Por asignar, rango personal e historial vacíos. No cambiar una fila en TAC-01.

| plaza_id | Turno | Rango mínimo | Contabilización |
|---|---|---|---|
| BR-T1-04 | Turno 1 | Teniente | Ya incluido en 48 puente |
| BR-T2-04 | Turno 2 | Teniente | Ya incluido en 48 puente |
| BR-T3-04 | Turno 3 | Teniente | Ya incluido en 48 puente |
| BR-T4-04 | Turno 4 | Teniente | Ya incluido en 48 puente |
| BR-T5-04 | Turno 5 | Teniente | Ya incluido en 48 puente |
| BR-T6-04 | Turno 6 | Teniente | Ya incluido en 48 puente |
| Jefatura propuesta (sin ID técnico) | Agenda propia | Teniente comandante | +1 neto condicionado |

Seis filas exactas se conservarán en CSV TAC-07 y conciliación por plaza_id o mapa autorizado, sin duplicar identidad. Jerarquía orgánica documentada ahora; supervisor vacío de puente no se sustituye por ID inventado; en cierre conciliar vínculo con jefe y autoridad de guardia, preservar equivalencia explícita. Fuente CSV 66 puente (48+18 Mando),348 ING,151 GDO,484 SEG;12 compartidas previas =1037 únicas. Al añadir Jefe Táctico, 1038 propuesto. Al exportar Táctica en cierre, seis compartidas adicionales se restan al unir catálogos; no importar CSV como manifiesto vivo.

## B. Fixture calendario titularidad y agenda
[Turnos ratificados](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md): D1 lunes, A08–16,B16–00,G00–08 civil siguiente. Ciclo seis días (T1/T2/T3; T6/T1/T2; T5/T6/T1; T4/T5/T6; T3/T4/T5; T2/T3/T4), repetir siete veces. Cada turno 7 A/7 B/7 G, 21 guardias,168h;126×8=1008h titularidad. Jefatura fuera rotación; hipotético 5×8,240h/42 días agenda,30 jornadas, no cobertura titular ni horas extra garantizadas. Si solape adicional hipotético 10min×126/60=21h, no incluido, medir entrega y tránsito. Relevo efectivo, pausas y descansos; saliente/libres no reserva. Comprobación aritmética JS de 42 días realizada; no prueba de ejecución.

## C. Casos de autoridad y continuidad
| Caso | Inyección abstracta | Criterio y resultado documental |
|---|---|---|
| A | Jefe TC llega al puente mientras T titular atiende puesto | No adquiere puesto por rango o presencia; PASS regla. |
| B | Jefe dirige preparación y propone prioridad recursos | OPS/ING y mando conservan decisión correspondiente; PASS. |
| C | MANDO competente emite orden válida | Verificar ámbito/vigencia y capacidad; ejecución y resultado por S09/Core; CONDICIONADO. |
| D | Jefe pretende ordenar alerta por jefatura | Recomienda; decisión mando/automatismo autorizado; PASS. |
| E | Contacto desconocido o clasificado hostil | Información conocida e incertidumbre, no autorización automática de fuego ni guerra; PASS. |
| F | Actuación no autorizada físicamente posible según ROE | Separar legalidad/posibilidad, registrar consecuencias por dominios; CONDICIONADO. |
| G | Brixon ocupa TÁCTICA excepcionalmente cualificado y autorizado | Identidad única, origen protegido, SGd-01/interinidad según alcance; CONDICIONADO. |
| H | Brixon asume CO por sucesión válida | Autoridad nave, SGd-01 guardia, TC apoyo interinidad formal; no operador simultáneo; CONDICIONADO. |
| I | Jefe Táctico pretende ser siguiente en sucesión por cargo | No autoridad automática; sucesor designado y cualificado F04, PASS. |
| J | Titular necesita pausa; SENSORES habilitado y origen liberable | Relevo técnico breve solo acciones necesarias; no titularidad ni fuego automático; CONDICIONADO. |
| K | SENSORES imprescindible o ya en COMUNICACIONES | No doble asignación; sustituto pleno o déficit; DÉFICIT potencial. |
| L | Titular incapacitado por Medicina, jefe en reunión incompatible | No cubierto por grado; sustituir solo origen protegido y habilitación; DÉFICIT potencial. |
| M | Jefe ausente semana, candidato T guardia | Interino requiere competencia y sustitución plena origen; si no, escalar déficit dirección; CONDICIONADO. |
| N | Ingeniería comunica sistema ficticio no disponible; orden válida | Capacidad física independiente, no ejecutar por texto; informar y solicitar recuperación; CONDICIONADO. |
| O | Táctica solicita intervención de Seguridad | SGd-01/autoridad SEG responde en ámbito; no asignar custodia ni apropiarse reserva; PASS. |
| P | Marines presentes o Defiant disponible | No mando orgánico Táctica ni despliegue por cargo, solo CO efectivo y comandantes propios; PASS. |
| Q | Jefe solicita apoyo externo/decisión Flota | Canal S22 según competencia y necesidad; no inventar aprobación o materialización; CONDICIONADO. |
| R | Curso lógico en holocubierta, titular crítico sin relevo | No confirmar hasta cobertura y recurso/instructor real; no crédito por reserva; CONDICIONADO. |
| S | Evaluación desfavorable o informe posible infracción | Evidencia F11, investigación/autoridad LEG/S22, no condena ni ascenso automático; PASS. |
| T | Guardar/cargar con orden, interinidad o formación en curso | Persistencia Core y revocación/revalidación; no duplicar actor, permiso ni mejora; QA futura. |
| U | Jefe necesita ayuda de tres ING-07 | Apoyo divisional compatible/permiso, no nueva plantilla ni mando táctico; PASS. |
| V | Se exportan siete plazas identificadas en hito | Seis BR compartidas, una propuesta nueva, unión1038; no 1044 ni identidad creada; PASS cálculo. |

## D. Criterios de aceptación futura — todos NOT_RUN
1. Adscripción tactical/operations y chief_tactical_officer reutilizados, cargo y titular distintos; 6 R y +1 SG condicionado.
2. Censo 1037 ratificado, 1038 solo tras ratificación; Seguridad 484 y puente 48 intactos.
3. Rango, destino, nombramiento, habilitación, guardia, aptitud y autoridad comprobados por persona y tiempo.
4. Orgánica vs mando efectivo y sucesión F04; interinidad formal sin duplicar origen.
5. Titular TÁCTICA crítica, relevo SENSORES breve solo competencia/estado/origen; reemplazo pleno separado.
6. Jefatura no sustituye automáticamente mando, Seguridad, Ingeniería, GDO, CONN ni Medicina.
7. Decisiones y resultados ficticios por ROE/S09/Core; alerta y amenaza no permiso de fuego, no nuevo motor.
8. PED y Marines independientes, CO efectivo único autorizado a despliegue.
9. Formación lógica S14, agenda y recurso compartido, cobertura origen y F11/mentor; no crédito automático.
10. Vestuario/instalaciones/medios conforme programa futuro, no activos validados por documento.
11. CSV final de 18 campos conciliado BR-Tn-04 y demás catálogos, sin inventar identidades ni rango real.
12. Cuadrante y suficiencia TAC-06, descansos y contingencias, sin garantías N-1/N-2; Core/HOST/UE y QA futuros.

Resultado PASS de censo y coherencia documental, condicionantes agenda, autoridad, cualificación y medios pendientes. Jefatura y rangos propuestos, no ratificación propia. TAC-02 NO iniciado.


### Ratificación formal TAC-01 — 12/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7654313482). **TAC-01 RATIFICADA Y CERRADA EN DISEÑO; hoja de ruta TAC-01–07 ratificada.** Auditoría favorable del HEAD `97c4f460155f6546e943cb73b7092019e03133cc` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48990920494)). A2 +1 Jefe Táctico, mínimo TC, SG/agenda propia, titular por asignar; interinidad formal desde T con competencia y origen protegido. Seis titulares TÁCTICA BR-T1-04…BR-T6-04, mínimo T, ya incluidos en puente. **7 plazas Táctica identificadas, unión parcial ratificada 1038 = 1037 + 1**; Seguridad 484 y puente 48 intactos. Se ratifican competencias, autoridad, formación lógica, vestuario y CSV final TAC-07; sin adjunto ni reservas nuevas. Cobertura plena y suficiencia pendientes TAC-02/06, instalaciones TAC-05, doce criterios futuros NOT_RUN. No implementación ni garantía efectiva. TAC-02 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta o espera de dictamen, sin alterar sus evidencias. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni modificación de otros sistemas o portal.
