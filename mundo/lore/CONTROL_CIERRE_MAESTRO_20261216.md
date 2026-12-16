# CONTROL MAESTRO — Cierre del LORE de Star Trek Legends
**Orden del propietario:** 16-12-2026. **Estado:** control abierto; ningún bloque nuevo ratificado por este documento.
**Base examinada:** main `45bf6d6c5391e11e2f7d1ac16acfbdd5f910bcdc`. Repositorio: robdor80/Videojuego_StarTrek.

## 1. Objetivo y gobierno
Completar el LORE de la primera versión privada de Star Trek Legends como biblioteca narrativa/editorial de referencia, antes de consolidar los Sistemas S01–S22 y construir el Content Pack. No crear un catálogo infinito del canon. Esta PR será el expediente único del cierre: la conversación LORE del proyecto Star Trek realiza los trabajos y actualiza **esta misma rama/PR**; Control Maestro en el proyecto CoreRPG audita los entregables y registra dictámenes; el propietario resuelve decisiones creativas y autoriza el cierre definitivo. La PR permanecerá abierta en borrador mientras existan trabajos o ratificaciones pendientes. No abrir una PR por bloque salvo dependencia externa o autorización expresa. No confundir la ratificación de una entrega con la fusión de la PR completa.

Orden estratégico: completar LORE; después concentrar el trabajo documental en Sistemas; después preparar Content Pack mediante conciliación de Lore, datos y reglas de Sistemas y fuentes pertinentes de Planificación 1/2. CoreRPG y HOST pueden avanzar en sus propios frentes independientes. Nimroel queda en pausa temporal, no cancelado; preservar universalidad de CoreRPG. Esta orden no altera contratos de CoreRPG ni el alcance de sus certificaciones.

**Dentro del alcance:** texto, fichas, investigación y procedencia, canon propio, correcciones editoriales, decisiones narrativas, índices y auditoría documental. Se pueden corregir datos editoriales existentes cuando sea imprescindible para reflejar el texto aprobado, sin convertirlos en Content Pack.
**Fuera del alcance:** transformación a esquemas de ejecución, importadores, reglas runtime, C++/Blueprints, UE5/MSI, integración de IA, modelos 3D, producción audiovisual, implementación de S01–S22 y cambios de ABI, guardados o pins. No utilizar Codex para este cierre documental. No borrar bibliotecas históricas ni documentación útil. No reabrir bloques cerrados sin carencia concreta.

## 2. Estado de partida contrastado
| Fuente / bloque | Estado documental | Evidencia y límites |
|---|---|---|
| LORE-01 — base galáctica | Cerrado en alcance original | [Índice Lore](README.md), [estado general](../../CONTENT_STATUS.md) |
| LORE-02 A–E — tecnología, equipo, medicina y ciencia | Cerrado documentalmente; fichas NEEDS_REVIEW | [PR #36](https://github.com/robdor80/Videojuego_StarTrek/pull/36); [auditoría E](../../proyecto/docs/roadmap/lore_02_e_audit_v0.1.md); revisión posterior de 202 fichas seleccionadas |
| LORE-03 — historia y conflictos | Cerrado documentalmente | [PR #49](https://github.com/robdor80/Videojuego_StarTrek/pull/49) y actas A–E |
| LORE-04 — sociedad, economía, logística, instituciones | Cerrado documentalmente | [Acta](../../proyecto/docs/roadmap/lore_04_e/ACTA_CIERRE_DOCUMENTAL_LORE04_20261029.md) |
| LORE-05 A–F — personajes, lugares, naves, idiomas y continuidad | Cerrado documentalmente | [PR #131 fusionada](https://github.com/robdor80/Videojuego_StarTrek/pull/131); elenco de 12 |
| Operación LORE 22–23/11 | Cerrada editorialmente, con reservas | [PR #199 fusionada](https://github.com/robdor80/Videojuego_StarTrek/pull/199); [decisiones vigentes](../../proyecto/docs/roadmap/operacion_lore_20261122/DECISIONES_RATIFICADAS_20261123.md); [D10](../../proyecto/docs/roadmap/operacion_lore_20261122/D10_AUDITORIA_CIERRE.md) |
| LEG-01–06 | Entrega 6/6; PR abierta; auditoría/ratificación pendiente | [PR #320](https://github.com/robdor80/Videojuego_StarTrek/pull/320); no duplicar ni fusionar desde este control sin dictamen propio |
| Academia | Biblioteca original conservada; rediseño obligatorio | Nueva orden autoral del 16/12, sección 4 |
| Enciclopedia/PADD | Idea aplazada | No reactivar sus 20 borradores como requisito de cierre |
La base cerrada no equivale a catálogo exhaustivo ni integración jugable. Los estados de actas históricas se interpretan con las fusiones reales. Los 45 sistemas tecnológicos objeto de revisión son la ampliación señalada por D10; el catálogo LORE-02 A histórico tiene 59 (14 iniciales + 45 ampliados). No confundir estos sistemas tecnológicos con los Sistemas S01–S22.

## 3. Hoja de ruta del cierre (identificadores locales CL-01–08)
Estados permitidos: PENDIENTE, EN_DESARROLLO, ENTREGADO_PARA_AUDITORIA, SUBSANACION, RATIFICADO, APLAZADO_AUTORIZADO. Cada cambio exige fecha, evidencia y responsable. No declarar trabajo realizado por el mero registro de esta planificación.

| Bloque | Trabajo / ubicación existente | Estado inicial | Criterio de aceptación |
|---|---|---|---|
| CL-01 — Tecnología | `mundo/lore/technology/` y `starships/ship_systems/`; revisar 45 fichas señaladas en D10 | PENDIENTE | Inventario con ID y resolución por ficha (conservar/corregir/justificar incertidumbre/aplazar autorizado); función, límites, disponibilidad temporal y procedencia; distinguir canon, inferencia y adición propia. No adjudicar automáticamente tecnologías a naves. |
| CL-02 — Equipamiento | `mundo/lore/equipment/`; revisar 73 fichas | PENDIENTE | Inventario y resolución por ficha: descripción, uso, limitaciones, compatibilidad y procedencia; sin modelos 3D ni inventario runtime. |
| CL-03 — Medicina y xenobiología | `mundo/lore/medicine/`, `species/`; 26 perfiles + 38 condiciones | PENDIENTE | Revisar las 64 fichas, características biológicas, síntomas/diagnóstico y tratamiento ficticio con incertidumbre y coherencia de especie; no inventar fisiología universal ni protocolos clínicos reales. |
| CL-04 — Ciencia | `mundo/lore/science/`; 20 fenómenos | PENDIENTE | Revisar las 20 fichas: naturaleza, observabilidad, riesgos, límites del conocimiento, potencial narrativo/científico y fuentes. Sin algoritmos de simulación. |
| CL-05 — Legislación | `mundo/lore/federation/starfleet/disciplinary_system/`; PR #320 | RATIFICADO_CERRADO_DOCUMENTALMENTE | LEG-01–06 (6/6) y bloque legislativo-disciplinario S22 ratificados 16/12/2026; [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7768684178), [fusión #320](https://github.com/robdor80/Videojuego_StarTrek/commit/00ff9ce18500c4342e093812671e9713cbd83b9a). S22 continúa abierto para DO; CL-06/07/08 no se cierran por este dictamen. |
| CL-06 — Academia | `mundo/lore/federation/starfleet/academy/`; F10, S04 como consumidores | PENDIENTE | Nuevo diseño textual conforme a sección 4: temario mínimo, preguntas y criterios de destino, guion de transición/cinemática, reconciliación de documentos anteriores. No campus 3D ni programación. |
| CL-07 — Continuidad narrativa | `mundo/lore/characters/`, `historical_events/`, `starships/`, decisiones autorales y Operación LORE | PENDIENTE | Conciliar decisiones posteriores (Academia, protagonista, Enterprise, Alto Mando, 12 legendarios, S05/S22 cuando proceda); fechar y señalar fuentes que prevalecen; resolver contradicciones relevantes o elevarlas al autor. No inventar arcos ni cambiar decisiones ratificadas. |
| CL-08 — Auditoría y cierre | Este control, `mundo/lore/README.md`, `CONTENT_STATUS.md` y actas | PENDIENTE | Auditar CL-01–07, comprobar inventarios, referencias, coherencia, deudas y entregas; enumerar carencias reales del alcance inicial y resolver o aplazar expresamente; registrar matriz de transferencia futura sin crear Content Pack; autorización de cierre y fusión del propietario. |

**Total de fichas de revisión CL-01–04:** 202 (45 + 73 + 26 + 38 + 20). Es un inventario inicial, no una cifra certificada de defectos ni obligación de reescribir todo. Verificar los IDs reales en cada bloque; registrar cualquier diferencia y su causa, no ajustar cifras por conveniencia.
Orden sugerido CL-01, 02, 03, 04, 05, 06, 07, 08; se puede adelantar una entrega independiente (por ejemplo, LEG o Academia). CL-08 exige las anteriores resueltas o aplazadas por el propietario. Profundidad proporcional, evitar auditorías redundantes. No iniciar automáticamente trabajo funcional.

## 4. Decisión autoral vinculante — Academia (16-12-2026)
La Academia es prólogo/tutorial narrativo en 2D (imágenes y menús atractivos, simples), cuatro años narrativos 2383–2387 condensados en aproximadamente 30 minutos jugables. El foco del juego es la Enterprise, no una universidad simulada. Material de estudio extremadamente corto, conciso, directo y suficiente para responder unas pocas preguntas. El cadete siempre se gradúa, obtiene el rango de Alférez y acaba destinado a la USS Enterprise NCC-1701-D; no hay suspenso definitivo ni destinos iniciales fuera de la Enterprise.

El jugador elige rama inicial (Mando, Operaciones, Ciencias); las notas y aptitudes condicionan el primer puesto y el acceso al puente. Resultados excepcionales permiten destino al puente compatible con rama, aptitudes y puesto; pilotaje excepcional puede abrir CONN en Mando. Resultados inferiores llevan a otros puestos de la Enterprise con progresión posterior hacia el puente. El cambio de rama posterior es posible mediante formación/conocimientos requeridos. **Punto a resolver con S05/F11:** compatibilidad entre Alférez y requisitos de plazas del puente vigentes; no rebajar silenciosamente rangos mínimos, inventar vacantes ni ascender automáticamente. Definir un destino de formación/puesto compatible si procede, con decisión del autor. No fijar ahora umbrales de notas ni un reparto artificial de plazas; no forzar rama distinta a la elegida sin aclaración del autor.

Cierre narrativo: graduación; salida de la Academia hacia lanzadera; despegue desde San Francisco; ascenso y salida de la atmósfera de la Tierra; aproximación a puerto/astillero orbital con la Enterprise-D esperando; atraque de la lanzadera en el puerto, cámara que continúa girando y revela la nave; música cinematográfica de Star Trek que culmina en fanfarria al encuadrar **USS Enterprise NCC-1701-D**. Desde entonces empieza el videojuego propiamente dicho. En este bloque solo se redacta el tratamiento narrativo, no se produce la cinemática ni se seleccionan/redistribuyen archivos musicales.

Conservar las 501 unidades y materiales anteriores como biblioteca histórica/referencia, potencialmente reutilizable en formación profesional o conocimiento de NPC/ordenador; no mantenerlos como temario jugable obligatorio. Marcar los documentos que contradigan la nueva decisión como superados en alcance sin borrar fuentes. F10, S04, S05 y F11 recibirán el traspaso pertinente en su propio ámbito. No modificar código ni contratos runtime.

## 5. Método de trabajo y aceptación
- La conversación LORE leerá este control, la base documental y los cambios recientes relevantes antes de trabajar cada CL. Los entregables definitivos van en sus directorios de Lore originales; no crear árboles paralelos ni copiar innecesariamente bibliotecas.
- Mantener canon propio ratificado por el autor por encima de canon audiovisual incompatible; clasificar fuentes, incertidumbre e inferencias. No añadir detalles ficticios para rellenar fichas. Para revisión de catálogos, registrar ID, disposición, fuente y razón; revisión selectiva según utilidad de juego, no recertificar cada episodio.
- Por bloque, actualizar esta tabla/registro con entrega, archivos, decisiones, IDs revisados, pruebas documentales si aplican, incidencias, límites y siguiente paso. No inventar PASS ni confundir CI documental con runtime. Preservar cambios ajenos; si hay conflicto de rama, reconciliar antes de sobrescribir.
- Control Maestro revisará el HEAD efectivo, diff, documentos y evidencia; dictamen RATIFICADO o SUBSANACION. La fusión de la PR general solo al cierre autorizado, tras resolver observaciones y verificar checks aplicables.
- El contenido aplazado por decisión expresa no impide cierre; registrar motivo y consumidor futuro. Enciclopedia/PADD e historias ilimitadas no bloquean la primera versión.
- Al acabar, traspasar a Sistemas un listado de dependencias, sin volver a crear Lore. El Content Pack se hará después de conciliar datos de Lore y Sistemas, separando reglas ejecutables y recursos de representación.

## 6. Registro vivo
| Fecha | Bloque | Acción / evidencia | Estado |
|---|---|---|---|
| 16-12-2026 | Apertura | Inventario documental focal, contraste de índices y auditoría D10; PR #131 y #199 fusionadas, #320 abierta. Orden autoral Academia registrada. Sin desarrollo de fichas, sin Codex/MSI, sin cambios de código. | Control abierto; CL-01 siguiente sugerido |

**Cierre global:** PENDIENTE. Este archivo constituye la hoja de ruta operativa, no una auditoría exhaustiva de todas las fichas ni una certificación de Lore completo.


## CL-05 — Dictamen y cierre documental (16/12/2026)
Control Maestro ratifica LEG-01–06 (6/6), 17 documentos, 12 subsanaciones y 24 casos adicionales PASS-D; 16 casos LEG históricos y 28 oráculos S22 NOT_RUN. [Acta](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7768684178) · [CI LORE-05A](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49783643453) · [CI LORE-05F](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49783643439) · [merge #320](https://github.com/robdor80/Videojuego_StarTrek/commit/00ff9ce18500c4342e093812671e9713cbd83b9a). #321 cerrada como sustituida sin fusión independiente. CL-05 CERRADO en alcance LEG; no duplicar textos legislativos ni reabrir sin hallazgo. S22 sigue abierto para DO (Primera Directriz, reglas de enfrentamiento, protocolos de contacto, actuación diplomática y demás normas operativas). DO amplía el marco sin duplicar LEG; su cierre es posterior e independiente. CL-06 mantiene garantía de graduación, Alférez y destino Enterprise, resolver plaza compatible según rendimiento sin rebajar mínimos ni inventar vacante. Sin modificar otros bloques ni implementación funcional.
