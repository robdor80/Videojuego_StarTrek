# S05 — DEF-02 anexo A: personal, agenda y dimensionamiento de sala

> **DIRECTRIZ VINCULANTE VIGENTE — 14/12/2026.** [Orden expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7692040162). Defiant y su Sala de Control de Misiones son destino de élite: mínimo absoluto **Teniente**, experiencia y competencia acreditadas, selección favorable previa. No alféreces, tenientes júnior, cadetes ni recién egresados en dotación asignada. Se conservan mínimos superiores y 48 plazas (43 embarcables+5 sala; mínimos 1 C/3 TC/44 T). Prevalece sobre mínimos anteriores de actas históricas preservadas. Sin ascensos automáticos, cambio de función ni cuadrante. No se extiende automáticamente a Infantería Estelar ni personal ordinario de apoyo. PED-03 aplicará mínimos vigentes al CSV.


14/12/2026 | [Expediente](./DEF-02_SALA_CONTROL_MISIONES_SEGUIMIENTO_REMOTO.md) | [DEF-01 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7690087572) | base `31adbeb44bef9bd8672195cbad9306cdabc422b7`. Fixture documental, no agenda aprobada, prueba runtime o certificación.

## A. Censo y alternativa recomendada

38 base embarcable ratificada (Mando7, CONN6, Planificación2, ING13, TAC7, COM3), 18 familias, mínimos1 C/2 TC/35 T. Propuesta sala 1 TC (J),4 T (S1…4), todos en Enterprise salvo asignación posterior explícita, no reserva de embarcados. Etiquetas de trabajo J/S1…4 y PCM-S-J/C1…4 equivalentes documentales, sin IDs técnicos/CSV. 43 naval provisional, Planificación7; 1 C/3 TC/39 T, suma43. Infantería separada, apodo Hijos de Odín informal. 1056 ordinarias (seis CSV leídos, cabecera18 campos, claves locales únicas,1080 filas−24 duplicadas exactas), +0 ordinario, no altas ni total final. No contar PM-E dos veces ni sumarlos de nuevo a38.

| Alternativa sala | Perfiles | Total naval provisional si se adoptara | Guardias de referencia 72h con primario / apoyo independiente nominal |
|---|---|---:|---|
| A0 sin propias |0, PM-E o prestados |38|No se acredita cobertura; ambos PM-E embarcados. |
| A1 compacta |1 J +2 C |41|6/9 primario, 0/9 apoyo, si J protege dirección; falta tercera franja. |
| A2 nominal |1 J +3 C |42|9/9 primario,0/9 apoyo. |
| **A3 propuesta** |**1 J +4 C** |**43**|**9/9 primario,3/9 apoyo**. |
| A4 reforzada |1 J +6 C |45|9/9 primario,9/9 apoyo; no requisito demostrado de segunda presencia continua. |

Cada coordinador trabaja tres jornadas de8h en testigo, no afirmar que horario real deba hacerlo. A1 puede reordenar si necesidades menores, pero bajo condición de tres guardias de8h sin usar J, 6×8=48h frente72h. A2 nominal deja sin candidato de relevo programado al único titular en toda franja, J no se presupone. A3 añade un recurso independiente para preparación, relevo, formación/ausencia planificada y coincidencias; si se reasigna a cubrir titular, deja de ser apoyo en esa ventana. A4 más cobertura, no garantía N-2. No demostrar óptimo matemático ni necesidad de 5 si sala no precisa presencia humana continua; criterio provisional ante misión con seguimiento significativo, respetar alternativa de simplificar si evidencia real lo permite. Sin porcentaje de bajas observado. No copiar 3×3 ni 5×8. No fijar 43 como techo. 

## B. Testigo de misión 72h

Inicio abstracto A=0h, B=8h, G=16h del día operativo; Gamma aquí es etiqueta de contraste, no horario civil ni política definitiva. Guardias primarias S1/A, S2/B, S3/G; apoyo S4 avanza una franja cada día; J agenda propia A como hipótesis, no cobertura. No contar personal embarcado, COM Enterprise, ayudantes, libres o salientes. 
| Día | Franja | Primario | Apoyo programado | J agenda separada |
|---:|---|---|---|---|
|1|A|S1|S4|J|
|1|B|S2|—|—|
|1|G|S3|—|—|
|2|A|S1|—|J|
|2|B|S2|S4|—|
|2|G|S3|—|—|
|3|A|S1|—|J|
|3|B|S2|—|—|
|3|G|S3|S4|—|
| Persona | Jornadas | Horas | Franjas | Descanso interno mínimo nominal |
|---|---:|---:|---|---:|
|S1|3|24|A/A/A|16h|
|S2|3|24|B/B/B|16h|
|S3|3|24|G/G/G|16h|
|S4|3|24|A/B/G|24h|
|J|3|24|A/A/A|16h|

**JS comprobó** nueve guardias, tres con apoyo, seis sin, cada persona24h nominales, sin solapes por actor, descanso interno16h primarios/J y24h S4. 96h de coordinadores (72+24),24h J aparte. No certificar borde anterior/posterior, comida, tránsito, formación, entrega, aptitud o presencia física; no repetición automática de ciclo. En siete días a jornadas8h diarias serían56h por primario, no política sostenible aprobada. DEF-03 valida duración y rotación. Si una guardia no precisa continuidad humana, puede reorganizarse y autorizar liberación compatible; el automático no se corta. Crítica exige relevo real antes de salida prevista o contingencia legítima ante pérdida súbita. 

Sensibilidad de pausa crítica: 45min propios y18min de transferencias (tres pausas, 3min antes+después por ejemplo), 63min cobertura por9=567min (9h27), tres guardias con apoyo ofrecen posibilidad nominal de189min (3h09), seis sin apoyo 378min (6h18) sin candidato independiente programado bajo inyección; no asegurar que S4 esté libre o que J cubra. Si todos críticos, falta relevo en seis, incluso si hay saldo de horas. Si 10min frontera adicional por9 guardias, 90min (1h30) agregados de entrada si necesaria y distinta de20 ya presupuestados; si fuera de turno requiere agenda real, no horas extra implícitas; si dentro, reduce capacidad primario de415 a405 y puede exigir otro actor para continuidad. No doble contar entrega. No transferir conocimiento por mero cambio de turno.

### Ausencias y concurrencia

| Inyección separada | Resultado |
|---|---|
| S1 falta D1A; S4 programado | Puede cubrir si competente, apto y tras entrega; pierde apoyo independiente; hueco real hasta asunción si crítica. |
| S2 falta D1B; S4 en A | Sin candidato de apoyo programado; no utilizar descanso ni J automáticamente, escalar y registrar déficit humano. |
| Ausencia S2 conocida durante72h | Testigo alternativo: sustituir *todo* calendario S4 A/B/G por B/B/B, 24h, descanso16h; cubre tres guardias de S2 nominalmente, desaparecen apoyos de base. Validar bordes/agenda; no sumar ambos calendarios. |
| S2 y S3 ausentes durante72h | Un S4 no sustituye dos franjas completas al día; déficit de tres guardias como mínimo en este testigo con resto intacto y J protegido; no garantía N-2. |
| J ausente día1 | Candidato T con competencia directiva y nombramiento asume sala, si S4, pierde apoyo D1; si primario, cubrir origen o registrar déficit. No autoridad institucional de CO. |
| S4 en curso/mentoría | Retirar ventana de disponibilidad, no cobertura doble; reprogramar si necesaria. |
| Sala y coordinación embarcada necesitan mismo PM-E | Una ubicación/agenda; no sumar ni usar traslado instantáneo. |
| Dos solicitudes independientes 20+25min en25 | Un actor déficit20min; dos podrían atender si competencia/ventanas disponibles. |
| Seguimiento crítico y otra tarea fuera de sala | No abandonar sin relevo; el saldo de jornada no resuelve exclusividad. |
| Misión Defiant y solicitud de Infantería simultáneas | Compartir contexto/recepción automática; si decisiones humanas distintas, priorizar/atender según competencia y ventana; no afirmar dos misiones completas cubiertas. |

No toda misión exige seguimiento crítico permanente. Para periodos de calma, actividad por necesidad y agenda ordinaria de preparación/descanso/formación, no fijar guardia 24h. Ejemplo documental de día sin misión: J 8h con planificación de agenda, 2 C con preparación/seguimiento de pendientes en una franja, otros dos C con formación/descanso o trabajo compatible según agenda real, sin obligación de ocupar cuatro puestos ni estar localizables. No dar por cubierta una activación súbita fuera de jornada; CO considera disponibilidad real y capacidad de misión. No llamadas a libres. Si no hay seguimiento humano requerido, comunicaciones y misión autónoma pueden continuar conforme mandato.

## C. Carga humana residual (no medida)

Tráfico ordinario automático=0min manual por mensaje. Se contabiliza trabajo exclusivo de sala por causa, actor y ventana, no audio, espera, repetición, recepción automática, decisión CO, diagnóstico ING ni tarea PM-E ya contabilizada. 
| Tarea distinta (min/guardia ilustrativos) | A | B | G |
|---|---:|---:|---:|
| Revisar estado recibido y preparar seguimiento pertinente |40|35|25|
| Conciliar disponibilidad/recursos y pendientes reales |35|30|20|
| Evaluar discrepancias/peticiones y preparar alternativas |45|40|25|
| Informe/resumen/debrief adicional no incluido antes |30|30|20|
| **Total** |**150**|**135**|**90**|

En72h 3×375=1125min=18h45. 9×415=3735min=62h15 primario, 3×415=1245min=20h45 apoyo, total4980min=83h; saldo3855min=64h15 antes de cobertura exclusiva y otros compromisos. Neto480−45−20=415 supuesto. Si una conciliación15min ya está en preparación de alternativa, descontarla una vez (p.ej. A135, no150); no sumar todo caso. Sensibilidad: reserva 63min de apoyo en3 guardias (189min) resta capacidad adicional disponible para otras tareas si exclusivas, no restar de nuevo la pausa del primario; saldo61h06 aritmético, no garantía. Si punta445min en guardia, déficit30 sin apoyo o pendiente si plazo lo permite; con830min aritméticos solo resuelve si tareas repartibles/ventanas. Si dos tareas 20+25 en25, déficit20 pese a margen415; no asumir que coinciden con apoyo. Tres puntas445 sin recuperación →90min de cola solo si diferible, si no30 por guardia. No imponer frecuencia, SLA o incidente artificial; registrar duración y vencimiento real. 

J agenda propia no se suma: ejemplo jornada480min, propios55, neto425, dirección/agenda100, revisión y coordinación120, preparación de informes60, evaluación y formación45, total325, margen100; +120 tarea exclusiva extraordinaria=445>425 déficit20. No convertir margen en disponibilidad de estación; si J cubre C, retirar tarea/agenda y reprogramar legítimamente. No doble contar trabajo de evaluación dentro del seguimiento.

## D. Preparación y medios

Propuesta fixture proporcional **5 plazas sala×4h=20h actividad +2,5h tránsito=22,5h agenda**; módulos: autoridad/recepción, conocimiento e informes, continuidad/relevo y decisión/contingencia, debrief/evidencia. Un grupo teórico de5 requiere4,5h sala y5h mentor si aforo y origen protegidos; cinco sesiones individuales requieren22,5h sala y25h mentor; no sumar alternativas ni afirmar mentor/aforo. El fixture no se suma automáticamente a formación de DEF-01: 2 PM-E conservan programa propio dentro38 y auditoría conjunta DEF-03 evita doble cómputo. Mentor distinto del alumno, competente y designado, no operador necesario; separar REAL/HOLÓGRAFO S14 y F11. Testigo de una sesión individual de C con agenda propia: ventana participante 270min, cobertura crítica si necesaria con candidato pleno, no S4 y mentor simultáneamente si incompatibles. Preferir programación sin misión o fuera de ventanas críticas dentro de jornada válida, no días libres; no inventar calendario aprobado. J formación+mentoría adicional no se presuponen compatibles con su carga. Si sala/mentor/medios no disponibles, reprogramar, no crear actividad o competencia ficticia.

Recinto propio candidato cerca de mando vs cerca de recinto PED, sin cubierta/aforo aprobados. Inventario Centro Táctico 5,71×11,69×3,95m envolvente histórica, no usurpar TAC; reutilización de módulos/estilo en copia solo tras inspección. No equipamiento, número de consolas, audio o vídeo exterior instalados por documento. Ropa específica Defiant; acceso real S18, medios S15, ubicación S12, audio S19, interfaz S02. No crear plazas técnicas dedicadas por necesidad de voz. 

**Pendiente:** dictamen A3 +5 sala, mantener38; DEF-03 valida jornadas, fronteras, baja/contingencia, formación, duración, presencia efectiva, PM-E/COM, recursos y alojamiento. PED-03 auditoría transversal y dos CSV. No suficiencia efectiva/N-1/N-2, no runtime, no avanzar sin autorización.


### Ratificación formal DEF-02 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7691580427). **DEF-02 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 3/9 fases ratificadas.** HEAD auditado `63932bafe2700b7abeed24bc56a982e078529b62`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49231995520). A3 ratificada como base provisional: +5 plazas propias de sala (1 TC responsable,4 T coordinadores),38 embarcables B conservadas, total naval provisional43; Planificación7 (2 PM-E ya incluidos en38+5 sala), no manifiesto/mínimo seguro/aforo/CSV. Mínimos navales1 C/3 TC/14 T/3 TJ/22 A. Seis CSV ordinarios intactos1080−24=1056, +0 ordinario. Sala en Enterprise, responsable local bajo comandante Defiant, informes al CO efectivo, sin tercer comandante, mando de Infantería o potestad de despliegue. Infantería Estelar separada, Hijos de Odín apodo informal. Ratificada experiencia de voz e informes autorizados desde sala/puente/despacho u otro punto autorizado, diálogo directo con comandantes, propuestas y decisiones reservadas CO; sin cámara exterior, micromanejo, narrador omnisciente, escucha universal, hechos/avisos/cortes artificiales ni pausa por ausencia del jugador. Distinguir emisión/recepción/aceptación/ejecución/resultado, conocimiento y autoridad; 15 clases de mensajes orientativas, tipos de evento y estados de orden/enlace contrastados sin nuevo vocabulario, voz/LCARS proyección S02/S19, Core autoritativo. A0/1/2/3/4 de0/3/4/5/7 sala comparadas; testigo72h reproducido,9 guardias primarias/72h,3 apoyo/24h,6 sin apoyo, J24h aparte, cada persona24h, descansos internos16/24h. Pausa crítica63min×9=567,189 con apoyo nominal y378 sin, frontera90min adicional condicionada; 150/135/90min por franja,18h45 carga hipotética,83h netas,64h15 saldo antes exclusividad,61h06 tras189min apoyo, no capacidad garantizada. Ventana20+25/25 déficit20, punta445/415 déficit30, J445/425 déficit20; no frecuencia observada ni N-1/N-2. Formación5×4h=20h+2,5h tránsito,22,5h agenda; grupo teórico4,5h sala/5h mentor o cinco individuales22,5h sala/25h mentor, no agenda aprobada. Sala física propia pequeña candidata próxima a mando o recinto PED, sin fijar cubierta/aforo/activos ni usurpar TAC/megahangar; no cinco consolas obligatorias. DEF-03 debe validar necesidad de seguimiento continuo, regímenes, descansos, bajas, presencia efectiva, relevo, duración de misión, dos PM-E/3 COM y medicina, medios y geometría, sin incremento o recorte automático. 36 casos/20 oráculos NOT_RUN; sin suficiencia efectiva ni ejecución. DEF-03 pendiente autorización específica, MUY ALTA. Sin Codex/MSI, runtime, contratos, workflows, portal, fusión #288 ni otros sistemas. Prevalece sobre estados históricos de propuesta; preservar evidencias.
