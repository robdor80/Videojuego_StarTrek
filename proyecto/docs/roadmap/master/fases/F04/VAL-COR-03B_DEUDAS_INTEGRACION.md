# VAL-COR-03B — Registro de deudas de integración

Orden [7838706433](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7838706433), [directriz AIP](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7838904074), [ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7836928082). Entrega técnica c15001ef0e5136db7c79728f0e1f99b8c6a47a6a, CI automática 13/13 observada antes del delta documental. Integración parcial candidata, no ratificada por este registro.

**Nota posterior a la entrega.** Control Maestro ratificó la integración técnica parcial REV-03 y verificó la fusión de #343 en `d1171225616d688317511b26cbc031c659e730df`. Siguen pendientes T05 físico, T06/T07 producción y T14-B (`NOT_RUN)). Se conserva el fallo procedural heredado. [PR #343](https://github.com/robdor80/Videojuego_StarTrek/pull/343) · [Acta de ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/343#issuecomment-7840193433) · [Registro de fusión](https://github.com/robdor80/Videojuego_StarTrek/pull/343#issuecomment-7840196850).

| Deuda | Responsable / fase natural | Criterio de cierre futuro |
|---|---|---|
| T05 restricciones y automatismos físicos | HOST/F04, Seguridad, Medicina, S22; integración física | Dos establecimientos habilitados, automatismos y restricciones reales emitidas por autoridades competentes; comprobar cobertura y degradación sin equiparar autoservicio a personal. |
| T06 producción | HOST/F04; integración de destinos y operaciones | Contratos reales de destino, traslado, capacidad, autorización, tránsito y retorno; manifiestos A2, 43 DEF embarcables +5 sala +42 INF, separación/reunión y persistencia sin duplicación; pruebas productivas positivas y negativas. |
| T07 producción | S05/F11/HOST; integración de personal y mando | Emisores reales de credenciales, designaciones, aptitud, disponibilidad y relevo; evidencia F11 de experiencia/evaluación; autoridad única y cobertura efectiva, rechazo sin mutación. |
| T14-B | HOST/Unreal; puerta física posterior | Ejecutar automatización Win64 real de lectura ABI1, perfil 7, navegación e integración; conservar NOT_RUN hasta evidencia. |

T06/T07 fixtures aisladas PASS, producción BLOCKED; T05 lógico/headless PASS. No se desarrollan estas deudas durante saneamiento. Fallo procedural test_operator_sample_matrix reproducido BASE/HEAD: No shipboard life profile for valhalla; no PASS. Preservar AG-02, CoreRPG, perfiles 5/6 y evidencias históricas. No iniciar VAL-COR-04–06. Ratificación y fusión exclusivamente Control Maestro tras REV-03 y checks pertinentes.
