# S05 — CIE-01: organización, autoridad y jefatura científica

**14/12/2026 | Profundidad ALTA | Entrega para dictamen independiente.** Autorización expresa del propietario: «Recomiendo aprobar la hoja de ruta e iniciar CIE-01 con profundidad ALTA. desarrolla y dale profundidad». Base `174a972c440ecc0fdfa12ee67af75a7ba7dcaead`; [hoja de ruta](./HOJA_RUTA_DIVISION_CIENCIAS_CIE_MED.md), [cierre PED](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7697382692), [CI planificación PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49278215562), [anexo perfiles, censo, autoridad y QA](./CIE-01_ANEXO_PERFILES_CENSO_AUTORIDAD_Y_QA.md). La orden autoriza desarrollar CIE-01; no se atribuye al Control Maestro una ratificación independiente de la planificación que no consta en el hilo de PR consultado. Elevar ambas para dictamen; no iniciar CIE-02 automáticamente.

## 1. Decisiones autorales y alcance

Rama de Ciencias: exclusivamente Ciencia y Medicina, cada departamento dirigido por un comandante (rango obligatorio del cargo). El Jefe de Medicina ejerce asimismo la jefatura de Rama y responde directamente ante el capitán; una plaza dual, no tercer jefe. El Jefe Científico responde orgánicamente ante el Jefe de Rama. Consejería no departamento independiente; atención psicológica dentro de Medicina si justificada, sin diseñar MED-01/04 ahora. Catálogo genérico Flota conserva science, medical y counseling; organización propia Valhalla no altera el catálogo general. Reutilizar chief_science_officer y chief_medical_officer; no crear ID técnico. No designar nombres ni grados personales.

**Propuesta B: una plaza propia de Jefe Científico C, agenda individual no rotatoria, incremento neto de diseño +1 pendiente de dictamen.** Doce titulares científicos ya existentes (seis SENSORES A mínimo, seis CIENCIA T mínimo) se adscriben profesionalmente a Ciencia, sin alterar sus plazas de puente. Subtotal identificado Ciencia13 (12+1), ordinarias proyectadas1057 y subtotal parcial Enterprise1147 condicionado; ocho CSV y unión publicada1146 intactos. Jefe Médico reservado por decisión autoral, no alta ni doble cuenta aquí; MED-01 lo desarrollará y MED-07 exportará. Ninguna otra plaza, total de Ciencia, Medicina o Rama fijados.

## 2. Fuentes y precedencia

| Fuente | Aplicación |
|---|---|
| [Hoja de ruta](./HOJA_RUTA_DIVISION_CIENCIAS_CIE_MED.md), [catálogo Flota](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json), [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json) | Dos departamentos y dos comandantes; cargo científico y médico existentes; no nuevo escalón. |
| [Jefe Ingeniería](./CARGO_ESPECIAL_JEFE_INGENIERIA.md), [Primer Oficial](./CARGO_ESPECIAL_PRIMER_OFICIAL.md), [Capitán](./CARGO_ESPECIAL_CAPITAN.md) | Patrón de jefatura dual sin doble plaza, coordinación ejecutiva, autoridad orgánica/operativa y sucesión separadas. No copiar plantilla ni ayudantes ING-07. |
| [SENSORES](./PUESTO_06_SENSORES.md), [CIENCIA](./PUESTO_07_CIENCIA.md), [auditoría puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md), [dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) | 8 estaciones/48 titulares, 3×3 intactos, 12 científicos, mínimos y experiencia F11, relevos condicionados, DEC-0021, crítica elevable. |
| [ING-04 I+D](./ING-04_ORDEN_AMPLIACION_ID_TECNOLOGICA.md), [ayudantes ING](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md) | Seis plazas técnicas I+D existentes; investigación, viabilidad y doble autorización; apoyo administrativo no se copia automáticamente. |
| [Norma suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [control CSV](./CATALOGOS_PLAZAS_WEB_CONTROL.md), [PED-03](./PED-03_AUDITORIA_INTEGRAL_CIERRE_PROYECTO_ESPECIAL.md) | Censo único, origen protegido, hipótesis, agenda42d y cierre posterior. |

Fuentes directamente contrastadas en rama: hoja de ruta, fichas de puesto06/07, jefatura Ingeniería y Primer Oficial, ING-07, ocho CSV; catálogo general y modelos médicos/ING-04 contrastados en planificación. Referencias de interfaz a CoreRPG, F04/F05/F06/F11, S09/S11/S12/S14/S15/S18/S19, LEG/S22 y conocimiento; no auditoría de implementación ni aprobación de contratos. CoreRPG autoritativo en identidades, decisiones, agenda, competencia, estado, información, resultados y persistencia. S05 diseño organizativo; HOST/UE proyección.

## 3. Organigrama y autoridades

Capitán efectivo Enterprise
- Comandante, Jefe de Medicina y Jefe de Rama de Ciencias (una persona/plaza).
  - Comandante, Jefe Científico (una persona/plaza propia propuesta).
    - Sensores y Apoyo Científico Operativo.
    - Exploración y Cartografía.
    - Investigación y Laboratorios.
    - Investigación y Desarrollo Científico.
  - Departamento de Medicina bajo dirección directa de su mismo Jefe de Rama; desarrollo MED-01.
- Primer Oficial: dirección ejecutiva transversal, no intermediario orgánico obligatorio ni jefe científico.

La jefatura dual coordina prioridades departamentales, necesidades de personal, formación, medios, evaluación profesional y elevación de decisiones al capitán. No convierte al Jefe Médico en científico universal ni en titular de CIENCIA; el Jefe Científico conserva criterio, evaluación y dirección profesional en su ámbito, sin autoridad clínica por proximidad orgánica. Los dos comandantes pueden asesorar directamente al mando efectivo cuando corresponda; informar directamente no modifica cadena orgánica. Un aviso urgente no necesita atravesar todas las jefaturas. El capitán conserva decisiones reservadas; el Primer Oficial coordina y ejecuta lo delegado; MANDO de guardia conserva su autoridad operacional legítima. Rango, cargo, destino, competencia, permiso, delegación, conocimiento y disponibilidad no son equivalentes.

| Decisión | Responsable competente | Límite |
|---|---|---|
| Organización/plan departamental | Jefe Científico en ámbito; Jefe Rama coordina y eleva | Destinos, ascensos y cambios reservados por autoridad competente F04/F11; propuesta no nombramiento. |
| Trabajo científico rutinario | Científico habilitado dentro de mandato/agenda; responsables coordinan | No aprobación jerárquica de cada análisis ni trabajo artificial. |
| Prioridad científica entre proyectos | Jefe Científico dentro de recursos y mandato | Si altera prioridades de nave, requiere mando/OPS según ámbito. |
| Orden de barrido o análisis operativo | Titular SENSORES/CIENCIA en competencia y orden vigente | F06/DEC-0021, restricciones y recursos intactos; no rediseñar consola. |
| Recurso energético, transporte, material | Autoridad de OPS/GDO/ING y dominio competente | Ciencia solicita; no reserva dos veces ni ejecuta sin permiso. |
| Expedición o cambio de misión | Capitán/mando competente según reserva | Científico propone riesgos/alternativas; S09 resuelve resultados; no despliegue por interés. |
| Diagnóstico, aptitud y datos clínicos | Autoridad médica competente | Ciencia no diagnostica personas ni accede a expedientes por rango. |
| Hallazgo e informe científico | Autor de análisis y revisor habilitado cuando proceda | Conocimiento/fuente/evidencia/incertidumbre; jefe no puede fabricar ni borrar resultado. |
| Innovación operativa | Ciencia aporta evidencia; ING viabilidad; Capitán Y Flota autorizan mejora | Reformas en astillero política vigente, excepción menor no aprobada; no rediseñar ING-04. |
| Evaluación de amenaza o navegación | TAC/CONN y mando según competencias | Ciencia asesora, no dispara, pilota o altera ruta por rango. |
| Conflicto normativo, seguridad o privacidad | Autoridad correspondiente SEG/LEG/S22/S18 | Sin sanción, acceso o intervención coercitiva automática. |

## 4. Perfil del Jefe Científico

Comandante obligatorio del cargo (no mínimo abierto por esta decisión); cualificación científica vigente, experiencia científica operativa acreditada, capacidad de dirección de equipos y evaluación profesional favorable según F11; competencia de mando departamental, no necesariamente certificación MANDO/CONN o todas las ciencias. No años/misiones/XP mínimos ni especialización única obligatoria. Nombramiento por autoridad competente, aptitud, disponibilidad y aceptación administrativa según reglas; si no hay elegible, conservar vacante y solución interina legítima, no ascender/recrear persona por necesidad.

Responsabilidades: organizar servicio, revisar necesidades y guardias con autoridad competente, supervisar preparación y cualificación, priorizar estudios, valorar recursos/risgo, coordinar responsables, recibir informes de relevancia, asesorar al mando, comunicar limitaciones, evaluar evidencias F11 y proteger continuidad de proyectos. No leer toda observación ni aprobar todos los experimentos; delegar trabajo técnico a especialista habilitado, respetando reservas y revisión cuando proceda. Participar en ciencia propia si competencia y agenda real, no investigador universal ni sustituto permanente. Puede ocupar CIENCIA del puente sólo con requisitos completos PUESTO_07 y asignación válida; entonces no cuenta simultáneamente como dirección disponible. No se convierte en séptimo titular rotatorio ni suplente garantizado.

Suplencias: propuesta de designación interina de un oficial científico experimentado mínimo TC, cualificado y disponible, con evidencia de dirección y ámbito/duración explícitos. No nuevo segundo jefe permanente. Si no existe candidato, Jefe Rama coordina continuidad administrativa dentro de competencia y eleva a CO; no inventar habilitación científica, puede asignar revisión técnica a profesional autorizado. Una ausencia de Jefe Rama no hace automáticamente al Jefe Científico jefe médico ni sucesor institucional. El cargo dual puede requerir soluciones administrativas y clínicas distintas; MED-01 desarrollará sin duplicar plazas. Relevo legítimo, entrega de obligaciones/estado conocido, revalidación de permisos; fin de interinidad no borra hechos válidos. Sin cambio de sucesión institucional.

## 5. Organización interna propuesta

| Agrupación funcional | Responsable/propuesta | Actividad y límites |
|---|---|---|
| Sensores y Apoyo Científico Operativo | Coordinador funcional T mínimo propuesto, habilitado en tarea y experiencia F11 si ejerce CIENCIA; sin plaza propia todavía | Doce titulares puente, continuidad, propuestas de cobertura, transferencias y análisis profesional; un solo rol no cubre dos estaciones ni releva TÁCTICA/COM/OPS si origen crítico. CIE-02 dimensiona. |
| Exploración y Cartografía | Coordinador funcional T mínimo propuesto, especialista competente | Plan de observación y análisis de misión, datos estelares/planetarios, informes y especialistas; no navegación CONN ni autorización de salida. CIE-03 dimensiona. |
| Investigación y Laboratorios | Coordinador funcional T mínimo propuesto, experiencia investigadora y dirección | Organizar análisis, muestras, medios y especialidades; validar evidencia, acceso, seguridad y recursos; no jefe por cada disciplina ni diagnóstico clínico. CIE-03. |
| Investigación y Desarrollo Científico | Responsable de proyecto T mínimo propuesto, cualificación pertinente; no jefatura separada permanente por ahora | Proponer investigación, coordinar evidencia y revisión, autoría y colaboración ING-04; estudiar en CIE-04 si basta función integrada en Laboratorios. No duplicar célula técnica de seis. |

Cuatro ámbitos profesionales, no cuatro plazas de mando ni cuatro equipos exclusivos. T como mínimo de responsable funcional es propuesta proporcionada, no regla universal de titular de laboratorio/investigador. Podrá ser superior si necesidad y nombramiento; responsables no sustituyen jefatura de comandante por cargo. No asumir que un titular rotatorio puede ejercer coordinación fuera de guardia: sólo en agenda real, cobertura y origen protegidos; si no se acredita responsable disponible, el Jefe Científico coordina personalmente dentro de capacidad o eleva déficit, no designación ficticia. CIE-02/03/04 estudian puestos y necesidades específicas, CIE-06 contrasta conjunto.

## 6. Agenda, actividad autónoma y dimensionamiento inicial

Jefe agenda propia de referencia SG flexible, sin rotación 3×3 ni obligación de despacho 24h. Propuesta de testigo 5 jornadas8h por semana (30 en42d), no política de guardia nueva ni agenda aprobada. Reuniones, preparación, revisión de personal/guardias, informes, consultas científicas, proyectos, inspecciones, formación, descanso y vida cotidiana. No asignar una reunión por rutina si no necesaria. NPC toman iniciativas según competencia, intereses, estado, conocimiento, recursos y autoridad, no todas por orden jugador; puede existir día tranquilo sin anomalía. Jefe puede pedir información, delegar o aplazar si legítimo; informes pertinentes de guardia llegan al mando efectivo sin retraso burocrático. Pérdida de aptitud o ausencia exige replanificación real.

Alternativas: A+0 titular rotatorio también jefe, no seleccionada: obliga a conciliar jefatura y guardia crítica, C mínimo y puesto T/A distintos, no da relevo. B+1 jefe propio recomendada, evita duplicidad y reserva automática, permite trabajo departamental sin dependencia de guardia; no prueba carga futura suficiente. C+2 jefe más segundo TC dedicado, D+5 jefe y cuatro responsables dedicados: no justificados aún por carga o censo, revisar cuando CIE-02/03/04 y CIE-06 aporten evidencia. No copiar tres ayudantes ING-07 por analogía: Ciencia aún sin plantilla ni volumen medido. No reducir plantilla por conveniencia gráfica. Si demanda de coordinación supera capacidad de jefe y responsables reales, comparar automatización/redistribución, agenda, formación, apoyo de origen protegido y, finalmente, nueva plaza justificada. Anexo cuantifica testigo y déficits explícitos, no certificar suficiencia.

## 7. Puerta CIE-02

Propuesta B y mínimos de responsables/interinidad pendientes de dictamen. CIE-02 deberá desarrollar Sensores y Apoyo Científico Operativo, 12 titulares existentes, funciones y relevos completos/técnicos, SG/reserva y carga según criticidad, simultaneidad y ausencia; no modificar PUESTO06/07 ni F06. CIE-03/04, MED y cierre no iniciados. CIE-07 CSV 18 campos, identidad y filas de puente preservadas; no alta CSV aquí. Sin runtime, cambios de contratos, lore, otros sistemas, workflows, portal, Codex/MSI ni fusión #288.

### Ratificación formal CIE-01 y hoja de ruta — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7698082183). **Hoja de ruta aprobada; CIE-01 RATIFICADA, 1/15 fases.** B+1 jefe C obligatorio agenda propia; 13 Ciencia identificadas,1057 ordinarias,1147 parcial diseño, CSV1146. Dos departamentos, dos comandantes, jefe Medicina dual reservado; cuatro agrupaciones funcionales sin nuevas jefaturas. T mínimo responsables, TC mínimo interinidad, sin alta por rango. Testigo jefe240h,16/64h, déficits,26 oráculos NOT_RUN; no suficiencia. [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49280671608). Autorización expresa habilita CIE-02 ALTA.
