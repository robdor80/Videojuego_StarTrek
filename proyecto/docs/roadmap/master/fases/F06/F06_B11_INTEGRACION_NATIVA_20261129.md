# F06-B11 — Ensayo de integración nativa

**29 de noviembre de 2026.** Revisión de implementación `c418ecfbd6aa8f8ca72a98727181b4db2b8214fc`. PR #236 en Draft. B12 conserva la auditoría independiente y la certificación de F06-B.

## Auditoría previa

- La rama de la PR partió de `c2e4183eced594323ed29a60fa81aab628ebd96e`, incluida la norma de unidades. GitHub indicó ocho workflows de PR correctos y trece resultados de job en verde en su resumen de checks. La base desplegada en `main` era `a325c54221806b0f45d29ff7acd4b77ca9e7d208` (H09-P03-C02, #235). [Checks iniciales](https://github.com/robdor80/Videojuego_StarTrek/pull/236/checks)
- `astro_physics_v1.py` conserva el blob `f8111892c9c655c84b45c1a42978473eea9a14f0` de ASTER #215 (`a534480f216d33e6abc4b40603a738704f208ad1`). El corte B11 parte del candidato B01–B10 en #236 y del HOST de `main`. Las líneas de integración jugable #91/#96/#97 y #206/#212/#213/#215 quedan como antecedentes de contrato y presentación. La futura observación debe consumir una proyección desde HOST, con el referencial y las unidades publicados, a través de la rama que el propietario elija reconciliar.
- Pin de CoreRPG `76a7b7b485616d8c4994f384a90f123bf333591d`, igual al de F05/HOST. La compilación de HOST exige checkout limpio con ese SHA. Los lectores y oráculos históricos siguen compilando el `f04_bridge.cpp` original. [H09-P03-C02](../../../../architecture/host/H09_P03_C02_C01_RESULTADO_CODEX_2026-11-27.md)

| Costura | Capacidad utilizada y alcance |
| --- | --- |
| Core `WorldState`, `bind_definition`, `place_entity`, `add_relation` | Identidad emitida por Core, definiciones inmutables, contención de cuerpos y compartimentos y relaciones internas. Los valores tienen un campo y tipo explícitos en relaciones propias del dominio. El pin persiste relaciones estructurales genéricas y carece de un esquema nativo de propiedades físicas o inventario. |
| Core `declare_population`, `materialize_population`, `population_origin` | Cada nave tiene un único grupo y manifestación de personas en lotes de hasta 256. Las adscripciones y compartimentos se validan en la misma campaña. F04 conserva el grupo y los puestos de su nave principal. |
| HOST `TrekF04Bridge`, `f04_advance`, `schema` | El ejecutable optativo compila el puente de HOST con un parche contextual propio sobre la copia generada por H09. La instalación explícita se valida sobre una copia transaccional de la campaña y se publica por intercambio. Cada avance aplica los cambios que corresponden al intervalo efectivamente recorrido por el reloj Core dentro de esa misma transacción. |
| Core `CampaignPersistence` y `HistoryPersistence` | El mismo formato representa la campaña histórica o la ampliada. `f04_load` y `f04_history_open` validan el WorldState candidato antes de publicarlo. `f04_history_snapshot` usa almacenamiento confirmado de Core. Los guardados históricos carecen de raíz B11 y se restauran sin instalarla. |
| H09 `nav_bridge::read`, Core `Visibility::project`, F05 `f05_schema` | La carta autorizada conserva origen, conocimiento y aristas. La validación rechaza enlaces, contención y conocimiento entre la parte privada y los observadores F04. Los recuentos F04 excluyen el lote. La revisión global sigue siendo la revisión de Core. |
| F12, F13 y F06 | El ensayo acredita presencia individual, contención, equipamiento y hechos causales de referencia. La agenda social, la economía viva, la publicación a Sensores y la ejecución de órdenes de Navegación corresponden a sus respectivos contratos de producto. |

## Flujo de datos

1. CMake invoca `embed_world.py` en la compilación optativa. El script llama a `generate`, `evolve` y `verify_candidate` de F06-B. Usa la solicitud B01–B10 y amplía ese escenario con la nave de prospección experimental del caso de referencia. El resultado de autoría es un conjunto acotado de definiciones, atributos tipados, relaciones y deltas causales. El sello incluye el contenido, la disposición de campos, el diccionario y los deltas.
2. `world_state.inc` crea las entidades con CoreRPG y enlaza los extremos con `EntityId`. La clave de autoría, designación y matrícula se resuelven desde los campos del WorldState y el vocabulario compilado. La identidad emitida por Core se conserva en su archivo. Una raíz identifica la materialización y valida el sello y la extensión completa, incluida la inexistencia de extremos ajenos. Un segundo intento en el arranque devuelve el mismo estado.
3. Cada diseño se comparte entre sus instancias. Cada instalación y persona tiene identidad y compartimento independiente. Las misiones enlazan origen, destino, puntos y causa. Los lotes identifican el depósito de procedencia y el destino. El plan de eventos conserva identidades y causas aun antes de la ejecución, con un campo de ocurrencia explícito. Los deltas cambian el estado médico y del módulo y su presupuesto energético en el avance, con el reloj de F04/Core. No hay cache persistente ni archivo lateral.
4. La posición y velocidad privadas se calculan desde el recorrido residente y el tick de Core. La interpolación entera reproduce el redondeo hacia abajo de Python también con un desplazamiento negativo. La velocidad conserva el cociente exacto delta en metros/intervalo en segundos. La posición solar se conserva como fotografía de época. El marco del encuentro guarda el origen baricéntrico en metros.
5. Las consultas puras leen el WorldState y las proyecciones Core. La instalación QA vive exclusivamente en `host_f06_b11_tests` y sucede antes de cualquier lectura. El ejecutable no registra un endpoint. `TrekHost`, la DLL normal de puente y el MSI conservan sus puntos de entrada actuales.

### Magnitudes y estados

| Datos privados | Lectura preparada |
| --- | --- |
| Temperatura absoluta y diferencia en K | °C mediante resta de 273,15 solo sobre la absoluta. |
| Posición astronómica de referencia en UA, encuentro y geometría en m | Conversión explícita a km. Las distancias del contrato propio de carta H09 siguen bajo su contrato actual. |
| Vector de velocidad m/s y masas kg | km/s en el espacio, km/h como conversión para superficie y t para masas grandes. |
| Presión de referencia en bar | kPa. Cero para vacío conocido, ausencia de presión superficial para un cuerpo sin superficie y desconocido para un parámetro que el generador no modela. |
| Paquetes energéticos e índices de efecto QA | Magnitudes ficticias identificadas en el almacenamiento. El adaptador no ofrece conversión a W o J. |

`metric.h` prepara una lectura tipada que conserva los estados conocido, desconocido, ausente y no observable. El formateador usa coma decimal, agrupación por millares y espacio antes del símbolo. Las pruebas incluyen 273,15 K → 0 °C, 292 K → 18,85 °C, 1 bar → 100 kPa, 1 UA → 149 597 870,7 km y 1 m/s → 3,6 km/h, además de lecturas de estrella, planeta gaseoso, vacío y luna desde el WorldState real. Las mediciones QA carecen de calibración física de energía y potencia.

## Evidencia reproducible

Entorno local Windows x64, MSVC 19.51.36256, CMake 4.4.3, Python 3.10.11, Git 2.52.0.windows.1. Usar rutas de salida y temporales de la tarea según `AGENTS.md`, y respetar el pin arriba indicado. En Linux puede omitirse `-A x64` y usarse `-DCMAKE_BUILD_TYPE=Release`. La configuración de HOST en Ubuntu requiere `libcurl4-openssl-dev` y `pkg-config`, añadidos a Actions tras detectar su ausencia en la primera ejecución Linux de B11.

```powershell
cmake -S desarrollo/integration/host -B $hostBuild -A x64 "-DCORERPG_SOURCE_DIR=$core" -DTREK_HOST_TESTS=ON -DTREK_HOST_F06_B11_TESTS=ON
cmake --build $hostBuild --config Release --parallel 4 --target host_f06_b11_tests host_navigation_tests host_persistence_tests host_native_tests f05_tests
ctest --test-dir $hostBuild -C Release -L f06-b11 --no-tests=error -V
$affected = '^(host\.(navigation\.|native\.|persistence\.)|f05\.(scenario|authority|recipient|unsupported|scope|stale|reception|duplicate|revalidate|expired|cancel|transition|determinism|corrupt|buffers|population|history|history_fault|process_save|process_load)$)'
ctest --test-dir $hostBuild -C Release -j 4 --no-tests=error --output-on-failure -R $affected
cmake -S $core -B $coreBuild -A x64
cmake --build $coreBuild --config Release --parallel 3
ctest --test-dir $coreBuild -C Release --no-tests=error -j 4 --output-on-failure
```

F06-B ejecuta `test_f06_b_world_reference.py`, `test_generate_starship_instance.py`, `test_generate_civilian_starship.py` y `test_v0_0_1_generator.py`. Actions añade una matriz nativa Linux/Windows al [workflow F06-B](../../../../../../.github/workflows/f06-b-world-reference.yml), con el SHA real en el log. Consultar también la [PR #236](https://github.com/robdor80/Videojuego_StarTrek/pull/236/checks) para las regresiones de H02 y su matriz de sanitizadores.

| Validación local | Resultado |
| --- | --- |
| Generación de referencia y regresiones históricas | PASS 39 + 23. |
| Corte nativo F06-B11 | PASS 8/8. Materialización, evolución directa y por tramos, restauración plana, H04 segmentado, historial anterior, aislamiento, unidades y restauración en un segundo proceso. |
| Regresión nativa HOST/H09 y F05 | PASS 80/80 (60 HOST, incluidos 14 H09, y 20 F05), 10,10 s de CTest. |
| CoreRPG independiente | PASS 374/374, 2,32 s de CTest. |
| Métricas del ensayo | 2.388 registros privados, 1 estrella, 4 planetas, 5 lunas, 4 naves, 1.857 personas (1.755 de tripulación y 102 pasajeros), 402 compartimentos, 50 módulos, 13 registros de evento y 15.000 kg de carga de 60.000 kg iniciales. El guardado inicial incluyó 1.389.133 bytes. Arranque local 5 ms, 16.494.592 bytes de pico residente para el proceso de prueba y 227 ms para la prueba de evolución de 14 puntos. Son observaciones del tamaño probado. |
| Identificadores reproducibles | Sello de autoría B11 `9d337fd2e42315ca17fe547fafd9c40bc34d9816a6c5454a1687a68053c0a244`. SHA-256 del candidato de referencia a 600 s `026a9cccc6be054b9e189e6876a6efda12191ee1c9e64a566d1f8fa3f081cd37`. |

La restauración semántica rechaza un archivo correctamente formado por Core al que se le retiró un atributo de persona, y otro con un hecho privado aprendido indebidamente por el capitán. Ambos conservan intacta la campaña activa. Los casos recuperan las muestras `schema1.hex` y `schema2.hex` y un archivo de historia F04 sin el sector. Las consultas de H09 y las lecturas privadas preservan bytes, reloj y RNG. El arranque, el avance subdividido y la restauración se contrastan con bytes canónicos completos. Así se cubren en conjunto equipamiento, identidades, población y recursos.

## Límites de producto y alcance de B12

- La importación de producción exige perfiles físicos y energéticos aprobados, una política de autoría para decidir qué parte nace y una admisión que corra en el hilo dueño de `SessionOwner` antes de que la campaña se publique. El bootstrap experimental usa la composición real de F04/H09 en un ejecutable de prueba. HOST productivo carece de una selección B11 aprobada. El sello estricto solo admite la revisión QA compilada. Si se distribuyen guardados con una publicación futura, el producto deberá conservar su catálogo versionado o autorizar una migración explícita.
- El pin permite el lote y su avance acotado porque F04 conserva el control de la transacción. `src/timeline.cpp` y `src/campaign_persistence.cpp` de Core solo despachan y restauran el conjunto de operaciones incorporadas. `schema` de F04 exige que Timeline carezca de registros. Para acciones emergentes tipadas habrá que acordar un despacho transaccional y un cursor persistente en la composición de producto o, si estos no pueden satisfacer los invariantes, someter a aprobación una ampliación de Core y un pin posterior. `HistoryPersistence` solo acredita la recuperación y publicación de checkpoints del sector aquí. La compactación de entidades y los presupuestos multirregión no se midieron.
- La revisión global, usada por referencias H09, puede cambiar por la actividad privada del mismo Core. B12 debe distinguir este efecto de invalidación de una publicación de datos. El ensayo acredita exclusión de hechos, lugares y recuentos en las fronteras nativas probadas. Quedan por verificar la compenetración con un cliente de producto cuando exista una política de publicación, el aislamiento de los metadatos observables en ese cliente y la certificación MSI. Las fases C–G mantienen sus propios gates.
- B12 puede auditar el diff desde `c2e4183`, reproducir los dos SHA de datos, comprobar las ocho pruebas por plataforma, comparar los símbolos de la ABI de producto y repetir la restauración con y sin el lote. El test de proceso conserva los identificadores Core emitidos y la hora y verifica el archivo después de continuar. La etiqueta QA y el alcance acotado se deben conservar durante la auditoría.
