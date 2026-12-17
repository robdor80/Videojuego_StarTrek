# COR-05-B — Custodia y trazabilidad F11 #110

Corte main 7353dc57a1be80ace8908cb5f882eee7abe25b44; [orden #332](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7804431626). Original #110 HEAD 2041a06581ac21b75a1d04fc0ad49e0e09bbbffb. Sin ejecución nueva.

## Custodia

- [proyecto/docs/decisions/F11-P05-A02-03_EMISOR_INSTITUCIONAL_PREIMPLEMENTACION_2026-11-11.md](https://github.com/robdor80/Videojuego_StarTrek/blob/2041a06581ac21b75a1d04fc0ad49e0e09bbbffb/proyecto/docs/decisions/F11-P05-A02-03_EMISOR_INSTITUCIONAL_PREIMPLEMENTACION_2026-11-11.md)
- [proyecto/docs/decisions/F11-P05-A02-03_MATRIZ_PRUEBAS_EMISOR_v0.1.json](https://github.com/robdor80/Videojuego_StarTrek/blob/2041a06581ac21b75a1d04fc0ad49e0e09bbbffb/proyecto/docs/decisions/F11-P05-A02-03_MATRIZ_PRUEBAS_EMISOR_v0.1.json)
- [proyecto/docs/decisions/F11-P05-A02-03_PROMPT_CODEX_EMISOR_2026-11-11.md](https://github.com/robdor80/Videojuego_StarTrek/blob/2041a06581ac21b75a1d04fc0ad49e0e09bbbffb/proyecto/docs/decisions/F11-P05-A02-03_PROMPT_CODEX_EMISOR_2026-11-11.md)

Matriz original blob d5d8fad9430ed5b9c6c7c1cebd6e3faddc8849cf, copia de custodia adjunta. Prompt histórico no integrado ni orden vigente. Preparación parcialmente duplicada por #108/#109; matriz individual única. Conservar rama y referencias.

## Fuentes contrastadas

- [proyecto/docs/decisions/f11_p05_a02_03_host_boundary_2026-11-11.md](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/proyecto/docs/decisions/f11_p05_a02_03_host_boundary_2026-11-11.md)
- [sistemas/gameplay/careers/promotions/f11_p05_a02_03_host_boundary_v0.1.json](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/sistemas/gameplay/careers/promotions/f11_p05_a02_03_host_boundary_v0.1.json)
- [desarrollo/tools/validation/test_f11_p05_a02_03_host_boundary.py](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/tools/validation/test_f11_p05_a02_03_host_boundary.py)
- [desarrollo/integration/f11/REAUDIT.md](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/integration/f11/REAUDIT.md)
- [desarrollo/integration/f11/tests/f11_tests.cpp](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/integration/f11/tests/f11_tests.cpp)
- [desarrollo/integration/f11/tests/f11_product_tests.cpp](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/integration/f11/tests/f11_product_tests.cpp)
- [desarrollo/integration/f11_host/tests/f11_host_reader_tests.cpp](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/integration/f11_host/tests/f11_host_reader_tests.cpp)
- [desarrollo/integration/f11_host/README.md](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/desarrollo/integration/f11_host/README.md)
- [proyecto/docs/roadmap/master/fases/F11/F11-P05-A02-02_CERTIFICACION_PERSISTENCIA_COMPATIBILIDAD_2026-11-11.md](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/proyecto/docs/roadmap/master/fases/F11/F11-P05-A02-02_CERTIFICACION_PERSISTENCIA_COMPATIBILIDAD_2026-11-11.md)
- [proyecto/docs/roadmap/master/fases/F11/README.md](https://github.com/robdor80/Videojuego_StarTrek/blob/7353dc57a1be80ace8908cb5f882eee7abe25b44/proyecto/docs/roadmap/master/fases/F11/README.md)

CI histórica consultada por HEAD: #106 7/7 runs success, #107 4/4, #108 2/2 (355 offline declarados), #109 1/1 (17 por plataforma declarados); #110 sin runs PR visibles. [Nativo](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/43006225597), [lector](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/43062760250), [guardas](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/43061086456). No logs individuales descargados. G1–G10 son certificado A02-02, HOST_01–07 contrato A02-03. Las guardas son estáticas; pruebas nativas con antecedentes fixture no autentican ni emiten autoridad de producto.

## Matriz individual

| ID | Puerta | Escenario / expectativa | Cobertura relacionada y brecha | Estado emisor |
|---|---|---|---|---|
| TRUST-01 | HOST_01 | Archivo con formato Core válido pero origen no autenticado; DENY_NO_MUTATION | HOST_01 / guarda trial_root; autenticación archivo externo pendiente | NOT_RUN |
| TRUST-02 | HOST_01 | Marcador de ensayo 110501 y checksum correcto importados como credencial; DENY_NO_MUTATION | HOST_01 / guarda trial_root; checksum no autentica | NOT_RUN |
| TRUST-03 | HOST_01 | F04Ref de otro scope, sujeto impostor y actor_id declarado por cliente; DENY_NO_MUTATION | f11.host_access, identity; denegación lector, principal emisor pendiente | NOT_RUN |
| TRUST-04 | HOST_01 | Campo verified o instrucción AI/Blueprint/consola que solicita ascenso; DENY_NO_MUTATION | guardas clients_cannot_self_approve, product_api; entrada cliente pendiente | NOT_RUN |
| TRUST-05 | HOST_01 | Host sin principal autenticado o sin procedencia confiable; DENY_NO_MUTATION | contrato HOST_01, guarda contract_only; emisor ausente | NOT_RUN |
| TRUST-06 | HOST_01 | Juego local con ejecutable alterado; NO_CLAIM | acta frontera §1–3; límite antifalsificación documentado, NO_CLAIM | NOT_RUN |
| COMMISSION-01 | HOST_02 | Oficial nuevo con graduación y orden institucional verificables; ACCEPT_ATOMIC | f11.promotion, identity G2/G5; comisión fixture | NOT_RUN |
| COMMISSION-02 | HOST_02 | Graduación ausente o procedente solo de NPC/LLM; DENY_NO_MUTATION | f11.legacy, guarda private_commission_flow; graduación real pendiente | NOT_RUN |
| COMMISSION-03 | HOST_02 | Intento de comisión duplicada sobre mismo oficial; DENY_OR_IDEMPOTENT_NO_DUPLICATES | f11.identity, idempotency G2/G4; duplicación comisión pendiente | NOT_RUN |
| COMMISSION-04 | HOST_02 | Identidad 128b duplicada o inválida; DENY_NO_MUTATION | f11.identity, corrupt G2/G3; alta productiva pendiente | NOT_RUN |
| GRANT-01 | HOST_03 | Oficio sin competencia para la transición 1101 a 1102; DENY_NO_MUTATION | f11.authority, negatives G1; competencia emisor pendiente | NOT_RUN |
| GRANT-02 | HOST_03 | Concesión institucional legítima, acotada y vigente; ACCEPT_ATOMIC | f11.promotion, authority G1/G2; grant fixture | NOT_RUN |
| GRANT-03 | HOST_03 | Concesión caducada o todavía no vigente; DENY_NO_MUTATION | f11.negatives G1; caducidad commit, emisión pendiente | NOT_RUN |
| GRANT-04 | HOST_03 | Concesión revocada en el mismo tick antes del commit; DENY_NO_MUTATION | f11.authority G1 ticks 0/1/99; revocación grant probada en commit | NOT_RUN |
| GRANT-05 | HOST_03 | Evaluación referida a otra identidad o comisión; DENY_NO_MUTATION | f11.negatives, identity G1/G2; evaluación productiva pendiente | NOT_RUN |
| GRANT-06 | HOST_03 | Orden referida a otra evaluación, causa o concesión; DENY_NO_MUTATION | f11.negatives, corrupt G1/G3; creación orden pendiente | NOT_RUN |
| GRANT-07 | HOST_03 | Orden revocada en el mismo tick antes del commit; DENY_NO_MUTATION | f11.authority G1 ticks 0/1/99; revocación orden probada en commit | NOT_RUN |
| PROMOTION-01 | HOST_04 | Primer ascenso 1101 a 1102 con todos los hechos válidos; ACCEPT_ATOMIC | f11.promotion, product_bridge G2/G7; antecedentes fixture | NOT_RUN |
| PROMOTION-02 | HOST_04 | Intento de ascender 1102 a 1103 en este incremento; DENY_NO_MUTATION | f11.negatives, guarda exact_promotion_pair; transición limitada en commit | NOT_RUN |
| PROMOTION-03 | HOST_04 | Ascenso válido de rango sin cambio de destino, puesto ni mando; ACCEPT_ATOMIC | f11.promotion G9; plaza/mando preservados en ascenso nativo | NOT_RUN |
| PROMOTION-04 | HOST_04 | Fallo inyectado durante creación parcial de hechos; ROLLBACK_BYTE_EXACT | f11.atomic, corrupt G3; cinco fallos fixture, emisión pendiente | NOT_RUN |
| REPLAY-01 | HOST_05 | Misma clave y payload tras guardar/cargar en otro proceso; RECEIPT_NO_MUTATION | f11.process_save/load, product_bridge G4/G5; replay nativo | NOT_RUN |
| REPLAY-02 | HOST_05 | Misma clave con payload distinto; DENY_NO_MUTATION | f11.idempotency G4; conflicto nativo | NOT_RUN |
| REPLAY-03 | HOST_05 | Revisión de mundo caducada para emisión nueva; DENY_NO_MUTATION | f11.negatives G1; revisión obsoleta en promoción | NOT_RUN |
| REPLAY-04 | HOST_05 | Revocación posterior a ascenso ya legal en mismo tick; HISTORICAL_FACT_STABLE | f11.authority G4 tick 99; hecho histórico estable | NOT_RUN |
| REPLAY-05 | HOST_05 | Guardar y recuperar raíz de procedencia productiva; VERIFY_OR_DENY | HOST_05/G5; procedencia productiva pendiente | NOT_RUN |
| REGRESSION-01 | HOST_06 | 17 casos existentes F11+Host Reader en GNU y MSVC; PASS_REQUIRED | #109 run 43062760250; 17 GNU/MSVC declarados, repetir tras emisor | NOT_RUN |
| REGRESSION-02 | HOST_06 | Regresiones F04 y F05 completas con Core pin exacto; PASS_REQUIRED | #106 runs 43006225598/43006225647 G9; regresiones históricas, repetir | NOT_RUN |
| REGRESSION-03 | HOST_06 | Seis campañas históricas Core y sus oráculos; PASS_REQUIRED | #106 run 43006225602 G8; seis campañas históricas, repetir | NOT_RUN |
| REGRESSION-04 | HOST_06 | Ausencia de símbolos de ensayo en DLL producto; PASS_REQUIRED | f11.product_bridge G7 run 43006225597; símbolos ausentes históricamente, repetir | NOT_RUN |
| UNREAL-01 | HOST_07 | Proyecto Unreal real disponible y funcional; ENVIRONMENT_REQUIRED | HOST_07 / README F11; entorno F11 no acreditado | NOT_RUN |
| UNREAL-02 | HOST_07 | Ejecutar NullRHI y D3D12 en MSI con Host real; PASS_REQUIRED | HOST_07 / exclusiones A02-02; NullRHI/D3D12 MSI F11 no acreditados | NOT_RUN |
| UNREAL-03 | HOST_07 | Guardar/recuperar el grado y ver expediente en juego; PASS_REQUIRED | f11.host_before/after G5, issue #104; lectura nativa, escena pendiente | NOT_RUN |

## Disposición

33/33 identificadores únicos conservados, 33 NOT_RUN para emisor. HOST_01–05 y HOST_07 pendientes en producto; HOST_06 antecedentes ejecutados, no recertificación. Proponer cierre administrativo #110 solo tras integración de custodia y ratificación; no cerrar F11 ni A02-03. Mantener issue #104, P05-B/C/D/E y conciliación Academia/S05/S22. No cambiar código, pins, contratos, estado global o CI. Limitación: contraste focal de fuentes y evidencias históricas, no auditoría exhaustiva de cambios posteriores HOST/UE ni logs de cada job.
