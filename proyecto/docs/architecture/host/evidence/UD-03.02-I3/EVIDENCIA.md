# HOST UD-03.02-I3 · Evidencia de compatibilidad histórica F04

**IMPLEMENTADO · PROBADO EN MSI · PENDIENTE DE CERTIFICACIÓN · NO FUSIONADO**

La autorización `HOST-COMPAT-UD-03.02-I3-001` cubre seis campañas históricas F04 y sus continuaciones. El MSI y GitHub Actions ejecutaron esas campañas con el mismo candidato. La auditoría definitiva corresponde a ChatGPT y la fusión sigue sujeta a autorización del propietario. [PR borrador #240](https://github.com/robdor80/Videojuego_StarTrek/pull/240) · [Evidencia estructurada](evidence.json)

## Identidades y procedencia

| Identidad | Revisión |
| --- | --- |
| Baseline contractual HOST y fusión de PR #238 | `8aabe39d7ee6bda8012eb519410ff2a236b4bd25` |
| Registro de autorización I3 | `ea00cccc7fd16947457b1b120d6655606945075e` |
| Código HOST ensayado en el MSI y cotejado en CI | `0ae00b411777768a73a49c8ec9c6ae7cbc56dc7b` |
| Candidato CoreRPG ejecutado | `ec5b1a13bd91179ac7e24fe4e8db86d54e32508a` |
| CoreRPG autorizado históricamente por F04 | `89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98` |
| CoreRPG productor de los oráculos | `63d2401edaf85960b4baaf6b537ae571ba52a439` |
| Evidencia histórica original | `19aaf9746927cac1e0596f7f828497a8b39eac3f` |

La autorización fija el alcance `f04-historical-validation-only` y `production_integration_authorized: false`. El SHA-256 del registro es `7e6dbc2d600ab72de6a1e30d251948eedb59f4dd46c09bee96f14e1f33b03356`. Las huellas de los manifiestos v1 y v2 son `3a065ade86c2d2b6a97e9ec50eaa39387aaf6060b5126ee5f65768a87e022f85` y `1d5a8faf6915c8e710de564818b713d654f30b0b1faecc1b6c3efd788ea5acb7`, respectivamente. La transición F11 tiene SHA-256 `76aa460931fe96e207998948cd14a519df53373514ef1e0cffd877c8b80b8052`. [Infraestructura HOST PR #238](https://github.com/robdor80/Videojuego_StarTrek/pull/238) · [Candidato CoreRPG PR #25](https://github.com/robdor80/CoreRPG/pull/25)

El ejecutor I2 compiló una DLL aislada a partir de los objetos Git del candidato y del contrato F04 congelado. El proyecto CMake, el ejecutor y el auditor son los de I2. Se verificaron los hashes de los originales y de sus copias consumidas, el inventario de fuentes, los binarios y las tres identidades de CoreRPG antes y después de las fases correspondientes. Windows bloqueó la escritura y sustitución de las entradas durante su consumo. `dumpbin /dependents` confirmó que el ejecutor y el auditor importaban `TrekF04HistoricalCompatibility.dll` y `KERNEL32.dll`.

El checkout del MSI usó LF y se verificaron los objetos Git de los pins, los contratos, los manifiestos, la procedencia, los seis oráculos y la evidencia I2 contra el baseline. La autorización I2 se preservó íntegra. El archivo local de F06 conservó el SHA-256 `fbb77bece154f5065fb85b2a4d2e01f3b06d447b455aec632333eb6e08f65033`.

## Campañas oficiales en el MSI

| Perfil | Días | Resultado | Bloques | Hechos cotejados | Máximo residente | Continuación |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| 1 | 365 | PASS | 53 | 41.123 | 1.926 | PASS, día 372 |
| 2 | 365 | PASS | 53 | 47.500 | 2.234 | PASS, día 372 |
| 3 | 365 | PASS | 53 | 177.697 | 8.492 | PASS, día 372 |
| 4 | 365 | PASS | 53 | 382.087 | 18.348 | PASS, día 372 |
| 5 | 365 | PASS | 53 | 433.616 | 21.218 | PASS, día 372 |
| 5 | 730 | PASS | 105 | 866.849 | 21.218 | PASS, día 737 |

El auditor nativo reconstruyó cada bloque a partir de su estado persistido y cotejó su hash canónico con el oráculo original. Se verificaron **370 bloques y 1.948.872 hechos**. Seis procesos nuevos reprodujeron exactamente el futuro congelado de siete días. La residencia máxima fue de 21.218 hechos frente al límite de 65.536. El JSON contiene los hashes del oráculo, de cada futuro, de los registros de fase y del inventario de cada estado persistido.

Entorno local de la prueba con MSI Raider GE78 HX 14VGG, Intel Core i9-14900HX, Windows 11 Pro build 26200, Release x64, MSVC 19.51.36256.0, CMake 4.4.3 y Python 3.10.11. La campaña oficial usó tres trabajos en paralelo.

## Regresiones en el MSI

| Comprobación | Resultado |
| --- | --- |
| Compatibilidad I3 y negativas | PASS, 22 pruebas |
| Selección I2 con el binario archivado | PASS, 22 pruebas |
| Contrato histórico de referencia sobre el binario I3 | PASS, 22 pruebas |
| Campañas estrictas con el pin histórico | PASS, seis campañas, seis continuaciones y seis auditorías de persistencia |
| F04 estable | PASS, 259 pruebas |
| F04 histórico nativo | PASS, 272 pruebas |
| F05 | PASS, 395 pruebas, 134 propias de F05 |
| F11 y lector institucional | PASS, 13 y 17 pruebas |
| HOST nativo | PASS, 234 pruebas |
| HOST Release productivo | PASS, pruebas desactivadas, pin original y ABI C 1 |
| Cliente C del producto | PASS, 5 pruebas |
| SDK nativo de Unreal | PASS, cinco pruebas y cotejo de los dos encabezados y las dos DLL preparadas |
| Regresiones estáticas de F04, F05, F06, H01 y H07 | PASS, 70 pruebas |

La ruta estricta volvió a usar el pin `89a0e4fe4c10fb86a03086f09f034fdd0b3d3d98` en los seis horizontes. Las suites cubrieron determinismo, restauración, reanudación, fallos de persistencia y divergencia forzada. La configuración productiva de F04 estable, F04 histórico, F05, F11 y HOST rechazó el SHA I3. Se verificaron también los dos rechazos cruzados con el ejecutor oficial y los checkouts exactos, antes de crear salidas. El producto Release conservó el pin `76a7b7b485616d8c4994f384a90f123bf333591d`.

Los controladores de F04 estable, F05 y el lector F11 requieren salidas bajo el `laboratorios/` del checkout auditado. La primera invocación local usó rutas hermanas y los controladores las rechazaron. El primer CTest de HOST recibió un prefijo incorrecto del fixture H07. Se corrigió el prefijo para apuntar al `process_save` generado por el lector F11 y se repitieron las 234 pruebas con la misma compilación y la ruta corta de H07. Ninguna de esas correcciones necesitó cambios de código.

## Diagnóstico anterior

Se preservaron los seis diagnósticos I3 de CoreRPG PR #25 y sus seis rechazos oficiales `Executed Core does not match proposed pin`. Su protocolo conserva el identificador histórico `UD-03.02-I2-F04-differential/v1` y el registro interno identifica el SHA I3. Los resultados oficiales de esta entrega provienen de una ejecución nueva bajo la autorización HOST I3. Se preservaron también la evidencia y los rechazos diagnósticos originales de I2. [CoreRPG PR #25](https://github.com/robdor80/CoreRPG/pull/25) · [Evidencia de I2](../UD-03.02-I2/EVIDENCIA.md)

## GitHub Actions

Los seis workflows completaron **25 comprobaciones** en `0ae00b411777768a73a49c8ec9c6ae7cbc56dc7b`.

| Workflow | Resultado | Registro |
| --- | --- | --- |
| F04 authoritative ship operations | PASS (1) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564422) |
| HOST native H02-H06 | PASS (5) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564509) |
| F04 authorized historical compatibility | PASS (1) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564510) |
| F04 proposed historical persistence | PASS (6) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564572) |
| F11 A02-01 native promotions | PASS (2) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564720) |
| F05 P05A integration audit | PASS (10) | [Ejecución](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46445564815) |

Las huellas de los binarios se registraron por entorno. El cotejo MSI–CI confirmó las tres identidades, el registro de autorización, el inventario de fuentes, los seis recuentos, las huellas de los oráculos, los resultados de las auditorías persistidas y los seis futuros. El JSON identifica el artefacto de CI `f04-authorized-compatibility-i3`, su huella y el compilador remoto.

## Reproducción

En PowerShell, preparar un checkout HOST limpio y otro de CoreRPG, y definir las rutas de salida, temporales y validación dentro del laboratorio. Ejecutar los comandos Python desde `$hostAudit`. `$candidateBin` apunta a `build/native/Release` dentro de la salida de la campaña.

```powershell
git -c core.autocrlf=false -c core.longpaths=true worktree add --detach $hostAudit 0ae00b411777768a73a49c8ec9c6ae7cbc56dc7b
git -c core.autocrlf=false clone --no-checkout https://github.com/robdor80/CoreRPG $coreCheckout
git -C $coreCheckout config core.autocrlf false
git -C $coreCheckout fetch origin refs/pull/25/head
git -C $coreCheckout checkout --detach ec5b1a13bd91179ac7e24fe4e8db86d54e32508a
$env:TEMP = $systemTemp
$env:TMP = $systemTemp
$env:F04_TEST_TEMP_ROOT = $referenceTemp
$authorization = 'HOST-COMPAT-UD-03.02-I3-001'
python -B desarrollo/integration/f04/tests/run_history_campaign.py --compatibility-authorization $authorization --core-source $coreCheckout --root $output --all --jobs 3
python -B desarrollo/integration/f04/tests/history_reference.py --compatibility-authorization $authorization --core-source $coreCheckout --profile 5 --days 730 --directory $verifiedReferences
python -B desarrollo/integration/f04/tests/history_reference_tests.py --bin $candidateBin
python -B desarrollo/integration/f04/tests/history_compatibility_tests.py --compatibility-authorization $authorization --bin $candidateBin --core-source $coreCheckout --scratch $testScratch
```

El JSON contiene los comandos de las regresiones y los hashes de sus registros. El checkout comprobado es el ancla de los resultados. Este ensayo cubre Windows x64. Unreal interactivo y Android/ARM64 físico quedan fuera de su alcance.

## Retención para la auditoría

Se eliminaron 4.817.773.393 bytes medidos de compilaciones, copias de fuentes y temporales propios. Se conservan 736.190.395 bytes en `laboratorios/host/i3-official/retained` con los registros de las seis campañas y continuaciones, la evidencia de las regresiones y CI, las huellas, los binarios aislados, y el estado persistido de 730 días. El auditor verificó de nuevo los 866.849 hechos desde esa copia retenida. La copia es prescindible una vez cerrada la auditoría de ChatGPT. Los laboratorios y diagnósticos anteriores permanecen íntegros.
