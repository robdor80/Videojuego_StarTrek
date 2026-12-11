# S05 — SEG-01: Organización, autoridad y jefatura del Departamento de Seguridad

**11/12/2026 | Profundidad MUY ALTA | Entrega documental para evaluación y ratificación de Control Maestro General.** [Orden SEG-01](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7634121960), [hoja de ruta vinculante SEG-01–08](./HOJA_RUTA_SEGURIDAD_SEG01_SEG08.md), base d6e18213691d9f9f8eeb70ca5c0ffaf694d9a1c9. PR #274 rama madre consultada (b3b09d3f7d8c373e027afd05a6b201293c4f810f); publicación exclusiva #288. Ingeniería, GDO y puente cerrados en diseño con auditorías complementarias ratificadas; no reabrirlos. **Solo SEG-01; SEG-02–08 pendientes de autorización.**

## 1. Resolución de partida y propuesta

| Decisión | Estado y efecto |
|---|---|
| Titular inicial | **Comandante Charles Brixon**, Jefe de Seguridad y Segundo Oficial institucional, tercero después de Riker y Data. Nombre, rango personal y existencia de retrato definidos expresamente por propietario y registrados en hoja de ruta. No inventar edad, especie, biografía, personalidad, identidad técnica, archivo de retrato ni cualificaciones efectivamente acreditadas. Designación narrativa para entrada efectiva en servicio, sujeta a mecanismos de nombramiento y habilitación. |
| Departamento | Seguridad, división Operaciones, dependencia orgánica del Jefe de Ingeniería/jefe divisional, que responde al Capitán. |
| Rango mínimo general | **Comandante propuesto**, preferencia expresa registrada por Maestro, pendiente de ratificación. El grado personal de Brixon sí está decidido; no equiparar ambas resoluciones. |
| Segundo Oficial | Vínculo por cargo ya aprobado: chief_security_officer → second_officer si habilitado, apto y disponible. No una segunda persona ni otra consola. |
| TÁCTICA 04/08 | Seis titulares rotatorios ya dentro de los 48 del puente, adscripción Táctica, mínimo teniente, cualificación Táctica y Seguridad. No sumar a Seguridad ni convertirlos en jefe o segundo oficial. |
| Dotación propuesta SEG-01 | **+1 plaza dedicada de jefatura SG/agenda propia**, Brixon, fuera 3×3. Base parcial ratificada 553; propuesta 554. No ayudante ni adjunto nuevo sin evidencia. |
| Uniforme | Operaciones mostaza #BF952F, negro común #242424; tres PIP dorados de comandante. Equipo de protección por actividad, activos pendientes de QA. No uniforme granate por sucesión. |

Referencias: [orden departamental](./ORDEN_DESARROLLO_DEPARTAMENTOS_OPERACIONES_2026-12-11.md), [Jefe de Ingeniería](./CARGO_ESPECIAL_JEFE_INGENIERIA.md), [Primer Oficial §5 bis](./CARGO_ESPECIAL_PRIMER_OFICIAL.md), [acta puente](./CIERRE_DISENO_PUENTE_VALHALLA_2026-12-11.md), [TÁCTICA](./PUESTO_04_TACTICA.md), [política vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md), [dictamen Ingeniería](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7632581755). La web/portal y el retrato existente no son fuente autoritativa de estado runtime; se recuperará el activo original cuando corresponda, sin editarlo ni generar otro.

## 2. Misión, objetivos y límites profesionales

Seguridad protege personas, instalaciones, información y continuidad segura de la Enterprise; previene, detecta, evalúa y gestiona incidentes interiores de acuerdo con reglas de Flota, misión, autoridad, riesgo conocido y competencias reales. Priorizar protección, asistencia, resolución proporcional, dignidad, privacidad y revisión. Una discrepancia, error o conflicto social no equivale automáticamente a infracción; sospecha no equivale a culpabilidad. La nave funciona sin jugador: el personal mantiene agendas, observa hechos accesibles, recibe avisos, responde y registra resultados; no es omnisciente ni genera incidentes para rellenar pantalla.

| Familia funcional | Resultado esperado | Límite / expediente dueño |
|---|---|---|
| Seguridad interior, vigilancia y patrullas | Presencia justificada, atención al personal, rondas dinámicas, detección y respuesta a avisos | SEG-02: zonas funcionales, responsables de guardia y equipos por necesidad; no fijar aquí rutas ni plantillas |
| Identidad, accesos, protección | Comprobar autorización, gestionar incidencias, visitantes, escolta y protección de áreas | SEG-03: S18/Core decide permisos; S12 estado físico; no guardia en cada puerta ni vigilancia omnisciente |
| Incidentes, investigación, detención y custodia | Atención, registro de hechos y evidencia, investigación legítima, custodia, revisión y entrega | SEG-04: no condena ni castigo automático, privacidad y garantías; adjudicación competente pendiente |
| Intervención, emergencias y defensa interior | Coordinar respuesta ficticia, protección, evacuación, contención, continuidad y recuperación | SEG-05: autoridad MANDO, ING-02, Medicina y Táctica; no tácticas operativas reales de combate |
| Preparación, medios, instalaciones, apoyo | Competencia, disponibilidad, inspecciones, equipamiento, organización de trabajo | SEG-06: inventario único, espacios y cargas justificados; no nuevos medios ni ayudantes por simetría |
| Relevos y reservas | Continuidad por competencia, descanso, respuesta concurrente y recuperación | SEG-07: auditoría integral, calendario, escenarios y refuerzos netos |
| Consolidación | Censo único, mapa tareas y autoridad, interfaces y catálogo exportable para portal | SEG-08: ratificación final, no implementación |

Estas familias **no son subdepartamentos, mandos, consolas, salas ni plantillas aprobadas**. Los bloques posteriores decidirán agrupaciones y puestos según necesidades. Separar NPC persistentes, programados, realmente disponibles y actores materializados; no recortar por coste gráfico ni asignar sin función.

## 3. Organigrama y autoridades distintas

```text
Capitán institucional (Riker inicialmente)
 ├─ Primer Oficial (Data inicialmente, Mando): coordinación ejecutiva transversal
 ├─ Jefe de Ingeniería / jefe de Operaciones (comandante exacto)
 │   ├─ Ingeniería (jefatura dual, una persona)
 │   ├─ Gestión de Operaciones
 │   ├─ Jefe de Seguridad (Charles Brixon)
 │   │   └─ Dirección de guardia y funciones [desarrollo SEG-02–07]
 │   ├─ Táctica [posterior]
 │   └─ Comunicaciones [posterior]
 ├─ Ciencias [posterior]
 └─ Proyecto Especial Defiant [independiente de divisiones ordinarias]
     ├─ Comandante Defiant
     └─ Comandante Marines
```

Organigrama acotado a relaciones de SEG-01, no exhaustivo. Dependencia orgánica normal: Brixon informa al jefe de Operaciones, quien conserva supervisión y recursos divisionales, responde directamente al Capitán; XO no es intermediario obligatorio. Brixon puede informar al Capitán/XO o MANDO efectivo por incidente, delegación, urgencia o función institucional. No bloquear respuesta urgente esperando trámite jerárquico. Tres ayudantes divisionales ING-07 ya contados apoyan según agenda/competencia y permiso de información, no son secretaría de Seguridad ni operadores de guardia.

**Cadena institucional separada:** Capitán → Primer Oficial → Segundo Oficial (Brixon si habilitado) → sucesor designado y cualificado conforme F04. El puesto MANDO 01/08 dirige guardia operativa; OPS 02/08 es segundo de esa guardia. Ninguno equivale automáticamente a segundo oficial institucional. Jefe divisional y Brixon pueden tener mismo rango de comandante: prevalece cargo, ámbito y autoridad vigente. Si Brixon asume legítimamente mando institucional, el jefe divisional y todos los servicios obedecen su autoridad de nave aun cuando orgánicamente Seguridad dependa de Operaciones; al cesar, retorna relación ordinaria. No ascenso ni modificación de división.

Separar: (a) presencia/visita al puente, (b) toma temporal de MANDO por delegación válida, (c) asunción institucional por sucesión. Solo (c) habilita facultades reservadas al titular institucional, como autorizar despliegue Defiant según [PED](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md). Una orden de guardia no adquiere ese poder. Se preservan anuncios aprobados del Capitán y Primer Oficial; no crear nueva ceremonia de entrada para Segundo Oficial. Rango, voz, proximidad, uniforme o presencia no transmiten mando. Referencias [verificación y relevo](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md), [F04-P03](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md), [política puente](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json).

## 4. Ficha del cargo

| Campo | Especificación |
|---|---|
| Denominación | Jefe de Seguridad, chief_security_officer; Segundo Oficial, second_officer, función vinculada ya aprobada. Catálogo existente, no nuevo ID. |
| Titular inicial | Charles Brixon, comandante por decisión expresa. Una identidad persistente y una plaza departamental; no inventar character_id. |
| Rango ordinario | Comandante mínimo propuesto, superiores solo si nombramiento y jerarquía compatibles. Requiere ratificación expresa del propietario. |
| División / departamento | operations / security, no command por ejercer sucesión. |
| Requisitos profesionales propuestos | Dirección profesional de Seguridad; criterio de riesgo, liderazgo, planificación y continuidad; normativa Flota, privacidad y gestión de incidentes; competencia en coordinación de emergencias; cualificación vigente de mando de puente/nave y sucesión para ejercer Segundo Oficial; aptitud, destino y nombramiento válidos. |
| Evidencia | F11: resultados y observaciones autorizadas de servicio, evaluación favorable, experiencia pertinente en dirección y contingencias, cualificaciones registradas y vigentes. No años/XP/antigüedad arbitrarios; no otorgar permiso por curso sin evaluación. |
| Nombramiento | Autoridad de nombramiento competente por F04/F11; propuesta/consulta del jefe divisional y XO según reglas. Verificar identidad, vigencia, requisitos, asignación, alcance, relevo y revocación del saliente. No crear facultad unilateral nueva. |
| Régimen | SG/agenda propia; no plaza 3×3, horario ilustrativo diurno flexible, descansos reales; no presencia/alerta permanente. |
| Mando ordinario | Dirige personal y servicios propios, asigna prioridades dentro de órdenes/recursos legítimos, informa a jefe divisional, solicita apoyo. No mando orgánico Táctica/Marines/Medicina. |
| Suplencia profesional | Interinidad explícita por TC mínimo propuesto, cualificación de dirección Seguridad, experiencia/evaluación F11, aptitud y disponibilidad, origen cubierto; no ascenso automático. |
| Suplencia institucional | Vínculo al titular legítimo del cargo y requisitos de mando. Delegación administrativa o dirección de guardia no convierte al sustituto en segundo oficial. Si se produce nombramiento/interinidad formal del cargo y cumple requisitos, evaluar vínculo conforme a política vigente, sin dos titulares efectivos; en otro caso sucesor designado F04. |
| Remoción / baja | Cese, traslado, pérdida de cualificación, incapacidad o ausencia con causa real; validar revocación, delegación, cobertura y continuidad de casos, bienes y registros. No borrar historial. |

Comparativa de grado: TC mínimo sería coherente para responsable operativo experimentado y podría dirigir legítimamente comandantes en sucesión; autoridad prevalece sobre rango. La amplitud del departamento, su criticidad interior y responsabilidad institucional de tercero justifican **comandante mínimo** como opción preferida. No exigir capitán para jefatura, que desdibujaría cargo/carrera. No reducir exigencia de cualificación por rango superior. Requisitos del jefe no se trasladan universalmente a patrulleros ni a TÁCTICA; habilitación táctica adicional solo si cubre realmente esa consola. [Catálogo cargos](../../../mundo/lore/federation/starfleet/positions/positions.json), [divisiones](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json), [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [evidencias F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json).

## 5. Matriz de competencias, decisiones y límites

| Situación | Decide/autoriza en su ámbito | Ejecuta/coordina | Límite, escalado o evidencia |
|---|---|---|---|
| Distribución ordinaria de servicio Seguridad | Jefe o responsable delegado de guardia | Personal asignado | Aptitud, habilitación, descanso y cobertura real; no doble destino |
| Cambio permanente de destino/rango | Autoridad F04/F11 competente | Jefe propone, personal tramita | No ascenso/degradación arbitrarios |
| Solicitud de protección adicional | Jefe o guardia según urgencia y recursos | Seguridad disponible | Si compromete misión/otros servicios, elevar a MANDO y jefe divisional |
| Denegación de acceso | S18/Core evalúa identidad y política vigente | Seguridad atiende, S12 presenta estado físico | No abrir por orden verbal falsa; no revelar presencia privada |
| Permiso temporal/escorta | Autoridad con facultad real de conceder el permiso | Seguridad facilita cumplimiento | Ámbito, caducidad, revocación y sujeto verificados; no poder universal por rango |
| Conflicto interpersonal | Responsable atiende riesgo y hechos; autoridad competente resuelve | Seguridad interviene si necesidad real | S06 relaciones, S16 vida a bordo; no convertir discusión en delito |
| Investigación o custodia | Autoridad competente conforme reglas de Flota/SEG-04 | Personal habilitado | Separar hechos, sospecha, decisión y resultado; no sanción automática |
| Urgencia médica | Medicina determina tratamiento/aptitud | Seguridad protege y apoya traslado | No diagnóstico, alta ni acceso indiscriminado a expediente médico |
| Avería, fuego, pérdida de atmósfera | Ingeniería/ING-02 dirección técnica; MANDO prioridades globales | Seguridad protege, coordina personas y accesos | No desbloquear barrera física insegura ni dirigir reparación |
| Actividad megahangar/transportador | GDO logística; Control de vuelo Mando; S18 permisos | Seguridad protege y verifica acceso en su competencia | No maniobrar nave, operar transportador, mover inventario por mera jefatura |
| Armamento/escudos/amenaza externa | MANDO órdenes; TÁCTICA ejecución autorizada | Seguridad informa y responde interiormente | No permiso de empleo de armamento por cargo, no duplicar operador |
| Defensa interior y apoyo Marine | MANDO legítimo coordina, autoridades profesionales propias | Seguridad, Táctica, ING-02, Medicina y Marines presentes según orden | Marines no son plantilla ordinaria ni bajo mando orgánico de Seguridad |
| Despliegue Defiant | Exclusivamente mando institucional efectivo | PED ejecuta misión autorizada | Brixon solo si ha asumido legítimamente ese mando, no por segundo oficial o guardia |
| Relevo de autoridad | Emisor competente y receptor habilitado con transferencia efectiva | Titulares implicados | Registrar alcance, vigencia, evidencia, estado y cese; sin doble mando |
| Revisión de informe/registro | Autoridad con acceso y finalidad válidos | Personal autorizado | S18 controla acceso, Core preserva hechos y trazabilidad; IA no inventa evidencia |

## 6. Dimensionamiento limitado de SEG-01

| Alternativa | Neto | Evaluación |
|---|---:|---|
| S0 acumular cargo en TÁCTICA rotatoria o jefe divisional | 0 | No recomendado: ambas agendas tienen funciones propias; estación crítica no puede abandonarse para despacho/incidente; jefatura divisional dual ya tiene responsabilidades. No aporta cobertura |
| S1 jefe dedicado, responsable de guardia e interinidad a dimensionar en SEG-02/07 | **+1** | Recomendado: una persona singular para función institucional y profesional; deja dimensionamiento de dirección de guardia y suplencia a evidencia posterior. No proclama suficiencia |
| S2 jefe y segundo jefe permanente exclusivo | +2 | Posible si interinidades prolongadas/carga de planificación y dirección lo justifican; un único adjunto no garantiza 24/7, descanso, doble baja; diferir |
| S3 ayudantes administrativos | +n | No justificado aún; evaluar carga real y apoyo de ING-07 en SEG-06 |

Condición de funcionamiento del diseño final: responsable de guardia de Seguridad 24/7 apto y habilitado en cada franja, capacidad de sustitución profesional real, candidato de interinidad con alcance suficiente sin desguarnecer origen. No basta alguien «localizable». SEG-02 estudia dirección de guardia, atención y coordinación, candidatos, horarios y cobertura. SEG-06 evalúa apoyo de jefatura; SEG-07 prueba sustitución, simultaneidad y reservas. Si hay carencia, incrementar por necesidad sin techo autoral. No usar RO/RL, RM/RC, RB o reservas ya contabilizadas para fingir Seguridad.

**Censo:** 48 puente +342 ING fuera +145 GDO fuera +18 reserva Mando = 553 ratificados. SEG-01 propone +1 Brixon = **554 parcial condicionado**. Seguridad identificada 1 jefe propuesto SG/agenda, no seis TÁCTICA ni segundo oficial extra. ING348, GDO151 intactos. Seis ingenieros, seis OPS y seis TÁCTICA ya dentro de 48; reservas RM/RC, RO/RL y RB ya incluidas en sus respectivos servicios. No sumar Riker, Data u otros cargos institucionales sin conciliación de plantilla única. No contar prestados, actores UE o sustituciones como nuevos efectivos. Brixon se incorpora al censo solo con dictamen; no fijar plantilla total.

## 7. Continuidad departamental y sucesión

- Responsable de guardia designado dirige el servicio en su ámbito bajo órdenes válidas; el jefe fija política/prioridades, no absorbe cada caso. Si jefe trabaja en despacho, inspección o reunión, conserva responsabilidad institucional y decide según agenda. Si descansa, come, se forma, está de misión o de baja, su disponibilidad procede del estado real, no alerta permanente.
- Si Brixon asume MANDO temporal o mando institucional, transferir dirección profesional necesaria al responsable habilitado o interino, según alcance/duración. Registrar origen, receptor, estado de incidentes, recursos, órdenes, límites, inicio y cese. No supervisar dos actuaciones presenciales incompatibles.
- Ante incapacidad súbita de superiores, la sucesión no se supedita a una entrega imposible: activar responsable de guardia previamente legítimo, verificar disponibilidad, escalar carencia al mando competente si no hay. No inventar delegado ni abandonar casos ficticiamente.
- Ausencia breve: responsable mantiene autoridad ordinaria ya delegada. Ausencia prolongada: interinidad formal por autoridad competente y continuidad de gestión; no renovar cobertura breve indefinidamente. Si jefe no apto, segundo oficial no efectivo, sucesor designado F04. Interino administrativo no hereda mando de nave.
- Retorno: relevo formal, revocar delegaciones vencidas, conservar decisiones y revisar casos pendientes. Si falla computadora/comunicación, aplicar evidencia de órdenes válidas y contingencia autorizada, registrar causa y reconciliar al recuperar conexión.

Ensayo preliminar de agenda, **no auditoría SEG-07**: supuesto SG 5×8 flexible, ejemplo D1 lunes, jefe Alpha 08–16 L–V, descanso S/D; 42 días=30 jornadas/240 h nominales, 12 días sin trabajo. Dirección de guardia 24/7 demanda 126 guardias/1008 h; aun si jefe dedicara todas sus 240 h a cobertura, faltarían 768 h y quedaría sin tiempo de jefatura. No contar 240 h como reserva. Proponer solución de guardia en SEG-02, auditar en SEG-07. Pausas, formación, vacaciones, atención médica, desplazamiento y transferencia reducen disponibilidad. Ejemplos de duración para escenarios (no SLA): pausa 10/20/5 min, preparación/entrega 5+5 min, tránsito 5–15 min según ruta supuesta; verificar geometría y tiempos después. No aceptar hueco de cobertura como objetivo.

## 8. Actividad autónoma del NPC y comportamiento profesional

Agenda ilustrativa, no horarios definitivos ni escenas rígidas:

| Contexto | Actividad y evidencia de finalización |
|---|---|
| Inicio de jornada | Revisar relevo previo, incidentes, personal/aptitud, órdenes, permisos y medios conocidos; confirmar prioridades. |
| Despacho | Evaluar planificación, solicitudes, informes, formación, revisiones y decisiones pendientes; resultado trazable, no papeles decorativos. |
| Inspección | Acudir a dependencias según agenda y acceso legítimo, comprobar evidencia real, solicitar corrección si procede. |
| Reunión con jefe divisional/XO | Informar estado, riesgos, alternativas y recursos; registrar decisión, ámbito y seguimiento. |
| Incidente | Recibir informe autenticado, evaluar evidencia y riesgo, ordenar o delegar dentro de competencia, comprobar respuesta/resultado; no conocer hechos no observados. |
| Toma de mando | Trasladarse y asumir por relevo legítimo; dirección de Seguridad delegada o interinidad, pendientes conservados. |
| Final | Entregar prioridades, casos abiertos, decisiones y medios al responsable competente; revisar agenda siguiente. |
| Vida privada | Comidas, descanso, relaciones, ocio y formación compatibles con servicio; no forzar trabajo perpetuo. |

Ciclo NPC: observar aviso/estado conocido → evaluar urgencia y competencia → elegir tarea/orden válida → comprobar identidad, autorización, disponibilidad, ruta y medios → ejecutar/delegar → verificar estado real → informar y persistir → replanificar/descansar. S05 configura tareas y agendas, S06 relaciones, S16 vida a bordo; CoreRPG conserva estado y efectos. Interacciones con jugador: informe, entrevista profesional, consulta, evaluación, orden legítima o discrepancia; misma comprobación de facultades y consecuencias para NPC/jugador. No inventar personalidad de Brixon ni imponer guion fijo.

## 9. Interfaces y reutilización comprobada

S18: consultados [CONTROL S18](../S18_Identidad_Accesos/CONTROL.md), [diseño](../../gameplay/access_control/S18_IDENTIDAD_CONTROL_ACCESOS_DISENO_v1.md), [contrato acceso](../../gameplay/access_control/s18_access_decision_contract_v0.1.json), [estado](../../gameplay/access_control/s18_status_v0.1.json). Alcance DEC-0024 aprobado; propuesta técnica documentada, runtime autenticado **no implementado según status consultado**. Contrato distingue sujeto autenticado, recurso, política/revisión, contexto, tiempo y evidencia; ALLOW/DENY/REQUEST_VISIT/STEP_UP_AUTH/NOT_AVAILABLE y resultado físico separado. No crear motor de permisos Seguridad: identidad de actor real, derecho vigente y alcance; regla de emergencia requiere incidente y autoridad; denegación no revela presencia privada; revocación y revalidación; fallo físico no es fallo de identidad. Seguridad gestiona casos e intervenciones profesionales, S18 valida permiso, S12 mecanismo y tránsito. Voz/IA propone intención, nunca concede acceso. Rango superior no abre automáticamente camarotes.

| Dominio | Dueño / frontera |
|---|---|
| CoreRPG | Identidad, autoridad, permisos, agenda, aptitud, ubicación, hechos, decisiones, consecuencias, inventario, persistencia. Sin duplicación ni API nueva. |
| Star Trek/S05/F04/F05/F11 | Política específica de Valhalla, destinos, competencias, guardias, órdenes, nombramientos, evaluación. Reutilizar [contrato guardias](../../gameplay/duty_system/shipboard_watch_generation_contract_v0.1.json) (relief_pool/on_call_pool, vacantes, fatiga), [F04-P03](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md). |
| S18 / S12 / S02 | Permisos e identidad, tránsito/puertas físicas, interacción LCARS; no confundir autorización y apertura real. |
| S15 | [Objetos únicos](../../gameplay/inventory/persistent_unique_object_contract.json), custodia y transferencia, sin generar equipo/evidencia duplicados. |
| S06 / S16 / S07 | Relaciones, vida y misiones; hechos y memoria persistentes, no criminalización automática. |
| Ingeniería / GDO / Medicina | Protección y coordinación de accesos/urgencia sin duplicar operaciones, recursos, reparación o atención clínica. |
| Táctica / Mando / PED | Seis TÁCTICA existentes, control defensa y órdenes; reserva propia de Táctica posterior, vuelo Mando, Marines separados. |
| HOST / UE | Integración y representación de actividad y actores por relevancia/continuidad, navegación, animaciones, audio; no decidir permiso ni efecto. |

TÁCTICA: mantener cobertura permanente, no liberar origen crítico. Brixon solo cubre la consola si tiene requisitos completos, disponibilidad y asignación válida; otro titular real se releva, no nueva consola. Si requiere pasar de TÁCTICA a mando institucional, primero protección efectiva de la estación o contingencia legítima. Sensores → Táctica es suplencia técnica breve condicionada a habilitación/permiso/origen liberable, no titular pleno. En SEG-07 documentar interfaz; en expediente posterior Táctica dimensionar reservas por necesidad, protección equivalente a otras estaciones críticas, sin duplicar Seguridad ni exigir licencia universal. No usar Brixon como reserva rutinaria de TÁCTICA.

## 10. Criterios de aceptación y cuestiones pendientes

[Anexo de escenarios y oráculos](./SEG-01_ANEXO_AUTORIDAD_CONTINUIDAD.md) prueba consistencia documental de autoridad y cobertura, no runtime. Requisitos futuros: cargo único de Brixon y vínculo segundo oficial sin duplicar; rechazo de mando por rango/presencia; aceptación sucesión legítima y cobertura departamental; rechazo de privilegio por uniforme/voz; interinidad sin salto institucional automático; autoridad limitada y revocación; no doble uso de TÁCTICA, Marines, reservas; S18 separación autorización/física; persistencia, agenda y descanso; evidencias F11 y permisos reales; pruebas CoreRPG/HOST/UE posteriores.

Pendientes de dictamen SEG-01: **rango mínimo comandante**, +1 plaza y régimen, mínimo TC para interinidad profesional, matriz de competencias y requisitos de acceso propuestos. Pendientes de bloques siguientes: SEG-02 guardia/patrullas y atención; SEG-03 acceso/protección; SEG-04 incidentes/investigación/detención/custodia; SEG-05 intervención/emergencia; SEG-06 medios/instalaciones/formación/apoyo; SEG-07 auditoría 42 días y reservas; SEG-08 conciliación y cierre. No certificar suficiencia, inventar ID/activo/biografía, diseñar geometría, ni implementar. Solicitar evaluación y ratificación; **SEG-02 no iniciado**. Sin Codex/MSI, workflows, contratos, runtime, CoreRPG, fusión ni modificación #274.


### Ratificación del propietario y autorización siguiente — 11/12/2026
El propietario en conversación S05 aprueba expresamente SEG-01 y da luz verde a SEG-02. Se ratifican comandante mínimo general, Brixon comandante Jefe Seguridad/Segundo Oficial, +1 plaza SG/agenda dedicada, mínimo TC para interinidad profesional y matriz de autoridad/requisitos de SEG-01. **SEG-01 CERRADO EN DISEÑO por autorización expresa**, 1 efectivo Seguridad, unión parcial 554; no certificación de runtime. La anterior anotación de espera queda superada. [SEG-02](./SEG-02_SEGURIDAD_INTERIOR_PATRULLAS_VIGILANCIA.md) entregado para evaluación; sin iniciar SEG-03.
