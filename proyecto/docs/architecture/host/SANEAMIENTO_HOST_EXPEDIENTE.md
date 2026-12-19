# Expediente de subsanación HOST

**Destinatario:** Corrector Maestro. **Profundidad:** ALTA. **BASE auditada y de trabajo:** `d1171225616d688317511b26cbc031c659e730df`. **Cambio técnico probado:** `9af89e4c1c3de4e06cd4da5300513a11a64d3ca7`. La descripción de la PR registra el HEAD completo de publicación y sus checks ordinarios. El corte remoto de `main` al iniciar coincidía con el auditado. [Orden de Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7867211725) · [Registro de Data](https://github.com/robdor80/Videojuego_StarTrek/pull/331#issuecomment-7867086724) · [PGAD](../../PROTOCOLO_GENERAL_AUDITORIA_DOT.md).

## Matriz de impacto

| Alcance | Cambio y resultado esperado | Evidencia y límites |
|---|---|---|
| HOST-01 · P1 · Continuar | El recorrido paginado trata la ausencia comprobada de `slots` como una campaña vacía y contabiliza su avance. Un objeto inválido en esa ruta sigue pasando por la apertura validada. | C público y procesos nuevos con una campaña incompleta y después con más de un tramo de paginación entre campañas sanas. Se comprueban orden, integridad, cursor, validación y restauración. El listado sigue siendo de solo lectura y una campaña vacía se omite antes de abrir registros o versiones. |
| HOST-02 · P2 · Carrera/Promoción | Cada observación conserva el resultado tras un poll que consume su ticket. Después de `RETRY` se reintenta solo la vigencia, una vez por recorrido. Se descartan observaciones al invalidar o perder el mundo, y se publica un resultado sin hechos ante una caducidad terminal. | Se comprueban cambios de época y generación, el descarte al soltar el mundo, el límite de observaciones, la reserva de CLOSE, la liberación de tickets y la revalidación de vistas en caché. Los hechos y su vigencia siguen bajo autoridad del HOST nativo. |
| HOST-03 · P3 · Historia HOST y 03B | Dos índices reflejan el cierre histórico de #183 y la conciliación #262. El registro de deudas 03B añade el acta de integración técnica parcial #343. | Se mantienen los estados T05 físico, T06/T07 producción y T14-B `NOT_RUN`, además del fallo procedural heredado. [#183](https://github.com/robdor80/Videojuego_StarTrek/pull/183) · [#262](https://github.com/robdor80/Videojuego_StarTrek/pull/262) · [Acta #343](https://github.com/robdor80/Videojuego_StarTrek/pull/343#issuecomment-7840193433) |
| ABI, producto y perfiles | La revisión de CoreRPG de HOST es `76a7b7b485616d8c4994f384a90f123bf333591d`. Se mantienen contratos ABI, datos de campañas y composiciones base y A2. | Pruebas existentes de admisión, persistencia, lectura institucional, integración y producto Release. Alcance físico y productivo pendiente. |
| Ramas | La operación administrativa queda restringida a las 21 candidatas y a sus SHA publicados. #236, #95 y las otras 59 ramas inventariadas se preservan. | [Manifiesto](SANEAMIENTO_HOST_MANIFIESTO.md) · [Registro de limpieza](SANEAMIENTO_HOST_LIMPIEZA.md) |

## Reproducciones y resultados

Cloud Linux con GCC 14.2.0, CMake/CTest 3.31.6, Python 3.12.14 y PowerShell 7.4.22 para validar el script. Se usó un checkout limpio de CoreRPG en el pin indicado arriba.

| Comprobación | BASE | Cambio técnico |
|---|---|---|
| `host.academy.abi_incomplete_campaigns` | `FAIL` reproducido con la regresión nueva contra la biblioteca de BASE. El catálogo del conjunto sano pasó y, al añadir una campaña sin `slots`, devolvió `PATH_REJECTED` (20) en lugar de `OK` (0). | `PASS`. Una campaña incompleta frente a una sana. Después, 561 incompletas antes, entre y después de tres campañas sanas, 132 filas, cursor incluso en páginas vacías, restauración de dos versiones con identidad y hechos conservados, y rechazo de ruta y registro dañados. |
| HOST-02 · métodos del subsistema, arnés C++17 | `FAIL` reproducido. `PollInstitutional` consumió el ticket con `OK` y publicó `GENERATION_EXPIRED` cuando el `current` simulado devolvió `RETRY`. | `PASS` en seis escenarios. Confirmación tras RETRY reiterado, expiración por época, expiración por generación observada, detach, pérdida del vínculo con el mundo e invalidación. Se verificaron la reserva de CLOSE, liberación del cupo, protección de la caché y ausencia de segundo poll. |
| SDK sin motor · CTest `juego/UE5/StarTrekRPG/Build/Tests` | — | `PASS` 6/6. Incluye la regresión mantenida `unreal_sdk.institutional_read`, la negociación y el flujo de menú de Academia. |
| Lectura F11 y fixture de carrera | — | `PASS` 17/17 mediante el driver nativo existente `f11_host/run_native.py`. |
| HOST nativo, F04 y F05 | — | `PASS` 390/390, sin omitidas: 235 HOST, 21 F04 y 134 F05. Incluye la regresión del catálogo, persistencia y procesos de guardado/carga, 18 casos H07 y la ABI institucional. |
| HOST A2 | — | `PASS` 21/21. T14-A nativo, 14 casos de navegación, ciclo ABI y catálogo, paginación y persistencia de Academia. |
| Producto Release con tests desactivados | — | `PASS`. Inspecciones de frontera, exportaciones, pin y negociación ABI1. Consumidor independiente 5/5 y SDK 6/6 contra esa biblioteca. |
| Unreal Editor/Win64 y puertas físicas | — | `NOT_RUN`. El ejecutor Linux carece del motor. El SDK se ejecutó como binario C++ headless y la matriz ordinaria de GitHub Actions limita Win64 a las pruebas nativas y de SDK. |

El arnés C++17 de reproducción ejecutó los cuerpos de `PollInstitutional`, `GetInstitutional`, `Detach`, `InvalidateInstitutional`, `CheckAdmission` y la comprobación de vigencia de cada revisión contra dobles de contenedor, mundo y API. El doble devolvió `OK` al poll una vez y `RETRY` en la comprobación inmediatamente posterior. Después de uno o varios recorridos devolvió `OK` o expiración según el caso. Es una prueba headless complementaria a la prueba versionada del flujo en `HostInstitutionalReadTest.cpp`.

### Repetición

- HOST base. Configurar `desarrollo/integration/host` con `-DTREK_HOST_TESTS=ON -DCMAKE_BUILD_TYPE=Release -DCORERPG_SOURCE_DIR=<checkout-del-pin>`. Seleccionar `host.academy.abi_incomplete_campaigns` con CTest para el caso focal. Para BASE, ejecutar sus binarios de producto con las pruebas nuevas y el consumidor C actualizado. Para la selección ampliada se usó la lista de targets de la matriz nativa HOST y el patrón `^(host\.|f05\.|f04\.(history_faults|thread|scope|identity|class|buffers|determinism|population_.*|process_save|process_load)$)`. [Definición de CI](../../../../.github/workflows/host-h02-native.yml)
- Lectura institucional. Ejecutar `python desarrollo/integration/f11_host/run_native.py --core-source <checkout-del-pin> --output <salida-f11> --parallel 3`. Usar `TREK_HOST_H07_FIXTURE=<salida-f11>/build/f11/process` para las pruebas de HOST. Cobertura de H07 sobre admisión, consultas y ABI por `ctest -R '^host\.h07\.'`.
- SDK. Configurar `juego/UE5/StarTrekRPG/Build/Tests` con `HOST_SDK_INCLUDE` apuntando a `desarrollo/integration/host/include` y `HOST_LIBRARY` a la biblioteca compilada. Ejecutar build y CTest.
- A2. Configurar `desarrollo/integration/host/a2` con los mismos flags nativos. Compilar `host_navigation_tests`, `host_abi_tests`, `host_academy_abi_tests` y `host_academy_persistence_tests`. Seleccionar `host.valhalla_a2.T14-A`, `host.navigation.*`, `host.abi.lifecycle`, `host.abi.unsupported_academy_open` y `host.academy.abi_{lifecycle,process,pagination,incomplete_campaigns}`.
- Producto base. Configurar `desarrollo/integration/host` con `-DTREK_HOST_TESTS=OFF` y compilar `TrekHost` en Release. Ejecutar `tests/inspect_product.py` y `tests/inspect_abi.py` con el directorio compilado. Compilar y ejecutar además el CTest de `tests/product_consumer` con `TREK_HOST_RUNTIME` apuntando a la biblioteca resultante.

## Expediente abierto

Persisten las puertas físicas y productivas registradas. El fallo procedural heredado de 03B conserva su estado. Quedan pendientes el registro local posterior de las ramas y, tras verificarlo, la única solicitud PGAD a Data sobre el HEAD definitivo. Control Maestro conserva la ratificación y la fusión. [Registro de limpieza](SANEAMIENTO_HOST_LIMPIEZA.md) · [Deudas de 03B](../../roadmap/master/fases/F04/VAL-COR-03B_DEUDAS_INTEGRACION.md).

Los artefactos temporales de Cloud se generaron en `laboratorios/saneamiento-host/`. Este expediente conserva los resultados y el procedimiento. La descripción de la PR registra el cierre del laboratorio y el estado de CI en el HEAD publicado.
