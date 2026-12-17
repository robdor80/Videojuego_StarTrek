# COR-05-C2 · Candidato F06

**17/12/2026 UTC · Draft para Corrector Maestro · Alcance técnico de QA.** La puerta de los dos recursos gráficos de #215 queda bloqueada por falta de licencia verificable. La aceptación física MSI/UE5.9, la certificación de F06 y H09-P02 siguen pendientes. Auditoría Data conforme al PGAD v1.0 a cargo de Corrector Maestro.

## Identidad y mandato

- Base `main` limpia, cotejada en el remoto antes de ejecutar: `2d690ea390c27ab9f59731ca1ac31fd8fb14c827`. Rama `codex/cor-05-c2-f06`. Corte funcional `57e759c2b7143f67bdedf97493a10e1700e7195a`, árbol `f01609d39f72f478f459ce6f5bc0803ed461aec0`. Los commits de evidencia posteriores son documentales. El HEAD publicado, el merge sintético, los estados y los artefactos de CI se registran en la PR.
- Pin F05/HOST/F11/F06 `76a7b7b485616d8c4994f384a90f123bf333591d`, cotejado con el checkout limpio de Core. Se preservan también los pins separados de F04 estable (`c147d81ed069da2e09149613ab02cbc3ebe95a4a`) y F04 historial (`89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98`).
- [Acta y reservas P2/P3](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7804915202), [orden C2](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7804918426), [prompt ratificado](COR-05-C1_PROMPT_CODEX.md), [expediente](COR-05-C1_EXPEDIENTE.md), [diagnóstico #336](COR-05-C_CONSOLIDACION.md) y [PGAD](../../../../PROTOCOLO_GENERAL_AUDITORIA_DOT.md).

## Reproducción focal HOST

| Dato | Revisión | Comprobación |
|---|---|---|
| Workflow histórico efectivo, reconstrucción | Merge de PR `af1db3af82bf5496d6b764e9f1ea40486da3e823`, parents `0c39542611d60c1c519636d87837eda19870a2fa` y `20fafcf9cd76dea0fbcabd6d840698660918a644`. Blob `6fc2d6bd6d03423aa0ca9b7cb72d35ea38c3976d` | El [run pull_request](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48076736496) registra la ruta `.github/workflows/host-h02-native.yml` y el comando que exige H07. El blob del merge coincide con el blob de main. El registro del run no exportó directamente `GITHUB_WORKFLOW_SHA`. |
| Checkout realmente compilado | `20fafcf9cd76dea0fbcabd6d840698660918a644` | Checkout explícito de `pull_request.head.sha` y `git rev-parse HEAD` en los [logs Linux](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48076736496/job/147513608457), [ASan](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48076736496/job/147513608219) y [MSVC](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48076736496/job/147513608346). El workflow que contiene ese checkout antiguo tiene blob distinto `eddeacc679d6acbddeecf775757998a02916918f`. |
| Core histórico ejecutado | `76a7b7b485616d8c4994f384a90f123bf333591d` | HEAD de Core y argumento `CORERPG_SOURCE_DIR` registrados en el run. |
| CMake HOST | Histórico `0d4fd37c0b14cb20ba3ff65a0d9a2ee44b1cb801`. Base y candidato `f3aa49eaf291b6a7650d97575768da8ad2cccdae` | Con tests habilitados y el mismo Core, la configuración histórica genera Makefiles. Construir solo H07 reproduce código de salida 2 y [target ausente](COR-05-C2_EVIDENCIAS/host-206-target.txt). El candidato genera H07 admisión, H07 consultas, ABI institucional y M0. El producto no enlaza `TrekF11TrialHost`. |

Los tres fallos históricos ocurrieron al resolver el target H07, después de compilar M0. Linux y ASan registran `No rule to make target`; MSVC registra `MSB1009`. La reproducción focal pasó como reproducción del fallo esperado. El resultado histórico no acredita una aserción F06 ni la CI del candidato. Los artefactos históricos se mantienen en el run original. Se reutilizaron los logs publicados sin repetir las tres suites antiguas.

## Disposición y compatibilidad

La [matriz final de 89 rutas](COR-05-C2_DISPOSICION.csv) coteja cada blob de C1 contra Git e identifica origen, destino, decisión, pruebas y razón. Incluye 47 incorporaciones, 24 rutas de main conservadas, 10 reconciliaciones, 6 exclusiones en custodia y 2 recursos bloqueados. Los siete refs de PR conservaron los SHA de la orden durante el cotejo. El árbol completo de #212 y #206 coincide en `f8686a35e2263a22e9002bf0507cf3b46955eeb4`. Se incorporó el archivo de especificación de #212 desde ese árbol.

- **#91** aporta el puerto, observación y persistencia sobre F04 y el disparo condicionado de una orden F05 ya validada. Se cotejó el delta del overlay, el esquema y el runtime. El candidato conserva el anclaje certificado `history_reference_v2` y las diez sustituciones exactas del derivado de #206. Los archivos F04, sus oráculos y los CMake F04/F05/F11/HOST quedan en sus blobs de base. El puente original tiene SHA-256 `00fd3c825fb69c9d5e52e3932484c51b68c2a28724b126bae7adffaa1e0e1fb1` y el oráculo v2 conserva el blob `dc7dab48b3950f64eb623fc3276f6184b6fd0d4c`.
- **#96 y #97** aportan la guardia, lectura rápida, navegación observada y seguimiento. Se cotejaron las diferencias de adquisición naval, temporización, archivos de guardia y disposiciones de interfaz. Los estudios temporizados del banco de ocho horas conviven con el análisis inmediato de ASTER_X1. Los informes crudos antiguos se conservan en su origen. Se mantuvieron los JSON de menú y acciones de main con la precedencia DEC-0021, así como R2 y los README vigentes de fase y Sensores.
- **#206, #213 y #215** se reconciliaron por capa. Se conserva `WorldState` único, guardado de Core, autorización F05, exposición limitada de observaciones, tres zonas/cuatro vistas, ciencia, interrupción y reanudación, seguimiento, exportación y persistencia en otro proceso. El radar cenital y de perfil se construye con coordenadas públicas, radio angular fijo y convención de orientación ASTER QA. La evidencia de posición archivada y el rumbo observado condicionan las flechas. La señal perdida conserva su última posición observada. La prueba histórica de composición con ambos PNG mantiene sus aserciones y su modo predeterminado. El modo `--without-art` comprueba radar y layout disponibles y exige la indicación visible del bloqueo.
- **Generación**. F06 CMake llama a `enrich_aster_f06_v1.py`, que importa `astro_physics_v1.py`. Se incluyen esa cadena directa y sus diez pruebas. El paso produce una entrada privada del instrumento dentro de la compilación, separada de las mediciones de F06. Se custodian el generador sectorial, sus pruebas, la especificación general y su workflow. #236 y #95 conservan su independencia. F04/HOST producto no incorporan productor QA ni emisor F11.
- **HOST y F11**. Se cotejaron `host-h02-native.yml`, sus filtros, el checkout explícito, las listas de targets y los modos de producto. El hook F05 dispara la matriz existente por `desarrollo/integration/f05/**`. La lectura privada F11 se compone por `F11_HOST_READ_ONLY=1` en su consumidor, con las pruebas de emisión y lectura en la composición aislada habitual. El workflow F06 propio registra `GITHUB_WORKFLOW_SHA`, checkout compilado, SHA de evento, pin y checkout de Core. Ejecuta las variantes Linux, MSVC y F06 con ASan/UBSan sobre la misma PR.

## Procedencia de los PNG de #215

Se verificaron los WebP en [academiaflota@0a46971059950bb234ec6fd5114cee03cb2c5984](https://github.com/robdor80/academiaflota/tree/0a46971059950bb234ec6fd5114cee03cb2c5984/holodeck/sensors-v03/assets) y los PNG en el SHA ratificado de #215. Pillow 13.0.0 comparó las dimensiones y los bytes de píxeles decodificados como RGBA. Resultado: identidad exacta por cada par, sin cambio de proporciones. La licencia de incorporación no figura en la metadata, árbol de licencias ni README de la fuente consultada. Los archivos se mantienen en custodia histórica. El candidato arranca con la indicación «imágenes pendientes».

| Recurso | Blob Git WebP | SHA-256 WebP | SHA-256 PNG | Dimensiones |
|---|---|---|---|---|
| Perfil | `12cb52e559a8d1b9478ff3794b73efdc071b37f5` | `c544369d88fd613108fe26526cca506898ec1a733bb0de274696ec0f35785849` | `6f453b493a747b78c6883414ba3ccb0c8dfe07f4764455324b00cf5372f09cb7` | 1672×941 |
| Cenital | `e5a35d4e2081006b44a0580b0ef18e0c59716866` | `3dcbc05a5c860787a7ce381ee226955206714dcf52dfebedf99b447f46af7eaf` | `1c6cc1f137b81a1b6edc057fefe01337e10bd2098c76563c9598a5002048b3f8` | 1086×1448 |

## Evidencia local y matriz final

Linux Debian 13, GNU C++ 14.2.0, CMake/CTest 3.31.6, Python 3.12.14. Los resultados locales iniciales se recogieron sobre el árbol candidato antes de confirmar el corte funcional. El único cambio nativo entre la ejecución inicial y `57e759c2b7143f67bdedf97493a10e1700e7195a` fue eliminar espacios al final de dos líneas en `f06_runtime.inc`. La CI usa el checkout que identifica su propio `provenance.json`.

| Verificación | Resultado | Evidencia |
|---|---|---|
| Reproducción focal y target candidato | FAIL esperado en #206. PASS de generación H07/ABI en candidato. | [Log](COR-05-C2_EVIDENCIAS/host-206-target.txt) |
| F06 nativo, autoridad y negativos, ABI de equipamiento, ASTER_X1 540 ticks, guardado/carga en proceso nuevo, regreso a contexto de UX | PASS 45/45 | [JUnit](COR-05-C2_EVIDENCIAS/f06-linux.xml), [ASTER_X1](COR-05-C2_EVIDENCIAS/aster-x1.json), [UX](COR-05-C2_EVIDENCIAS/aster-ux.json) |
| F04/F05 focal, historial, identidad, permisos, guardado/carga | PASS 16/16 | [JUnit](COR-05-C2_EVIDENCIAS/f04-f05-linux.xml) |
| F11 aislado y fixture confirmada para HOST | PASS 17/17 | [JUnit](COR-05-C2_EVIDENCIAS/f11-linux.xml) |
| Guardia independiente de ocho horas | PASS 28.800 ticks a ×15, ×30 y ×60 | [Métricas](COR-05-C2_EVIDENCIAS/ocho-horas.json) |
| Proyección, física y H01 | PASS 3 + 10 + 11. Catálogo validado con 25 entradas de metadatos. | [Log](COR-05-C2_EVIDENCIAS/linux-resumen.txt) |
| MSVC, ASan/UBSan, Core nativo completo, HOST producto, UX Tk y guardia a ×1 real | Consultar la ejecución asociada al HEAD de la PR. NOT_RUN en este corte de evidencia local. | Artefactos de Actions con logs, JUnit y revisiones. |
| Arte y aceptación física | NOT_RUN. Licencia de los PNG pendiente. MSI/UE5.9 físicos reservados al propietario. | Acta y bloque de procedencia anterior. |

### Relojes de los umbrales de 3 s y 2 s

- **Adquisición ≤3 s.** En la especificación histórica de ASTER_X1, el evento inicial es la entrada observable del carguero/romulano/desconocido o reaparición de la nave antes oculta en los ticks 60, 150, 240 y 390. El runner registra entrada de fixture, recepción Core y publicación utilizable F06 con su reloj monotónico nativo. Tk registra la recepción y el render después de `update_idletasks()` con el monotónico de Python. La demora a la ficha Tk se calcula desde `wall_origin + tick` según la guardia ×1. Se reportan ambas mediciones por separado; los relojes de procesos no se restan entre sí. La prueba exige cuatro publicaciones en los ticks previstos, ambas duraciones ≤3 s y duración real de la corrida entre 538 y 550 s. Los ticks acelerados y tiempos de protocolo local no sustituyen esa prueba.
- **Análisis ≤2 s.** El reloj monotónico comienza al invocar la acción `SCAN` sobre el objetivo observado. Termina tras procesar Tk y comprobar el hallazgo adicional de presión parcial de O₂ en la ficha de resultados. La prueba exige ≤2 s y ausencia de barra de progreso para el análisis rutinario. La medición es Tk con runner nativo en el entorno que indica el artefacto. La prueba física MSI se mantiene por separado.

### Comandos principales

Con `LAB` como laboratorio aislado de la tarea, `CORE` como checkout limpio fijado al pin, y `HIST` como checkout histórico de #206:

```sh
cmake -S "$HIST/desarrollo/integration/host" -B "$LAB/host-historico" -DTREK_HOST_TESTS=ON -DCMAKE_BUILD_TYPE=Release -DCORERPG_SOURCE_DIR="$CORE"
cmake --build "$LAB/host-historico" --config Release --target host_h07_admission_tests
cmake -S desarrollo/integration/host -B "$LAB/host-linux" -DTREK_HOST_TESTS=ON -DCMAKE_BUILD_TYPE=Release -DCORERPG_SOURCE_DIR="$CORE"
cmake --build "$LAB/host-linux" --target help
cmake -S desarrollo/integration/f06 -B "$LAB/f06-linux" -DCMAKE_BUILD_TYPE=Release -DCORERPG_SOURCE_DIR="$CORE"
cmake --build "$LAB/f06-linux" --config Release -j 3 --target f06_tests f06_equipment_tests f06_aster_runner f04_tests f04_history_faults f05_tests f05_delegation_tests f05_integration_audit_tests
ctest --test-dir "$LAB/f06-linux" -C Release -j 3 --no-tests=error -R '^f06\.' --output-on-failure --output-junit "$LAB/f06-linux.xml"
ctest --test-dir "$LAB/f06-linux" -C Release -j 2 --no-tests=error -R '^(f04\.(history_faults|thread|scope|identity|class|buffers|determinism|process_save|process_load)$|f05\.(auth|authority|execution|process_save|process_load|p02_process_save|p02_process_load|p05a_I_process_save|p05a_I_process_load)$)' --output-on-failure --output-junit "$LAB/f04-f05-linux.xml"
python desarrollo/integration/f11_host/run_native.py --core-source "$CORE" --output "$LAB/f11" --parallel 2
python desarrollo/integration/f06/qa/test_aster_spatial.py
python desarrollo/tools/generation/test_astro_physics_v1.py
python desarrollo/integration/f06/build_ship_visual_catalog.py --check sistemas/gameplay/ship_operations/consoles/sensors/ships_visual_catalog.json
python desarrollo/tools/validation/test_host_h01_contracts.py
```
