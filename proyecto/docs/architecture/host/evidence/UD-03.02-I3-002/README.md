# HOST UD-03.02-I3-002 — Recertificación de la incidencia CoreRPG #27

**PREPARADO · EJECUCIÓN PENDIENTE · NO CERTIFICADO · NO FUSIONADO**

Autorización HOST-COMPAT-UD-03.02-I3-002. CoreRPG 83bbecce496bbdd664caf4ce6871ed951229218f, PR https://github.com/robdor80/CoreRPG/pull/35.
Baseline HOST d49024854eb0eda5cbbe9c96432e1f995d5bbcca, PR #240 fusionada y CI posterior 5/5 PASS.
Manifiesto SHA-256 1d5a8faf6915c8e710de564818b713d654f30b0b1faecc1b6c3efd788ea5acb7.
Alcance exclusivo f04-historical-validation-only; producción no autorizada.

Se conservan I2 e I3-001, el ejecutor, el auditor, los contratos, los pins, los oráculos y las evidencias originales. No se repiten las campañas de candidatos anteriores. Las pruebas negativas cubren los seis pares ordenados de candidatos diferentes. CI selecciona I3-002 y etiqueta el artefacto separadamente.

## Ejecución MSI (sin Codex)

Desde la copia principal HOST, usar PowerShell y Git/MSVC/CMake/Python 3.10+. Obtener el SHA exacto de código revisado de la PR de recertificación. Crear un laboratorio nuevo bajo laboratorios/host, y un worktree limpio denominado h en él, con LF y rutas largas. No cambiar de rama en la copia principal. El lanzador versionado es:

`python -B desarrollo/integration/f04/tests/compatibility/run_i3_002_msi.py --host-sha <SHA HOST exacto> --jobs 3`

Ejecutar desde el worktree h. El script valida identidades, manifiesto y registro, crea un clon CoreRPG propio, ejecuta las seis campañas oficiales, pruebas de referencia y compatibilidad, auditoría repetida de 730 días y las seis campañas estrictas con pin histórico original, además de sus regresiones nativas. La salida se escribe en r dentro del laboratorio; nunca se sobrescribe una ejecución existente. Ante error conservar logs, no repetir sobre la misma salida.

Entregar MSI-RESULTADO.json y conservar el laboratorio hasta auditoría. El JSON contiene resultados de campañas, hashes de logs, huellas nativas, entorno y códigos de salida. Los resultados locales no certifican por sí mismos. No se ejecutan localmente las otras regresiones de producción en este lanzador; contrastarlas con CI de la PR, y repetir localmente si la auditoría lo exige. No se realiza limpieza automática ni se publica material local automáticamente; aplicar AGENTS.md una vez registradas las evidencias. No borrar laboratorios anteriores.

## Criterios de cierre

6/6 campañas oficiales y estrictas; 370 bloques y 1.948.872 hechos oficiales; seis continuaciones en procesos nuevos; 22 pruebas de referencia y 22 de compatibilidad (seis rechazos cruzados dentro de un caso); auditoría nativa; CI y regresiones aplicables aprobadas; coincidencia de oráculos y futuros con I3-001; integridad de fuentes y producción. Windows x64; Unreal interactivo y Android/ARM64 físico excluidos. Conservar evidencia MD/JSON independiente en esta carpeta y comunicar a CoreRPG PR #35. No fusionar sin autorización.
