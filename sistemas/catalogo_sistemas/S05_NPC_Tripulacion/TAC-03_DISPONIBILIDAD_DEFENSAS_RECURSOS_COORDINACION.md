# S05 — TAC-03: disponibilidad profesional de defensas y sistemas tácticos, recursos y coordinación técnica

**12/12/2026 | Profundidad ALTA | Ratificada y cerrada en diseño.** [Ratificación TAC-02](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7655627796), HEAD de partida 9ae055117491e489ffecdbbcad249f99cd87f33e. Propietario autoriza TAC-03 con profundidad ALTA. **Base ratificada: 16 Táctica (6 R ya en puente, 9 RT SG, 1 TC jefatura), 1047 plazas únicas parciales. Propuesta TAC-03: +0.** [Hoja de ruta](./HOJA_RUTA_TACTICA_TAC01_TAC07.md), [TAC-02](./TAC-02_SERVICIO_OPERATIVO_COBERTURA_Y_APOYO.md). Exclusivo #288, sin Codex/MSI, contratos, runtime, workflows, fusión, portal ni modificaciones a otros sistemas/PR. TAC-04 no iniciado.

## 1. Propósito y precedencia

La disponibilidad profesional consiste en que el personal de Táctica conozca, compruebe por medios autorizados y comunique qué capacidades ficticias instaladas están realmente utilizables, qué limitaciones afectan al servicio y qué solicitudes están pendientes. No equivale al estado físico autoritativo, una inspección de Ingeniería, permiso de uso, autorización de fuerza ni resultado de combate. S05 dimensiona personas, agendas, cualificaciones, tareas y coordinación. S09 resuelve el dominio de combate y sus efectos; CoreRPG conserva estado, órdenes, recursos, acciones, tiempo y consecuencias. HOST/UE proyectan. No crear un controlador de armas, otro inventario, otra cola logística, motor de mantenimiento, reglas de combate o permisos nuevos.

| Fuente comprobada | Reutilización y límite |
|---|---|
| [DEC-0021](../../../proyecto/docs/decisions/enterprise_d_valhalla_superioridad_sensores_reputacion_2026-11-17.md) | Enterprise NCC-1701-D Galaxy modernizada configuración galaxy_refit_a2. Supremacía tecnológica y reputación aprobadas en diseño, no instalación ni victoria automática. |
| [IDEA-0005](../../../proyecto/ideas/IDEA-0005_blindaje_ablativo_y_torpedos_transfasicos_valhalla.md) | Propuesta histórica conceptual, todavía pendiente de viabilidad/diseño/implementación. Su denominación antigua de clase nueva no prevalece sobre DEC-0021. No materializar blindaje, munición transfásica ni separación por texto. |
| [PUESTO_04_TACTICA](./PUESTO_04_TACTICA.md), [estado táctico](../../gameplay/tactical/tactical_state.json), [S09](../S09_Combate_Espacial/CONTROL.md) | Familias, referencias a defensas/armamento/recursos, permisos y contactos conocidos. No reescribir ni acreditar runtime. |
| [Energía](../../gameplay/ship_operations/power_allocation_model.json), [OPS](./PUESTO_02_OPS.md), [INGENIERÍA](./PUESTO_08_INGENIERIA.md) | Capacidad, límites, reservas, fallos y asignaciones; OPS coordina, ING verifica estado técnico, MANDO decide prioridades en su ámbito. |
| [Inventario](../../gameplay/logistics/resource_inventory_state.json), [reaprovisionamiento](../../gameplay/logistics/resupply_job_model.json), [solicitud de apoyo](../../gameplay/logistics/support_request_model.json), [transferencia](../../gameplay/logistics/facility_transfer_job.json), [objeto persistente](../../gameplay/inventory/persistent_unique_object_contract.json) | Un recurso/objeto autoritativo, reserva real reduce disponible, entregas parciales, proveedor y tiempo; no duplicar existencias. |
| [Daños](../../gameplay/damage_and_repairs/damage_control_model.json), [mantenimiento](../../gameplay/logistics/maintenance_state_model.json), [reparación](../../gameplay/logistics/repair_requirement_model.json), [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md), [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md), [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md) | Ingeniería posee diagnóstico, intervención, aceptación técnica, pruebas y recuperación parcial/total. No declarar reparado por recepción de aviso. |
| [GDO-05](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md), [SEG-06](./SEG-06_PREPARACION_MEDIOS_INSTALACIONES_APOYO.md), [SEG-08](./SEG-08_CONSOLIDACION_CIERRE_SEGURIDAD.md) | Logística y custodia restringida por dominio, protección física y acceso; no crear almacén, custodio o armería por duplicado. |
| [Órdenes](../../gameplay/orders/starship_order_contract.json), [ROE](../../gameplay/conflict/war_authority_rules_of_engagement_contract_v0.1.json), [alerta](../../gameplay/ship_operations/alert_state_model.json), [F04-P03](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md) | Autoridad, capacidad, recursos, seguridad y norma se verifican separadamente. No crear permiso por cargo o alerta. |
| [Registro](../../gameplay/ship_operations/operational_event_log/operational_event_contract.json), [tipos](../../gameplay/ship_operations/operational_event_log/event_type_catalog.json), [conocimiento](../../gameplay/knowledge/character_knowledge_state.json), [entrega](../../gameplay/duty_system/watch_handoff_model.json) | Hechos, referencias y versiones conocidas, comunicación y entrega persistentes; no inventar estado/eventos ni omnisciencia. |

Los README de lore de sistemas tácticos/escudos están reservados: no constituyen una ficha técnica instalada. S09 control indica integración y runtime por acreditar. No se han inspeccionado activos MSI, configuración runtime ni CoreRPG. Se mantiene la nomenclatura y clase de DEC-0021; la conciliación histórica no modifica IDEA-0005 ni DEC-0021.

## 2. Familias de responsabilidad profesional (no catálogo de instalación)

| Familia ficticia prevista/referenciada | Táctica comprueba y comunica | Dependencia y límite |
|---|---|---|
| Escudos y defensas de nave | Estado operativo conocido y limitaciones, compatibilidad con postura autorizada | Ingeniería estado/recuperación, OPS recursos, S09 efectos; no parámetros, cobertura física o capacidades inventadas. |
| Blindaje ablativo desplegable | Solo si instancia instalada y validada; disponibilidad y limitaciones reportadas | Capacidad conceptual decisiva de Valhalla; no sustituir escudos, ni aprobación por visual, ni generar placas/estado. |
| Armamento ficticio de nave | Disponibilidad profesional de sistemas instalados y recursos autorizados | ING mantiene/acepta, GDO aprovisiona, Core/S09 recursos/estado/resultados; no especificaciones, cantidades, uso operativo ni procedimientos. |
| Recursos consumibles tácticos | Consulta de existencia, reserva, condición y solicitud legítima de reposición | Modelo inventario y S09; transfásicos son tecnología conceptual de diseño, no inferir existencias, compatibilidad o producción. |
| Sensores y datos de apoyo táctico | Consulta de contactos conocidos y calidad/limitaciones de información | SENSORES/CIENCIA detectan, interpretaciones tácticas TAC-04; no sensores paralelos ni verdad oculta. |
| Rayo tractor en función táctica (si instalado) | Disponibilidad y coordinación de uso compartido | OPS/GDO y demás usuarios autorizados, recurso único y estado común; no dos controladores, no atribución universal. |
| Estado de consola y comunicaciones pertinentes | Acceso y capacidad de trabajo; informes y entrega | S02 LCARS/S18 permiso, ING estado, COMUNICACIONES canal; TÁCTICA no repara ni suplanta estación. |

No se fijan capacidades numéricas, dotaciones, existencias, configuración de armamento, ubicación de depósitos, bancos, rutas o procedimientos operativos. Separación platillo/sección motriz y puente de batalla: dependencias de diseño pendientes, no segundo servicio crítico acreditado ni dos instancias por actor; solo considerar si configuración autorizada y cobertura real futura. PED Defiant y Marines mantienen censo, recursos y autoridad propios; no usar existencias de otra unidad por pertenecer al mismo proyecto.

## 3. Cinco comprobaciones independientes y informe profesional

Para cada capacidad pertinente se consulta la referencia existente, no se crea estado nuevo. Cinco dimensiones descriptivas, no enum ni contrato:

1. **Configuración**: instalación aprobada y existencia real; si no consta, informar desconocido o no confirmado, no equiparar ausencia de evidencia a inexistencia.
2. **Condición técnica**: diagnóstico/limitación informada por ING, tiempo, fuente y alcance, estado parcial o pendiente de verificación.
3. **Recursos y capacidad operativa**: energía y demás recursos realmente disponibles, asignaciones/reservas, medios, dependencia de otros servicios y configuración. Sin stock inventado ni duplicación.
4. **Personal y autorización**: actor habilitado/aptitud, asignación, permiso, orden válida, prioridad y restricciones vigentes. La autorización no repara ni crea recursos.
5. **Resultado y conocimiento**: resultado confirmado por dominio autoritativo, conocido por quien tiene acceso, informe de alcance e incertidumbre; no identificar una propuesta, aviso, acción aceptada o animación con resultado.

Un informe de disponibilidad describe «confirmado», «limitado», «pendiente de confirmar», «no utilizable en el contexto» según hechos conocidos; son palabras de interfaz/informe, no nuevos estados del modelo. No usar semáforo global que borre discrepancias, caducidad, dependencia o alcance. Si discrepancia entre informe previo y estado conocido más reciente, solicitar actualización al responsable; si es legítimo conservar historial de corrección, no sobrescribir hecho anterior silenciosamente. Un estado desconocido no satisface requisito de disponibilidad positiva ni obliga por sí a declarar fallo físico. Revalidar antes de una acción por modelos vigentes y autoridad; no elevar permisos por necesidad. El oficial informa del riesgo de una orden lícita subóptima; si se ejecuta conforme reglas, consecuencias reales, no corrección invisible. Si violación físicamente posible bajo ROE, distinguir posibilidad y legalidad, consecuencias LEG/S22; no introducir bloqueo universal.

## 4. Distribución de funciones y responsabilidad

| Actor | Responsabilidad TAC-03 | No hace / entrega |
|---|---|---|
| Jefe Táctico (TC, agenda propia) | Prioriza preparación y seguimiento de recursos, revisa carencias recurrentes, coordina jefe divisional y mando, propone ajustes de agenda | No asumir guardia por cargo, no autoriza compras/transferencias reservadas, ni certifica técnicamente. |
| Titular TÁCTICA (T, R) | Supervisa capacidad conocida pertinente durante guardia, informa MANDO, solicita apoyo, acepta resultado profesional dentro de habilitación, entrega pendientes | Conserva puesto crítico, no abandona para inspecciones, no repara ni duplica almacén. |
| RT (9 T, SG) | Relevo pleno prioritario; cuando libre, comprobaciones profesionales autorizadas, conciliación de referencias y seguimiento, preparación de informes/solicitudes | No operador paralelo, custodio automático, ingeniero o proveedor. Actividad interrumpible con entrega real. |
| INGENIERÍA puente / ING-01–03/05 | Estado técnico, diagnóstico, limitaciones, intervención, pruebas y aceptación de recuperación | Comunica resultado y alcance; no concede permiso de TÁCTICA ni decide fuerza. |
| OPS / GDO | OPS coordina asignación y prioridades de recursos según órdenes; GDO aprovisiona, reserva/traslada/entrega y concilia, con custodio receptor legítimo | No prueba de sistemas, no doble reserva/consumo, no acceso universal. |
| Seguridad | Acceso y protección, custodia propia y expedientes SEG, incidentes físicos | No operar sistemas de nave o ser custodio táctico por defecto; no agregar SEG ni sus reservas al censo TAC. |
| MANDO / CO efectivo | Decide prioridades y conflictos de misión en ámbito legítimo, recibe asesoramiento y carencias; autoridad reservada y reglas F04/F05 | No crear medio/energía/aptitud por orden; Defiant solo CO efectivo. |
| SENSORES/CIENCIA/COMUNICACIONES | Datos, incertidumbre, informes/canales de su dominio | Táctica consume información autorizada, no duplicar detección, transmisión o autoridad. |

**Reparto de custodia por dominio (propuesta funcional, no instalación):** GDO mantiene aprovisionamiento y registro logístico único; Táctica responsable de demanda y aceptación operativa de recursos asignados a sistemas tácticos de nave, conforme permisos, recepción y condición acreditada; Ingeniería aceptación técnica de componentes y mantenimiento; Seguridad protección física, acceso, custodia de medios asignados a su servicio y de evidencias conforme SEG-04/06. La referencia de armería restringida de SEG-06 no se convierte automáticamente en depósito de recursos tácticos de nave, ni implica dos armerías o un guardia/custodio nuevo. Una transferencia requiere custodio competente real y registro autoritativo; si no existe, pendiente o bloqueada. Propiedad, localización, custodia y condición no son equivalentes. PED permanece separado. TAC-05 evalúa función/instalación y necesidad de medios, sin reabrir SEG ni fijar geometría aquí.

## 5. Ciclo de trabajo del NPC (gestión de servicio)

En guardia ordinaria se recibe información válida y pendientes de la entrega; titular revisa situación y solicita a RT labores delegables si hay disponibilidad; RT consulta referencias autorizadas, informa discrepancias y tramita necesidades al propietario de dominio. El receptor acusa recibo y decide/agenda conforme autoridad, capacidad, prioridad y recursos. Solicitud no equivale a aprobación; aprobación no entrega; entrega parcial no completa; resultado de reparación no prueba todos los sistemas; verificación profesional de disponibilidad no reemplaza aceptación técnica. El titular informa a MANDO de las limitaciones relevantes y continúa la guardia; el jefe revisa tendencias y prepara alternativas. Transferir pendientes al relevo, con fuente, fecha, alcance, estado conocido y receptor, sin copiar dominio completo. No crear tarea periódica de repetir un aviso sin novedad; automatizar consultas compatibles y agrupar seguimientos, intervenir por necesidad.

Ejemplos de tareas NPC: revisar información de preparación durante actividad tranquila; contrastar informe técnico y recursos reservados; tramitar solicitud legítima de diagnóstico o suministro; comprobar recepción y condición por referencia; preparar resumen autorizado de limitaciones; entregar pendientes; reprogramar apoyo si se solicita relevo. Si prioridad de mando cambia, registrar modificación y revalidar; si apoyo no puede interrumpirse sin entrega, no contar a actor como disponible. Si recurso falta, registrar limitación y elevar o diferir; no inventar material ni utilizar personal libre. No fijar localización, trayecto, acciones físicas exactas ni simulación visual de cada tarea; representación lógica si válida y consume tiempo real de campaña. Preparación profesional incluye pausas y descanso. 

### 5.1 Interfaces y trazabilidad sin contratos nuevos

- Reutilizar órdenes (identidad, emisor, alcance, disponibilidad, recursos y resultado), soporte/reparación/reaprovisionamiento/transferencia existentes por dominio. Consultar o enlazar solicitudes ya abiertas antes de crear duplicadas; reservar solo mediante propietario. Registrar prioridad, receptor legítimo, estado de solicitud y limitación informada. No añadir estados ni campos contractuales.
- Reutilizar registro operacional de hechos y referencias: REQUEST_MADE/REQUEST_ACKNOWLEDGED, REPORT_MADE/REPORT_CORRECTED, DIAGNOSTIC_RUN (actor técnico competente), SUPPORT_REQUESTED/ACKNOWLEDGED/COMPLETED con tipo exacto SUPPORT_ACKNOWLEDGED y SUPPORT_COMPLETED según catálogo, ACTION/ORDER y DATA cuando corresponda. No emitir SUPPORT_COMPLETED para entrega parcial que sigue abierta; reflejar alcance/outcome del modelo. Correcciones nuevas, no reescribir historial. No crear eventos por consultar UI.
- S18 controla identidad/permiso, S12 tránsito/estado físico, S02 muestra limitaciones en castellano; S15 distingue identidad/propiedad/localización/condición. F11 evalúa evidencia autorizada, no sanción por alerta/defecto, no mérito automático por petición. LEG/S22 competencia y justicia independiente. HOST/UE solo proyección y materialización pertinente; Core aplica mutaciones persistentes, no informe ni texto IA. 

## 6. Dimensionamiento y alternativas

TAC-02 ratificado: 6 R (uno crítico siempre), 9 RT T SG 5×8, jefe TC agenda. RT dos/tres programados; cada uno 425min netos ilustrativos de 480 (20 preparación/entrega,35 pausas). Pausas titular 83min de agenda incluyendo hipótesis de tránsito/entregas; ausencia completa 490min con relevo interno de dos RT. No sumar ambas situaciones para mismo titular ausente. Se conserva el cuadrante de TAC-02. **El trabajo TAC-03 refina y sustituye la carga de apoyo 150/170/100, no se suma íntegramente a ella.** Hipótesis en minutos-persona por guardia, incluida coordinación y registro lógico; tránsito adicional, instalaciones y verificaciones reales pendientes.

| Trabajo auxiliar compatible | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Revisar disponibilidad conocida y excepciones | 70 | 80 | 50 |
| Solicitudes/seguimiento de recursos | 45 | 50 | 30 |
| Conciliación con ING/OPS/GDO de limitaciones y resultados | 45 | 50 | 30 |
| Informe, pendientes, demás apoyo ordinario no duplicado | 40 | 40 | 30 |
| **Total revisado** | **200** | **220** | **140** |
| Base TAC-02 sustituida | 150 | 170 | 100 |
| Diferencia ilustrativa | 50 | 50 | 40 |

En día mínimo 2 RT, 850 netos; guardia normal 83+200/220/140 =283/303/223, saldo567/547/627. Ausencia titular 490+200/220/140=690/710/630, saldo160/140/220, condicionado a ventana, aptitud y entrega. Pico doble de apoyo Beta con ausencia titular 490+440=930>850, déficit80: diferir tareas compatibles, informar y revisar si se repite. Un RT solo 425<480, déficit55 aun sin apoyo, ya ratificado TAC-02; no declarar cobertura por saldo agregado. Un RT interino de jefe, en formación, indisponible o comprometido puede reducir capacidad. Con tres RT, 1275 netos agregados, no disponibilidad universal ni solución de doble ausencia. 42 días/126 guardias: 270 jornadas RT×425=114750min, apoyo23520min=392h (antes294h, +98h hipótesis), pausas titular 10458min=174,3h; saldo teórico80772min=1346,2h **no reserva libre garantizada**, excluye contingencias, formación, tránsito adicional, nuevas tareas TAC-04/05, reemplazos e interinidad. [Anexo](./TAC-03_ANEXO_CAPACIDAD_RECURSOS_Y_CASOS.md) verifica cuadro y testigo temporal. No usar saldo para imponer nuevas tareas o reducir plantilla.

| Alternativa | Neto | Dictamen propuesto |
|---|---:|---|
| A0 reutilizar 9 RT, consultas y apoyo compartido por competencia | 0 | **Recomendada**; carga hipotética ordinaria cabe, preserva relevo prioritario y no crea servicio duplicado. |
| A1 3 oficiales SG de seguimiento, uno adscrito a cada franja | +3 | Cinco jornadas/semana por perfil/franja, no servicio 24/7 ni sustitución plena por cargo; valorar solo si trabajo diferible persistente no cabe. |
| A2 6 oficiales SG especializados (2/franja) | +6 | 1–2 programados/franja, carga adicional no acreditada; no confundir especialidad con licencia plena RT. |
| A3 ampliar RT a cuatro por franja | +3 | 2–3 programados según descansos, aporta capacidad de relevo si acreditados; no garantiza 3 diarios ni resolver doble baja; decisión TAC-06 con evidencia conjunta. |

No se aprueban otras alternativas ni nuevo jefe, responsable de medios, operador de sala, custodio o especialista técnico. No imponer presencia física permanente ni central de control por disponibilidad de modelo. Si carga recurrente/urgente excede ventana, medir tipo, frecuencia, concurrencia, recursos y capacidad de delegación; comparar redistribución, especialidad y refuerzo en TAC-06. Si requiere continuidad crítica distinta, demostrar necesidad y fuente, no desatender TÁCTICA. Jefe mantiene fixture 27h semanales TAC-01; coordinación/revisión aquí es parte de sus bloques previos, no segunda agenda, incremento real pendiente.

## 7. Formación, vestuario y censo

Reutilizar SEC, F11, mentoría y S14 futuro. Objetivos: distinguir condición técnica y operativa, leer referencias autorizadas, gestionar solicitudes/entregas parciales, límites de autoridad y comunicación de incertidumbre; formación no convierte RT en ingeniero, gestor logístico, custodio ni titular por mera práctica. Práctica lógica en holocubierta compartida con tiempo, recurso, mentor, cobertura origen, resultados evaluados; no XP/licencia/ascenso automático. Se mantiene fixture TAC-02 16×4h=64h actividad/42 días, 3 sesiones,13,5h sala,72h participante con tránsito y15h instructor; no añadir horas por bloque, módulo integrado en programación futura TAC-05/06. No agenda acreditada. Uniforme Operaciones mostaza #BF952F/negro #242424, protección por tarea y QA futuro, no nuevo activo. 

| Concepto | Ratificado TAC-02 | Propuesta TAC-03 |
|---|---:|---:|
| Titulares TÁCTICA ya en 48 puente | 6 | 6 |
| RT SG 5×8 | 9 | 9 |
| Jefe TC agenda | 1 | 1 |
| **Táctica** | **16** | **16** |
| Incremento neto TAC-03 | — | **0** |
| **Unión parcial Enterprise** | **1047** | **1047** |

Seguridad484 intacta, rangos mínimos T15/TC1; seis BR-Tn-04 conservadas. Sin nuevas identidades, inventario, plaza o contrato. CSV individualizado obligatorio de 18 campos TAC-07, conciliación con catálogos existentes y seis filas compartidas exactas; sin modificar web. 

## 8. Dictamen solicitado y pendientes

Solicitar ratificación A0 +0 y reparto de responsabilidades profesional/técnico/logístico/custodia, no certificar disponibilidad real. Medir carga, concurrencia, trayecto, pausa, relevo frontera, licencias, capacidad instalada y validación técnica/recursos; TAC-04 solo tras autorización, TAC-05 medios/formación/instalaciones y TAC-06 auditoría integrada de plantilla. Integración Core/HOST/UE/S09/S02/S12/S15/S18/F04/F11/S14 y QA no ejecutadas; sin modificación otros sistemas, PR, SEG ni catálogos. 


### Ratificación conjunta TAC-03, TAC-04 y TAC-05 — 12/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7657020351). **TAC-03, TAC-04 y TAC-05 RATIFICADAS Y CERRADAS EN DISEÑO, sin subsanaciones obligatorias; TAC-01/02 intactas.** A0 +0 exclusivamente en cada bloque; 16 Táctica (6 R ya en puente,9 RT SG,1 jefe TC), **1047 plazas únicas parciales ratificadas**, Seguridad484 y puente48 intactos. TAC-03: disponibilidad profesional, recursos, competencias y aceptación técnica diferenciadas; 392h apoyo/42 días, sustituidas por TAC-04. TAC-04: autonomía profesional, alertas, misiones, autoridad y conocimiento, S09/Core y PED independiente; DEC-0021 vinculante: identificación/análisis inmediato completo de contactos ordinarios detectables, incertidumbre de intención no justifica degradación artificial. 518h apoyo integrado/42 días; 72/126 guardias con déficit aritmético en hipótesis de ausencia titular y doble apoyo, no frecuencia observada. TAC-05: formación lógica S14/F11, matriz de preparación, medios, uniforme mostaza y PIP real; Centro Táctico de Control apoyo compartido A/L, sin segundo mando ni plaza permanente; envolvente histórica 5,71×11,69×3,95m, no activo, ubicación o aforo acreditado. Fixture 16×4h/42 días: tres sesiones mínimo teórico 13,5h sala/15h instructor; nueve sesiones testigo conservador comprobado 40,5h sala/45h instructor,72h agenda participante, no sumar ni afirmar agenda aprobada. Déficits 238min agregado con pérdida de RT en sesión R Beta y 1h05 jefatura con formación propia y mentoría adicional. No se aprueban ayudante, instructor dedicado ni otras alternativas de incremento. 14/15/15 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. CI documental PASS de los tres HEAD auditados: [TAC-03](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48999222620), [TAC-04](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49000082452), [TAC-05](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49006816146). TAC-06 pendiente autorización específica, profundidad recomendada MUY ALTA; integrar carga, formación, pausas, fronteras, relevos, ausencias, interinidad y alternativas reproducibles. TAC-07 conserva CSV de18 campos y conciliación seis BR compartidas. Esta resolución prevalece sobre estados históricos de propuesta o aceptación para continuar; se preservan las evidencias originales. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni otros sistemas/portal.
