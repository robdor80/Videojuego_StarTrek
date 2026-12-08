# Planificación 1 — Control de cierre de atrasos (08-12-2026)

**Alcance:** subsanaciones administrativas y documentales existentes, sin Codex, sin MSI, sin implementación ni certificación nueva. Documento operativo breve. **La auditoría de origen es PR #174** y no se repite.

## Resuelto en GitHub

| PR | Resolución | Límite |
|---|---|---|
| [#176](https://github.com/robdor80/Videojuego_StarTrek/pull/176) | **FUSIONADA** 08-12; 37/37 checks; R0 estado, 16 fases/80 pasos y validador | No cierra F05–F15 |
| [#177](https://github.com/robdor80/Videojuego_StarTrek/pull/177) | **FUSIONADA** 08-12; 19/19 checks; R1 expediente P05B | No es acta F05 |
| [#179](https://github.com/robdor80/Videojuego_StarTrek/pull/179) | **FUSIONADA** 08-12; 14 workflows satisfactorios; R2–R7 integradas | No ejecuta UE5 ni sensores |

## PR antiguas abiertas: clasificación y destino, sin fusiones imprudentes

| Conjunto | PR | Decisión administrativa |
|---|---|---|
| F06, núcleo de integración | [#91](https://github.com/robdor80/Videojuego_StarTrek/pull/91), [#96](https://github.com/robdor80/Videojuego_StarTrek/pull/96), [#97](https://github.com/robdor80/Videojuego_StarTrek/pull/97) | **CONSERVAR EN DRAFT**: cadena de bases no alineada; validar Core/Host/UE5, no fusionar por CI aislada |
| F06, laboratorio ASTER posterior | [#206](https://github.com/robdor80/Videojuego_StarTrek/pull/206), [#212](https://github.com/robdor80/Videojuego_StarTrek/pull/212), [#213](https://github.com/robdor80/Videojuego_StarTrek/pull/213), [#215](https://github.com/robdor80/Videojuego_StarTrek/pull/215) | **CONSERVAR/RECONCILIAR**: QA y cambios de UX posteriores a R2; #215 depende de #213, que depende de #212. Aceptación visual del propietario pendiente |
| F07 y puente piloto | [#95](https://github.com/robdor80/Videojuego_StarTrek/pull/95), [#48](https://github.com/robdor80/Videojuego_StarTrek/pull/48) | **CONSERVAR**: UI HTML aislada y diagnóstico ergonómico; no equivalen a UE5 jugable |
| F11 emisor | [#110](https://github.com/robdor80/Videojuego_StarTrek/pull/110) | **CONSERVAR EN DRAFT**: documentación y casos NOT_RUN, no emisor productivo |
| Idea sensores | [#90](https://github.com/robdor80/Videojuego_StarTrek/pull/90) | **PENDIENTE DE REBASE DOCUMENTAL**: idea aprobada en PR antigua; cotejar BUZON actualizado antes de integrar, sin perder idea |
| Assets y Valhalla | [#32](https://github.com/robdor80/Videojuego_StarTrek/pull/32), [#79](https://github.com/robdor80/Videojuego_StarTrek/pull/79), [#80](https://github.com/robdor80/Videojuego_StarTrek/pull/80), [#143](https://github.com/robdor80/Videojuego_StarTrek/pull/143) | **FUERA DE CIERRE AUTOMÁTICO**: requieren revisión de geometría/asset o pertenecen a proyecto Valhalla; no cerrar ni mezclar |
| Cinemáticas/guiones | [#178](https://github.com/robdor80/Videojuego_StarTrek/pull/178), [#217](https://github.com/robdor80/Videojuego_StarTrek/pull/217), [#220](https://github.com/robdor80/Videojuego_StarTrek/pull/220) | **CONSERVAR**: autoría y producción audiovisual; no tratar como deuda de F06 |
| Narrativa transversal | [#24](https://github.com/robdor80/Videojuego_StarTrek/pull/24) | **CONSERVAR**: PR antigua fuera del corte de subsanaciones; no fusionar schemas/runtime sin evaluación |
| Otros proyectos | #175, #183, #184, #236, #239, #244, #248, #249, #250, #254, #259 | **FUERA DE PLANIFICACIÓN 1**: Lore/Sistemas/HOST/NPC/menús; sus responsables conservan autoridad |

**Total al inicio de la revisión: 33 PR abiertas**. La clasificación evita cerrar trabajo útil por antigüedad y evita reabrir proyectos paralelos. Ninguna PR funcional Draft se fusiona ni se da por obsoleta sin cotejar su sucesora efectiva.

## Pendiente, con responsable y condición de cierre

| Asunto | Responsable | Evidencia necesaria |
|---|---|---|
| **F05** — acta P05B y 14 mensajes de aserción del arranque Unreal | Propietario (decisión); ChatGPT puede cotejar expediente | Resolver excepción técnica sin ocultarla, validar hashes y firmar acta; hasta entonces F05 EN_CURSO |
| **F06** — PDF manual y aceptación de UX ASTER | Propietario + MSI | Revisión visual completa, funcionamiento a ×1 y decisión sobre diseño |
| **F06** — cadena #91/#96/#97 y posteriores | Codex/ingeniería cuando se autorice | Rebase ordenado, Core/Host regresión, autoridad espacial real y UE5 |
| **F07** — asiento, puente y LCARS | MSI + propietario; Codex si requiere código | Sin intersecciones, import UE5, interacción y métricas |
| **F08** — recorrido jugable | Codex + MSI + propietario | Orden→sensores→Ciencia→persistencia→SAVE/LOAD en otro proceso, evidencia y aceptación |
| **F10/F11** — protagonista fijo, emisor y carrera | Codex + decisiones autorales | Migración reversible, permisos reales, guardado y pruebas negativas |
| **F13** — universo dinámico | CoreRPG/HOST cuando se autorice | P2 B01–B10 ya es referencia, falta simulación de producto |
| **F15** — instalación privada | MSI + propietario | Build local, E2E, backup/restauración, rendimiento, acta |
| **PR documentales antiguas** | ChatGPT al retomar cada ámbito | Comparar contra `main` y fusionar solo sin conflicto ni pérdida de decisiones |

## Regla de control maestro

La fecha de esta revisión **no cambia** estados de fases o pasos sin evidencias. La única fase administrativa completada de manera consecutiva sigue siendo **F04**; la fase actual de gobierno **F05**. Un `CERRADA` en un subpaso solo significa su alcance declarado, nunca aceptación global UE5. Se conserva la separación CoreRPG/StarTrek Fxx/HOST/UE5, el carácter exclusivamente privado de F15 y el destino Enterprise-D **Galaxy refit**.

**Actualización 08-12:** R0–R7 integradas. Propietario autoriza cierre técnico F05 con excepción de arranque Unreal, condicionado al cotejo de evidencias. No se declara F05 cerrada todavía.
