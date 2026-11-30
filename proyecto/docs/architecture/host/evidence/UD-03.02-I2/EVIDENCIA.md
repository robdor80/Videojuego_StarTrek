# HOST UD-03.02-I2 · Evidencia de compatibilidad histórica F04

**IMPLEMENTADO · PROBADO EN MSI · PENDIENTE DE CERTIFICACIÓN · NO FUSIONADO**

La autorización `HOST-COMPAT-UD-03.02-I2-001` habilitó exclusivamente las seis campañas históricas F04. Las seis completaron campaña real, reanudación en otro proceso y auditoría independiente de hechos persistidos. Se cotejaron **370 bloques** y **1.948.872 hechos** acumulados entre campañas, además de los seis futuros de siete días. La certificación definitiva de I2 corresponde a la auditoría de cierre. [PR borrador #238](https://github.com/robdor80/Videojuego_StarTrek/pull/238)

## Identidades y alcance

| Identidad | Revisión |
| --- | --- |
| Baseline contractual HOST | `757f83c49018951a625502f2a60c9494a5385257` |
| Código del ejecutor HOST en el MSI | `f0874a5849713ac11a1bf1e8aed2111510e8fd00` |
| CoreRPG candidato ejecutado | `14dfb1855a55c74a7578124059a309ca96ae74fc` |
| CoreRPG autorizado históricamente por F04 | `89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98` |
| CoreRPG productor de oráculos | `63d2401edaf85960b4baaf6b537ae571ba52a439` |
| Commit de evidencias originales | `19aaf9746927cac1e0596f7f828497a8b39eac3f` |

El registro versionado se verifica contra el commit HOST. Vincula las seis combinaciones de perfil y duración, el baseline, la procedencia F11 y las tres identidades de CoreRPG. La huella SHA-256 del registro es `8e6ad7f3addea2f0cdcc2cd4303a18dd8ac3ebb1d1f735606ea9a3f57a6a0ed4`. Las huellas de los manifiestos son `3a065ade86c2d2b6a97e9ec50eaa39387aaf6060b5126ee5f65768a87e022f85` para v1 y `1d5a8faf6915c8e710de564818b713d654f30b0b1faecc1b6c3efd788ea5acb7` para v2. La autorización prohíbe la integración en producción.

Para validar otro candidato, una revisión HOST debe incorporar una entrada independiente en `tests/compatibility/authorizations.json`. El ID explícito selecciona esa autorización y el checkout limpio aporta el SHA realmente compilado. Cada autorización requerirá sus propias ejecuciones y evidencias.

El ejecutor compila desde los objetos Git exactos de CoreRPG y las fuentes F04 congeladas, en un proyecto CMake independiente con una DLL de certificación propia. Conserva History v1, el volumen original, la autoridad de CoreRPG y los procesos nativos originales. Verifica fuentes, procedencia, oráculos originales y consumidos y huellas de artefactos antes y después de cada fase pertinente. Durante la ejecución, Windows impide la escritura y la sustitución de los inputs sujetos a bloqueo. El modo estricto conserva su pin, y F04 estable, F05, F11, HOST y el SDK de Unreal conservaron sus revisiones de producción.

MSI Raider GE78 HX 14VGG, Intel Core i9-14900HX, Windows 11 Pro build 26200, MSVC 19.51.36256.0, cmake version 4.4.3, Python 3.10.11, Release x64. El ejecutor y el auditor importan la misma DLL de certificación y `KERNEL32.dll`. El JSON contiene las huellas de los binarios, fuentes y registros de fases, y los comandos de regresión. [Evidencia estructurada](evidence.json)

## Campañas oficiales en el MSI

| Perfil | Días | Resultado | Bloques | Hechos originales | Máximo residente | Día futuro |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 1 | 365 | PASS | 53 | 41.123 | 1.926 | 372 |
| 2 | 365 | PASS | 53 | 47.500 | 2.234 | 372 |
| 3 | 365 | PASS | 53 | 177.697 | 8.492 | 372 |
| 4 | 365 | PASS | 53 | 382.087 | 18.348 | 372 |
| 5 | 365 | PASS | 53 | 433.616 | 21.218 | 372 |
| 5 | 730 | PASS | 105 | 866.849 | 21.218 | 737 |

El auditor reconstruyó cada bloque persistido y cotejó su hash canónico con el oráculo congelado. La residencia máxima observada fue 21.218 frente al límite original de 65.536. Cada campaña confirmó las identidades emitidas y reprodujo el mismo futuro en otro proceso.

## Regresiones y rechazos

- F04 estable pasó 259 pruebas. F04 histórico pasó 271 pruebas nativas, 22 pruebas contractuales y las seis campañas por la ruta estricta con el pin histórico.
- F05 pasó 395 pruebas de integración, incluidas 134 propias. F11 pasó 13 pruebas y el lector HOST de F11 pasó 17.
- HOST pasó 234 pruebas. La compilación productiva con pruebas desactivadas confirmó ABI C 1, el pin original y la identidad del bridge. La preparación del SDK de Unreal pasó las cinco pruebas nativas. La sesión interactiva de Unreal quedó fuera del ensayo.
- La suite de compatibilidad pasó 21 pruebas. Comprobó las tres identidades y 20 pruebas de límites, que abarcan SHA incorrectos, manifiestos y registros alterados, revisiones discrepantes, fuentes y oráculos modificados, horizontes ajenos, sustitución de binarios, cambios de entradas durante el consumo, divergencia nativa, rechazo por defecto y protecciones de F04, F05, F11 y HOST.
- Los manifiestos, la procedencia, las aceptaciones históricas, los seis oráculos, el CMake F04, los pins y el código funcional tienen los mismos objetos Git que el baseline. El checkout principal ya mostraba el manifiesto v1 con CRLF. El ensayo histórico se ejecutó desde una copia limpia con los bytes LF registrados. HOST H07 requirió el fixture del lector F11 y una ruta corta de trabajo en Windows, tal como permite su CMake.
- El fichero local de F06 permaneció íntegro y fuera de la PR. SHA-256 `fbb77bece154f5065fb85b2a4d2e01f3b06d447b455aec632333eb6e08f65033`.

## Diagnóstico anterior

Se verificó `UD-03.02-I2-audit-evidence.zip` contra su fichero `.sha256`, sus **891 archivos** y el índice `SHA256SUMS`. La huella del ZIP es `d13cebc0a566138e7b7e4caf85f3221970bccbdd59c2d2b77bfc6aad9e685cf9`. El protocolo `UD-03.02-I2-F04-differential/v1` conserva seis PASS diagnósticos y seis FAIL oficiales de procedencia por el pin propuesto. La PR #20 de CoreRPG sigue en borrador y contiene el marcador literal `$checksum`. El paquete y la PR #20 se preservaron. [PR #20 de CoreRPG](https://github.com/robdor80/CoreRPG/pull/20)

## GitHub Actions

Los resultados siguientes corresponden a `46e7bf7f6556d8306ae7303ec7defdfd3885ef48`. El código del ejecutor coincide con el ejercitado en el MSI. La PR muestra las comprobaciones de su HEAD y el JSON identifica las ejecuciones archivadas.

Las 25 comprobaciones de los seis workflows finalizaron correctamente en el SHA de código.

El artefacto del candidato fue cotejado con los resultados del MSI. Los seis recuentos de bloques y hechos, las huellas de los oráculos y los seis futuros coinciden. El runner Windows de GitHub usó MSVC 19.52.37029.0.

| Workflow | Resultado | Registro |
| --- | --- | --- |
| F11 A02-01 native promotions | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850565) |
| F04 authoritative ship operations | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850520) |
| F04 authorized historical compatibility | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850821) |
| HOST native H02-H06 | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850647) |
| F04 proposed historical persistence | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850466) |
| F05 P05A integration audit | success | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46396850731) |

## Reproducción y retención

En PowerShell, `$hostAudit` identifica un checkout limpio, `$coreCheckout` el checkout exacto de CoreRPG y las demás variables rutas desechables. Ejecutar los tres comandos Python desde `$hostAudit`. La suite de negativas se versionó en el commit de pruebas identificado en GitHub Actions. `$candidateBin` corresponde al directorio `build/native/Release` creado por la campaña.

```powershell
git -c core.autocrlf=false -c core.longpaths=true worktree add --detach $hostAudit 46e7bf7f6556d8306ae7303ec7defdfd3885ef48
python -B desarrollo/integration/f04/tests/run_history_campaign.py --compatibility-authorization HOST-COMPAT-UD-03.02-I2-001 --core-source $coreCheckout --root $output --all --jobs 3
python -B desarrollo/integration/f04/tests/history_reference.py --compatibility-authorization HOST-COMPAT-UD-03.02-I2-001 --core-source $coreCheckout --profile 5 --days 730 --directory $verifiedReferences
python -B desarrollo/integration/f04/tests/history_compatibility_tests.py --bin $candidateBin --core-source $coreCheckout --scratch $testScratch
```

La limpieza liberó **al menos 2.695.159.238 bytes medidos** en la carpeta de la tarea. Once carpetas de compilación o temporales se eliminaron en el primer intento, antes de registrar sus tamaños. Se conservan **721.858.660 bytes** para la auditoría, con los registros nativos, las huellas, las regresiones y el estado persistido de 730 días junto con los binarios de campaña y auditoría. El auditor volvió a verificar los 866.849 hechos desde el estado retenido. Los laboratorios anteriores y el paquete de CoreRPG permanecen íntegros.
