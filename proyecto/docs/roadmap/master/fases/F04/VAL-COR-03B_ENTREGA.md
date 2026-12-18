# VAL-COR-03B — Subsanación final y expediente para Corrector Maestro

[PR #343](https://github.com/robdor80/Videojuego_StarTrek/pull/343) · Rama `codex/val-cor-03b` · BASE `873adbc7adf1b08df197c0501238ec81accaed94` · Entrada REV-01 `5f56fcdbd8de75abe5ed0fd1118ee5e946ad51e7`.

La implementación se evaluó en `9021013ceb5a547e6c3c0ad860febaaf8a1830e2`. El oráculo documental T15 se reprodujo además en `a46a052be24454878fbd434971f3ca6d7df3e9c7`, que elimina la dependencia de un clon Git con historial completo para ese test. El relevo coordinado de mando y OPS se evaluó en `780b111b433ee8f4ca045cf619ad925cb61415d9`. El comentario de entrega fija el SHA completo del HEAD publicado del expediente y la lectura de CI para ese mismo corte. [Cambio funcional](https://github.com/robdor80/Videojuego_StarTrek/commit/9021013ceb5a547e6c3c0ad860febaaf8a1830e2) · [Ajuste de T15](https://github.com/robdor80/Videojuego_StarTrek/commit/a46a052be24454878fbd434971f3ca6d7df3e9c7) · [Relevo coordinado](https://github.com/robdor80/Videojuego_StarTrek/commit/780b111b433ee8f4ca045cf619ad925cb61415d9)

[Orden REV-01](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7836399029) · [Propuesta](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7836746735) · [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7836928082) · [PGAD](../../../../PROTOCOLO_GENERAL_AUDITORIA_DOT.md) · [Matriz de impacto, credenciales y destinos](VAL-COR-03B_MATRIZ_V.md) · [Registro individual de pruebas](VAL-COR-03B_EVIDENCIA.json)

## Resultado y límites

| Criterio | Resultado | Evidencia y frontera |
|---|---|---|
| T04 | PASS lógico y headless | 20 civiles autorizados y 1.282 plazas intactas. Guinan conserva identidad. La creación se reproduce byte a byte; los IDs civiles reservados no se admiten como militares. |
| T05 | PASS lógico y headless | 42 días y 126 guardias. Semana nominal de 336 h de servicio humano, 504 h programadas, 168 h de apoyo y 28 h de media por profesional rotatorio. Se verificaron N-1 con apoyo, N-2 con sustitución autorizada y N-2 con degradación lógica automatizada. Se registran carencias, permisos, ausencias y retorno tras clearance. Los sistemas físicos de ambos establecimientos, sus automatismos y el suministro automatizado de restricciones desde seguridad, medicina y S22 quedan pendientes de integración. |
| T06 | PASS de fixture aislada · BLOCKED de producto | Despliegue de 43 DEF, cinco en sala, 42 INF independientes, misión conjunta de 85, retornos, separación y reunión. Persisten los itinerarios, ubicaciones lógicas y el censo. Los destinos operativos de HOST carecen de un contrato de traslado y de manifiestos militares A2 habilitados. El bridge de producto rechaza la orden y los archivos con evidencias sintéticas. |
| T07 | PASS de fixture aislada · BLOCKED de producto | Seis grupos y ocho puestos. Relevos con designación, aptitud y ventana, credencial revocada, falta de habilitación, conflicto, descanso, baja persistente y carencias protegidas contextuales. El relevo técnico OPS conserva la autoridad de mando separada. Faltan emisores productivos de credenciales, designaciones, disponibilidad y evidencias F11 para Ciencia e Ingeniería. La ruta de producto informa las carencias reales sin acreditar suficiencia. La fixture ejecuta el relevo encadenado OPS→MANDO con cobertura simultánea de la consola y conserva la unicidad de mando durante el retorno. |
| T08 | PASS lógico y headless | Permisos locales, restricciones y rechazo civil; prueba separada de visita, rescate y custodia, con alta y salida temporal. La lógica genérica se conserva. Los flujos físicos y las integraciones futuras de VAL-COR-04/05/06 conservan su puerta propia. |
| T09 | PASS lógico y headless | Carga en otro proceso, conservación exacta de bytes, tiempo, continuación, identidad, agendas, ausencias y vacantes. |
| T10 | PASS en pruebas de compatibilidad ejecutadas | Corrupción estructural y semántica rechazada sin mutar. Guardados históricos con los oráculos congelados y archivo REV-01 A2 en perfil 6 con una residente. |
| T14-A | PASS | HOST A2, alta explícita, navegación y recuperación. |
| T14-B | NOT_RUN | Unreal Win64 diferido a la puerta física. La automatización actualiza las expectativas de lectura ABI1 del perfil y queda sin ejecutar en Cloud. |
| T14-C | PASS | Proyectos nativos F05/F06 y composición de sus overlays. La prueba transversal Python se registra como referencia. |
| T14-D | PASS | F11 nativo y frontera de comisión. El catálogo STL no da de alta credenciales ni certifica la experiencia. |
| T14-E | PASS headless | Cliente ABI1 enlazado con BASE abre el perfil vigente y pagina las 20 identidades. El cliente anterior abre el archivo REV-01 y mantiene su semántica. El proveedor BASE rechaza el discriminante nuevo con código 6 del arnés. |
| T14-F | PASS headless | Configuración inválida y rechazos de operación/carga preservan el guardado anterior. |
| T15 | PASS | Integridad AG-02, fixtures, vectores y contratos congelados. Actualización focal de VAL-COR-01/02, LORE, HOF-02/HOF-10 y perfil. |

T14 queda **parcial** por la puerta Unreal. T06 y T07 alcanzan verificación lógica aislada. El expediente queda **candidato a revisión técnica parcial**, con integraciones productivas pendientes. La prueba de autoridad con fixture es local al proyecto F04 y los binarios productivos rechazan su evidencia sintética.

Las altas nuevas usan el discriminante 7. El discriminante 6 mantiene intacta la antigua excepción de Guinan, y el template 5 conserva 1.800+400. El censo nominal continúa separado de asignaciones, presentes y desplegados. La validación y el commit transaccionales usan el grafo existente de Core. Se preservó el blob AG-02 `b3f49431fcc70bd3448cc2a700593a0bd0164d89` y no se modificó CoreRPG.

## Regresiones y CI

| Suite | Resultado Cloud |
|---|---|
| F04 estable más fixture aislada | PASS 283/283 |
| F04 A2 de producto | PASS 13/13 |
| Focales de la fixture con relevo coordinado | PASS 13/13 |
| F05/F06 nativo | PASS 181/181 |
| Composición F05/F06 en el corte final | PASS 2/2 |
| F05 A2 independiente | PASS 1/1 |
| F11 nativo | PASS 14/14 |
| HOST A2 | PASS 15/15 |
| HOST histórico | PASS 59/59 |
| Campañas históricas Linux | PASS 6/6 |
| Continuidad A2 con historia | PASS 1/1 |
| Controles negativos de historia | PASS 2/2 |

El fallo `test_operator_sample_matrix` retornó 1 en BASE y en HEAD con `No shipboard life profile for valhalla`. Las dos suites conservaron los demás casos. El JSON contiene comandos reproducibles, códigos de salida e identificadores individuales del JUnit, además de los resultados de referencia y los negativos esperados.

CI automática de la revisión funcional más reciente al corte de este expediente. 11 de 13 workflows terminaron con éxito y 11 habían concluido. El JSON conserva el estado de ambos SHA funcionales. [Checks de la PR](https://github.com/robdor80/Videojuego_StarTrek/pull/343/checks)

## Entrega a Corrector Maestro

La PR se mantiene abierta. Este expediente queda disponible para que Corrector Maestro tramite la auditoría independiente Data REV-02 conforme al PGAD. Identificador previsto `[AUDITORIA][STL][CONTROL][PR-343][VAL-COR-03B][REV-02][SOLICITUD]`. La aceptación de producto y la ratificación permanecen en Control Maestro. [PR y conversación de entrega](https://github.com/robdor80/Videojuego_StarTrek/pull/343)

---

## Expediente original de REV-01 preservado

# VAL-COR-03B — Expediente de entrega a Corrector Maestro

PR #343 · Rama `codex/val-cor-03b` · BASE `873adbc7adf1b08df197c0501238ec81accaed94`. El commit funcional evaluado es `df737959e7b7de35581ebfb2374588c15117a064`. La prueba de admisión y frontera F11 de HOST se amplió en `5610817d58f8de187a099eca4c1fa742bde4e1b9`. La revisión de entrega incorpora el expediente y sus resultados. El HEAD íntegro publicado y el estado de CI se registran en la conversación de la PR. [PR](https://github.com/robdor80/Videojuego_StarTrek/pull/343) · [Orden](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7811525999) · [Acta y reservas de Data](https://github.com/robdor80/Videojuego_StarTrek/pull/342#issuecomment-7811519037).

**Estado de aceptación BLOQUEADO.** La entrega incorpora el perfil lógico persistente, el censo nominal de AG-02, la presencia civil singular y las lecturas compatibles. La aceptación integral queda pendiente de resolver las correspondencias autorizadas y concluir la validación de Unreal.

## Cambios y justificación

| Paso | Implementación y frontera |
|---|---|
| Selección e instalación | El alta explícita recibe identidad `uss_enterprise_ncc_1701_d`, configuración `galaxy_refit_a2` y estado operativo. Crea e instala el censo como una sola operación, sin inferencias por clase, nombres, fechas o efectivos. El template 5 y las entradas ABI1 históricas conservan su semántica. |
| AG-02 | La compilación verifica el blob, los 18 campos, la unicidad, las subcuentas 1192+90 y los puestos y equipos rotatorios. El grafo conserva IDs de plaza, departamento/sección y personas de Flota aportadas explícitamente por HOST. Los campos nominales conservan rango mínimo, servicio, dependencia, régimen, turno y perfil objetivo; las personas se importan con sus identidades y sin credenciales ni cargos inferidos. |
| Residente y agenda | Guinan es la única residente permanente, con identificador canónico, fuera de plazas y sin autoridad. Su reserva civil diaria es opcional, idempotente y persiste. Se identifica su responsabilidad lógica en Ten Forward sin destinar personal de Flota por inferencia. Las visitas iniciales se proyectan como pasajeros. |
| Áreas y PED | El área lógica de servicios comunes conserva su ID. La población A2 omite familias y comunidad civil permanente. Las 43 plazas embarcables, las 5 de Sala de Control y las 42 de Infantería permanecen dentro del censo. La separación, el despliegue y la reunión efectivos carecen de evidencias de destinos habilitados. |
| Persistencia | `TEMPLATE=6` distingue el perfil en el grafo persistente. El puente valida identidad, planta, pertenencia, singularidad y agenda antes de hacer visible la campaña candidata. Save/load, historia, snapshot de HOST, continuidad y rechazo de corrupción se prueban con el mismo Core. |
| Integración y HOF-02 | La compilación A2 conserva las fuentes y autoridades de compatibilidad congeladas. Se compone en las variantes nativas F04, F05, HOST, F11 y después del overlay existente de F06. HOF-02 separa aceptación poblacional histórica y A2. Se conservó HOF-10 y la deuda física de las 16 VAL-TEC, Defiant, separación y Ten Forward. |

La capa A2 se compiló desde la fuente y el manifiesto históricos intactos. Un primer HEAD de la PR modificó los proyectos CMake de F05, F11 y HOST y la comprobación autorizada rechazó ese cambio. Se restauraron los tres CMake y se trasladó la composición a subproyectos aditivos. El verificador local aceptó las cinco autorizaciones históricas con el nuevo HEAD. La prueba nativa de compatibilidad autorizada tiene puerta Win64 y se reporta aparte de las campañas Linux con el Core histórico original. La CI automática del HEAD funcional completó con éxito las seis campañas autorizadas de candidato Win64, la recuperación en otro proceso, la auditoría y las pruebas de frontera. [Fallo del HEAD anterior](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/50141773093/job/154615778419) · [Corrección de la composición](https://github.com/robdor80/Videojuego_StarTrek/commit/df737959e7b7de35581ebfb2374588c15117a064) · [Compatibilidad Win64](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/50142500183/job/154618288783).

## Reservas vinculantes y decisión requerida

- **Inventario previo.** La matriz se publicó como primer commit de la rama. Distingue las rutas efectivas de HOST, Unreal, F05, F06 y F11 de `collect_persistence_audit.py` y `test_f04_f05_f06_cross_phase.py`. Las verificaciones procedurales reproducen una identidad `gen:starship:*` y el rechazo de la identidad canónica reservada. El nominal 1800/400 y el generador genérico permanecen como antecedentes compatibles. [Matriz V en su commit original](https://github.com/robdor80/Videojuego_StarTrek/commit/1b06c7409e19229ac41df9405a10b726a73a69cf)
- **P2.** Faltan las correspondencias de las credenciales de OPS, CONN, TÁCTICA, COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA DE PUENTE. MANDO también exige credencial, autorización, aptitud y relevo efectivos, que el CSV nominal no acredita. La consulta de guardia conserva el ciclo de seis equipos, ocho puestos por equipo y cuatro carencias críticas para una guardia sin titulares habilitados. Para completar asignación, cobertura y despliegues se requieren los IDs técnicos ratificados, los destinos/órdenes efectivos y la autoridad para aplicarlos. [Política de puente](../../../../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [Puertas AG-02](../../../../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/S05_AG-02_ANEXO_PUERTAS_INTEGRACION_Y_RIESGOS.md)
- **P3.** AG-02 no identifica un equipo Ten Forward. Se requiere señalar las plazas existentes y el origen de sus destinos efectivos. Se validó la agenda de Guinan y el rechazo de un alta permanente adicional. Se preserva la capacidad genérica de presencia temporal y se mantiene pendiente la aceptación HOF-10. [Custodia](../../../../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/VAL-COR-01_PRECEDENCIA_Y_CUSTODIA.md) · [HOF-02/HOF-10](../../../lore_05_f/MATRIZ_DE_HANDOFF_Y_DEUDAS.md)

## Desglose de los consumidores F06 agrupados en la matriz

Líneas en el corte BASE. Los cuatro consumidores leen el `SHIP_ID` existente y producen identificadores opacos bajo el esquema F06 del mismo mundo. Se conservó su comportamiento y se verificó la composición nativa.

| Ruta | Función o dato | Acceso | Clase | Impacto y acción |
|---|---|---|---|---|
| `desarrollo/integration/f06/src/f06_runtime.inc:265,384,453,844,876` | Contactos, resultados y trazas con `f06_public` | R/W | Producto | El identificador de nave delimita claves de F06. Las altas A2 usan la identidad estable; las reglas de resolución y proyección permanecen intactas. |
| `desarrollo/integration/f06/src/f06_autonomy.inc:85,89,192` | Clave de decisión y token de proyección | R/W | Producto | Preservar el cálculo y ámbito de las claves para campañas históricas y sesiones A2. |
| `desarrollo/integration/f06/src/f06_bis.inc:7` | Identificador de informes y estado técnico | R | Producto | Conservar el cálculo de referencia por nave, independiente del censo o clase. |
| `desarrollo/integration/f06/src/f06_equipment.inc:35,134,175` | Identificadores de equipo y decisiones | R/W | Producto | Conservar productores y consultas. La selección A2 deja las instalaciones a su flujo de evidencia propio. |

## Compatibilidad y alcance acreditado

El cliente ABI1 se enlazó contra la biblioteca de BASE con el header extraído de BASE. Cargó y paginó A2 con la biblioteca nueva, sin recompilar ni reenlazar el cliente. La biblioteca anterior rechazó el discriminante A2 y el puente ampliado leyó un guardado Valhalla creado por la biblioteca anterior. El soporte de los esquemas históricos se verifica con las fixtures y oráculos originales y las pruebas de restauración cruzada. El blob de AG-02 verificado es `b3f49431fcc70bd3448cc2a700593a0bd0164d89`.

Unreal requiere Win64 en el laboratorio existente. La prueba de automatización específica quedó incorporada y su resultado es **NOT_RUN** en Cloud Linux. La lectura ABI1, las estadísticas y la paginación ejecutadas en headless se registran por separado. [Consumidor y automatización](../../../../../../desarrollo/integration/f04/unreal/F04Automation.cpp)

El caso `test_operator_sample_matrix` del generador procedural falla en BASE y en el árbol de implementación por `No shipboard life profile for valhalla`. Se reprodujo desde una exportación de las dependencias de BASE. El caso nuevo de reserva de identidad pasó en el árbol ampliado.

## Evidencias y auditoría

Ejecución en Codex Cloud Linux x86_64, GCC 14.2.0, CMake 3.31.6, Python 3.12.14. Core estable `c147d81ed069da2e09149613ab02cbc3ebe95a4a`, Core histórico `89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98`, Core fijado para F05/HOST/F06/F11 `76a7b7b485616d8c4994f384a90f123bf333591d`.

| Suite | Resultado acreditado |
|---|---|
| F04 estable con A2 | 283/283. Incluye los 13 casos focales formales, los guardados y las campañas de capacidad históricas. |
| F05/F06 nativo | 181/181 con las dos composiciones A2. El producto F05 independiente pasó su caso específico. |
| F11 nativo | 14/14, incluida la frontera de comisionamiento en A2. |
| HOST nativo | 15/15 en la variante A2 y 59/59 en la regresión del producto histórico con la fixture oficial F11. |
| Historia nativa Linux | 6/6. Cinco campañas de 365 días y Valhalla de 730 días completaron los horizontes, la recuperación en otro proceso y la auditoría. Coincidieron con los oráculos congelados. La ejecución independiente de 730 días cubre el último caso de la matriz. |
| Referencia Python | 22/22 de F04 y 3/3 transversales F04/F05/F06. |
| Cliente ABI1 | Carga y paginación A2 con el binario cliente enlazado originalmente contra BASE. Guardado y continuación de Valhalla de BASE leídos con el puente ampliado. |

Se mantuvieron en el registro dos intentos con incidencias de preparación. La repetición de F05 P05A encontró una salida de prueba previa y pasó con un directorio de salida limpio. HOST H07 exigió indicar la fixture de guardado de F11 por su variable de entorno y pasó al repetir con esa entrada. El fallo heredado del generador procedural sigue contabilizado como FAIL.

El registro estructurado incluye los comandos de reproducción y extractos de los logs. Las pruebas nativas, las pruebas de referencia y los controles documentales tienen rótulos propios. [Resultados Cloud](VAL-COR-03B_EVIDENCIA.json) · [CI automática](https://github.com/robdor80/Videojuego_StarTrek/pull/343/checks).

Se eleva la revisión a Corrector Maestro para solicitar auditoría independiente de Data conforme al PGAD v1.0, con alcance técnico parcial y reservas explícitas. La ratificación queda a cargo de Control Maestro. [PGAD](../../../../PROTOCOLO_GENERAL_AUDITORIA_DOT.md)
