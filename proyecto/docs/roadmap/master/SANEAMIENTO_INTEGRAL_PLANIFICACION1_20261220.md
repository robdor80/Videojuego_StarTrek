# PLANIFICACIÓN 1 — Saneamiento integral PLAN-01–PLAN-04

**Orden vinculante:** [Control Maestro, #332 / 7886739690](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7886739690). **Informe completo Data:** [inspección PLANIFICACION-1 REV-01, #331 / 7886719596](https://github.com/robdor80/Videojuego_StarTrek/pull/331#issuecomment-7886719596) y correo oficial. **Corte auditado:** `5db5b638b1419e8fdb2b43630720f5c99fa93e43`. PGAD v1.0.

## PLAN-01 — Concordancia de estado sin promoción de madurez

- F06 `ESTADO_GLOBAL.json`, `PLAN_MAESTRO.md` y README: #91/#96/#97 **cerradas sin fusión directa**; referencia/QA consolidada #338 y PNG #339. No recrear ASTER ni confundir QA con consola. **EN_REVISION / REFERENCIA_PROBADA**; manual P01, H09-P02 y UE física pendientes.
- F11: #110 **cerrada sin fusión directa**, custodia #335 y **33 NOT_RUN**; #106/#107/#109 integradas en su alcance de primer ascenso y lector HOST solo lectura. **EN_REVISION**; sin emisor institucional productivo ni carrera UE jugable.
- Estados por fase y madurez son ejes distintos. F05 R1 continúa pendiente de acta de alcance de laboratorio; **no resolverlo en esta PR**.

## PLAN-02 — Robustez del gate F08

`desarrollo/tools/validation/f08_acceptance_gate.py`: comprobar tipo de `subject_refs` antes de usar `.get`; no reconstruir causalidad con `causal_refs` no lista; comprobar referencias de evidencia antes de buscar su clave. Verificar **cada artefacto declarado**, incluidas claves adicionales, mediante fichero, ruta segura y SHA-256, sin dar por íntegro un adjunto por su mera presencia. `runtime_certified=false` siempre; `READY_FOR_MANUAL_REVIEW` **no es aceptación**.

`test_f08_acceptance_gate.py`: se añadieron cinco regresiones sintéticas (subject malformado, causalidad malformada, referencia no cadena, evidencia adicional válida y manipulada, clave de artefacto no cadena), además de las 20 pruebas preexistentes. **No se han ejecutado pruebas físicas ni recertificaciones.** CI automática debe verificarse por SHA y no inferirse de runs históricos. El alcance es únicamente el gate de lectura, no Core/UE.

## PLAN-03 — Precedencias

DEC-0020 prevalece: **USS Enterprise NCC-1701-D Galaxy modernizada**, Odyssey operativa 2383, alta objetivo 2387. Dotación A2 **1.282 militares (1.192 + 90 PED: 43 Defiant, 5 sala, 42 Infantería) + 20 profesionales civiles de restauración incluida Guinan = 1.302 nominales**, sin familias civiles residentes. Preservar **perfiles 5 y 6**, ABI, fixtures, guardados y datos históricos. #343 técnico parcial: T05 lógico no físico, T06/T07 fixtures no producción, T14-B Unreal NOT_RUN, fallo procedural heredado no PASS. F04 cerrada solo en alcance original. S04/M1 integrado en su alcance, F10/HOST/UE productivos pendientes. CL-06 garantiza graduación, Alférez, rama y destino Enterprise, no puesto, credencial o mando; #325 no fusionada, conciliación S05/F11 pendiente.

## PLAN-04 — Enlaces y tabla

Corregidas las dos rutas de F04 hacia `proyecto/docs/decisions`, la ruta del addendum F01 hacia `mundo/lore/technology` y ordenadas las filas DEC-0019/DEC-0020. **REV-02:** la referencia F01 a IDEA-0010 sí estaba rota: desde `fases/F01` requiere `../../../../../ideas/IDEA-0010_nave_auxiliar_tactica_furtiva_valhalla.md`, destino real verificado en `proyecto/ideas/`. Se corrige el enlace; la valoración inicial del expediente era errónea. Sin reescribir decisiones históricas.

## Subsanación focal REV-02 (orden #332, comentario 7886818685)

1. `ESTADO_GLOBAL.json` **gates.R2/R5** reconciliados con #338/#339/#335; en `PLAN_MAESTRO.md` los párrafos inferiores y filas históricas se identifican explícitamente como fotografía R0, no como estado vigente.
2. Gate F08 comprueba `isinstance(status, str)` antes de pertenencia a `OUTCOMES`, evitando excepción `TypeError` para listas y diccionarios; nuevo test sintético `test_26` verifica `INCONSISTENT` y `runtime_certified=false` con estados JSON no escalares. No certifica runtime ni se ejecutan pruebas físicas.
3. Enlace F01 IDEA-0010 corregido según ruta real; expediente rectificado. Auditoría DOT REV-02 limitada exclusivamente a este delta; no se reabre el alcance completo de REV-01.

## Exclusiones y continuación

**Conservar todas las ramas**, incluidas las cuatro candidatas condicionales de Data; no eliminar, fusionar ni reabrir PR históricas. No iniciar F06/F07/F08, no cerrar F05 R1, no migrar #325, no modificar contratos, ABI, fixtures ni guardados. Continuación ordinaria separada: decisión F05 R1 y posterior guardia F08 en Sutherland cuando se autorice. Auditoría final única DOT tras fijar HEAD y evidencias, ratificación/fusión reservada a Control Maestro.
