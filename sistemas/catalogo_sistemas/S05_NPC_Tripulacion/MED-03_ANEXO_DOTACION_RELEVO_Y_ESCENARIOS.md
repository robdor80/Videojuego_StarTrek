# MED-03 — Anexo A: dotación, calendario, relevo y escenarios

[Expediente](./MED-03_URGENCIAS_CONTINGENCIAS_AISLAMIENTO_MISIONES.md) | Diseño documental. Hipótesis ficticias para videojuego, no demanda observada ni clínica real.

## 1. Cuadrante optimizado

D1 lunes08, A08–16/B16–00/G00–08 civil siguiente. Los 12 fijos descansan dos días civiles consecutivos; el flexible trabaja G lunes civil (G del domingo operativo anterior), A martes/miércoles, B jueves/viernes. En cada celda los números son MC-franja-n; F es MC-F1 único. No dos agendas, preservar perfiles MED-02 salvo redistribución autorizada.
| Etiqueta | Mínimo | Franja | Descanso propuesto | Antes |
|---|---|---|---|---|
|MC-A1|Teniente comandante|A|X/J|L/M|
|MC-A2|Teniente|A|V/S|X/J|
|MC-A3|Teniente|A|D/L|V/S|
|MC-A4|Teniente|A|M/X|Nueva plaza|
|MC-B1|Teniente|B|V/S|L/M|
|MC-B2|Teniente|B|D/L|X/J|
|MC-B3|Teniente|B|M/X|V/S|
|MC-B4|Teniente|B|J/V|Nueva plaza|
|MC-G1|Teniente|G|L/M|L/M|
|MC-G2|Teniente|G|X/J|X/J|
|MC-G3|Teniente|G|V/S|V/S|
|MC-G4|Teniente|G|D/L|Nueva plaza|
|MC-F1|Teniente|G L / A M-X / B J-V|S/D|Nueva plaza|
| Día | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|1,2,4|1,3,4|2,3,4|
|2|1,2,3,F|1,2,4|1,3,4|
|3|2,3,F|1,2,4|1,3,4|
|4|2,3,4|1,2,3,F|1,2,4|
|5|1,3,4|2,3,F|1,2,4|
|6|1,3,4|2,3,4|1,2,3|
|7|1,2,4|1,3,4|2,3,F|
|8|1,2,4|1,3,4|2,3,4|
|9|1,2,3,F|1,2,4|1,3,4|
|10|2,3,F|1,2,4|1,3,4|
|11|2,3,4|1,2,3,F|1,2,4|
|12|1,3,4|2,3,F|1,2,4|
|13|1,3,4|2,3,4|1,2,3|
|14|1,2,4|1,3,4|2,3,F|
|15|1,2,4|1,3,4|2,3,4|
|16|1,2,3,F|1,2,4|1,3,4|
|17|2,3,F|1,2,4|1,3,4|
|18|2,3,4|1,2,3,F|1,2,4|
|19|1,3,4|2,3,F|1,2,4|
|20|1,3,4|2,3,4|1,2,3|
|21|1,2,4|1,3,4|2,3,F|
|22|1,2,4|1,3,4|2,3,4|
|23|1,2,3,F|1,2,4|1,3,4|
|24|2,3,F|1,2,4|1,3,4|
|25|2,3,4|1,2,3,F|1,2,4|
|26|1,3,4|2,3,F|1,2,4|
|27|1,3,4|2,3,4|1,2,3|
|28|1,2,4|1,3,4|2,3,F|
|29|1,2,4|1,3,4|2,3,4|
|30|1,2,3,F|1,2,4|1,3,4|
|31|2,3,F|1,2,4|1,3,4|
|32|2,3,4|1,2,3,F|1,2,4|
|33|1,3,4|2,3,F|1,2,4|
|34|1,3,4|2,3,4|1,2,3|
|35|1,2,4|1,3,4|2,3,F|
|36|1,2,4|1,3,4|2,3,4|
|37|1,2,3,F|1,2,4|1,3,4|
|38|2,3,F|1,2,4|1,3,4|
|39|2,3,4|1,2,3,F|1,2,4|
|40|1,3,4|2,3,F|1,2,4|
|41|1,3,4|2,3,4|1,2,3|
|42|1,2,4|1,3,4|2,3,F|

Verificación JS confrontó42 filas originales MED-02 y construyó126 guardias nuevas,13 agendas de30 jornadas cada una,390 jornadas,3120h nominales (9 previos2160 +4×240=960), jefe240h aparte, 114 guardias3 y12 guardias4. Mínimo descanso nominal cíclico16h; máximo64h fijos y48h flexible, descansos civiles S/D del flexible. No horas gratuitas. 
| Actor | Jornadas42d | Descanso mínimo h | Máximo h |
|---|---:|---:|---:|
|MC-A1|30|16|64|
|MC-A2|30|16|64|
|MC-A4|30|16|64|
|MC-B1|30|16|64|
|MC-B3|30|16|64|
|MC-B4|30|16|64|
|MC-G2|30|16|64|
|MC-G3|30|16|64|
|MC-G4|30|16|64|
|MC-A3|30|16|64|
|MC-F1|30|16|48|
|MC-B2|30|16|64|
|MC-G1|30|16|64|
El flexible cubre el día con sólo2 fijos de G lunes, A miércoles, B viernes, y refuerza A martes/B jueves. Con12 hay60 jornadas vs63 mínimas para3 por cada guardia semanal, aun flexible; con13 hay65. No sumar simultáneamente otro flexible ni asignar la misma persona por índice. El flexible puede no ser elegible; si no, valorar15 fijos con descanso escalonado. Frontera10min entrante hipotética MED-02:126×10=21h/ciclo adicionales si autorizadas, 3141h asistenciales (no 3120+21 gratuitas), revalidar descanso, tránsito y tiempos de entrega; no afirmar hueco cero entre guardias. Si transferencia informativa previa basta conforme caso/permiso, no sustituye entrega presencial cuando requerida.

## 2. Comparación aritmética

Capacidad programable de contraste MED-02: q≥2,330+425(q−2)min, mantiene un responsable de respuesta con pausas/relevo95min; q<2 no se acredita respuesta continua. Ordinario A285/B190/G50, punta doble. Inyecciones independientes por126 guardias; déficit si q<2 o capacidad inferior a demanda, no tasa ni predicción. Para 14 fijos se prueba 5 A/5 B/4 G; descansos L/M X/J V/S D/L M/X, no se presume óptimo.
| Alternativa | q:guardias | Horas42d | q<2 | Normal déficit | Punta déficit | Pérdida1 q<2 | Pérdida1+ordinario déficit | Pérdida1+punta déficit | Pérdida2 q<2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|9 fijos|2:108 / 3:18|2160|0|0|72|108|108|120|126|
|12 fijos|2:18 / 3:108|2880|0|0|12|18|18|90|126|
|13 optimizada|3:114 / 4:12|3120|0|0|0|0|0|72|114|
|14 fijos (5/5/4)|2:6 / 3:72 / 4:48|3360|0|0|0|6|6|42|78|
|15 fijos|3:54 / 4:72|3600|0|0|0|0|0|36|54|

13 elimina déficit aritmético ordinario tras pérdida1, **no** garantiza punta tras pérdida1 (72/126), pérdida2 (114/126 sin segundo), llegada, especialidad, enfermería o medios. 15 mejora punta/pérdida2 pero no elimina ambos; no alta por etiqueta. No interpretar déficit agregado de consultas como ausencia completa de atención; distinguir crítica no diferible y cola admisible. 
| Población hipotética | A | B | G | Normal déficit guardias | Min | Pérdida1 déficit guardias | Min |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1200|285|190|50|0|0|0|0|
|1500|357|238|63|0|0|36|972|
|1800|428|285|75|0|0|36|3528|
Sensibilidad proporcional MED-02, no prevalencia ni generación de consultas; diferir sólo tareas con ventana válida. No techo poblacional.

## 3. Dos urgencias simultáneas, prueba minuto a minuto

Tres médicos P/S/Q de misma franja, todos presentes y habilitados como hipótesis; no nombres asignados. P y S siguen ventanas MED-02: P preparación30–50, pausas90–100/220–240/360–365; S preparación0–20, pausas65–75/180–200/400–405; S cobertura25–55/85–105/215–245/355–370. Q preparación0–20, pausas70–80/200–220/400–405. Casos ficticios U1/U2, sólo intervalos abstractos de ocupación exclusiva, no procedimiento ni duración real:
| Actor | Tarea | Inicio | Fin |
|---|---|---:|---:|
|P|U1|105|165|
|Q|U2|115|175|
|S|Respuesta libre de consulta exclusiva|105|175|
|Q|Aptitud desplazada|245|270|
Se verificó480 minutos: sin hueco de responsabilidad de respuesta intrafranja,50min de simultaneidad U1/U2 con S disponible, S260min programables (330−70), Q365min netos tras caso (425−60); no afirmar que todos los huecos permiten tareas indivisibles. En Alfa285 ordinarios: mover una tarea25min a Q245–270, las demás a S **sólo si caben en sus ventanas y vencimientos**; no afirmar empaquetado íntegro ni paciente disponible. No doble cuenta del P durante U1, S no consulta en reserva, Q no intervención durante su pausa. Si S falta, dos casos ocupan P y Q simultáneamente50min, no tercera respuesta; si Q falta, S cubre segundo caso y puede perder relevo P, revalidar; si intervalo excede ventanas, prioridad y déficit explícito. 
Dos casos continuos y respuesta independiente toda franja: 1440min-función, con3×425=1275 déficit165; con2 déficit590; con4 1700 agregado pero ventanas/competencias no certificadas. No convertir saldo agregado en cobertura. Si sólo dos casos y no se exige respuesta independiente, carga960 vs3×425=1275 nominal, no probar que se mantiene cada caso sin transferencia. Pérdida de medio exclusivo puede bloquear aunque haya4 médicos. 
Punta sostenida tres días con una baja en A guardia3:570−330=240min pendientes cada franja,720min si todo no diferible, no frecuencia; recuperar sólo si plazo, actores y recursos reales. Formación270min en guardia3 deja dos plenamente disponibles únicamente si alumno no cubre otra tarea y no hay otra baja; con pérdida adicional queda uno durante curso. Mentor300min no reserva. MED-06 integrará curso, permisos, evacuaciones y turnos reales.

## 4. Permisos, interinidad, salida y aislamiento

Retiro independiente D8–14 operativo; calendario civil Gamma debe cortar a frontera legítima. No política anual ni tasa.
| Plaza | Jornadas retiradas | Mínimo restante | Franjas sin segundo | Detalle |
|---|---:|---:|---:|---|
|MC-A1|5|2|0|8A:2, 9A:3, 12A:2, 13A:2, 14A:2|
|MC-B2|5|2|0|9B:2, 10B:2, 11B:3, 12B:2, 13B:2|
|MC-G3|5|2|0|8G:2, 9G:2, 10G:2, 13G:2, 14G:2|
|MC-F1|5|2|0|9A:3, 10A:2, 11B:3, 12B:2, 14G:2|
Una baja de una semana conserva dos candidatos en todas sus jornadas, no acredita competencia ni medios. TC en interinidad consume misma retirada; si no elegible, continuidad organizativa ratificada MED-01 y caso por médico habilitado, no ascenso automático. Dos coausencias en guardia3 dejan1 (55min déficit mínimo ante480); guardia4 deja2 sin redundancia. Vacaciones y formación conocidas: evitar simultaneidad que reduzca por debajo de criterio, no negar derecho por sistema ni llamar libres; si imposible elevar refuerzo, reprogramar tareas legítimas. 
Expedición alternativa D2 A, MC-F1 intervalo60–360 (300min, tránsito/preparación incluidos hipotéticamente), origen conserva MC-A1,MC-A2,MC-A3. Actor y franja verificados, no manifiesto/misión/competencia ni autorización. Si retorno tardío hasta siguiente jornada, revisar continuidad y descanso; si médico asignado aislamiento exclusivo, tratarlo como retirada del origen en su ventana, no como presencia simultánea. Si requiere segundo médico o asistencia, nuevo contraste; MED-05 dimensionará cuidados y diagnóstico. 
