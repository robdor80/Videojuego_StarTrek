# HOST · UD-03.03-I4-001 · MSI Windows x64

**PASS_LOCAL_HISTORICAL_ONLY**. Autorización `HOST-COMPAT-UD-03.03-I4-001`. Alcance `f04-historical-validation-only`.

CoreRPG ensayado `3d5c676672f46906f547f454eb858a934f0dd7e3`. Baseline contractual `d49024854eb0eda5cbbe9c96432e1f995d5bbcca`. Código HOST ensayado `dbc04b4b358a2413c5380b719cd9899275601d3a`.

- Ejecutor de #241 reutilizado con nueva autorización. 27/27 pasos efectivos con salida 0 tras la recuperación.
- Campañas oficiales 6/6, estrictas 6/6, 370 bloques, 1948872 hechos y 6 continuaciones en procesos nuevos.
- Referencia 22, compatibilidad 22, F04 estricto {'total': 272, 'final_passed': 272, 'first_run_failed': 1, 'recovered_case': 'f04.valhalla_contracts'} y F11 nativo PASS (13/13).
- Manifiesto histórico SHA-256 `1d5a8faf6915c8e710de564818b713d654f30b0b1faecc1b6c3efd788ea5acb7`. La evidencia estructurada registra las huellas del informe MSI, las campañas y la comparación con I3-002.

Ejecutor `python -B desarrollo/integration/f04/tests/compatibility/run_i4_001_msi.py --host-sha <SHA HOST exacto> --jobs 3` desde el worktree de laboratorio. F11 usa el ejecutor nativo versionado y el pin F05 vigente.

El checkout disperso inicial omitió el documento de plantilla de Valhalla. Se recuperó el archivo del mismo commit de HOST y se repitió únicamente f04.valhalla_contracts, que pasó. Las otras 271 pruebas, las seis campañas oficiales y la reauditoría ya habían pasado y se conservaron. Se ejecutaron las seis campañas estrictas pendientes con la misma compilación y los mismos oráculos.

Alcance histórico headless. Dictamen técnico y CI por separado.

[Evidencia estructurada](evidence.json) · [Autorización](https://github.com/robdor80/CoreRPG/pull/51#issuecomment-7369499683)
