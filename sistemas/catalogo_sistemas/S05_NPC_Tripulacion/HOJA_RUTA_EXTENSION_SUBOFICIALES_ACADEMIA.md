# S05 — Ampliación controlada de diseño
Orden del propietario, 26/12/2026. PGAD vigente. S04 cerrado en diseño por PR #347, implementación/integración/certificación en standby hasta finalizar Universo Dinámico. No reabrir S04.

## Decisión autoral vinculante
Incorporar suboficiales y personal de tropa cuando las funciones lo justifiquen. Las 1.282 plazas militares AG-02 son referencia de partida, no límite: se autoriza aumentar la dotación, incluso hasta 1.500 como ejemplo orientativo, sin fijar objetivo ni techo. No reclasificar ni eliminar plazas existentes por obligación de mantener cifra; conservar lo ratificado salvo justificación y aprobación expresa de cambios. Dimensionar por necesidades, turnos, cobertura, especialidades, medios, capacidad y habitabilidad; evitar doble cómputo. Enterprise exclusivamente militar salvo Guinan; reconciliar perfil histórico de 20 civiles sin darlo por vigente. No introducir población civil residente adicional.

## Hoja de ruta propuesta y autorizada para desarrollo secuencial
| Fase | Alcance | Profundidad |
|---|---|---|
| S05.EXT-00 | Recuperación y auditoría previa de Data: antecedentes S05, S04, CL-06, F04/F05/F11, S22, LORE, CoreRPG/HOST; identificar omisiones, decisiones vigentes, dependencias y discrepancias. Contrastar todas las cuestiones S05 surgidas en S04, no solo las enumeradas aquí. | ALTA |
| S05.EXT-01 | Escala de suboficiales y tropa, rangos, especialidades, acceso, competencias, autoridad, carrera y ascensos; distinguir rango, cargo, experiencia y habilitación. | MUY ALTA |
| S05.EXT-02 | Dimensionamiento por departamentos, plazas adicionales o reclasificación justificada, turnos y cobertura; mantenimiento, ingeniería, transportadores (Miles O'Brien como referencia), logística y demás servicios pertinentes. Conservar AG-02 como línea base histórica, matriz delta y nuevo total propuesto, Defiant/PED sin duplicidad. | MUY ALTA |
| S05.EXT-03 | Jerarquía y mentoría: oficiales noveles supervisados/formados por profesionales veteranos, autoridad de mando y técnica diferenciadas, seguridad, evaluación, práctica acreditada y S22. | ALTA |
| S05.EXT-04 | Organización de Academia, mandos, profesores, instructores, personal militar y administrativo, cursos, horarios, actividades y necesidades de plantilla; coordinar CL-06/F10, no inventar hechos aprobados. | MUY ALTA |
| S05.EXT-05 | Alumnos de promoción de Rise y otros cursos, profesores, identidades persistentes, carreras autónomas, destinos, traslados, ascensos y reencuentros; no desaparición tras graduación, no omnisciencia; coordinar S06 y UD-03.07/.08. | MUY ALTA |
| S05.EXT-06 | Conciliación de carrera, destinos, plazas, competencias, oportunidades legítimas, XO desde las tres ramas con adscripción Mando al nombramiento, titularidad única, S04 INT-05/07/09/10/11/12/14, CL-06/F11/S22 y población civil Guinan. Documentar capacidad y deudas, sin modificar runtime. | ALTA |
| S05.EXT-07 | Consolidación, matriz de trazabilidad y deltas, auditoría global y cierre documental por Control Maestro. | ALTA |

## Procedimiento
PR acumulativa en borrador. Iniciar exclusivamente EXT-00 solicitando a Data auditoría previa exhaustiva por Gmail conforme PGAD, con HEAD/base y criterios reales; registrar SOLICITADO_DOT. Control Maestro ratifica y autoriza cada siguiente fase; presentar decisiones nuevas al propietario antes de adoptarlas. No fusionar hasta autorización expresa. Diseño exclusivamente desde ChatGPT, sin Codex ni MSI; no certificar ejecución ni ampliar UD-03.06. CoreRPG y HOST general universales, especificidad en STL. Conservar ramas y evidencias. No modificar otras PR ni reabrir decisiones S04 por inferencia. Cuaderno Personal corresponde principalmente a S06; S05 aporta fuentes institucionales y NPC, no acceso omnisciente. La auditoría previa deberá recuperar y comprobar el alcance exacto de las cuestiones de Academia y suboficiales antes de fijar requisitos definitivos.

Referencias: [S04 ratificado](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8099197173), [S04.09](../../../proyecto/docs/S04_09_INTEGRACION_TECNICA.md), [AG-02](https://github.com/robdor80/Videojuego_StarTrek/pull/288), [CL-06](https://github.com/robdor80/Videojuego_StarTrek/pull/325). No se acredita ejecución funcional.

## Estado 28/12/2026 — ampliación acumulativa
- EXT-00: ratificada mediante [acta vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/348#issuecomment-8099785526).
- EXT-01: DEC-01–08 aprobadas por propietario y DEC-09 consolidada en [documento de diseño](./S05_EXT-01_ESCALAS_CARRERA_AUTORIDAD.md); REV-02 ratificada documentalmente mediante [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/348#issuecomment-8150570214); reserva P3 incorporada, AP-01–05 NOT_RUN.
- [Matriz de reservas R01–09 e INT-01–14](./S05_EXT_MATRIZ_TRAZABILIDAD.md) con responsabilidades y criterios que conservan las fuentes originales.
- EXT-02 entrega documental REV-02: [dimensionamiento y QA §§9–12](./S05_EXT-02_REDIMENSIONAMIENTO_TRIPULACION.md), 1282 intactos +3 garantía, 22 mínimos nominales, 72 condicionadas; 1379 escenario completo, no dotación definitiva. Pendiente auditoría focal Data y Control Maestro. EXT-03–07 no iniciadas; no se cambia runtime ni perfiles persistentes. Se conserva el requisito de demostración funcional de aprendizaje de Rise, pendiente NOT_RUN.
