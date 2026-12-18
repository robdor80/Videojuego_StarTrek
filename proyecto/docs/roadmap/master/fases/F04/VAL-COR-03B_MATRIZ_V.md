# VAL-COR-03B — Inventario previo a cambios funcionales

Corte `873adbc7adf1b08df197c0501238ec81accaed94`, punta de `origin/main` al iniciar. Primera línea de merges: #342 (03A), #341 (02), #340 (01). Las líneas de esta matriz corresponden a ese corte. Clasificación: **P** producto nativo, **L** legado, **C** contrato o fuente autoral, **R** referencia/diagnóstico, **I** evidencia o integración de compilación. R = lee, W = escribe o produce, R/W = ambos. [Orden](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7811525999) · [Acta](https://github.com/robdor80/Videojuego_StarTrek/pull/342#issuecomment-7811519037) · [Expediente 03A](VAL-COR-03A_DIAGNOSTICO_Y_PLAN.md).

## Identidad, selección, catálogo y población

| Ruta y línea | Función o dato | Acceso | Clase | Impacto y acción |
|---|---|---|---|---|
| `mundo/lore/starships/classes/core_starship_classes.json:155,365,380` | Catálogo de clase Galaxy y Valhalla | R | L/C | Nominal Valhalla 1800/400 histórico. Conservar catálogo y comprobar que la clase o cifras no seleccionan A2. |
| `mundo/lore/starships/classes/class_catalogue_index_v0.1.json:1` | Índice de definiciones de clase | R | C | Preservar índices, clases y referencias visuales. No registrar una instancia en el índice de clases. |
| `mundo/lore/starships/individual_ships/project_valhalla_enterprise_d_v0.1.json:15–21,40–51,89–93,207–225` | Identidad, refit, cronología y población | R | C | Vincular la identidad exacta y el refit con alta operativa explícita. Los años 2383 y 2387 no autorizan la activación. |
| `desarrollo/tools/generation/generate_starship_instance.py:107–174,344–438,463–485` | Selección de clase/configuración, `generate`, `validate` | R/W | L/R | Genera `gen:*`, con procedencia procedural; rechaza que una fixture reclame identidad reservada. Mantener el generador y probar que sus salidas no seleccionan A2, incluso si usan una clase o presentación afín. |
| `desarrollo/tools/generation/test_generate_starship_instance.py:1` y `generate_civilian_starship.py:1` (mismo directorio) | Oráculos procedurales y productor civil | R/W | L/R | Conservar el generador y capacidad civil genérica sin rutas al selector A2. |
| `desarrollo/integration/f04/generate_catalog.py:1–fin` | Proyección de clases y complementos al catálogo C++ | R/W | L/P | Usa clase y nominal; cotejado con el catálogo de clase congelado. Mantener la salida de los complementos y consumir AG-02 por separado. |
| `desarrollo/integration/f04/generate_valhalla_profile.py:7,18,37,68–69` y `src/f04_valhalla.h:3` | Header y TSV del template 5 | R/W | L | Mantener 1800/400, 8191, reparto, 90 secciones, 7 departamentos y capacidades civiles históricas. |
| `desarrollo/integration/f04/src/f04_templates.h:212,219` | `profile`, `find` | R | L/P | IDs 1–5 identifican presets históricos. Separar registro A2 y conservar estos IDs. |
| `desarrollo/integration/f04/include/f04_bridge.h:46,60–86,94–118,151–169` | ABI1, complementos, puestos, residentes | R/W | P/L | No cambiar estructuras, ID u operaciones ABI1. Usar una entrada versionada para establecer identidad y estado. |
| `desarrollo/integration/f04/src/f04_bridge.cpp:44–49,278–325,774–795,859–894` | `SHIP_ID`, `initialize_population`, creación, manifiesto, estadísticas | R/W | P | El alta actual toma el nominal de la clase y crea un capitán sintético. Seleccionar A2 antes de la inicialización, con nominal y residente específicos, sin ese nombramiento implícito. Proyectar plantilla, presencia y ocupación por separado. |
| `desarrollo/integration/f04/src/f04_organization.inc:2–6,25–59,60–80,84–120` | Organización, instalación, bootstrap y esquema | R/W | P | Exige clase, mismo nominal y organización válida. Mantener el chequeo de presets y validar instalación A2 contra catálogo, perfil y ocupación propios. El bootstrap histórico asigna y habilita por ordinal; inaplicable a AG-02. |
| `desarrollo/integration/f04/src/f04_roster.inc:115–119,241` y `src/f04_roster_queries.inc:1` | `plan_watches`, validación y cobertura | R/W | L/P | Scheme 4 y turnos de presets existentes. No reutilizar su seed ni suplencias para atribuir autoridad A2. Conservar y reportar carencias según política AG-02. |
| `desarrollo/integration/f04/src/f04_valhalla_state.inc:2–27,31–69` | `seed_valhalla`, `valhalla_schema` | R/W | L/P | Familias, subcategorías, parentesco, agenda antigua y despliegue sintético corresponden al template 5. Conservar. Guinan requiere validación propia de unicidad y agenda. |
| `desarrollo/integration/f04/src/f04_valhalla_queries.inc:1–45` | `f04_specialists_page`, `f04_residents_page`, `f04_auxiliary` | R | P | Filtros de template 5 y categorías civiles. A2 necesita proyección singular de residente y plazas PED sin habilitar un auxiliar físico implícito. |
| `desarrollo/integration/f04/src/f04_bridge.cpp:488–492,552–593,639–669` | Presencia civil, altas/bajas, asignación, nombramiento y delegación | R/W | P | Alta genérica de civiles y autoridad operativa son rutas sensibles. A2 conserva tránsito temporal y rechaza otro residente; no permite vías genéricas para acreditar plazas o Guinan. |
| `sistemas/catalogo_sistemas/S05_NPC_Tripulacion/exportaciones/S05_CATALOGO_GENERAL_PLAZAS.csv:1–1283` | AG-02, 18 campos | R | C | Blob `b3f49431fcc70bd3448cc2a700593a0bd0164d89`. Importar campos literales y plazas únicas, conservando mínimos y perfiles objetivo separados de credenciales reales. |
| `sistemas/catalogo_sistemas/S05_NPC_Tripulacion/S05_AG-02_ANEXO_VALIDACION_PROCEDENCIA_Y_EQUIVALENCIAS.md:3–87,148–153` | Orígenes, jerarquía, equivalencias | R | C | Preservar 1192+90, raíz y alias. No crear personas o autoridad por equivalencia censal. |
| `sistemas/catalogo_sistemas/S05_NPC_Tripulacion/S05_AG-02_ANEXO_PUERTAS_INTEGRACION_Y_RIESGOS.md:3–18` | F01–F07, fronteras y límites | R | C | Competencias, cargos efectivos, recurso/agenda y certificación pendientes. Conservar reservas. |
| `sistemas/catalogo_sistemas/S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json:14–33,35–224,284–331,337–391,944–956` | Ciclo, 8 estaciones, criticidad, credenciales y relevo | R | C | Identificar puestos nominales y fases de guardia. OPS, CONN, TÁCTICA, COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA DE PUENTE tienen IDs técnicos pendientes explícitos. MANDO exige credencial, asignación, aptitud y autorización verificadas. Se eleva el mapeo efectivo y se conserva la carencia. |
| `mundo/lore/federation/starfleet/qualifications/command_qualification.json:1` y `sistemas/gameplay/careers/assignments/f11_p02_billet_profiles_v0.1.json:1` | Etiquetas y requisitos de carrera y mando | R | C | No aportan equivalencia ratificada entre credenciales del puente y los bits F04. No conceder cargo a partir de rango, texto o formación objetivo. |
| `sistemas/catalogo_sistemas/S05_NPC_Tripulacion/VAL-COR-01_PRECEDENCIA_Y_CUSTODIA.md:1–fin`, `mundo/lore/characters/federation_civilians/guinan_lore05b_v0.1.md:1–fin` | Guinan, Ten Forward, límites CIV | R | C | Única residente, equipo de Flota dentro del censo, ocio y presencia temporal preservados. La búsqueda literal de «Ten Forward» en AG-02 no identifica un equipo, por lo que queda sin asignaciones concretas hasta recibir correspondencias autorizadas. |
| `proyecto/docs/roadmap/lore_05_f/MATRIZ_DE_HANDOFF_Y_DEUDAS.md:7,15` | HOF-02 y HOF-10 | R/W | C | Separar aceptación A2 de regresión histórica. Preservar estado y puertas de Ten Forward, separación, Defiant y 16 VAL-TEC. |

## Guardados e historia

| Ruta y línea | Función o dato | Acceso | Clase | Impacto y acción |
|---|---|---|---|---|
| `desarrollo/integration/f04/src/f04_bridge.cpp:336–464,899–914` | Esquemas 1–4, `f04_save`, `f04_load` | R/W | P/L | Persistencia Core y commit por intercambio de campaña validada. Extender sólo la forma A2 y preservar lógica y datos de esquemas históricos. |
| `desarrollo/integration/f04/src/f04_host_snapshot.inc:12–46` | `f04_history_snapshot` | R/W | P | Usa el validador del puente y checkpoint de Core. Comprobar la variante nueva también en composición HOST. |
| `desarrollo/integration/f04/src/f04_history.inc:5–43,72–125,127–179` | Selección, validación, migración, apertura y publicación | R/W | P | Conservar historia y filtros. A2 mantiene discriminante y estado en el grafo activo. Restauración anterior queda aislada hasta validar. |
| `desarrollo/integration/f04/tests/fixtures/schema1.hex:1`, `schema2.hex:1`, `persistence_contract_vectors.json:1`, `history_reference_v1.json:1`, `history_reference_v2.json:9–30` (mismo directorio) | Archivos, vectores y hashes históricos | R | I/L | Preservar bytes. v2 fija incluso fuentes C++, CMake, catalog y headers. Construir extensiones desde composición aditiva y probarlas aparte de este oráculo. |
| `desarrollo/integration/f04/tests/history_reference.py:39–76,105–129`, `history_compatibility.py:117–159,181–230` y `history_contract_transition.py:5–30` (mismo directorio) | Verificación de oráculos y autorización por SHA | R/W | R/I | Comprueban procedencia y contrato histórico, o extraen reproducciones autorizadas. Mantener hashes, lectores, pruebas y reglas. A2 requiere continuidad nueva fuera de los fixtures. |
| `desarrollo/integration/f04/tests/history_campaign.cpp:1–fin`, `tests/persistence_audit.cpp:1–fin`, `tests/run_history_campaign.py:1–fin` | Campaña, medición, reanudación | R/W | I/R | Ejecutables ejercitan el puente nativo; scripts recolectan/comparan resultados, no instalan población. Preservar los casos 365/730, IDs y segmentos. |
| `desarrollo/integration/f04/collect_persistence_audit.py:18–fin` | `main`, resumen y digest | R/W | R | Recolector de builds, métricas y trazas. No es el lector ni escritor efectivo de partidas. Conservar. |
| `desarrollo/integration/f04/check_valhalla_compatibility.py:1–fin` | Binarios ABI1 anterior/actual y archivos | R/W | I | Mantener matrices históricas y añadir cliente anterior sin relink para T14-E. |
| `desarrollo/integration/f04/CMakeLists.txt:26–64,75–102,123–140,174–217` | Builds exactos, suites y oráculo | R/W | I | Mantener proyecto congelado para regresión. Habilitar build A2 por composición aditiva. |
| `desarrollo/integration/f04/tests/valhalla_tests.cpp:5,43–55,73,93`, `tests/valhalla_contract_tests.py:13–20`, `tests/population_tests.cpp:33–34` | Complemento, secciones, áreas, reparto y presupuesto | R/W | I/L | Mantener fuentes, fixtures y desempeño de otras clases. Ejecutar oráculos originales y añadir oráculos focales. |

## Rutas transversales

| Ruta y línea | Función o dato | Acceso | Clase | Impacto y acción |
|---|---|---|---|---|
| `desarrollo/integration/host/src/f04_session_bridge.cpp:30–46,59–67` | Restauración, `create` y envío a navegación | R/W | P | Transporta clase y config, tiene dos rutas de alta. Selección explícita en composición nativa y operación atómica. |
| `desarrollo/integration/host/include/trek/host/session_owner.h:58–74`, `src/session_owner.cpp:1283–1302`, `src/host_abi.cpp:205–234` | Configuración C++, admisión y ABI HOST | R/W | P | La admisión anterior es genérica. Separar selección A2 sin cambiar layout binario. Mantener puerta de jugador y autorización de navegación. |
| `desarrollo/integration/f04/src/f04_host_navigation.inc:3–21`, `src/f04_navigation_state.inc:89–138` | Alta nativa, origen, publicación y observadores | R/W | P | El bootstrap debe correr en la misma campaña y validar antes de publicar sesión. No convertir entrada operativa en permiso de navegación. |
| `desarrollo/integration/host/CMakeLists.txt:54–100`, `src/navigation/compose_f04_bridge.py:1–23`, `src/navigation/f04_host_navigation.patch:1–fin` | Sustitución compositiva, anclas y build | R/W | I | Aplicar primero composición certificada de navegación. Ejecutada en Cloud antes de editar con salida 0. |
| `desarrollo/integration/f04/unreal/F04CampaignSubsystem.cpp:9–11,24–36,42–51,57–74`, `unreal/F04Automation.cpp:1–fin` | ABI1 OpenPopulation, estadísticas, paginación, carga y pruebas UE | R/W | P/I | Ruta anterior genérica. Comprobar creación/lecturas ABI1 y paginación con datos A2; declarar ejecución UE por separado. |
| `desarrollo/integration/f05/CMakeLists.txt:1–20`, `src/f05_schema.inc:4–42,42–fin`, `src/f05_player_binding.inc:1–fin` | Puente único, esquema de órdenes y admisión jugador | R/W | P | Conservar la única campaña, las validaciones de jugador/órdenes y las definiciones condicionales. Prueba nativa F05 con A2 y regresión. |
| `desarrollo/integration/f06/CMakeLists.txt:3–26`, `assemble_f04_bridge.py:15–38`, `f04_bridge_overlay_patches.json:1–fin`, `src/f06_schema.inc:1–fin` | Ensamblado, anclas, esquema F06 | R/W | P/I | Montaje certificado desde fuente inalterada, 10 anclas exactas compuesto en Cloud con salida 0. Aplicar extensión A2 sólo tras verificar el montaje existente. |
| `desarrollo/integration/f06/build_ship_visual_catalog.py:19–79`, `generate_equipment_catalog.py:1–fin` | Catálogo visual y equipo instalable | R/W | P/I | Resolver clases y equipo por contratos existentes. La identidad A2 no certifica assets, sensores ni instalación VAL-TEC. |
| `desarrollo/integration/f11/CMakeLists.txt:1–21`, `src/f11_schema.inc:1–fin`, `src/f11_promotions.inc:1–fin` | Composición condicional y modelo de carrera | R/W | P/I | Validación F11 facultativa y comisión legítima. Preservar separación de políticas; demostrar composición sin concesión implícita de autoridad. |
| `desarrollo/integration/host/src/f04_session_bridge.cpp:113–167`, `desarrollo/integration/f11_host/src/f11_host_reader.cpp:11–47` | Lectura interfrontera con sesión HOST autenticada | R | P | Vigilar rechazo sin sujeto militar comisionado. Mantener límites de F11 de sólo lectura en HOST. |
| `desarrollo/tools/validation/f04_reference.py:24–54,132–193,234` | Referencia Python de autoridad/roster | R | R | Genérica e independiente del nominal. Ejecutar como regresión de referencia; conservar. |
| `desarrollo/tools/simulation/test_f04_f05_f06_cross_phase.py:1–fin` | Adaptadores de contratos Python para integración | R | R | No carga DLL ni HOST/Unreal. Ejecutar como referencia junto a la prueba nativa que corresponda. |
| `.github/workflows/f04-history-compatibility.yml:3`, `f04-history-persistence.yml:3`, `f04-native-integration.yml:3`, `f04-reference-contracts.yml:14`, `f06-sensors-reference.yml:1` y `host-h02-native.yml:1` (mismo directorio) | Disparadores y suites por ruta | R/W | I | Conservar workflows; registrar los runs automáticos y el alcance exacto de cada uno. |

## Cobertura de búsqueda y límites

Se recorrieron los árboles `desarrollo/integration` (F04, HOST, F05, F06, F11, F11_HOST), `desarrollo/tools`, `desarrollo/validation`, `mundo/lore`, `sistemas`, `proyecto/docs`, `Portal_Enterprise`, `juego` y `.github/workflows` con búsquedas por identidad, nombre del refit, template, nominales y APIs. Se contrastaron los matches con dependencias de CMake, includes, bindings, fuentes de provisión y fixtures. Identificadores de otras naves, coincidencias 400/1800/2200 de tiempo, coordenadas, recursos, ilustraciones y auditorías 3D no intervienen en creación, restauración ni selección. Las menciones de histórico/LORE se leen como antecedentes. La tabla consolida usos de pruebas auxiliares bajo el consumidor común.

Reproducción de la búsqueda a partir del corte:

```sh
git grep -n -I -Ei 'ship_identity|class_id|SHIP_ID|valhalla_flagship|galaxy_refit_a2|uss_enterprise_ncc_1701_d|civil_community|ten forward|\b(1800|400|2200)\b' 873adbc7adf1b08df197c0501238ec81accaed94 -- desarrollo mundo sistemas proyecto Portal_Enterprise juego .github
git grep -n -I -E 'f04_create_population|f04_population_stats|f04_residents_page|f04_template_spec|F04_ENABLE_HISTORY|F05_ENABLE_ORDERS|F06_ENABLE_SENSORS|F11_ENABLE_PROMOTIONS|F11_HOST_READ_ONLY' 873adbc7adf1b08df197c0501238ec81accaed94 -- desarrollo .github
```

La puerta de inventario se cierra con su publicación previa. La falta de correspondencias técnicas aprobadas se eleva para guardias/cobertura efectiva y la falta de destinos identificados para el equipo de Ten Forward. Los oráculos T14-A–F se registrarán independientemente y T14 conservará el agregado.

## Subsanación de REV-01

Los números de línea se anclan en la revisión funcional de la subsanación. R/W indica lectura y escritura. La matriz previa conserva el inventario histórico publicado antes de intervenir en F04. [Ratificación de subsanación](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7836928082)

| Ruta y línea | Función o dato | Acceso | Clase | Impacto y acción |
|---|---|---|---|---|
| `desarrollo/integration/f04/a2/f04_a2_state.inc:20,58,146` | `a2_world`, alta y schema | R/W | Producto nativo | Discriminante 7 para nuevo censo, 6 para A2 archivada. Guinan conserva ID e índice relativo al manifiesto. Validar censo autorizado y no rescatar por inferencia. |
| `desarrollo/integration/f04/a2/compose_bridge.py:31,37,77` | Composición y lectura ABI1 | R/W | Producto nativo | Incorporar las clases de registro propias de A2, verificar anclas y conservar el código fuente del oráculo. Las variantes F05/F06/F11 mantienen sus validadores condicionales. |
| `desarrollo/integration/f04/include/f04_enterprise_d_a2_operations.h:31,73` | ABI aditiva, catálogos y comandos | R/W | Producto nativo | Las operaciones de restauración y censo temporal usan referencias acotadas y un control de revisión. Los emisores de pruebas se exponen solo en compilación explícita de fixtures. |
| `desarrollo/integration/f04/a2/f04_a2_operations_state.inc:10,59,115` | Tipos, cobertura y schema | R | Producto nativo | Validar ausencias, ámbito funcional y exclusividad. Los intervalos conservan pruebas de alta y clearance, reconstruyen déficits y modo automatizado. La biblioteca de producto rechaza registros sintéticos. |
| `desarrollo/integration/f04/a2/f04_a2_operations_api.inc:78,93,136,155,172,239` | Agendas, ausencias, permisos, altas temporales y movimiento | R/W | Producto nativo | Conservar el acceso acotado y devolver revisión requerida cuando no existe ruta militar autorizada. S22, medicina y seguridad se evalúan como restricciones aportadas a F04. Vinculación automática de estos emisores a sus servicios y operación física siguen pendientes. |
| `desarrollo/integration/f04/a2/f04_a2_military_fixture.inc:37,75,105,145` | Cualificaciones y trayectorias | R/W | Fixture nativa aislada | Prueba permisos, 43+5 DEF, 42 INF, destino, órdenes y relevos bajo evidencias sintéticas. La ubicación es una proyección lógica del itinerario persistido. |
| `desarrollo/integration/host/tests/navigation_tests.cpp:322` | Alta, navegación y snapshot HEADLESS | R/W | Prueba nativa HOST | Verificar discriminante 7, censo 1.282+20, navegación y supervivencia de identidades. Bajor y Trill siguen siendo navegación, no pruebas de traslado de personal DEF/INF. |
| `desarrollo/integration/f04/unreal/F04Automation.cpp:265` | `F04.Core.EnterpriseDA2Population` | R | Prueba Unreal | Ajustar las expectativas de censo y paginación al perfil vigente. T14-B queda diferido, con estado NOT_RUN. |
| `desarrollo/integration/f11/include/f11_promotions.h:6,21,32,38` | Comisión, rangos, promoción y evaluación | R/W | Frontera nativa F11 | El resultado de promociones existente no acredita por sí mismo experiencia operacional de Ciencia o Ingeniería ni habilitación vigente de consola. La carga de A2 no concede credenciales. |
| `sistemas/gameplay/navigation/operational_destinations.json:4,139,243` | Catálogo de destinos y navegación | R | Producto | Bajor, Trill y el catálogo de puertos y ubicaciones respaldan navegación. No se hallaron destinos o contratos habilitados para embarque, tránsito, sala, operación INF o separación en A2. Se preserva el catálogo. |
| `desarrollo/integration/f04/a2/tests/rev02_oracles.inc:1,102,192,286` | T04–T09 y aislamientos | R/W | Pruebas nativas | Censo, ventana de 42 días, N-1/N-2, persistencia, destinos, relevos, huecos, revocación y ausencia de mutación. |
| `desarrollo/integration/f04/a2/tests/abi1_client.cpp:16` | Cliente ABI1 enlazable con BASE | R | Prueba nativa | Paginación de 1 y 20 residentes y 1.282 puestos con la biblioteca de subsanación. |
| VAL-COR-01, decisión VAL-COR-02, LORE de Guinan y elenco, perfil de instancia, HOF-02/HOF-10 | Precedencia y alcance | R | Contratos y lore | Registrar 20 profesionales para el alta vigente, conservar la decisión singular histórica y las puertas físicas. |
| CSV AG-02, template 5, fuentes CoreRPG y oráculos congelados | Datos ratificados y legado | R | Autoridades preservadas | Sin cambios. Contrastar blob, manifiesto histórico, fixtures, vectores y selección genérica. |

### Inventario de credenciales para los puestos de puente

La política ratificada determina el mínimo, la división donde procede y las condiciones de designación, aptitud y relevo. Los identificadores nuevos expresan requisitos técnicos STL. Su presencia en el catálogo, rango, plaza, capacitación cruzada y comisión F11 carecen por sí solos de efecto habilitante. El emisor aislado solo concede evidencias sintéticas con procedencia, vigencia y revocación en las pruebas. [Política de puente](../../../../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json)

| Puesto | Requisito y procedencia | Regla y deuda de producto |
|---|---|---|
| 01 MANDO | `command_qualified` definido en `mundo/lore/federation/starfleet/qualifications/command_qualification.json`. Alias STL `F04_A2_C_COMMAND` con alcance equivalente. | Teniente comandante con designación efectiva independiente de la credencial. Sin asociación productiva de credenciales o nombramientos A2. |
| 02 OPS | `F04_A2_C_OPS` nuevo. Mando temporal por `command_qualified` para el titular ordinario. | Teniente para titular. La habilitación técnica de consola tiene alcance propio. La fixture comprueba la designación temporal de un titular OPS y el relevo de la consola en una sola operación. |
| 03 CONN | `F04_Q_HELM` existente más `F04_A2_C_NAVIGATION`, navegación como evidencia específica. | Alférez de Mando. El rango por sí solo no habilita. |
| 04 TÁCTICA | `F04_Q_TACTICAL` y `F04_Q_INTERIOR_SECURITY` existentes. | Teniente de Operaciones. Ambas competencias y el nombramiento son necesarios. |
| 05 COMUNICACIONES | `F04_Q_COMMUNICATIONS` existente. | Alférez de Operaciones. Su criticidad puede elevarse por contexto. |
| 06 SENSORES | `F04_A2_C_SENSORS` nuevo. `F04_SENSORS` identifica un dominio/departamento. La competencia DEF se limita a su propia adscripción. | Alférez de Ciencias. El nombre del departamento no acredita competencia profesional. |
| 07 CIENCIA | `F04_A2_C_SCIENCE`, `F04_A2_C_SCIENCE_EXPERIENCE`, `F04_A2_C_F11_SCIENCE_REVIEW` nuevos. | Teniente de Ciencias. Competencia, experiencia y evaluación F11 real requeridas en producto. |
| 08 INGENIERÍA DE PUENTE | `F04_A2_C_ENGINEERING`, `F04_A2_C_ENGINEERING_EXPERIENCE`, `F04_A2_C_F11_ENGINEERING_REVIEW` nuevos. Las competencias F04 de propulsión y energía son parciales respecto al puesto. | Teniente de Operaciones con especialidad Ingeniería. Competencia, experiencia y evaluación F11 real requeridas en producto. |

### Destinos y evidencia de composición

| Origen | Entrada comprobada | Estado |
|---|---|---|
| Navegación HOST | Bajor, Trill y destinos del catálogo operativo. | Rutas productivas de navegación. |
| Defiant e Infantería | Enterprise de origen, sala de control, Defiant embarcada y desplegada, destino de misión INF. | Identificadores de fixture en `f04_enterprise_d_a2_operations.h`. La adscripción espacial definitiva sigue pendiente. |
| Separación y reunión | Módulo aislado y manifiesto explícito de fixture, origen Enterprise. | Evidencia lógica aislada. Falta el contrato de módulos y destinos productivos. |
| Contratos recolectores | `collect_persistence_audit.py`, `test_f04_f05_f06_cross_phase.py`. | Herramientas de referencia. La composición nativa se mide por separado. |
