# S05 — PED-03: auditoría integral, catálogos y propuesta de cierre de Proyecto Especial Defiant

**14/12/2026 | Profundidad MUY ALTA | Entrega para dictamen independiente.** Autorización expresa del propietario «Ped-03 lista, desarrolla muy alto... luz verde. Haz la auditoria integral, catálogos CSV para la web y cierre». [PED-02 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7697122394). Base `8a800600ea14e58ce7f7dba75419e69b16514b07`. Ocho de nueve fases ratificadas; no autoaprobar la novena. [Agenda y suficiencia](./PED-03_ANEXO_AGENDA_FORMACION_Y_SUFICIENCIA.md), [catálogos/interfaces/QA](./PED-03_ANEXO_CATALOGOS_INTERFACES_Y_QA.md), [CSV Defiant](./PED-03_CATALOGO_PLAZAS_DEFIANT.csv), [CSV Infantería](./PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv).

## 1. Dictamen propuesto y alcance

**Alternativa A +0: mantener 90 plazas especiales de diseño y proponer cierre documental condicionado a dictamen de Control Maestro.** No suficiencia efectiva, aforo, capacidad de misión universal, N-1/N-2, runtime ni publicación web acreditados. No iniciar Ciencias automáticamente. Aplicación de [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md) y [control CSV](./CATALOGOS_PLAZAS_WEB_CONTROL.md). Se contrastaron directamente fuentes de perfiles, agendas, seis CSV y actas; las interfaces de otros sistemas se reutilizan por referencia de PED-01/02, no se auditó implementación.

| Componente | Diseño ratificado | Propuesta | Delta |
|---|---:|---:|---:|
| Naval embarcable |43|43|0|
| Sala naval en Enterprise |5|5|0|
| Defiant total (incluye sala) |48|48|0|
| Infantería Estelar |42|42|0|
| Especiales |90|90|0|
| Ordinarias únicas previas |1056|1056|0|
| Subtotal parcial conjunto |1146|1146|0|

Los dos CSV suman 90 filas nuevas de exportación, no 90 plazas nuevas respecto a diseño ratificado; seis CSV originales intactos. 1170 filas totales, 24 compartidas exactas BR-Tn-02/04/05/08, 1146 únicas. Los cargos institucionales separados no se suman por inferencia. Ciencias, Medicina y complemento Mando pendientes; no total definitivo de nave. No inventar nombres, identidades, grados reales, historial, ID runtime o capacidad.

## 2. Organigrama y perfil profesional consolidado

CO institucional efectivo Enterprise
- Comandante Defiant (C): Mando11, CONN6, Planificación y Control de Misiones7 (2 PM-E y 5 sala), Ingeniería14, Táctica7, Comunicaciones3. Segundo y guardia legítimos, jefes ING/sala TC, no autoridad de Enterprise por cargo. Clínicos bajo Mando administrativo e independencia profesional.
- Comandante Infantería Estelar (C): Mando5, Planificación de Operaciones2, Combate e Intervención25 (responsable TC y cuatro unidades de seis), Reconocimiento e Inteligencia5, Armamento y Equipamiento Táctico3, Formación y Entrenamiento2. Segundo TC, jefes/mentores según INF-01; especialistas TJ experimentados admitidos.
- Primer Oficial Enterprise: coordinación transversal dentro de delegación legítima. Sala naval sigue adscrita a Defiant, recibe informes conjuntos autorizados; no tercer comandante, cuarta división ordinaria ni mando cruzado. Infantería Estelar oficial; Hijos de Odín apodo informal.

| Mínimo | Defiant | INF | Total |
|---|---:|---:|---:|
| Comandante |1|1|2|
| Teniente comandante |3|2|5|
| Teniente |44|10|54|
| Teniente júnior |0|29|29|
| Total |48|42|90|

Selección por vacante, experiencia, expediente, competencia, aptitud y evaluación, nombramiento válido; sin antigüedad fija, ascenso automático ni novatos. Defiant mínimo absoluto T; INF TJ experimentado en especialista, no A/cadetes. Perfil objetivo no licencia. [DEF directriz](./DEF_DIRECTRIZ_SELECCION_PERSONAL_ELITE.md), [INF-01](./INF-01_MANDO_ORGANIZACION_AUTORIDAD_CARRERA.md). Si vacante, no generar candidato artificial: ajustar viabilidad.

## 3. Auditoría integrada: resultados y alternativas

| Comprobación | Dictamen documental | Límite |
|---|---|---|
| Censo/rangos/adscripción | PASS | 90 claves, 1146 unión, sin nuevas identidades. |
| Agenda nominal 42 días | PASS aritmético | 90 agendas reconstruidas sin solape, mínimos cíclicos 14h naval/16h INF; no presencia efectiva. |
| Cobertura naval ordinaria | CONDICIONADO | 80640 min-función verificados sin huecos bajo testigo y habilitaciones, pausas, transferencias y tránsito; cuatro funciones hipotéticas, no mínimo seguro universal. |
| Sala/PM-E y clínica | DÉFICIT si se exige continuidad humana 24h | Ventanas 16h nominales navales; INF médico 6h M y no segunda persona equivalente. COM automático distinto de atención humana. |
| Postura alta prolongada | DÉFICIT | 1134min/día por dominio CONN/técnico adicional en pauta, no se tapa con INF. |
| Formación conjunta | PASS aritmético, CONDICIONADO efectivo | 15 días distintos, 90 alumnos, medio y mentor pendientes; reprogramadas seis INF, sin horas extra. |
| Alojamiento/transporte/recursos | CONDICIONADO no acreditado | 43/51/59 no aforo, no camas, soporte vital o medios reales. |
| Ausencias, retorno tardío, dos solicitudes | DÉFICIT o CONDICIONADO según misión | No N-1/N-2; proteger descanso y origen, replanificar antes de autorizar. |
| Integración, voz, persistencia, 3D | NOT_RUN | No ejecución ni QA MSI; Core autoritativo. |

No hay techo de plantilla. Contraste A90 conserva base ratificada y usa automatización, distribución, agenda y cualificación cruzada validada. B92 naval +2 guardias ING dedicados (alternativa D DEF-03) reduciría dependencia de IN-E/P pero no garantiza alta sostenida ni resto; C92 naval +2 sala (E DEF-03) estudiable sólo si demanda crítica 24h probada; D92 INF +1 médico/+1 mentor o recurso (D44 INF-03) si carga sostenida demuestra déficit, no cobertura clínica universal. E96 combinación hipotética de B,C,D no justificada ni suma de capacidades. Alternativa reducción no demostrada: retirar COM/PM-E o especialistas sacrifica funciones ratificadas sin medición. No aprobar refuerzo ni recorte por este análisis; si una misión exige cobertura que no existe, limitar mandato, reprogramar, aportar recurso legítimo con origen protegido o no desplegar. Si déficit persistente medido, elevar a Maestro nueva propuesta. No asumir que toda misión exige todas las funciones.

## 4. Funciones cotidianas, instalaciones y vestuario

| Perfil/servicio | Actividad en Enterprise | Durante misión, si asignado |
|---|---|---|
| Mando naval/INF | Planificación, coordinación, expedientes, entrevistas, descanso | Dirección profesional autónoma según mandato; no control directo. |
| CONN/ING/TAC/COM naval | Preparación, comprobación, mantenimiento, formación, disponibilidad | Funciones según competencia/agenda; COM automático y supervisión excepcional. |
| PM-E y sala | Preparar información, reservar ventana, informes, revisar cambios | PM-E embarcable, sala permanece Enterprise; voz autorizada, sin omnisciencia. |
| INF unidades e información | Preparación, actividad profesional y cotidiana, formación, revisión | Objetivos abstractos S09, información observada/recibida, no técnicas reales. |
| INF equipamiento/formación | Inventario ficticio, custodia, revisión, mentoría, coordinación | Sólo quienes asignados; no retirar función de origen gratis. |
| Sanitarios de ambos | Aptitud, preparación, atención autorizada y privacidad | Independencia clínica, asistencia no médico, cobertura no garantizada. |

Defiant recinto exclusivo bajo deflector, fuera del megahangar; referencia 100–110m no geometría. Sala pequeña candidata junto a Mando o recinto PED; INF despacho, preparación, recursos y espacios compartidos; camarotes habituales Enterprise y vida cotidiana según capacidad. D/E candidatos, sin fijar cubierta/aforo/activos. Antes de salida verificar capacidad habitable y logística de personas reales; soporte vital, descanso, alimentación, atención, acceso, transporte, recursos y recuperación. Los tres números de ocupación son testigos, no manifiestos. Dos uniformes propios UE5 indicados por propietario (naval/sala y táctico INF), no colores ordinarios impuestos; insignias PIP por grado real, no mínimo. Paquetes, versiones/licencias, MetaHuman, materiales, LOD, colisiones/anclajes y QA MSI pendientes; no inventar nombres de activos ni colores. S12/S15/S18 y política vestuario vigentes.

## 5. Jugabilidad y responsabilidad de integración

NPC autónomos, misión naval/INF independiente o conjunta, preparación y regreso observables dentro de Enterprise, exterior fuera de cámara. Capitán decide autorización, objetivos y cambios reservados; mandos ejecutan dentro de mandato. Pregunta/propuesta/orden, emisión, recepción, acuse, aceptación y ejecución distintas; aceptación de modelo no concede derecho general a desobedecer órdenes legítimas. Voz y LCARS son proyecciones de conocimiento permitido, informes relevantes, último contacto e incertidumbre real; sin video, micromanejo, narrador omnisciente, pausa por ausencia del jugador o hechos por animación. Pérdida de enlace: continuidad legítima dentro de mandato y contingencias, sin asumir resultado. Resultado y retorno reales, debrief/evidencia/garantías. No campaña separada.

CoreRPG dueño único de identidad, estado, tiempo, orden, mandato, agenda, recursos, conocimiento, consecuencias y persistencia; S05 define personal/organización, F04/F05/S09/F11/S14/S15/S18/LEG/S22 conservan ámbitos, UD-03.06 I2/I3 futura conciliación; HOST/UE proyectan por relevancia/visibilidad/continuidad, no reducir plantilla por coste gráfico. Sin contrato, vocabulario, código ni sistema nuevo. Anexo QA recoge interfaces, criterios NOT_RUN y pendientes.

## 6. Puerta de cierre

Se entregan dos CSV UTF-8 18 campos, comprobados por lectura de filas, referencias, jerarquía, rangos, unión y conciliación. Anexo agenda incluye reconstrucción y solución de formación; anexo QA registra oráculos y responsabilidades. **Propuesta cierre de diseño PED-01–03/DEF-01–03/INF-01–03, 9/9 sólo tras ratificación de Maestro.** Cierre no certifica suficiencia operativa ni ejecución. Sin alterar seis CSV, runtime, contratos, workflows, portal, otros sistemas, Codex/MSI ni fusión #288. Ciencias no iniciada, requiere orden posterior. Incorporación al portal sólo por autorización separada, conservar identidades y datos.

### Ratificación formal PED-03 y cierre del Proyecto Especial — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7697382692). **PED-03 ratificada; PED/DEF/INF 9/9 cerradas en diseño.** A+0, 48 naval (43+5),42 INF,90 especiales,1056 ordinarias,1146 únicas parciales. Ocho CSV 1170 filas−24 duplicadas exactas, seis previos intactos, 1088 referencias/58 raíces sin ciclos ni huérfanos; catálogos especiales ratificados para incorporación al portal por orden separada. 90 agendas42d,19363h40 nominales, 15 días/90 alumnos, déficits y pendientes conservados; no suficiencia operativa, aforo, N-1/N-2 ni ejecución. [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49275961606). Ciencias autorizada sólo para planificación por orden posterior del propietario.
