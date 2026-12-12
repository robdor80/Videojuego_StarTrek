# S05 — SEG-07: anexo B — escenarios de suficiencia, relevo y formación

12/12/2026. [Expediente](./SEG-07_AUDITORIA_SUFICIENCIA_RELEVOS_RESERVAS.md), [cuadrante](./SEG-07_ANEXO_CUADRANTE_42_DIAS.md). PASS = consistencia aritmética/regla/testigo de agenda bajo hipótesis, CONDICIONADO = depende de permiso/licencia/ubicación/medio, DÉFICIT = carencia explícita. Todos los oráculos funcionales NOT_RUN. No tácticas, posiciones, rutas ni instrucciones de actuación ante ataque; exclusivamente gestión abstracta de personas, descanso, capacidad y derechos.

## B1. Testigos de continuidad y exclusividad

Intervalo relativo [0,480) de jornada hipotética; C=responsabilidad continua de plaza ausente, P=ventana de relevo por pausa de otro titular (45min incl 35 pausa+10 tránsito/entrega), O=pausas propias/20 preparación de reserva. No ubicaciones ni tiempos de llegada. Los solapes entre dos reservas C son transferencia explícita, no duplicación de personal ni doble tarea. Pausa conjunta de titulares solo si tarea y relevo lo permiten. No universalizar O en bloque: se representa indisponibilidad total por preparación y pausas, distribuir fisiológicamente antes de ejecutar; si no es posible, prueba CONDICIONADA. No desplazar necesidades clínicas por calendario.

### RP, una pareja titular ausente toda guardia y 14 pausas de parejas restantes

Tres parejas reserva, capacidad390 cada una. Las 14 P se asignan a titulares distintos (solo etiquetas P1…14); las ventanas simultáneas son en plazas distintas, no dos relevistas para una. Cubre la responsabilidad ausente en todo el intervalo, con dos solapes de10. O ≥90 por pareja. 

| Reserva | Ventanas relativas, minutos |
|---|---|
| Reserva 1 | 0–160 C; 160–195 O; 195–240 P; 240–285 P; 285–330 P; 330–375 P; 375–420 P; 420–475 O |
| Reserva 2 | 0–45 P; 45–90 P; 90–150 O; 150–310 C; 310–355 P; 355–400 P; 400–445 P; 445–480 O |
| Reserva 3 | 0–45 P; 45–90 P; 90–125 O; 125–170 P; 170–215 P; 215–270 O; 300–480 C |

Comprobación JS: carga C+P y O por reserva [[385,90],[385,95],[360,90]]; todas las ventanas dentro de jornada, sin solape individual, 14 P, unión C cubre 480min, carga total1130≤1170. O se reparte en dos ventanas de pausas/entrega por reserva, R2 60+35; aún requiere validar pausas reales y tránsito. No garantía de llegada a tiempo ni misma ubicación, si incremento de relevo a 20 por pausa carga1270>1170. Doble ausencia 2×480 +solapes+13×45≥1565, no N-2.

### RE (también testigo RI con capacidad individual 390, O distribuible)

Dos equipos reserva, un equipo titular ausente y dos pausas restantes. Cubre responsabilidad ausente todo intervalo con tres solapes de 10; 2 P, O 160 para equipo de cuatro. Para RI se conserva la misma reserva de tiempo de forma conservadora (O≥90), no inferir tareas intercambiables.

| Reserva | Ventanas relativas, minutos |
|---|---|
| Reserva 1 | 0–125 C; 125–215 O; 235–365 C; 365–410 P; 410–480 O |
| Reserva 2 | 0–45 P; 45–115 O; 115–245 C; 245–335 O; 355–480 C |

Comprobación JS RE: [[300,160],[300,160]], C cubre480, carga600≤640; sin cuarta tarea simultánea ni ubicación. Si solo una reserva programada, 320<480. El uso del testigo no certifica que un equipo deba mantener siempre una responsabilidad de 480, es prueba de robustez. Para RG dos individuos pueden dividir C en [0,245) y [235,480), cada uno245<425 y pausas propias en tiempo libre; RD/RC mismos dos segmentos más tres P de 45 (uno puede atender 2, el otro 1; cargas335/290<425, con O55 por persona). Ejemplo RD1 P245–290,290–335, O335–390; RD2 O0–55, P55–100; C según segmentos, sin solape individual. Si un relevo no puede iniciar al minuto0 por tránsito/entrega anterior, registrar hueco y contingencia legítima; no convertir supuesto en SLA.

### Cola y recuperación de trabajo diferible

Fixture genérico de agenda no táctica: dos solicitudes compatibles de documentación de 90min cada una, un oficial disponible y otra solicitud de 30min a mitad de primera. Si primera ocupa 0–90, segunda 90–180 y tercera 180–210, espera de tercera 135min desde45. Si tercero tiene prioridad legítima y se puede reordenar antes de iniciar segunda, 90–120 y segunda120–210; espera de tercero45, segunda30 extra si ambas iniciales llegan en0. No suspender responsabilidad crítica para reducir cola. Si otra tarea de 120min consume capacidad de mismo oficial, no duplicar; registrar pendiente y transferencia. Picos de carga y equipo ausente no se compensan con promedios; en escenario de déficit, comunicar y recuperar al liberar capacidad real.

## B2. Holocubiertas, mentores y cobertura de origen

Decisión autoral [dictamen](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314), [SEG-06](./SEG-06_PREPARACION_MEDIOS_INSTALACIONES_APOYO.md). 59 sesiones de grupos hasta6, 236h sala de actividad y 236h-instructor originalmente sin overhead. Con 0,5h sala preparación/reinicio, 0,5h tránsito por participante, 0,5h instructor preparación/reinicio+0,5 tránsito: 265,5h sala, 1593h participante, 295h instructor. A3 incluyendo 484 y apoyo/jefe: 81 sesiones (última4), 364,5h sala, 2178h participante, 405h instructor. 14 mentores incluyendo responsable T, una sesión/semana cada uno, aportan84 ventanas hipotéticas, no certifica agenda. No fijar número de holocubiertas; modelo 3D confirmado por propietario, no inspeccionado. Reutilizar instancias y agenda compartida con otros usos; S14 futuro. 

Prueba de una sesión mixta hipotética, no currículo definitivo: D2 Beta, T1 activo, seis R (una pareja RP-compatible de SEG-02/03, una pareja de atención inicial SEG-04, un T y un TJ de coordinación con perfiles distintos), mentor T preparación Beta trabaja civil martes. Verificar cada licencia, pertinencia común y reserva S14. 4h actividad +30min viaje participante +10min transferencia de origen =280min de cobertura por plaza (transferencia de origen adicional al tiempo de participante contabilizado como formación). RP un relevista pareja 280 + restantes14×45=910≤1170, los otros dos pares pueden distribuir 7 pausas cada uno =315<390. RI un relevista 280 +2×45=370≤780; segundo cubre pausas, custodia activa solo si responsabilidad y recursos no desplazados. RD y RC un reserva 280, otro 3×45=135; 415≤850 cada perfil. Ejemplo intervalo [100,380) para sustitutos (no ubicación); antes/después disponibilidad propia, pueden realizar O fuera de ventana; otras reservas distribuyen pausas de titulares, cuidar descansos de ambos. Mentor ocupa5h incluida preparación y tránsito; 29+5=34h/semana ≤35h25 bajo hipótesis. No usarlo simultáneamente como suplente. Sala 4,5h reservada incluida preparación/reinicio, no dos grupos en misma instancia. PASS aritmético, CONDICIONADO a agenda, licencias, disponibilidad de sala, trayecto y cobertura real. Si falta un RP reserva (solo dos pares,780), 910>780 por130: aplazar/reorganizar curso o necesidad; no liberar origen. Si curso interrumpido, registrar trabajo realmente realizado, liberar reserva y reprogramar sin crédito automático.

El resultado de aprendizaje se evalúa por evidencia individual y del equipo participante (capacidad, experiencia, preparación y contexto) con F11/mentoría; no puntos/XP/licencia automática ni inventar un evento real. Core mantiene tiempo, participantes, recurso, resultado y conocimiento; HOST/UE pueden no materializar programa; un curso lógico sí ocupa recursos y tiempo. Si se guarda/carga, misma reserva y evidencia, no repetir mejora. Formación de reserva, instructor y apoyo también reduce su capacidad real. No prueba completa de 81 sesiones: faltan calendario de todas las holocubiertas y ocio, instructores acreditados, tránsito, prioridades y coberturas. SEG-08 podrá registrar necesidad de coordinación global S05/S14, no número definitivo ni implementación aquí.

## B3. Matriz de escenarios (documentales)

| ID | Inyección / comprobación | Base 359 | A3 / criterio y límite |
|---|---|---|---|
| C01 | 42 días, 126 guardias, cada turno 21, plazas únicas | PASS nominal | PASS 484/91296h sin Brixon; no presencia efectiva |
| C02 | D1 Alpha T1 SGd-01 solicita pausa, titular continúa hasta relevo | DÉFICIT si no sustituto | RG cualificado, transferencia; CONDICIONADO tránsito |
| C03 | D2 Alpha T6 incapacidad súbita SGd-01, Medicina determina aptitud | DÉFICIT | RG dos programados, testigo C continuo si ya presentes; registrar hueco real hasta relevo, no SLA |
| C04 | D3 Beta T6, T de accesos ausente y otros T en pausas | DÉFICIT | RD específicos 2 min, 625≤850; licencia y ventana CONDICIONADAS |
| C05 | D4 Gamma T6 civil viernes, TJ seguimiento ausente, revisión activa | DÉFICIT | RC 2 min, 625≤850; privacidad y competencia, no titular T |
| C06 | D1 Alpha T1, ausencia de pareja ordinaria y pausas 14 pares | DÉFICIT | RP testigo B1 1130≤1170 con tres, PASS aritmético/CONDICIONADO |
| C07 | RP pausa relevo tarda 20min en vez de10 | DÉFICIT | 1270>1170 con tres, déficit100; medir y ajustar |
| C08 | Dos parejas ordinarias ausentes, RP mínimo tres | DÉFICIT | ≥1565>1170, no N-2 |
| C09 | Móvil ya en atención y otro necesita relevo; no retirar ambos por rutina | CONDICIONADO | RP si disponible, no doble asignación |
| C10 | D1–D7 vacaciones de titular R T1; D1A,D2B,D3G,D7A 32h | DÉFICIT | Usar perfil por cada franja real, no mismo relevista en tres franjas; condicionado |
| C11 | SG RP-A1 permiso D1–D7 (5 jornadas si programadas), otra pareja titular ausente | DÉFICIT | Si mínimo3→2,780<1130, déficit350; no N-2 |
| C12 | D5 Beta T4, ámbito D1 con +30% carga territorial: 416>390 | DÉFICIT local | RP solo con disponibilidad y ruta, no saldo global fungible; replanificar |
| C13 | SEG-03 tres casos concurrentes, cuarta solicitud diferible | CONDICIONADO/cola | RP puede ayudar si libre/habilitada, no sumar a relevo ya ocupado |
| C14 | Atención TJ accesos Alpha +30% 442>425 | DÉFICIT17 | RC si libre y ámbito, prioridad/cola y recuperación |
| C15 | D2 Alpha T6 custodia activa 480, una pareja fuera | DÉFICIT90 | RI testigo B1 600≤780 si dos disponibles; cuidado y entrega, condicionado |
| C16 | Dos responsabilidades custodia continuas y atención adicional | DÉFICIT 960>780 base custodia | RI incrementa capacidad, no garantizar brig ni dos cuidados sin medios/relevo |
| C17 | Custodia continua, RI reserva usada en otra tarea incompatible | DÉFICIT | no doble cuenta, escalada legítima y cese si no causa |
| C18 | Detención urgente durante relevo: LEG <=2h, revisión antes de8, máximo inicial24 | CONDICIONADO autoridad | mismo reloj Core, revisión y derechos, no prolongar por falta de personal |
| C19 | Enlace caído, riesgo cesa | PASS regla | cese legítimo, no usar carencia como fundamento de custodia; S22 independiente |
| C20 | SG INV Alpha pierde pareja una semana | DÉFICIT 390 vs660 | 5 equipos/franja, mínimo3→2, 780≥660 antes de otras ausencias |
| C21 | INV Beta pierde pareja, +30% carga 793 | DÉFICIT | 793>780 por13 en día de3 tras baja, registrar cola/urgencia |
| C22 | D4 Gamma civil viernes, revisión urgente 240 min-pareja hipotéticos | DÉFICIT sin SG | 2 parejas programadas, pérdida una deja390≥240; autoridad/medios condicionados |
| C23 | Dos INV Gamma ausentes y necesidad urgente | DÉFICIT | mínimo2→0, no N-2; SEG-04 R atiende en competencia, no juez |
| C24 | D3 Beta T6, equipo SEG-05 ausente, dos pausas | DÉFICIT 640<690 carga base | RE testigo 600≤640 min de reserva; no prometer atención plena ni ubicación |
| C25 | RE reserva fuera, solo una completa y ausencia titular | DÉFICIT | 320<480, priorizar/solicitar apoyo legítimo, no cancelar descanso rutinariamente |
| C26 | 3 equipos respuesta ya comprometidos y nuevas necesidades simultáneas | DÉFICIT | RE si disponibles y medios; no cobertura de número ilimitado |
| C27 | Incidente prolongado cruza guardia, entrega no confirmada | CONDICIONADO | preservar responsabilidad, relevo efectivo y recuperación, registrar hueco |
| C28 | TÁCTICA crítica requiere sustituto y Brixon dirige Seguridad | DÉFICIT de licencia/agenda posible | expediente Táctica propio, no usar RG/RD o Brixon automáticamente |
| C29 | Brixon asume CO legítimo, TC apoyo disponible e interino formal | CONDICIONADO | TC deja tarea propia, SGd-01 guardia, no segundo oficial automático |
| C30 | TC apoyo libre (sábado/domingo), Brixon indisponible, RG candidato | DÉFICIT de interinidad | acto legítimo y origen protegido; si 2→1 y guardia titular ausente 425<480, déficit |
| C31 | Brixon implicado en incidente, decisión de su propio caso | PASS regla | SEG-04/S22 autoridad imparcial y justicia independiente; no sanción por cargo |
| C32 | Ingeniería pierde equipo ING-02, Medicina no disponible | DÉFICIT dominio | Seguridad no sustituye técnica/clínica; capacidad real y prioridad MANDO |
| C33 | Marines fuera de nave, apoyo no presente | PASS frontera | cero capacidad, no duplicar; Defiant solo CO efectivo |
| C34 | Permiso S18 válido pero S12 bloqueo físico/medio no apto | DÉFICIT medio | no teletransporte ni bypass; alternativa legítima y registrar |
| C35 | D2 Beta sesión mixta B2, mentor y sala reservados | DÉFICIT relevo potencial | PASS aritmético 910/370/415/415, CONDICIONADO, no doble cuenta |
| C36 | Mismo curso con pérdida RP reserva | DÉFICIT | 910>780, 130 min carencia, reprogramar |
| C37 | Curso lógico sin actor UE, 4h reales de campaña, reserva y mentor | CONDICIONADO S14 | resultado/evidencia F11 persistente, mejoras evaluadas no automáticas |
| C38 | Holocubierta solo 1 ventana/día, 42 sesiones vs81 | DÉFICIT | 39 sesiones/175,5h sala, no fijar cifra de holocubiertas |
| C39 | Mentor también participante/guardia en misma ventana | DÉFICIT | exclusividad, reasignar legítimamente; no contar 405h libres |
| C40 | Reserva S14 revocada por prioridad de mando antes de comenzar | CONDICIONADO | notificar, liberar y replanificar, no crédito por reserva |
| C41 | Guarda/carga a mitad de curso y custodia | PASS regla | Core tiempo/identidad/resultado, no reiniciar LEG ni duplicar mejora; QA |
| C42 | Días tranquilos, reserva sin solicitud | PASS regla | tareas compatibles/descanso, no inventar incidente ni fijar guardia decorativa |
| C43 | Pico +40% respuesta Beta966>960 | DÉFICIT6 | RE solo si libre y compatible con relevo; no garantizar simultaneidad |
| C44 | 3 tareas documentación, cola B1 y repriorización | CONDICIONADO | espera explícita, no confundir cola con hueco crítico |
| C45 | Sostener todas las familias con 10% indisponibilidad durante42 días | DÉFICIT no cuantificado por rol | sensibilidad 1141 jornadas A3, distribución/licencias y concurrencia imprescindibles; no N-2 |
| C46 | Auxiliar SG medios ausente durante avería/solicitud | CONDICIONADO | GDO/ING titular de recursos; guardia atiende ámbito, no convocar libre |
| C47 | Rango superior sin cualificación RD/RC o licencia S18 | DÉFICIT | no sustituye titular, verificar perfil específico y origen |
| C48 | Relevo entre turnos, 10min adicional hipotético no presupuestado | CONDICIONADO | medir 1197h R máximo universal, no aceptar hueco ni horas gratuitas |

## B4. Oráculos funcionales futuros NOT_RUN y conclusión

1. Censo 359/912 base, +125 SG, 484/1037 propuesto; no duplicar R/PED/puente/prestados.
2. Fixture 42 días, 126 guardias, 342 R, 141 SG y 1 agenda, 91296h nominales sin Brixon.
3. Identidad única, turno persistente, SG civil Gamma correcto, descanso y aptitud reales.
4. RG dirección continua y autoridad, RD/RC habilitación de función, exclusividad y relevo.
5. RP/RI/RE unidades completas y competencia, no usar reserva dos veces.
6. Pausas titulares y reserva, transferencia, tránsito y tiempos medidos sin SLA inventado.
7. Custodia/cuidado/entrega y LEG/S22, revisión y cese, instalación real.
8. Investigación A/B reforzada y Gamma, no competencia judicial por perfil.
9. Interinidad formal y sucesión, TÁCTICA/PED/ING/Medicina separados.
10. Ausencias concretas, picos y contingencias, déficit residual reconocido; no N-2.
11. Reutilizar F11/mentor, curso lógico S14 y evidencia persistente, no XP o licencia automática.
12. Reserva de sala/tiempo real y prioridades, cobertura origen e instructor, no número global de holocubiertas.
13. Medios/permiso/ubicación reales, Core autoritativo, HOST/UE representación, save/load.
14. Colas diferibles vs responsabilidad crítica; informar y recuperar, sin negar descanso.
15. A4 no ratificada, SEG-08 no iniciada, sin certificar suficiencia efectiva/runtime.

Resultado: PASS documental de aritmética y ventanas abstractas, mitigación razonada de déficits, **CONDICIONADO** a acreditaciones y datos; quedan déficits de doble ausencia, formación completa, medios, interinidad prolongada y concurrencia. No presentar el incremento como suficiencia certificada. Solicitar dictamen Control Maestro.

### Ratificación formal SEG-07 y autorización SEG-08 — 12/12/2026
[Acta oficial de ratificación del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653549255). El propietario ratifica expresamente SEG-07 tras el dictamen favorable de la auditoría del HEAD `4110b958faa0d39d8cf6a62e30a0cac082894c09` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48985517066)). **SEG-07 CERRADA EN DISEÑO.** Se aprueba exclusivamente A3: +125 SG 5×8 de franja fija, 111 reservas por competencia (RG 9 TC, RD 9 T, RC 9 TJ, RP 30 = 15 parejas, RI 18 = 9 parejas, RE 36 = 9 equipos de cuatro) y 14 investigadores (8 refuerzo Alpha/Beta y 6 Gamma, 26 investigación total). Incremento por rango 9 TC/16 T/49 TJ/51 A. **Seguridad 484 efectivos ratificados en diseño (342 R +141 SG +1 Brixon; 1 C/16 TC/47 T/207 TJ/213 A), unión parcial Enterprise 1037**, no censo total. 57 R por guardia intactos; reservas 24–35, investigación A/B 6–8, Gamma 4–6, apoyo A/B 0–2; A/B 88–101 y Gamma 85–98 programados nominalmente, Brixon aparte. 42 días/126 guardias, 30.000 h-persona nuevas, 91.296 h-persona nominales Seguridad sin Brixon. Se ratifican el diagnóstico, alternativas comparadas, perfiles, calendario, escenarios y pruebas documentales bajo hipótesis, no las otras variantes ni una garantía N-1/N-2. 48 escenarios documentales y 15 oráculos NOT_RUN. Quedan condicionadas la suficiencia efectiva, cualificaciones, desplazamientos y entregas físicas, pausas, concurrencia, bajas múltiples/sostenidas, interinidad prolongada, capacidad de brig/medios y coordinación con Táctica. A4 no aprobada; nuevos incrementos solo con evidencia. No utilizar personal libre, otros departamentos, Táctica ni Marines como reserva automática.

**Formación en holocubiertas:** ratificada la aplicación de la decisión autoral de SEG-06: prácticas lógicas con reservas de sala, agenda, participantes/instructores, cobertura del servicio, evaluación y mejoras individuales/colectivas persistentes, sin ejecución 3D obligatoria ni ascenso/licencia/beneficio automático. Se conserva como fixture ilustrativo, no obligación ni reserva confirmada: 484 participantes ×4h/42 días = 1936h actividad, 81 sesiones, 364,5h ocupación sala (60h45 por semana), 2178h participante con tránsito y 405h instructor con preparación/tránsito. No se ha acreditado agenda completa ni número de holocubiertas. Dimensionado global al cierre S05, futura coordinación S14/F11/CoreRPG sin modificar esos sistemas ahora.

**LUZ VERDE A SEG-08 — Consolidación y cierre del Departamento de Seguridad, profundidad MUY ALTA.** Consolidar SEG-01–07 ratificados, organigrama completo, 484 plazas únicas con rango mínimo, régimen/franja, adscripción, responsabilidades, cualificaciones objetivo, funciones y actividades NPC, cadena de mando, interinidad, vestuario, programa de instalaciones, interfaces, reservas y formación. Preparar datos exportables para la web de Enterprise con nombres confirmados (Brixon) y restantes por asignar; no inventar identidades, historial, retratos o recursos. Conciliar unión parcial 1037 sin duplicar puente/Táctica/Marines/ING/GDO/Mando; preservar históricos. Registrar requisitos pendientes de medición, pruebas y dependencias, sin declarar suficiencia efectiva ni implementación. Remitir cierre documental para dictamen de Control Maestro, sin avanzar a Táctica hasta nueva autorización. Publicar exclusivamente en #288. Sin Codex, MSI, implementación, contratos, workflows, fusión ni modificación #274/#320/#321/S14/CoreRPG.
Esta resolución prevalece sobre estados históricos de propuesta o espera de autorización. Conserva el contenido auditado y las cifras históricas SEG-01–06.
