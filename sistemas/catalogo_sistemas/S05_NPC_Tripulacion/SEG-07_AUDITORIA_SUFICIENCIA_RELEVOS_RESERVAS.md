# S05 — SEG-07: Auditoría integral de suficiencia, relevos, reservas y dimensionamiento

**12/12/2026 | Profundidad MUY ALTA | Entrega documental para dictamen.** [Orden vinculante SEG-06/07 y holocubiertas](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314), commit 66e14863581287ea86ce89a32c66bdc3c973b893. SEG-01–06 cerrados en diseño: **359 Seguridad y 912 unión parcial ratificados**, 342 R, 16 SG (12 investigación, 4 apoyo) y Brixon (1 agenda). Revisión exclusivamente #288, sin Codex/MSI, runtime, contratos, workflows, S14, CoreRPG, fusión ni #274/#320/#321. SEG-08 no autorizado. [Norma obligatoria](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [turnos](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), precedentes [puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md), [Ingeniería](./ING_AUDITORIA_COMPLEMENTARIA_COBERTURA.md), [GDO](./GDO-07_AUDITORIA_COBERTURA_DIMENSIONAMIENTO.md).

## 1. Dictamen de suficiencia de partida

**PASS de censo y calendario nominal; DÉFICIT de continuidad/relevo, reserva especializada y revisión nocturna; suficiencia efectiva CONDICIONADA.** La plantilla de 359 no es suficiente para el nivel de robustez de diseño que se exige si coinciden ausencia, pausa y servicio crítico. Los 57 R por guardia son titulares de responsabilidades, no reserva. Las 12 plazas SG de investigación A/B y cuatro apoyos de jefatura no cubren la noche ni son comodines. No hay margen autoritativo para retirar persona de origen crítico, eliminar descanso, declarar presencia instantánea o usar Marines/TÁCTICA/ING. 

**A3 recomendada: +125 efectivos netos en SG 5×8 de franjas fijas**, 111 de reservas por competencia y 14 investigadores (8 refuerzo Alpha/Beta y 6 nueva Gamma). Mantener intactos 57 titulares R por guardia y funciones SEG-01–06. Propuesta **484 Seguridad, 1037 unión parcial**, no plantilla final. No es una cifra mínima matemática ni garantía de N-1/N-2: se elige con objetivos y supuestos explícitos, pruebas de agenda/exclusividad y déficit residual; corregir al medir. No añadir jefatura, nueva guardia R, centro, instalaciones, dotación de Táctica ni PED.

## 2. Censo reconciliado y criticidad

| Bloque | R | SG fijo | Agenda | Por guardia R | Competencia |
|---|---:|---:|---:|---:|---|
| SEG-01 | 0 | 0 | 1 | 0 | Brixon, comandante/Segundo Oficial institucional |
| SEG-02 | 162 | 0 | 0 | 27 | 3 dirección/avisos, 12 parejas (10 territoriales+2 móviles) |
| SEG-03 | 48 | 0 | 0 | 8 | 2 coordinación, 3 parejas accesos |
| SEG-04 | 48 | 12 | 0 | 8 | 2 coordinación, 1 pareja atención inicial+2 custodia; SG investigación |
| SEG-05 | 84 | 0 | 0 | 14 | 2 coordinación, 3 equipos de cuatro |
| SEG-06 | 0 | 4 | 0 | 0 | TC apoyo/interinidad, T preparación, TJ medios, TJ agenda |
| **Base ratificada** | **342** | **16** | **1** | **57** | **359 personas** |

Por turno R: 1 TC, 4 T, 25 TJ, 27 A. Nueve funciones coordinación (1 TC/4 T/4 TJ), 15 parejas ordinarias SEG-02/03, 3 parejas SEG-04 y tres equipos de 4 SEG-05. Las 9 coordinaciones no son nueve puestos de puente. [Anexo A](./SEG-07_ANEXO_CUADRANTE_42_DIAS.md) enumera plazas de prueba y reconstruye todos los días, franjas y perfiles sin inventar identidades de campaña.

| Función | Continuidad requerida | Cobertura y restricciones |
|---|---|---|
| SGd-01 dirección de guardia | Crítica continua 24/7 | RG TC cualificado en dirección de Seguridad; no sustituir por T sin habilitación y alcance legítimos. Incapacidad súbita puede producir hueco real hasta relevo, no se acepta como SLA. |
| SGd-02 campo, responsables T accesos/incidentes/respuesta | Dirección efectiva, crítica cuando su rama activa; prueba conservadora de continuidad 4 funciones | RD T con cualificación específica de rama; un T no dirige cuatro servicios simultáneamente. |
| SGd-03 avisos, TJ seguimiento de tres ramas | Atención/entrega continua según servicio, parte de documentación diferible | RC TJ habilitado por función, no titular pleno T/TC. Registro y responsabilidad no desaparecen. |
| SEG-02 patrullas y móviles / SEG-03 accesos | Cobertura territorial/servicio y atención por necesidad, actividades diferibles | RP parejas multiacreditadas en ambos servicios, no guardia estática por puerta. No retirar móviles como sustitución rutinaria. D/E ámbitos dobles y H provisional conservados hasta medición, no redefinir geometría. |
| SEG-04 atención inicial y custodia | Atención urgente, responsabilidad de custodia continua cuando ocupada | RI pareja específica atención/cuidado/entrega, no patrulla genérica. Custodia no se abandona durante pausa; dos obligaciones continuas independientes pueden exceder capacidad física/humana. |
| SEG-05 respuesta | Disponibilidad especializada 24/7; atención continua si evento exige | RE equipos de cuatro, capacidad y preparación reales; no dividir equipo y contarlo completo. No tácticas. |
| Investigación SG | Atención inicial R 24/7, revisión especializada urgente/diferible según caso y LEG | A/B reforzadas y Gamma nueva con cualificación; custodia y revisión jurídica requieren autoridad distinta. No inferir plazo de investigación de 2/8/24h LEG. |
| SEG-06 apoyo y Brixon | Agenda, trámites diferibles, interinidad formal prolongada | No imponer segundo jefe 24/7; RG puede ser candidato interino si tiene cualificación/acto de autoridad y origen protegido. Si falta, escalar; no hereda Segundo Oficial. |
| TÁCTICA | Crítica en puente, seis titulares ya dentro de 48 | No adscribir a Seguridad, no predimensionar Táctica. Relevo técnico breve vs titular pleno, licencia y origen; si Brixon ocupa consola, continuidad departamental; necesidad de reserva propia en expediente Táctica. |

## 3. Hallazgos de carga, descanso y ausencias

Se recuperan fixtures [SEG-02](./SEG-02_ANEXO_CUADRANTE_Y_CARGA.md), [SEG-03](./SEG-03_ANEXO_COBERTURA_Y_CASOS.md), [SEG-04](./SEG-04_ANEXO_COBERTURA_EXPEDIENTES_CUSTODIA.md), [SEG-05](./SEG-05_ANEXO_COBERTURA_COORDINACION_Y_GARANTIAS.md), [SEG-06](./SEG-06_ANEXO_AGENDA_CAPACIDAD_Y_ACEPTACION.md). Hipótesis conservadora por jornada 480 min: 20 preparación/entrega +35 pausas por persona (aseo/hidratación/comida, sin duración universal), neto 425 min individual, 390 pareja completa, 320 equipo de cuatro cuando pausas separadas. Tareas con tránsito/registro incluidos según anexos; añadir relevo explícito 10 min (suma ilustrativa de tránsito/transferencia) por ventana de pausa cubierta; para ausencia continua, solape interno 10 min entre relevistas. No son tiempos reales, SLA, ubicación ni itinerario. Una pausa conjunta de titulares requiere sustitución completa y cobertura real; no programar todas juntas ni inferir pausa simultánea si tarea no permite. Reservas también descansan y entregan responsabilidad. Capacidad agregada no acredita ventanas; anexo B incluye testigos con intervalos abstractos de agenda, sin instrucciones de intervención o rutas.

| Servicio | Carga de referencia A/B/G | Base y déficit constatado bajo supuesto |
|---|---|---|
| Territorial SEG-02 | 2685/2740/1825 min-pareja + móviles a demanda | 3900 territorial+780 móvil teóricos; D1 Beta +30%=416>390, E1 Beta 409,5>390; dos avisos móviles concurrentes no son relevo permanente. |
| SEG-03 atención de campo | 800/730/460 min-pareja | 1170 agregado, cuarta tarea concurrente sin pareja; recepción Alpha +40%=406>390; atención TJ Alpha +30%=442>425. |
| SEG-04 atención inicial | 310/320/220 | 390, Beta +30%=416>390. |
| SEG-04 custodia | 630/660/580 (incluye 480 continuos en fixture) | 780 agregado, una pareja perdida deja 390<480; dos necesidades continuas 960>780 antes de extras. No afirmar brig ocupado real. |
| SEG-04 investigación SG | 660/610/0 programados; Gamma hipótesis 240 min-pareja de revisión urgente | A/B 780 días 2 parejas, una pérdida deja 390 (déficit270/220); +20% Alpha 792; Gamma no SG, demanda no medida. |
| SEG-05 respuesta | 650/690/500 min-equipo | 960, pierde equipo→640, déficit10/50 A/B; +40% Beta 966. Caso de 480 continuos precisa relevo. |
| Coordinación | SEG-03 TJ Alpha 340; SEG-04 TJ Alpha 350; SEG-05 TJ Beta 350 | +30%=442/455/455, déficit17/30/30 frente a425. Dirección crítica no puede depender de saldo diario. |
| SEG-06 apoyo | 105h/semana ilustrativas | Cuatro SG 141h40 teóricas; TC interino desplaza 27h propias; T preparación +30%=37h42>35h25. No duplicar ayudantes ING-07. |

Ausencias: en ciclo 42 días cada R realiza 21 guardias/168h; una semana D1–D7 del T1 pierde cuatro guardias (32h), SG 5×8 pierde 5 jornadas/40h, saliente/libre no es reserva. 5/10/15% indisponibilidad no cubierta de base 7182 jornadas R ≈359/718/1077 jornadas (2872/5744/8616h redondeadas); 480 SG ≈24/48/72 (192/384/576h). No tasas previstas ni calendario anual. Incapacidad médica F04-P04, condición y descanso se comprueban; no imponer retorno ni castigar ausencia legítima.

## 4. Objetivo de robustez y alternativas

Objetivo documental elegido: al menos dos profesionales programados por perfil de mando/seguimiento y dos unidades de reserva para atención/custodia y respuesta por franja; **tres parejas de atención ordinaria** por volumen de 15 titulares; revisión especializada A/B con 3 parejas programadas mínimas para conservar dos tras pérdida semanal de una y Gamma con 2 para conservar una. Probar una ausencia de unidad titular y pausas del resto bajo ventanas compatibles, no afirmar cada contingencia simultánea cubierta ni convertir N-1 en certificación. SG es refuerzo, titulares esenciales continúan 3×3; franja fija 5×8 escalonada es modalidad de reservas ya usada por puente/ING. Tres unidades de cada perfil por franja ⇒ 15 jornadas/unidades semana, 2–3 programadas; cinco ⇒25, 3–4. Dos ⇒10, 1–2; cuatro ⇒20, 2–3. No cubrir con saliente/libre.

| Variante | RG/RD/RC | RP (parejas) | RI (parejas) | RE (equipos) | Investigadores extra | Netos |
|---|---:|---:|---:|---:|---:|---:|
| A0 redistribuir, formación cruzada y automatización | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 refuerzo compacto | 27 | 18 | 12 | 24 | 6 | 87 |
| A2 ampliar investigación y atención/custodia | 27 | 30 | 18 | 24 | 14 | 113 |
| **A3 recomendada** | **27** | **30** | **18** | **36** | **14** | **125** |
| A4 elevar mando/seguimiento a 5 por perfil/franja | 45 | 30 | 18 | 36 | 14 | 143 |

A0 obligatorio como mejora organizativa (escalonar tareas y formación, automatizar comprobaciones S18 sin intervención humana innecesaria, cubrir solo por cualificación real), pero no crea sustituto TC ni horas de investigación nocturna. A1: RP 2–3 parejas programadas no cubren ventana conservadora 1130 min de ausencia completa+pausas, RI/RE 1–2 no aseguran dos unidades, A/B investigación sigue expuesta a pérdida. A2: RE solo 1–2, con 1 programado 320<580 de cota inferior de sustitución continua+pausas; A3 2–3, 640 mínimo agregado y testigo temporal de 600 con tres entregas. A4 añadir 18 a coordinación para escenarios de dos pérdidas/tercera demanda, no justificado como base sin medición; no acumulativo ni aprobado. Si el usuario prioriza cubrir dos pérdidas independientes en todas las familias, requiere otra auditoría (A4 por sí sola no cubre N-2). 

## 5. Dimensionamiento y cualificaciones

| Perfil reserva / nueva plaza | Por franja fija | Total | Mínimo y requisito de uso |
|---|---:|---:|---|
| RG dirección de guardia | 3 individuos | 9 | 9 TC, dirección SGd-01; interinidad formal solo si acreditada, no mando institucional automático |
| RD dirección de rama/campo | 3 individuos | 9 | 9 T, acreditar cuatro funciones de dirección de servicio o combinación específica que cubra roles; no licencias técnicas universales |
| RC coordinación/seguimiento | 3 individuos | 9 | 9 TJ, avisos y seguimiento de accesos/incidentes/respuesta, acceso de datos específico; no sustituir T/TC |
| RP atención ordinaria y accesos | 5 parejas (10) | 30 | 15 TJ+15 A, cualificación conjunta SEG-02/03 y familiarización; no custodia/intervención por defecto |
| RI atención inicial/custodia | 3 parejas (6) | 18 | 9 TJ+9 A, SEG-04 cuidado, autoridad, entrega y atención inicial, evidencia y aptitud |
| RE respuesta especializada | 3 equipos de 4 (12) | 36 | 9 TJ+27 A, mismo perfil SEG-05, capacidad conjunta; no Marina ni TÁCTICA |
| INV refuerzo SG A/B | 2 parejas extra cada A/B | 8 | 4 T+4 TJ, 5 parejas totales por cada franja, 3–4 programadas |
| INV Gamma | 3 parejas | 6 | 3 T+3 TJ, 2–3 programadas; revisión especializada nocturna dentro de competencia |
| **Incremento** | **111 reservas +14 investigación** | **125** | **9 TC/16 T/49 TJ/51 A** |

RG/RD/RC no son plazas de nueva jefatura; SGd-01, titulares y Brixon mantienen autoridad. Los perfiles de RD/RC deben tener habilitaciones verificadas para la función concreta; el cálculo supone matriz objetivo completa o cobertura equivalente demostrada, **no se acredita por rango ni curso**. Si no puede alcanzarse, dividir perfiles y reevaluar dotación en lugar de fingir disponibilidad. RP requiere competencias de patrulla y acceso, RI de cuidado/atención inicial, RE de respuesta. No extrapolar a licencias de TÁCTICA, Medicina, ING o justicia. Reutilizar F11, ciclo de cualificación/mentoría SEG-06 y [norma LEG/S22](./SEG-05_EQUIPOS_INTERVENCION_EMERGENCIAS_DEFENSA_INTERIOR.md); reserva no emite autorización ni sanción por destino. Uniforme mostaza, protección/medios según tarea y aptitud; no nuevas prendas ni especificaciones. Actividad cuando no hay relevo: preparación, formación compatible, revisión/seguimiento y apoyo asignado; disponibilidad disminuye mientras ocupa tarea. Liberar solo tras transferencia real y recuperación. 

## 6. Ventanas y prueba de carga

Para cubrir pausas de titulares, una unidad reserva acepta la responsabilidad y se verifica transferencia; pausa titular de 35 min y 10 de preparación/tránsito/transferencia =45 de carga por unidad (hipótesis). Si ausencia de jornada completa, continuidad 480 min más solapes internos. Reservas deducen sus propias pausas/20 min como arriba. Los resultados se prueban como **agenda abstracta**; no son tiempos de llegada ni instrucciones de servicio operativo. No se contabiliza de nuevo el tiempo de pausa del titular como trabajo; los relevistas sostienen responsabilidad durante ventana, no crean una persona adicional para misma tarea. 

| Familia | Mínimo SG programado | Capacidad neta supuesta | Caso de prueba de ausencia titular y pausas restantes | Saldo |
|---|---:|---:|---:|---:|
| RG | 2 | 850 min-persona | 480+10=490, dos segmentos con solape | 360 |
| RD | 2 | 850 | 480+10+3×45=625 | 225 |
| RC | 2 | 850 | 480+10+3×45=625 | 225 |
| RP | 3 parejas | 1170 min-pareja | 480+20+14×45=1130 (dos solapes) | 40 |
| RI | 2 parejas | 780 | 480+10+2×45=580 | 200 |
| RE | 2 equipos | 640 min-equipo | 480+10+2×45=580 | 60 |
| INV A/B | 3 parejas total | 1170 | pierde una→780 vs 660/610; +20% Alpha 792>780 | 120/170 sin pico tras baja |
| INV Gamma | 2 parejas total | 780 | pierde una→390 vs 240 ilustrativos | 150 |

Las cotas de 580 para RI/RE usan una sola entrega de 10 min; el testigo temporal más distribuido de RE/RI consume 600 min con tres entregas y ventanas propias de pausa repartidas (saldo40/180). Los testigos temporales de RP y RE/RI (anexo B) comprueban intervalos, pausas propias y exclusividad dentro de una guardia sin ubicación real; el resto son cotas agregadas con testigos simples para mando. No asumir que una pareja reemplaza a cualquier otra: asignar por función, competencia y medio. Si 20 en lugar de 10 min por pausa (55 min), RP 480+20+14×55=1270>1170: déficit100; con dos pérdidas RP mínimo 960+20 (al menos)+13×45=1565>1170, con 4 pares netos1560 aún puede faltar. RE dos pérdidas 960>640 antes de pausas; RG dos ausencias de responsabilidades distintas 960>850 y si una es interinidad prolongada cambia demanda. RI dos necesidades de custodia continua pueden requerir simultaneidad de cuidado, instalación y recepción, no garantizar por saldo. Si reserva también pierde unidad, RP mínimo2→780, RE 1→320, RI1→390; no N-2. 

Picos de carga de tareas ordinarias no se suman automáticamente como un segundo uso de las mismas reservas: la ventana de sustitución consume capacidad, la atención real de titulares y reservas debe simularse con agenda conjunta. Si una reserva ya hace relevo, formación, mentoría o una tarea de apoyo, no disponible a otro caso. Para un día ordinario sin bajas, RP 15×45=675 de pausas vs1170 mínimo; RI 3×45=135 vs780; RE 3×45=135 vs640; coordinación 4×45=180 vs850 (RG 45). Saldo para otras tareas condicionado a simultaneidad, ubicación, medios y aptitud; no horas de respuesta garantizadas. Si actividad diferible espera, registrar cola, responsable y nueva ventana, no confundir con hueco crítico. Una emergencia prolongada con pérdida de equipo requiere recuperación y transferencia al siguiente turno real, no extender guardia indefinidamente. El calendario de reservas no sustituye prueba de distancia, carga medida, licencias y capacidad de brig. 

## 7. Holocubiertas y formación: decisión autoral incorporada

El [dictamen](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314) confirma modelo 3D de holocubierta Enterprise-D disponible por el propietario; no inspeccionado/validado aquí. S14 conceptual, no integración acreditada. Usar **agenda compartida y reservas reales de horas**, no sala exclusiva ni cuatro unidades aprobadas. Formación de toda tripulación generalizable a S14 futura, aquí se dimensiona solo Seguridad. Es válida realización lógica simulada: el NPC emplea tiempo ficticio de servicio y medio reservado incluso sin representación física del programa holográfico en UE. No fingir entrenamiento si no hay sala/recurso, tiempo, instructor cuando proceda, participante apto, autorización y cobertura de origen. Se conserva evidencia de resultado individual y, cuando proceda, coordinación colectiva, referenciada a F11/mentoría, contexto y miembros reales. Mejoras en desempeño se evalúan según capacidad, experiencia, preparación, evidencia y contexto, no XP, licencia o ascenso automático por reservar horas, ni sumar una mejora a todo equipo sin participación. Core conserva sesión, agenda, recurso, resultado y evidencia (semántica documental, sin nuevos contratos); HOST/UE proyectan si relevante. Interrupción por prioridad legítima, liberar reserva, registrar actividad realmente completada y reprogramar; no duplicar tiempo ni resultado tras save/load. Ocio y otros servicios tienen demanda real; mando decide prioridades sin reservar 24h a Seguridad.

| Fixture por 42 días | SEG-06 (354 R+investigación) | Base completa 359 | A3 propuesta 484 |
|---|---:|---:|---:|
| Participantes (incluye jefatura/apoyo si completo) | 354 | 359 | 484 |
| Horas de actividad, 4h/persona | 1416 | 1436 | 1936 |
| Sesiones si grupos hasta 6 (última parcial) | 59 | 60 | 81 |
| Horas de sala durante sesiones | 236 | 240 | 324 |
| Ocupación total sala +0,5h preparación/reinicio/sesión | 265,5 | 270 | 364,5 |
| Horas-participante con +0,5h tránsito/persona | 1593 | 1615,5 | 2178 |
| Horas-instructor 4h/sesión (uno) | 236 | 240 | 324 |
| Instructor +0,5h preparación/reinicio +0,5h tránsito/sesión | 295 | 300 | 405 |

Son hipótesis de carga, **no requisito universal de 4h, número de alumnos, duración obligatoria ni reserva confirmada**. Una sala hipotéticamente con dos bloques de 4,5h al día aporta84 sesiones/378h en 42 días; 81 consumen364,5h, 3 bloques libres, ≈8h41min/día de media Seguridad. Una sala podría alcanzar agregado si se dispone de esas ventanas compatibles; no afirmar agenda factible ni número de holocubiertas de la Enterprise. No contar ocupación de sala como horas-persona, incluir simultaneidad real, otros departamentos, ocio, mantenimiento y energía. Si solo 1 bloque/día, 42 sesiones/189h; déficit39 sesiones/175,5h para fixture A3. 

A3: R 342×4,5=1539h de agenda (no toda crítica simultánea); SG 141×4,5=634,5h (incluye reservas, investigación y apoyo); Brixon 4,5h en agenda propia. Instructor 405h adicionales de agenda; si mentor ya en roster, no sumar persona, sí descontar disponibilidad, y su propio aprendizaje es separado. T preparación 29h/semana hipotéticas +5h por una sesión=34h vs35h25 teóricas, permite 1 sesión semanal en ese fixture, 6 en42 días; quedan 75 sesiones para mentores reales/otra modalidad válida, no demostrar que existan 75 instructores ni exigir nuevo instructor por cifra. Si hay 6 mentores con 1 sesión semanal además del T, aportan36, faltan39 sesiones; si 13 mentores +T (14×6=84) es posibilidad condicionada, no plaza nueva ni asignación real; cada mentor debe acreditar capacidad y origen. Evaluar formación distribuida, individual no inmersiva si competencia permite, y demanda completa al cierre S05. Anexo B prueba una sesión con relevos y una con ausencia concurrente. **No se ha demostrado una planificación completa de 81 sesiones sin carencias**; pendiente de disponibilidad real S14 y F11, agenda/medios y mediciones. 

## 8. Interinidad, apoyo externo y LEG

Brixon jefe y Segundo Oficial institucional único; cuando asume CO por sucesión válida, SGd-01 mantiene guardia, TC de apoyo de SEG-06 candidato a interinidad formal profesional. Si no disponible, RG TC cualificado puede ser designado (mandato, aptitud, ámbito, entrega y cobertura de origen); se descuenta de RG, no hereda Segundo Oficial institucional. RG min2→1 durante uso, no garantía simultánea de guardia completa y descansos; si titular SGd-01 ausente y solo uno RG, 425<480 antes de solape, déficit. Interinidad de largo plazo no se cubre por cadena de sustituciones ficticias; si necesidad sostenida, revisar refuerzo dedicado tras evidencia. TÁCTICA permanece crítica y seis titulares en 48; no contar Brixon como reserva de puente y jefe activo simultáneamente; relevo Táctica depende expediente futuro, protección de origen y autoridad. RO/RL, RM/RC del puente (RC de puente no equivale a RC de Seguridad), ING-02 y reservas ING, Medicina, GDO, Marines/PED no son reserva ordinaria de Seguridad. Si colaboran por orden y competencia, verificar origen y no sumar a censo. 

LEG-04/05 y S22: protección/restricción/custodia distinta de sanción; reloj Core desde privación real, ratificación urgente <=2h, revisión antes de 8h, máximo inicial 24h salvo continuidad expresa competente y revisiones conforme LEG; enlace caído excepción estrecha según norma, no castigo ni extensión por falta de personal/medio. La nueva investigación Gamma no concede autoridad judicial ni capacidad de brig; Rourke no juez. Medicina aptitud y atención, S18 permiso y S12 estado/transitabilidad, S15 inventario, F11 cualificación y evidencia, CoreRPG verdad/decisiones/agenda/persistencia. No motor nuevo. Ante déficit: comunicar, priorizar dentro de competencia, diferir tarea compatible, solicitar relevo/apoyo legítimo, conservar continuidad y derechos, registrar déficit y recuperar estado. No crear personas o medios, no renunciar a cuidado, descanso o garantías.

## 9. Censo y resultado

| Rango | 359 ratificados | A3 neto | A3 total |
|---|---:|---:|---:|
| C | 1 | 0 | 1 |
| TC | 7 | 9 | 16 |
| T | 31 | 16 | 47 |
| TJ | 158 | 49 | 207 |
| A | 162 | 51 | 213 |
| **Total** | **359** | **125** | **484** |

484=342 R +141 SG fijo (111 reservas +26 investigación +4 apoyo) +1 Brixon. 1037=48 puente+342 ING fuera+145 GDO fuera+18 reserva Mando+484 Seguridad. 912 ratificado hasta dictamen, 1037 propuesto, no Riker/Data, PED, prestados, actores o dobles cargos. 57 R intactos por guardia; reservas 24–35 programadas según franja/día, investigación A/B 6–8, Gamma4–6, apoyo A/B0–2, Brixon aparte; calendario exacto A 88–101, B 88–101, G 85–98 nominales antes de ausencias. 125×30×8=30000h nuevas/42 días, 91296h total sin Brixon (57456 R +33840 SG). No equiparar con horas netas, disponibilidad, presencia UE o suficiencia. [Anexo A calendario](./SEG-07_ANEXO_CUADRANTE_42_DIAS.md) y [anexo B escenarios](./SEG-07_ANEXO_ESCENARIOS_SUFICIENCIA_Y_FORMACION.md).

**Dictamen solicitado: ratificar A3 +125 y reservar SEG-08 para conciliación/cierre, no certificar N-2.** Déficits residuales: licencia y matriz de sustitución reales, medios/espacios y tránsito, pausas y relevo entre guardias, ausencias simultáneas y sostenidas, capacidad clínica/brig, interinidad prolongada y Táctica, agenda e instructores S14, datos reales de carga/picos y recursos, tiempo nocturno SG, entrenamiento propio de reserva, integración Core/S18/S22/F11/HOST/UE y QA. A4 solo revisar si demanda justifica; no preaprobar. SEG-08 NO INICIADO, exige dictamen y nueva autorización. Sin implementación.

### Ratificación formal SEG-07 y autorización SEG-08 — 12/12/2026
[Acta oficial de ratificación del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653549255). El propietario ratifica expresamente SEG-07 tras el dictamen favorable de la auditoría del HEAD `4110b958faa0d39d8cf6a62e30a0cac082894c09` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48985517066)). **SEG-07 CERRADA EN DISEÑO.** Se aprueba exclusivamente A3: +125 SG 5×8 de franja fija, 111 reservas por competencia (RG 9 TC, RD 9 T, RC 9 TJ, RP 30 = 15 parejas, RI 18 = 9 parejas, RE 36 = 9 equipos de cuatro) y 14 investigadores (8 refuerzo Alpha/Beta y 6 Gamma, 26 investigación total). Incremento por rango 9 TC/16 T/49 TJ/51 A. **Seguridad 484 efectivos ratificados en diseño (342 R +141 SG +1 Brixon; 1 C/16 TC/47 T/207 TJ/213 A), unión parcial Enterprise 1037**, no censo total. 57 R por guardia intactos; reservas 24–35, investigación A/B 6–8, Gamma 4–6, apoyo A/B 0–2; A/B 88–101 y Gamma 85–98 programados nominalmente, Brixon aparte. 42 días/126 guardias, 30.000 h-persona nuevas, 91.296 h-persona nominales Seguridad sin Brixon. Se ratifican el diagnóstico, alternativas comparadas, perfiles, calendario, escenarios y pruebas documentales bajo hipótesis, no las otras variantes ni una garantía N-1/N-2. 48 escenarios documentales y 15 oráculos NOT_RUN. Quedan condicionadas la suficiencia efectiva, cualificaciones, desplazamientos y entregas físicas, pausas, concurrencia, bajas múltiples/sostenidas, interinidad prolongada, capacidad de brig/medios y coordinación con Táctica. A4 no aprobada; nuevos incrementos solo con evidencia. No utilizar personal libre, otros departamentos, Táctica ni Marines como reserva automática.

**Formación en holocubiertas:** ratificada la aplicación de la decisión autoral de SEG-06: prácticas lógicas con reservas de sala, agenda, participantes/instructores, cobertura del servicio, evaluación y mejoras individuales/colectivas persistentes, sin ejecución 3D obligatoria ni ascenso/licencia/beneficio automático. Se conserva como fixture ilustrativo, no obligación ni reserva confirmada: 484 participantes ×4h/42 días = 1936h actividad, 81 sesiones, 364,5h ocupación sala (60h45 por semana), 2178h participante con tránsito y 405h instructor con preparación/tránsito. No se ha acreditado agenda completa ni número de holocubiertas. Dimensionado global al cierre S05, futura coordinación S14/F11/CoreRPG sin modificar esos sistemas ahora.

**LUZ VERDE A SEG-08 — Consolidación y cierre del Departamento de Seguridad, profundidad MUY ALTA.** Consolidar SEG-01–07 ratificados, organigrama completo, 484 plazas únicas con rango mínimo, régimen/franja, adscripción, responsabilidades, cualificaciones objetivo, funciones y actividades NPC, cadena de mando, interinidad, vestuario, programa de instalaciones, interfaces, reservas y formación. Preparar datos exportables para la web de Enterprise con nombres confirmados (Brixon) y restantes por asignar; no inventar identidades, historial, retratos o recursos. Conciliar unión parcial 1037 sin duplicar puente/Táctica/Marines/ING/GDO/Mando; preservar históricos. Registrar requisitos pendientes de medición, pruebas y dependencias, sin declarar suficiencia efectiva ni implementación. Remitir cierre documental para dictamen de Control Maestro, sin avanzar a Táctica hasta nueva autorización. Publicar exclusivamente en #288. Sin Codex, MSI, implementación, contratos, workflows, fusión ni modificación #274/#320/#321/S14/CoreRPG.
Esta resolución prevalece sobre estados históricos de propuesta o espera de autorización. Conserva el contenido auditado y las cifras históricas SEG-01–06.
