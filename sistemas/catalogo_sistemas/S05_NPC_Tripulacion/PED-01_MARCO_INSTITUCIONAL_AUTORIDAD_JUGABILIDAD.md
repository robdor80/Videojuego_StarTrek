# S05 — PED-01: marco institucional, autoridad, organización y jugabilidad de Defiant e Infantería Estelar

**14/12/2026 | Profundidad MUY ALTA | Entrega para dictamen.** Autorización expresa del propietario: adoptar Infantería Estelar y desarrollar ambos componentes. [Orden de planificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7681151658), [cierre COM-07](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7675500809), base `864f0e883b59ded7bb54f0becc95d0f732d24b37`. [Hoja de ruta vigente](./HOJA_RUTA_PROYECTO_ESPECIAL_DEFIANT_MARINES.md), [anexo de autoridad, interfaces y casos](./PED-01_ANEXO_AUTORIDAD_INTERFACES_Y_CASOS.md). **No iniciar DEF-01 ni fases siguientes hasta dictamen independiente y autorización.** Censo ordinario1056 ratificado e intacto; dos cargos de comandante expresamente previstos, sin fijar efectivos de los componentes ni exportar plazas todavía.

## 1. Nomenclatura, fuentes y precedencia

El Proyecto Especial Defiant (PED, etiqueta documental) reúne dos componentes hermanos: Defiant e Infantería Estelar. **Denominación oficial: Infantería Estelar.** «Cuerpo de Infantería Estelar» es una expresión descriptiva, no un nombre oficial distinto. «Infantería» es la abreviación cotidiana. **«Hijos de Odín» es exclusivamente un apodo informal, no una denominación oficial ni un nombre formal de destacamento.** Nace como homenaje al Proyecto Valhalla, proyecto de renacimiento de la Enterprise-D, y es de uso común entre su tripulación y también conocido y empleado por otros miembros de la Flota Estelar. No implica pertenencia religiosa, título, escalón de mando, nueva unidad, identidad, credencial o autorización. En órdenes, nombramientos, expedientes, organigramas, catálogos CSV y nomenclatura institucional usar Infantería Estelar; en diálogos informales y referencias sociales pertinentes puede aparecer «Hijos de Odín», sin imponerlo a todos los NPC ni convertirlo en tratamiento reglamentario. Esta decisión expresa del propietario de 14/12/2026 prevalece sobre la denominación formal histórica de DEC-0017 y sobre la propuesta de PED-01 de conservarla como nombre propio oficial del destacamento. Se preserva la evidencia histórica, no su vigencia en esa materia. Los antiguos términos Marines y MAR-01–03 se reconocen como equivalentes históricos a Infantería Estelar e INF-01–03; no generar colectivos o identidades nuevos. No afirmar canonicidad televisiva. El nombre USS/NCC definitivo de la Defiant, si procede, no se inventa.

| Fuente contrastada | Decisión reutilizada / límite |
|---|---|
| [DEC-0017–0019](../../../proyecto/docs/decisions/valhalla_proyecto_defiant_hijos_de_odin_doctrina_2387.md) | Identidad histórica, origen del apodo Hijos de Odín, separación naval/infantería, capacidad militar de ficción bajo autoridad; no generalizar doctrina a empleo automático. Prevalecen decisiones posteriores de separación física y orgánica y la aclaración autoral de 14/12/2026 sobre el carácter no oficial del apodo. |
| [Antecedentes autorales](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md), [distribución D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | Dos comandantes de rango comandante, dependencia directa, recinto exclusivo bajo deflector, no megahangar; separación de componentes, cinemáticas. |
| [Capitán](./CARGO_ESPECIAL_CAPITAN.md), [Primer Oficial](./CARGO_ESPECIAL_PRIMER_OFICIAL.md), [sucesión](../../../mundo/lore/federation/starfleet/command_structure/succession_rules.json), [autoridad operativa](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json) | Cargo, rango, aptitud y autoridad separados. Riker titular inicial aprobado en lore; Data primer oficial; no confundir guardia MANDO/OPS con sucesión efectiva. |
| [Órdenes](../../gameplay/orders/starship_order_contract.json), [delegación](../../gameplay/chain_of_command/command_decision_delegation_state_v0.1.json), [misión emergente](../../gameplay/missions/emergent_mission_from_world_state_contract.json) | Propuesta, autorización, asignación, ejecución y consecuencia causal; no nuevo permiso, plantilla no crea hecho, orden no equivale a resultado. |
| [Reglas de autoridad de conflicto](../../gameplay/conflict/war_authority_rules_of_engagement_contract_v0.1.json), F04/F05, S09, LEG/S22 | Límites profesionales, normativos y externos; no aumentar alcance de mandato por rango ni declarar guerra por capacidad. Reutilización conceptual, no certificar implementación. |
| [Subespacio](../../gameplay/communications/subspace_communication_contract.json), [registro](../../gameplay/ship_operations/operational_event_log/operational_event_contract.json), [cierre COM](./COM-07_CONSOLIDACION_CIERRE_COMUNICACIONES.md), S18 | Recepción efectiva, visibilidad, continuidad automática; sala no sustituye COM ni tiene verdad omnisciente. |
| [Evidencia F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json), S14/S15/S12, [vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md), [norma suficiencia](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [catálogos](./CATALOGOS_PLAZAS_WEB_CONTROL.md) | Carrera, formación, medios, evidencia individual, agenda, recursos y CSV futuro. No inventar habilitaciones, assets, dotaciones, permisos o rangos personales. |

CoreRPG único autoritativo en identidades, localización, estado, tiempo, orden, mandato, agenda, conocimiento, recursos y resultados; HOST/UE representan, S05 define personal y organización. UD-03.06 I2/I3 se referencia para futura conciliación de conducta y misiones, sin declarar integración. No modificar modelos, código, Lore, contratos, otros sistemas ni portal. Los antecedentes conservan textos históricos y la ruta original de hoja de ruta.

## 2. Organización institucional

```text
Titular efectivo del mando institucional de Enterprise
 ├─ Proyecto Especial Defiant — agrupación documental, no cargo
 │   ├─ Comandante de la Defiant (comandante)
 │   │   ├─ Mando
 │   │   ├─ CONN
 │   │   ├─ Planificación y Control de Misiones (incluye sala en Enterprise)
 │   │   ├─ Ingeniería
 │   │   ├─ Táctica
 │   │   └─ Comunicaciones
 │   └─ Comandante de Infantería Estelar (comandante)
 │       ├─ Mando
 │       ├─ Planificación de Operaciones
 │       ├─ Combate e Intervención
 │       ├─ Reconocimiento e Inteligencia
 │       ├─ Armamento y Equipamiento Táctico
 │       └─ Formación y Entrenamiento
 └─ Estructura ordinaria de Enterprise (sin modificación)
```

Ambos comandantes dependen directamente del CO efectivo de Enterprise, no existe jefe PED adicional, cuarta división ni subordinación orgánica automática entre ellos. Primer Oficial mantiene funciones institucionales transversales según sus atribuciones y coordina cuando se autoriza; no adquiere potestad de despliegue por su cargo. Seguridad mantiene servicio y defensa interior ordinarios; Infantería no se adscribe a Seguridad. Planificación y Control de Misiones de Defiant incluye su sala en Enterprise y eventual función embarcada; no contar misma persona en ambas localizaciones. La sala no es tercer componente ni un departamento adicional. La Defiant tiene tripulación naval propia, los miembros de Infantería no pilotan ni ocupan puestos navales por pertenecer a su unidad; ningún actor puede integrar dos dotaciones simultáneas. Funciones de sensores, apoyo médico y servicios auxiliares se estudiarán en DEF-01/03 dentro de perfiles y apoyos autorizados; no abrir séptimo departamento por simetría. Organización de Infantería se concretará en INF-01/02/03 como estructura ficticia de juego, sin trasladar manuales militares reales.

| Componente | Cometidos de sus seis departamentos (alcance, no plazas) |
|---|---|
| Defiant | Mando: dirección y continuidad; CONN: navegación autónoma; Planificación y Control de Misiones: preparación, seguimiento, informes; Ingeniería: disponibilidad y mantenimiento; Táctica: sistemas de juego y asesoramiento; Comunicaciones: enlaces automáticos y excepciones pertinentes. |
| Infantería Estelar | Mando: dirección y responsabilidad; Planificación de Operaciones: propuestas, coordinación y agenda; Combate e Intervención: resolución abstracta de tareas autorizadas; Reconocimiento e Inteligencia: información de misión conocida; Armamento y Equipamiento Táctico: recursos ficticios y custodia; Formación y Entrenamiento: preparación S14/F11. |

No declarar jefes departamentales, rangos, puestos adicionales ni cifras por existencia de cada departamento; un perfil polivalente puede cubrir funciones compatibles si tiempo, mandato y competencia lo permiten, no dos puestos exclusivos simultáneos. Auditar funciones, no consolas o ratios de otras naves.

## 3. Fichas institucionales de comandantes

| Campo | Comandante de la Defiant | Comandante de Infantería Estelar |
|---|---|---|
| Titular | Por asignar | Por asignar |
| Rango requerido de diseño | Comandante (decisión autoral) | Comandante (decisión autoral; equivalencia/insignias pendientes) |
| Adscripción | PED, componente naval | PED, Infantería Estelar (apodo informal: Hijos de Odín) |
| Dependencia | CO institucional efectivo Enterprise | CO institucional efectivo Enterprise |
| Responsabilidad | Tripulación, preparación, nave y Sala de Control de Misiones, ejecución naval autorizada | Personal, preparación, disciplina en su ámbito, ejecución autorizada de misiones de Infantería |
| Competencias objetivo | Mando naval, familiarización Defiant, decisiones profesionales, coordinación y evaluación | Dirección de unidad, cualificación profesional, coordinación, juicio normativo y evaluación |
| Régimen | Agenda propia/mission duty por concretar DEF-01/03, no guardia Enterprise | Agenda propia/mission duty por concretar INF-01/02/03, no guardia Enterprise |
| Sustitución | Candidato cualificado, disponible, apto y designado según reglas de unidad/orden | Candidato cualificado, disponible, apto y designado según reglas de unidad/orden |
| Vestuario | Paquete específico UE5 naval indicado, activo sin inspección | Paquete específico UE5 Infantería indicado, activo sin inspección |
| Identidad y cargo técnico | Nombre, retrato, historial, ID y nombramiento efectivos pendientes | Nombre, retrato, historial, ID y nombramiento efectivos pendientes |

La ficha no acredita titular real, grado personal ni nombramiento; no inventar ID, insignias, equivalencia de escalafón o cargo de otro catálogo. Competencia y designación no equivalen a rango. Si ausencia/incapacidad, preservar funciones legítimas y elevar al CO para sustitución; el interino no adquiere autoridad del CO Enterprise, no aumentar rango permanente. DEF-01/INF-01 concretarán sustitutos por perfil; no reservar automáticamente un segundo comandante. No inferir doble ubicación: comandante naval embarcado dirige por enlace si viable, responsable local de sala actúa dentro de mandato; función de sala y candidato por determinar DEF-02.

## 4. Autoridad, orden y autonomía

Regla especial estricta: **solo el titular efectivo del mando institucional de Enterprise autoriza despliegue de Defiant y asigna o cambia sus misiones reservadas**. En normalidad capitán titular; si impedido, sucesor legítimo conforme F04, nombramiento/aptitud/disponibilidad y asunción efectiva. No basta ser Data, Brixon, MANDO, OPS o comandante PED. Delegación ordinaria permite ejecución y preparación dentro de alcance, no transferir esa reserva por una delegación genérica. Mandato específico y restricciones sobreviven relevo según reglas, se revalidan vigencia y autoridad; nuevo CO puede revisar/revocar según derecho aplicable. La sala transmite/proyecta y confirma recepción, no emite orden reservada por cargo. El jugador no obtiene autoridad por visitar recinto, escuchar audio o controlar cámara.

Distinguir decisiones reservadas de ejecución profesional. CO autoriza objetivo, alcance, límites, medios y decisión de despliegue; comandantes proponen, informan, aceptan mandato válido, organizan sus recursos y resuelven ejecución dentro de competencia. Durante tránsito naval el comandante Defiant conserva seguridad y funcionamiento de nave; Infantería mantiene responsabilidad sobre su personal; acciones conjuntas requieren mandato explícito de coordinación, no subordinación orgánica. Si conflicto de órdenes/recursos, conservar autoridad, alcance y restricciones, resolver por CO y dominios profesionales; no inventar permiso ni cumplir automáticamente orden inválida. El capitán no elimina límites externos o normativos por mando; LEG/S22 y competencias profesionales se preservan.

Propuesta de criterio para ratificación: ante contacto perdido o situación no prevista, **no crear una nueva misión ni ampliar mandato**. Continuidad de misión vigente si reglas, recursos y condiciones lo permiten; actuación profesional de seguridad/recuperación solo bajo atribuciones existentes, órdenes válidas y límites; si decisión reservada no accesible, registrar pendiente/limitación y gestionar contingencia legítima, no afirmar éxito ni inventar permiso de retorno, aborto o despliegue. PED-02 especificará resolución de casos con contratos existentes; no fijar automatismo universal de aborto/continuación ni nuevo protocolo técnico. Estado de comunicación real y orden recibida se separan de emisión, aceptación y ejecución. El registro conserva referencias y hechos, correcciones posteriores sin reescritura; F11 evaluación y S22 garantías por evidencia.

## 5. Experiencia de juego

El jugador juega **en Enterprise**, no como tripulante de Defiant o miembro de Infantería, ni cambia a un avatar remoto. Si su destino actual no es CO recibe solo información/decisiones que le correspondan; no puede ordenar despliegue por ser protagonista. Como CO legítimo dispone de propuestas e informes, elige objetivos/autorizaciones de su ámbito y recibe comunicaciones de voz de los NPC; no maneja pilotaje, armamento, equipo ni acciones individuales. Misiones emergen de estado real o mandato válido; ausencia del jugador no detiene la simulación. No campaña de acción paralela, minijuego, vídeo o cámara de operaciones exteriores, telemetría omnisciente ni victoria prefijada. Informes y mensajes según recepción efectiva, permiso, conocimiento, emisor real, pertinencia y causalidad; no dramatizar hechos falsos. Si enlace no disponible, conservar incertidumbre y estado autoritativo; al recuperar contacto presentar lo realmente conocido y permitido. No cortes artificiales ni espera obligatoria; seguimiento por voz y consulta autorizada posterior. DEF-02 concreta sala y flujos, PED-02 coordinación y consecuencias.

Dentro de Enterprise observar NPC persistentes en preparación, descanso, formación, tránsito, ocio, zonas y embarque, de acuerdo con agendas reales y acceso; visitar el recinto exclusivo de Defiant y observar su escala, sin asignar puesto jugable o permiso automático. Visita interior concreta pendiente de DEF-03 y arquitectura/S18. Ubicación casco secundario inferior, zona bulbo/deflector, no megahangar, referencia de eslora100–110m, geometría final por validar. Salida/regreso mediante cinemática; Core valida autorización, condición, personal, ubicación y resultado, UE reproduce, no segundo despliegue por repetir escena ni retorno por animación. Sin presencia simultánea Enterprise/Defiant/misión para misma persona. La Infantería no es obligatoria para salida naval; puede permanecer total/parcialmente en Enterprise, embarcar según orden, o colaborar en defensa cuando esté efectivamente presente y autorizada. S14/F11 entrenamiento simulado sin convertir efectos ficticios en hechos reales; medios, vestuario y zonas propios se dimensionarán después. No juego directo por el hecho de ver entrenamiento.

## 6. Censo y plan de dimensionamiento

Lectura de seis CSV ordinarios:66+348+151+484+22+9=1080 filas,24 compartidas exactas,1056 únicas. Censo ordinario ratificado intacto; PED fuera. **Dos titulares de mando previstos por decisión previa, uno por componente; delta confirmado de plazas ordinarias +0; no total PED ni total combinado todavía.** No sumar cargos de Riker/Data, Brixon, ayudantes divisionales, prestados, sala, embarcados o Infantería en dos categorías. Futuro CSV Defiant incluye naval y sala una sola vez; CSV Infantería Estelar independiente; claves únicas y referencias externas explícitas al CO, sin ID inventado; no exportar antes de dimensionar y ratificar. Comparar por ciclo alojada/desplegada, duración, relevos, personal en sala/embarcado, competencias, bajas, recuperación, mantenimiento, formación, descanso y recursos. No copiar 3×3/5×8 Enterprise ni predimensionar por canon. DEF-01 plantilla provisional naval, DEF-02 sala, DEF-03 disponibilidad y regímenes, INF-01–03 estructura y personal, PED-02 coordinación, PED-03 auditoría y dos CSV. No avanzar antes de dictamen.

## 7. Entrega y límites

[Anexo](./PED-01_ANEXO_AUTORIDAD_INTERFACES_Y_CASOS.md): matriz de autoridad y conocimiento, presencia/censo, decisiones reservadas, 26 casos de diseño y16 criterios futuros NOT_RUN. Comprobación documental del censo y fuentes, no pruebas runtime, ni cobertura, plantilla definitiva, activos/aforo, permisos, rangos de carrera o integración certificada. Pendientes: dictamen de PED-01, incluyendo la aclaración autoral sobre el apodo no oficial, y ratificar criterio de continuidad/contingencia, perfiles técnicos y sustitutos, sala, regímenes, arquitectura y medios, integración S05/Core/HOST/UE y demás sistemas. **PED-01 ENTREGADA para dictamen. DEF-01 no iniciada.** Sin Codex/MSI, runtime, contratos, workflows, portal, fusión ni otros sistemas.
