# S05 — NPC y tripulación · CONTROL

**Control operativo iniciado:** 10-12-2026. **Responsable del seguimiento:** conversación SISTEMAS (Control Maestro).  
**Conversación de desarrollo:** S05 — NPC y tripulación (apertura documental 10-12-2026).  
**Rama/PR del desarrollo:** `sistemas/s05-informe-apertura-20261210` (PR documental; pendiente de aprobación general).

## Situación verificable

| Dimensión | Estado | Evidencia / condición de actualización |
|---|---|---|
| Sistema catalogado y concepto | Aprobado conceptualmente | Ficha original enlazada más abajo. |
| Creación independiente | **Diseño del puente aprobado; definición funcional de puestos en curso** | No iniciado desarrollo funcional. |
| Creación terminada | **No acreditada por este control** | Entregables, pruebas pertinentes y aceptación documentada. |
| Integración CoreRPG | **Por acreditar** | Contratos, código consumidor, validación y PR/commit verificables. |
| Integración Star Trek | **Por acreditar** | Evidencia de uso funcional real en el juego, no solo diseño. |

## Referencias oficiales y trabajos previos

- [Informe completo de apertura y propuesta S05](./INFORME_APERTURA_2026-12-10.md).
- [Organización de turnos, guardias y Servicio General](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md): criterio organizativo aprobado por Control Maestro General según orden transmitida el 10/12/2026.
- [Dimensionamiento del puente y criticidad dinámica](./DOTACION_PUENTE_Y_CRITICIDAD.md): ocho puestos y 48 profesionales rotatorios aprobados definitivamente por propietario y Control Maestro General; capitán, primer oficial y consejero/a excluidos del conteo.
- [Contrato específico de Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json): diseño aprobado, no runtime.
- [Puesto 01 — MANDO](./PUESTO_01_MANDO.md): aprobado en diseño por Control Maestro General.
- [Puesto 02 — OPS](./PUESTO_02_OPS.md): **APROBADO en diseño**; mínimo teniente, cualificación OPS y mando temporal para titulares; relevo técnico temporal distinto de segundo al mando.
- [Puesto 03 — CONN](./PUESTO_03_CONN.md): **APROBADO EN DISEÑO**; funciones completas y requisitos aceptados; implementación pendiente.
- [Puesto 04 — TÁCTICA](./PUESTO_04_TACTICA.md): **APROBADA EN DISEÑO** por Control General, incluido relevo técnico SENSORES → TÁCTICA condicionado.
- [Puesto 05 — COMUNICACIONES](./PUESTO_05_COMUNICACIONES.md): **APROBADO EN DISEÑO**; mínimo alférez de Operaciones, cualificación Comunicaciones, CONN complementario no obligatorio para titular.
- [Puesto 06 — SENSORES](./PUESTO_06_SENSORES.md): **APROBADO EN DISEÑO**; mínimo alférez de Ciencias, cualificación real, DEC-0021 y relevo técnico CIENCIA condicionado.
- [Puesto 07 — CIENCIA](./PUESTO_07_CIENCIA.md): mínimo teniente y experiencia profesional aprobados por propietario; ficha remitida a dictamen general.

- [Ficha conceptual aprobada](../../../proyecto/docs/sistemas/FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md).
- [Catálogo y precedencia S01–S21](../../../proyecto/docs/sistemas/README.md).
- [Control Maestro de todos los sistemas](../CONTROL_MAESTRO.md).
- Dominio técnico existente potencialmente relacionado: [`sistemas/ai/npc_behavior/`](../../../sistemas/ai/npc_behavior/). Este enlace **no certifica** implementación ni integración; comprobar contenido antes de reutilizar.

## Alcance de creación

El trabajo de esta carpeta consistirá en desarrollar el sistema respetando su ficha aprobada, las decisiones del propietario y los límites CoreRPG / Star Trek / HOST / UE5. Código, configuraciones, contratos, datos y pruebas permanentes se añadirán aquí **solo cuando corresponda**. No duplicar sin necesidad implementaciones existentes.

## Registro cronológico de TODO el trabajo

**Obligatorio por cada intervención efectiva:** añadir una entrada en orden temporal con fecha, persona/conversación o agente, qué se hizo realmente, rutas/PR/commit, decisión o pruebas y asuntos pendientes. Las modificaciones de otros archivos del sistema deben actualizar este control en la misma PR.

| Fecha | Responsable | Trabajo realizado / decisión | Evidencia (archivo, PR, commit o prueba) | Resultado / pendientes |
|---|---|---|---|---|
| 10-12-2026 | Control Maestro SISTEMAS | Alta de la ficha operativa de seguimiento. No se modifica la funcionalidad del sistema. | Rama `sistemas/control-maestro-s01-s21-20261210` | Registro abierto; desarrollo e integraciones por verificar. |

| 10-12-2026 | Conversación S05 | Inventario y análisis de SISTEMAS, CoreRPG, HOST, F01–F15, P2 e INV-10; propuesta de seis etapas. Publicación documental solicitada por el propietario. | [Informe completo](./INFORME_APERTURA_2026-12-10.md) · commit `dad39bafc5baa5a9e743d0da16ff7df8579d6a78` | Pendiente de dictamen general; sin implementación, Codex ni nuevas pruebas. |

| 10-12-2026 | Propietario y conversación S05 | Acordar tres guardias de ocho horas, seis turnos transversales estables por nave y Servicio General complementario (Alpha/Beta/Gamma y agenda propia); dimensionamiento por puestos reales. | [Documento consolidado](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Pendiente de visto bueno general. Cuadrante exacto, descansos, refuerzos y dotaciones por dependencia pendientes. Sin implementación ni pruebas nuevas. |

| 10-12-2026 | Control Maestro General (orden transmitida por el propietario) | Aprobar el criterio organizativo y los seis servicios críticos de Valhalla; distinguir tres servicios inicialmente localizables. | [Organización general](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) | Dimensionar departamentos de uno en uno. |
| 10-12-2026 | Propietario y conversación S05 | Revisar puente: ocho puestos, comunicaciones a cargo de CONN, cuatro puestos de cobertura obligatoria, secuencia de sustituciones y criticidad contextual decidida por el oficial al mando. | [Dimensionamiento del puente](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | 48 profesionales base, pendiente de visto bueno; sin implementación. |

| 10-12-2026 | Propietario (decisión expresa) | Confirma de forma definitiva ocho puestos para el puente de la Enterprise-D modernizada, descarta sustituirlos por las nueve estaciones de la plantilla Galaxy y excluye al capitán, primer oficial y consejero/a (si existe) del conteo de estaciones y de los 48 rotatorios. | [Dotación definitiva propuesta](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Decisión autoral registrada; pendiente evaluación/autorización superior; sin modificar plantilla Galaxy ni código. |

| 10-12-2026 | Propietario y Control Maestro General | **Aprobación definitiva del cuadrante 3×3** de Valhalla: M→T→N→Saliente→Libre→Libre, seis turnos estables, tres guardias de ocho horas y cobertura diaria sin huecos. | [Cuadrante formalizado](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Patrón laboral fijado en diseño. Pendientes vacaciones/bajas, refuerzos y ejecución CoreRPG; sin implementación. |

| 10-12-2026 | Propietario y Control Maestro General | Aprobación definitiva de MANDO, OPS, CONN, TÁCTICA, COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA; OPS segundo habitual, COMUNICACIONES independiente, matriz de formación cruzada y criticidad aprobadas. Sustituye propuestas anteriores. | [Dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [contrato](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | 8/48 y 3×3 aprobados documentalmente; pendientes funciones detalladas, habilitación táctica complementaria y runtime. |

| 10-12-2026 | Propietario y conversación S05 | Definir MANDO: responsabilidades, información, tareas, autoridad, emergencias, coordinación, formación y sustitución. Titular mínimo teniente comandante; sustituto temporal mínimo teniente habilitado. | [Ficha MANDO](./PUESTO_01_MANDO.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para análisis general; no iniciar OPS hasta visto bueno. Sin implementación. |

| 10-12-2026 | Propietario y Control Maestro General | **Requisito cerrado de OPS:** todos sus titulares tienen rango mínimo teniente, cualificación OPS y cualificación de mando temporal, obligatorias al asignarlos. OPS es el segundo al mando habitual de la guardia; asumir MANDO sigue requiriendo relevo y designación válidos. | [MANDO](./PUESTO_01_MANDO.md) · [dotación del puente](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Regla definitiva en diseño; su ejecución queda pendiente de integración. |

| 10-12-2026 | Propietario y Control Maestro General | **MANDO — rango mínimo, no rango único:** titular ordinario desde teniente comandante; un **comandante** también puede ocupar MANDO con nombramiento y habilitación, **sin ser primer oficial**. Separar rango, cargo institucional y puesto de guardia. | [Ficha MANDO](./PUESTO_01_MANDO.md) · [contrato Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Aprobado en diseño, pendiente de consumo por CoreRPG; sin nuevo cargo ni dotación. |

| 10-12-2026 | Propietario y Control Maestro General | **MANDO cerrado en diseño:** mayor rango o cualificación no desplaza al mando efectivo. Capitán/primer oficial pueden asumir con relevo; comandante de otro departamento no adquiere autoridad por presencia. La orden de cesión debe verificarse (identidad, emisor, alcance, vigencia, habilitaciones); voz del emisor autenticada y contingencia reglamentaria. Aplicación transversal sin duplicar CoreRPG. | [Ficha MANDO](./PUESTO_01_MANDO.md) · [Procedimiento transversal](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | MANDO 01/08 **APROBADO**; S05 **autorizado a definir OPS 02/08**. Solo diseño, integración pendiente. |

| 10-12-2026 | Propietario y conversación S05 | Definir OPS 02/08: coordinación operativa, recursos/energía, sistemas, tareas, autonomía, órdenes, emergencias, formación y sustituciones; frontera con Ingeniería y demás estaciones. Requisitos de acceso ordinario ya aprobados: teniente y doble cualificación OPS/mando temporal. | [Ficha OPS](./PUESTO_02_OPS.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para dictamen general. Pendiente precisar requisitos de cobertura temporal de OPS y segunda autoridad durante el relevo. CONN no iniciado; sin implementación. |

| 10-12-2026 | Control Maestro General | **OPS 02/08 aprobado en diseño:** funciones, recursos/energía, atribuciones y límites, enlace Ingeniería. Todo titular de OPS exige teniente + doble cualificación; el relevo temporal de la consola por profesional técnico habilitado no crea titular de OPS ni segundo al mando. | [Ficha OPS](./PUESTO_02_OPS.md) · [contrato Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | OPS cerrado en diseño; CONN 03/08 autorizado. Pendiente implementación y pruebas. |

| 10-12-2026 | Propietario y Control Maestro General | **Aclaración definitiva de cobertura del puente:** ausencia de minutos = relevo interno entre puestos con formación cruzada; indisposición/resto de guardia = sustituto cualificado de Servicios Generales u otra dotación disponible; si la baja persiste para nuevas guardias del mismo tripulante, gestionar sustitución **guardia por guardia**, con el mismo profesional o uno distinto según disponibilidad y descanso. No suplencias en saliente/libres. | [Dotación y política de ausencias](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [MANDO](./PUESTO_01_MANDO.md) · [OPS](./PUESTO_02_OPS.md) · [Contrato Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Diseño aprobado; MANDO y OPS cerrados; **CONN siguiente**. Implementación en CoreRPG pendiente. |

| 10-12-2026 | Propietario y Control Maestro General | **CONN 03/08 — requisitos de acceso aprobados:** alférez como mínimo y división Mando obligatoria para el titular ordinario, más cualificación real de pilotaje/navegación. Destino formativo para jóvenes oficiales; cambio de rama posible con traslado y capacitación, no por ascenso automático. Se mantiene la cobertura de minutos desde COMUNICACIONES habilitada, sin exigir cambio de rama para suplencia técnica. | [Dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [Política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **Requisitos CONN cerrados en diseño; funciones detalladas pendientes de S05**. Sin implementación. |

| 10-12-2026 | Propietario y conversación S05 | Definición funcional CONN 03/08: pilotaje/navegación, modalidades, tareas, autonomía y límites, órdenes, emergencias, coordinación S11, formación, carrera y relevos. Se reutilizan contratos de Navegación existentes y catálogo Flota (división `command`). | [Ficha CONN](./PUESTO_03_CONN.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para validación general; pendiente identificador técnico de cualificación de vuelo, permisos y capacidades efectivas. TÁCTICA no iniciado; sin implementación. |

| 10-12-2026 | Control Maestro General | **CONN 03/08 aprobado en diseño** tras revisión de funciones: mínimo alférez de Mando y cualificación vuelo/navegación; pilotaje, rumbo, velocidades, órbitas y atraque; autonomía profesional dentro de órdenes; modalidades conceptual automática/asistida/manual; coordinación con S11/Navegación; suplencia técnica breve por Comunicaciones sin mando ni titularidad. | [Ficha CONN](./PUESTO_03_CONN.md) · [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **CONN cerrado en diseño; TÁCTICA 04/08 autorizado**. Pendientes cualificación técnica y runtime. |

| 10-12-2026 | Propietario y conversación S05 | Definición funcional TÁCTICA 04/08: mínimo teniente de Operaciones, preparación Táctica y Seguridad, compatibilidad con jefe de Seguridad, competencias, órdenes, emergencias, fronteras S09/S18 y sustituciones. El propietario aprueba formación cruzada SENSORES → TÁCTICA como primera opción de relevo técnico breve. | [Ficha TÁCTICA](./PUESTO_04_TACTICA.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido a dictamen general; nueva formación cruzada aún no definitiva. COMUNICACIONES no iniciada; sin implementación. |

| 10-12-2026 | Control Maestro General | **TÁCTICA 04/08 APROBADA EN DISEÑO:** titular desde teniente de Operaciones, cualificación Táctica y Seguridad; jefe de Seguridad puede ocupar plaza si está cualificado sin duplicar jefatura/guardia. TÁCTICA conserva S09 combate, S18 identidad y reglas de enfrentamiento. **SENSORES primera opción de suplencia técnica breve**, únicamente con formación/habilitación específica, fuente liberable y capacidades efectivas según criticidad; no crea mando, titularidad ni fuego automático. | [Ficha TÁCTICA](./PUESTO_04_TACTICA.md) · [dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **4/8 puestos aprobados en diseño. COMUNICACIONES 05/08 autorizado**, pendientes mapeo cualificaciones, runtime, permisos y pruebas. |

| 10-12-2026 | Propietario y conversación S05 | Definición funcional COMUNICACIONES 05/08: mínimo alférez de Operaciones, cualificación profesional, canales, comunicaciones internas/externas, traducción, cifrado, órdenes, autonomía, emergencias, coordinación y relevos. Se propone habilitación complementaria efectiva CONN obligatoria para titulares ordinarios. | [Ficha COMUNICACIONES](./PUESTO_05_COMUNICACIONES.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para dictamen general; obligatoriedad CONN y requisitos pendientes de aprobación. SENSORES no iniciado. Sin implementación. |

| 10-12-2026 | Control Maestro General | **COMUNICACIONES 05/08 APROBADO EN DISEÑO:** rango mínimo alférez de Operaciones, cualificación profesional obligatoria; funciones internas/externas, subespacio, cifrado, privacidad y lingüística/primer contacto, con límites diplomáticos y de acceso. **No se aprueba cualificación CONN obligatoria para todos los titulares**; formación cruzada recomendada, habilitación efectiva obligatoria para cada sustituto real de CONN. No duplicar personal ni dejar COMUNICACIONES/SENSORES críticos desatendidos. | [Ficha COMUNICACIONES](./PUESTO_05_COMUNICACIONES.md) · [dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **5/8 aprobados en diseño; SENSORES 06/08 autorizado**. Sin runtime, pendientes mapeos y pruebas. |

| 10-12-2026 | Propietario y conversación S05 | Definir SENSORES 06/08: mínimo alférez de Ciencias, cualificación Sensores, tareas, autonomía, fronteras con CIENCIA/TÁCTICA, reutilización F06 y DEC-0021, informes, energía, transferencias y sustituciones condicionadas. | [Ficha SENSORES](./PUESTO_06_SENSORES.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para dictamen general; CIENCIA 07/08 no iniciada. Sin implementación ni modificación de F06. |

| 10-12-2026 | Control Maestro General | **SENSORES 06/08 APROBADO EN DISEÑO:** titular mínimo alférez de Ciencias, cualificación efectiva, autonomía profesional, diez familias F06 sin duplicación, prioridad específica DEC-0021 Valhalla (fiabilidad inmediata ordinaria sin grind ni verdad oculta), transferencias a CIENCIA y solicitudes energéticas a OPS. Formación cruzada a TÁCTICA/COMUNICACIONES sin doble habilitación universal. **CIENCIA primera opción de relevo técnico breve de SENSORES**, solo si habilitada, apta, autorizada y liberable. | [Ficha SENSORES](./PUESTO_06_SENSORES.md) · [dotación](./DOTACION_PUENTE_Y_CRITICIDAD.md) · [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | **6/8 aprobados en diseño; CIENCIA 07/08 autorizada**. Pendientes identificadores de cualificación, F06/HOST/CoreRPG y runtime. |

| 10-12-2026 | Propietario y conversación S05 | Definir CIENCIA 07/08: mínimo teniente de Ciencias por madurez y experiencia profesional, no criticidad; cualificación efectiva, análisis, autonomía, coordinación SENSORES/F06 y S11, jefatura científica compatible y relevos condicionados. | [Ficha CIENCIA](./PUESTO_07_CIENCIA.md) · [PR #274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Remitido para validación general; experiencia y cualificación pendientes de mapeo técnico. INGENIERÍA no iniciada. Sin implementación. |

## Decisiones, bloqueos y próximos pasos

- **Aprobado:** existencia y propósito conceptual S05, según su ficha oficial.
- **Por comprobar:** componentes previos, pruebas, dependencias e integraciones reales; no asumir vacío ni finalización.
- **Próximo paso:** Control Maestro General debe validar [CIENCIA 07/08](./PUESTO_07_CIENCIA.md). Seis puestos anteriores aprobados en diseño. Tras visto bueno, estudiar INGENIERÍA 08/08. Sin implementación.
- **Bloqueos:** UD-03.04–.06 y generador S21 pendientes; F05 con aceptación pendiente según registro consultado, adaptación de dotación Enterprise-D y representación física UE5 por integrar.

## Avisos al Control Maestro absoluto del videojuego

Registrar aquí las decisiones o bloqueos que afecten a CoreRPG, HOST, Unreal, Lore, otras fases Fxx u otros sistemas. Cada actualización relevante se resumirá en el `CONTROL_MAESTRO.md` de la carpeta madre. No atribuir automáticamente a CoreRPG acceso en ejecución a estos documentos: son referencias de desarrollo consultables desde GitHub.
