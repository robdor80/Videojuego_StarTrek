# S05 — MED-06: auditoría integral de suficiencia médica

**15/12/2026 | MUY ALTA | Entrega a Control Maestro.** Autorización «Luz verde a Med6». [MED-05 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725168986), base `29f9793ed49499f518d1a00e081ebc337d640e35`. [Cuadrante y escenarios](./MED-06_ANEXO_CUADRANTE_OPTIMIZADO_Y_ESCENARIOS.md); [formación, competencias, recursos y QA](./MED-06_ANEXO_FORMACION_COMPETENCIAS_RECURSOS_Y_QA.md). Auditoría de diseño, no certificación clínica, ni implementación.

## 1. Dictamen propuesto M6: reforzar Diagnóstico, mantener resto

Reconstruidas 42 filas de MED-03/04/05, 126 celdas iguales, 42 agendas/1260 jornadas/10080h. CIE-07 nueve CSV conciliados 1221−36=1185, blob Ciencia comprobado, cinco sanitarios PED comprobados no reservas. No reparseo de los nueve catálogos ni nueva exportación. La dotación DG9 deja un operador único en108/126 inyecciones de pérdida individual. Incluso si prepara/prueba sólo425min, no mantiene respuesta disponible480min con pausas. **No se ha acreditado ningún médico o enfermero con habilitación diagnóstica independiente suficiente, agenda protegida y medio compatible para resolverlo**. No contar la automatización clínica como sustituto autorizado. Probar primero escalonamiento, redistribución, pruebas integradas al acto, apoyo por competencia real; ninguna alternativa documentada certifica relevo independiente en todas franjas. No inventar credenciales. Para tres candidatos en21 guardias/semana se requieren63 jornadas: 12×5=60,13×5=65. Por tanto **+4 DG, 13 diagnósticos**, 3 TJ existentes y10 A mínimos (cuatro nuevas A cualificadas, no aprendices). Cuatro fijos por franja y DG-F1 flexible tipo MC-F1; seis horarios A/B redistribuidos sin cambiar perfiles existentes. No nueva jefatura. Alternativa 15 fijos si flexible no apto, previa autorización, no alta automática. M6 mínimo aritmético en familia5×8 para conservar dos candidatos tras pérdida individual; no óptimo universal.

| Concepto | Ratificado | M6 propuesto |
|---|---:|---:|
| Jefatura C exacto |1|1|
| Médicos asistenciales |13|13|
| Psicología clínica |2|2|
| Enfermería |17|17|
| Diagnóstico y Apoyo Clínico |9|13|
| **Medicina** |42|46|
| Ciencia |51|51|
| **Rama Ciencias** |93|97|
| Ordinarias únicas |1137|1141|
| PED |90|90|
| **Enterprise subtotal diseño** |1227|1231|
| Unión CSV ratificada |1185|1185|

Medicina 1 C exacto/1 TC/17 T/17 TJ/10 A mínimos, no rango personal inventado. CIE-JEFE vínculo institucional pendiente MED-07. Conservar 13 MC,17 EN,2 SM y jefe sin cambiar agendas. 46 agendas/1380 jornadas/11040h, min descanso16h, máximos64h fijos/48h flex. Ver anexo. Rango, cargo, competencia, permiso, ubicación, agenda y recurso distintos. No prejuzgar plantilla total, no techo de población.

## 2. Suficiencia por función y límites

| Función | Criterio nominal de respuesta | Resultado tras una pérdida del perfil |
|---|---|---|
| Médicos | Una responsabilidad continua con relevista | ≥2 en126/126, capacidad programable mínima330 |
| Enfermería | Dos funciones continuas y relevista compartido | ≥3 en126/126, capacidad adicional235 |
| Diagnóstico | Una responsabilidad urgente y relevista | ≥2 en126/126 tras refuerzo, antes18/126 |
| Psicología | Acceso especializado diario programado | Una semana de ausencia deja dos días sin especialista; atención médica urgente según competencia |
| Jefatura | Continuidad organizativa y clínica dentro de autoridad | Interino TC sólo elegible y nombrado, origen protegido; no jefe sustituto universal |

MED-03/05 testigos de 480min reproducidos para MC/DG (95min relevo,330 programables) y EN (190min relevo,235 programables con tres) sin colisión intrafranja. No afirmar continuidad entre turnos, llegada inmediata, cobertura de todas especialidades ni personal real. Con una pérdida de cada perfil simultánea, quedan al menos2 MC/3 EN/2 DG, pero EN tiene déficit de carga ordinaria en78/126 si todo no diferible; anexo separa un testigo crítico acotado del total ordinario. Las tareas restantes sólo pueden diferirse si sus plazos, riesgo y permisos permiten; no declarar admisible una cola por promedio. Con dos pérdidas por perfil, funciones críticas incumplidas; dos casos continuos y respuesta independiente tampoco garantizados. No N-1/N-2 integral, ni suficiencia clínica efectiva.

Mantener17 EN porque cubren dos funciones continuas con relevo después de pérdida1 y carga crítica adicional de contraste A200/B200/G180 (≤235), **hipótesis no verificada de demanda**, no porque sobre personal en promedio. Pérdida1 y ordinario completo A360/B300/G220 da déficit125/65 en franjas con tres; si toda carga se vuelve no diferible, no basta. 18 fijos reduce exposición pero no elimina déficit; 21 fijos permite cinco en cada guardia (105 jornadas/semana), conserva cuatro después de baja, alternativa si se exige toda carga ordinaria no diferible incluso tras baja. 19/20 no pueden garantizar cinco por guardia con SG5×8, sí podrían cubrir ventanas específicas. Mantener13 MC: MED-03 respuesta nominal reforzada, punta+una baja72/126; 15 fijos mejora pero no universal, ampliar por necesidad demostrada. Mantener2 SM: citas voluntarias y atención especializada diaria nominal, no guardia24h; un tercer profesional mejora cobertura pero no se justifica sin demanda/ventana no resuelta. No médico/EN/DG como reserva cruzada, no llamar libres, no sumar jefe/PED. 

## 3. Concurrencia, urgencias, medios y contingencias

Base física de MED-05: 10 posiciones de ingreso/atención (6 ordinarias,2 críticas,2 aislables), 2 consultas generales+1 privada, 1 intervención, 1 zona DG de2 posiciones. Capacidad funcional candidata, no aforo ni recursos instalados. Si simultáneamente hay un crítico que ocupa cuidado continuo, un aislamiento que ocupa segundo, urgencia que exige un cuidado exclusivo adicional y sólo tres EN tras baja, los tres ocupados no permiten pausas/relevo, se debe elevar déficit, limitar actividad diferible y pedir apoyo o derivar conforme autoridad. No inferir cobertura de 10 ingresados. Dos casos complejos continuos más respuesta independiente requieren 1440min-función frente1275 netos MC con3; no se resuelve sólo añadiendo DG. 14 solicitudes incompatibles en punta (8/3/3) dejan4 sin posición aun antes de personal; no convertir holocubierta en clínica sin autorización, medio, acceso, energía, consumibles y personal efectivos. Dos actos simultáneos con único espacio intervención, un diagnóstico que requiere equipo averiado o dos aislamientos incompatibles con un único espacio real son carencias materiales, no curación ficticia.

Objetivos de competencia, no asignaciones personales: todos los MC guardia general y respuesta urgente en su ámbito, todos EN cuidados continuos/relevo/soporte autorizado, todos DG respuesta diagnóstica básica no diferible y relevo; acreditar por franja y tarea, no especialidad universal. Casos avanzados (intervención compleja, crítico, aislamiento y salud mental urgente) requieren profesional específico habilitado, cuidados y medio. Si no hay elegible, restringir procedimiento, elevar apoyo/derivación; MED-07 catálogo puede consignar perfiles objetivo, no credenciales reales ni afirmar cirugía continua. Jefe comandante agenda propia, MC-A1 TC candidato interino sólo designado, retirar de clínica y comprobar origen. No autoridad por grado; privacidad y aptitud MED-01/04 y LEG/S22. 
Expediciones por riesgo y necesidad, comprobar salida simultánea MC/EN/DG, origen protegido, disponibilidad de retorno, no duplicar PED ni médico exterior. Anexo prueba D2A y búsqueda de franjas con redundancia completa conjunta; si no existe, ajustar manifiesto/horario/mandato, no suponer apoyo de Defiant. Contingencia prolongada se decide por estado/autoridad real, no evento artificial ni motor paralelo. 

## 4. Formación y recuperación de actividad

Se replanifican las 17 sesiones anteriores, 39 alumnos nominales; con nuevo cuadrante DG se propone una ventana para los 46 (incluidas las tres pendientes y cuatro nuevas), máximo uno por familia por sesión. Excluidos días CIE/PED, Gamma civil siguiente, sin colisión nominal de un medio testigo. 17 sesiones,207h alumno, 76.5h medio, 85h mentor. 9 sesiones reducen carga ordinaria EN, 885min de déficit hipotético de franja si no diferible; condiciones explícitas de prioridad/replanificación, no declarar curso aprobado ni completado. Sin mentor y medio reales, credenciales, reserva global o demanda medida, **no se acredita formación efectiva**. Si no existe ventana protegida tras revalidar, posponer y usar otro ciclo legítimo, no libres. 

## 5. Dictamen y puerta

M6 propone **46 efectivos, suficiencia nominal crítica condicionada** para criterio definido, no cierre clínico ni autorización de toda actividad. Déficits residuales, especialidades, elegibilidad de cuatro flex (MC,EN×2,DG), fronteras/tránsito, recursos, carga real, formación y espacio pendientes; deben ser puertas de integración, no supuestos aprobados. No ocultar carencia por ahorro de plantilla ni declarar cierre definitivo sin Maestro. S05 organización; CoreRPG estado, salud, memoria, agenda, recursos, permisos, decisiones y persistencia; HOST/UE proyección; no nuevos contratos/motor/estado. 48 oráculos NOT_RUN. Solicitar dictamen independiente y autorización MED-07 para catálogo si procede; de no ratificarse refuerzo, mantener42 y DG déficit explícito. Sin CSV, portal, código, runtime, contratos, workflows, otros sistemas, Codex/MSI ni fusión.

### Ratificación formal MED-06 — 15/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725351272). **MED-06 RATIFICADA, 6/7 Medicina y 13/15 Rama.** M6 +4 DG Alféreces mínimos,13 DG,46 Medicina (1 C exacto/1 TC/17 T/17 TJ/10 A),51 Ciencia,97 Rama,1141 ordinarias+90 PED=1231 diseño, CSV1185 anterior. 46 agendas/1380 jornadas/11040h, min16h, máximos64h fijos/48h flex. Combinaciones MC/EN/DG 3/4/3=108,4/4/4=12,3/5/3=6. Una pérdida por perfil mínimos2/3/2 nominales, DG déficit ordinario108→0, EN78/126 (7590min si no diferible); punta+bajas72/120/72, no N-1/N-2 integral, carga crítica acotada hipotética, no techo; 21 EN alternativa si se exige toda carga ordinaria no diferible tras baja, no aprobada. Cuatro flex condicionados; frontera84h hipotética no gratuita, medios/credenciales no certificados. No excedente conjunto4/5/4; replanificar expediciones primero. Formación46 ventanas/17 sesiones,207h alumno/76h30 medio/85h mentor hipotéticos,9 sesiones EN déficit885min, no ejecución ni reserva global. [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49475704241),48 oráculos NOT_RUN. Autorización propietario habilita MED-07 ALTA, exportar46 y resolver vínculo CIE-JEFE mediante único campo de CSV Ciencia; no portal/DC-01 automático.
