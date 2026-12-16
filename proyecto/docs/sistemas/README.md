# Sistemas S01–S22 — catálogo conceptual vigente (S01–S19 formalizados; S20–S22 añadidos posteriormente)

**Actualización 16/12/2026 — orden integral de Control Maestro:** base del 12/12 ratificada y conservada; complementos y subsanaciones del 16/12 entregados para auditoría y ratificación conjunta en #320. No hay fusión ni implementación. Las nuevas precisiones [G] no se consideran ratificadas por el dictamen anterior.

**Base histórica:** 19-11-2026 · **Catálogo ampliado:** 12-12-2026 · **Ámbito:** exclusivamente SISTEMAS · **Estado:** revisión y ampliación conceptual, sin implementación nueva.

Este directorio es la **entrada de referencia** para los sistemas funcionales del videojuego Star Trek RPG: S01–S19 formalizados en la auditoría histórica, S20 aprobado el 20/11 y S21 incorporado conceptualmente el 09/12/2026 y S22 por orden de Control General Maestro el 12/12/2026. Consolida la auditoría [AUDITORIA_SISTEMAS_S01_S19_2026-11-19](../auditorias/AUDITORIA_SISTEMAS_S01_S19_2026-11-19.md) (PR #172, fusionada), sin reescribir decisiones históricas, Lore, Planificación 1, Planificación 2, HOST, CoreRPG ni código UE5.

## Documentos

1. [Fichas S01–S10](FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md) y [fichas S11–S19](FICHAS_S11_S19_FORMALIZADAS_2026-11-19.md): propósito, funciones, exclusiones, propietarios, consumidores, dependencias, criterio conceptual de aceptación y madurez.
2. [Gobierno transversal, matriz de autoridad y pendientes](MATRIZ_TRANSVERSAL_Y_PENDIENTES_S01_S19_2026-11-19.md): rutas de acciones, servicios compartidos, conflictos/duplicidades resueltos documentalmente y avisos a otras auditorías.
3. [S19 — Audio, música y ambientación dinámica](S19_AUDIO_MUSICA_AMBIENTACION_DINAMICA_2026-11-19.md): alcance ya aprobado por el autor, efectos prioritarios y música condicionada a calidad.
4. [S20 — Sistema de Voz de NPC y gestión dinámica de recursos](S20_SISTEMA_VOZ_NPC_Y_GESTION_DINAMICA_RECURSOS_2026-11-20.md): **nueva aprobación conceptual del 20-11-2026**, posterior a la revisión original. Revisión autoral 26-11-2026: casting de voces preentrenadas en castellano de España (sin entrenamiento propio), CPU base y conmutación dinámica CPU/GPU, presupuesto VRAM, streaming seguro y pruebas futuras; no implementación.
5. [S21 — Generación procedural de nombres de NPC](S21_GENERACION_PROCEDURAL_NOMBRES_NPC_2026-12-09.md): **aprobación conceptual del 09-12-2026**; nacionalidades y culturas humanas, reglas extraterrestres por especie/planeta, porcentajes configurables por población y contratos propuestos CoreRPG. Sin porcentajes aprobados, sin catálogo masivo y sin implementación.
6. [S22 — Legislación, régimen disciplinario y justicia](S22_LEGISLACION_REGIMEN_DISCIPLINARIO_JUSTICIA_2026-12-12.md): alta ordenada el 12-12-2026; propuesta documental de Alto Mando y aplicación LEG, pendiente de evaluación.
7. [Acta de formalización](ACTA_REVISION_S01_S19_2026-11-19.md): trazabilidad A01–A16, conservación de decisiones, estados reales y decisiones que siguen abiertas.

## Precedencia y alcance de la aprobación

- **Los 19 números S01–S19 permanecen invariantes**. En la formalización **del 19-11-2026** no se aprobaba S20. La **aprobación autoral posterior del 20-11-2026** incorpora ahora **S20 — Sistema de Voz de NPC y gestión dinámica de recursos** sin modificar los diecinueve anteriores. Véase la ficha independiente S20.
- **Autoría creativa:** las aprobaciones conversacionales prevalecen dentro de su ámbito, y las decisiones explícitas posteriores DEC-0020–0024 prevalecen solo en lo que modifican. Este documento formaliza límites y referencias; no revoca decisiones creativas ni convierte recomendaciones técnicas de la auditoría en aprobaciones autorales.
- **Campaña vigente:** proyecto personal de un jugador, continuidad propia, protagonista único híbrido humano-vulcano descendiente de Khan (DEC-0022), Academia desde 2383, USS Enterprise NCC-1701-D Galaxy reconstruida mediante Proyecto Valhalla (DEC-0020; **Valhalla es el programa, no la clase/nave**). La Enterprise-D no se adquiere ni se manda automáticamente; depende de vacante, mérito y autoridad.
- **Sensores del refit:** supremacía sensorial con lecturas ordinarias completas/prácticamente inmediatas cuando el equipamiento está instalado, operativo y el fenómeno es observable (DEC-0021). Ni fallo aleatorio de escaneo ni capacidades automáticas por escribir un documento.
- **Reglas de producto:** aventura predominantemente tranquila, emergencias excepcionales, experiencia Star Trek en castellano, interfaz LCARS y 3D premium sin sacrificar calidad por cantidad. El juego no requiere cuentas/servidores/multijugador. Las voces TTS deben buscar coste adicional cero y bajo impacto CPU/GPU/VRAM; S20 excluye entrenamiento y clonación de voces originales de NPC en su alcance aprobado.
- **No cambiar los otros pilares aquí:** inconsistencias de F10/F11, P2, Lore y HOST quedan registradas para sus auditorías independientes.

## Jerarquía de autoridades (no intercambiables)

| Capa | Responsabilidad |
|---|---|
| **CoreRPG** | Estado verdadero del mundo, identidad persistente, tiempo canónico, acciones admitidas y persistencia general; jamás inferir hechos de un texto de IA ni una animación. |
| **Reglas y dominios Star Trek / Fxx** | Semántica de Flota, rangos, acceso, doctrina sensorial, misión, carrera, órdenes y restricciones específicas; sin segunda copia en HOST. |
| **HOST** | Sesiones, encaminamiento, composición de servicios, adaptación de mensajes, ejecución de integraciones y cola/seguridad de IA; no crea una autoridad de mundo paralela. |
| **Unreal Engine 5** | Escena 3D, input, LCARS, animaciones, sonido, efectos y control del jugador; presenta el resultado autorizado, no inventa permisos ni estado. |
| **LORE** | Identidad, continuidad, marco narrativo y canon autoral; no convierte una posibilidad futura en hecho de WorldState. |
| **IA central S01 mediante HOST** | Lenguaje, diálogo y análisis de datos permitidos, bajo demanda; nunca es autoridad para crear/validar por sí misma acciones, identidades, permisos o sensores. |

## Registro de madurez de los 19 sistemas — corte 19-11-2026

| Sistema | Idea aprobada | Evidencia técnica disponible | Estado integral que **NO** se atribuye |
|---|---|---|---|
| S01 — IA central | Sí | Servicio HOST IA-01 en C++ parcial documentado | No IA común conectada a todos los consumidores E2E |
| S02 — Interacción/LCARS | Sí | Diseños y contratos de ordenador/consolas | No interacción unificada UE5 certificada |
| S03 — Universo Vivo | Sí | P2 B01–B10 documentados/referencias | No simulación galáctica ejecutable certificada |
| S04 — Personaje/carrera | Sí, DEC-0022 | S04 v2 diseño; anterior F10/H06 parcial | No migración del protagonista fijo implementada/certificada |
| S05 — NPC/tripulación | Sí | Contratos y trabajo F04/F05 parcial | No autonomía total UE5 certificada |
| S06 — Relaciones | Sí | Contratos sociales/memoria | No relaciones jugables E2E certificadas |
| S07 — Misiones | Sí | Contratos narrativos/planes | No director narrativo E2E certificado |
| S08 — Navegación | Sí | Contratos y referencias de operaciones | No vuelo UE5 completo certificado |
| S09 — Combate espacial | Sí | Contratos de táctica/daños | No combate completo UE5 certificado |
| S10 — Sensores | Sí, DEC-0021 | F06/contratos/prototipos acotados | No perfil refit integrado y certificado |
| S11 — Astrometría | Sí, DEC-0023 | Diseño y contratos S11 | No holograma/sala UE5 runtime |
| S12 — Interiores | Sí | Concepto, geometría y propuestas en rama separada | No recorrido/puertas/turbolift E2E certificado |
| S13 — Planetas | Sí | Concepto y referencias de expedición | No zonas 3D de superficie certificadas |
| S14 — Holocubierta | Sí | Diseño de experiencias | No programa inmersivo UE5 certificado |
| S15 — Objetos | Sí | Contratos de tipos/instancias | No ciclo de manipulación/custodia UE5 certificado |
| S16 — Vida a bordo | Sí | Contratos de estado y ocio | No vida cotidiana jugable integral certificada |
| S17 — Minijuegos | Sí | Concepto y motores candidatos estudiados | No ajedrez/damas/póquer/mus integrados |
| S18 — Identidad/accesos | Sí, DEC-0024 | Diseño y contratos S18 | No evaluador compartido/puertas UE5 runtime |
| S19 — Audio/música | Sí | Ficha S19 + biblioteca IDEA-0002 | No gestor central de audio runtime certificado |

La madurez de cada **componente** se acredita con su fuente original; esta tabla no rebaja resultados ya probados en ámbitos acotados ni los extrapola al sistema entero.

## Lectura correcta del estado

**Aprobado conceptualmente** no equivale a **diseño técnico validado**; **contrato documentado** no equivale a **implementación**, **código nativo parcial** no equivale a **integración UE5**, y **prueba reportada** no equivale a **aceptación E2E certificada**.

Las fichas indican expresamente **evidencia localizada y madurez máxima demostrada en su alcance**, no un porcentaje de sistema completado. A fecha de esta formalización **ningún S01–S19 queda certificado integralmente como experiencia CoreRPG + HOST + UE5 por esta revisión**. Existen componentes parciales y algunas pruebas ajenas a una certificación transversal del sistema; se conservan sin inflar su alcance.

La fuente que prevalece para cada avance técnico futuro es una evidencia identificable (artefacto/versionado, prueba realmente ejecutada, entorno, resultado, revisión), conforme a [CRITERIOS_DE_CIERRE](../roadmap/master/CRITERIOS_DE_CIERRE.md). No asumir que «Fxx completada» implica «Sxx completo».

## Fuentes principales

- [Decisiones autorales vigentes](../decisions/README.md), especialmente DEC-0020, DEC-0021, DEC-0022, DEC-0023 y DEC-0024.
- [Auditoría original S01–S19](../auditorias/AUDITORIA_SISTEMAS_S01_S19_2026-11-19.md).
- [S04 — protagonista v2](../../../sistemas/gameplay/character_creation/S04_PROTAGONISTA_IDENTIDAD_CARRERA_v2.md).
- [S11 — astrometría](../../../sistemas/gameplay/astrometrics/README.md).
- [S18 — accesos](../../../sistemas/gameplay/access_control/README.md).
- [IA-01 HOST](../../../sistemas/ai/HOST_AI_SERVICE_IA01.md) y [decisión OpenAI](../../../sistemas/ai/OPENAI_RUNTIME_DECISION_2026-11-15.md).
- [Biblioteca musical personal](../../ideas/IDEA-0002_biblioteca_musical_personal.md).
- [Criterios de cierre de proyecto](../roadmap/master/CRITERIOS_DE_CIERRE.md).

**No ejecutado por esta formalización:** código, CI, compilación, juego UE5, mediciones en MSI, cambio de contratos, migración de guardados o integración de IA.


## Ampliación posterior — S20 (20-11-2026)

Por instrucción expresa posterior del autor se incorpora [**S20 — Sistema de Voz de NPC y gestión dinámica de recursos**](S20_SISTEMA_VOZ_NPC_Y_GESTION_DINAMICA_RECURSOS_2026-11-20.md) como sistema **conceptualmente aprobado**, sin implementación ni proveedor TTS elegido. Su cometido específico es investigar y finalmente coordinar el presupuesto de GPU/VRAM/CPU para síntesis dinámica de voces NPC en UE5.8.2 (RTX 4070 8 GB), incluyendo evaluación de Piper, Kokoro, modelos alternativos y descargado/precarga *seguros* de recursos gráficos no visibles, **siempre tras perfilar el juego y sin prometer liberar memoria fija**.

La revisión S01–S19, su matriz, fichas y acta **permanecen como fotografía válida de 19-11-2026**. La ampliación no cambia sus estados históricos ni atribuye rendimiento/certificación a S20. **S01/HOST** continúan gobernando el acceso a IA y el texto; **S19/UE5** gobiernan la mezcla y reproducción; **S20** gobierna la **política específica de coste/síntesis de voz** y solicita medidas de gestión gráfica que **solo UE5 puede ejecutar**. La reconciliación de contratos se reserva a la implementación futura.

### Revisión autoral S20 — 26-11-2026

La estrategia vigente sustituye la creación de voces originales por un casting de modelos preentrenados locales en castellano de España, seleccionados por semejanza acústica y escucha, con perfiles persistentes y ajustes ligeros. Se conservan los diálogos dinámicos y la dirección emocional dentro de las capacidades de cada motor. La CPU es la ruta base; el modo automático puede acelerar por GPU cuando exista soporte y margen medido, con retorno seguro a CPU y prioridad gráfica UE5. No se entrenan modelos propios ni se fija un proveedor. Véanse §§3.1 y 5.1 de S20 para el procedimiento y las condiciones de aceptación. La revisión es exclusivamente documental.


## Ampliación posterior — S21 (09-12-2026)

Por decisión autoral se incorpora [**S21 — Generación procedural de nombres e identidad onomástica de NPC**](S21_GENERACION_PROCEDURAL_NOMBRES_NPC_2026-12-09.md) como sistema **conceptualmente aprobado**. La composición de especies y la distribución de nacionalidades de cada nave se definirán con el propietario; los ejemplos de la ficha no son porcentajes ni nombres definitivos. Se preserva la separación entre nacionalidad española y los países latinoamericanos, así como entre EE. UU., Reino Unido, Australia y Canadá. Para especies extraterrestres se definen perfiles dependientes de especie/planeta, empezando por la propuesta vulcana de nombre simple o prefijo con apóstrofo.

**Madurez S21: SOLO DISEÑO.** Las bibliotecas masivas, los pesos, el contrato de producción, CoreRPG, HOST, Unreal, pruebas y aceptación están pendientes. CoreRPG conservará la autoridad sobre la identidad persistente y podrá ofrecer el mecanismo reutilizable a otros juegos; los datos culturales específicos serán del paquete Star Trek. No se altera la auditoría histórica S01–S19 ni el alcance de S20, ni se abre una fase funcional nueva por esta incorporación documental.


## Ampliación posterior — S22 (12-12-2026)

Por orden expresa de Control General Maestro se incorpora [**S22 — Legislación, régimen disciplinario y justicia**](S22_LEGISLACION_REGIMEN_DISCIPLINARIO_JUSTICIA_2026-12-12.md) al catálogo, con **22 sistemas conceptuales**, sin renumerar ni reabrir los anteriores. Diseño de Alto Mando y aplicación funcional de LEG-01–06 remitido para evaluación independiente; no ratificación de la propuesta, integración ni implementación. [Control S22](../../../sistemas/catalogo_sistemas/S22_Legislacion_Disciplina_Justicia/CONTROL.md). LORE #320 y S05 #288 se conservan; F04/F11 y CoreRPG retienen sus responsabilidades. La planificación técnica será posterior.

## Ratificación definitiva de Control General Maestro — 12/12/2026
[Acta de ratificación del propietario y dictamen final](https://github.com/robdor80/Videojuego_StarTrek/pull/321#issuecomment-7652601942). El propietario ratifica expresamente S22 y las decisiones propuestas tras la auditoría del HEAD `5fd1fe68935d19c0bd4db4e2f7bd4e9b219d9658`. **S22 CERRADO EN DISEÑO DOCUMENTAL, 22 sistemas conceptuales ratificados en catálogo; implementación aplazada hasta nueva orden.** Fuente normativa LEG-01–06 ratificada en [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7652591142), versión sustantiva `50f0ac468d6927ee4c68af56a861bb903374067d`, registro de cierre `67a5c6d2d633860f675800cbf5a7fd2d810e1941`. Se aprueba Alto Mando de cinco NPC persistentes: Picard máxima autoridad ejecutiva, Janeway operaciones/exploración, Rourke seguridad/defensa, T’Vaen ciencia/tecnología, Myers personal/carrera. Picard resuelve asuntos estratégicos, nombramientos de especial relevancia expresamente reservados y conflictos de competencias, sin doble firma universal ni anular resoluciones judiciales. Myers representa autoridad de personal facultada, reutilizando F11 y su futuro emisor institucional #110; no crea ascensos, destinos o degradaciones por mero texto. Justicia independiente de cadena ejecutiva, designación y suplencia legítimas bajo marco institucional de Federación; revisión de decisiones de Picard por instancia competente independiente administrativa o judicial según materia. No inventar juez, identidad, tribunal, sucesor ni nueva burocracia: concreción de titulares, mandatos y reservas operativas exactas en implementación futura, sin poder por defecto si falta competencia. Se aprueban circuito de solicitudes, límites por cargo, aplicación LEG, dependencias y 28 escenarios NOT_RUN. CoreRPG conserva autoridad y persistencia, no segundo motor ni duplicación F04/F05/F11/SEG. Auditoría exhaustiva de código, conciliación de contratos históricos, equilibrio temporal, infraestructura y pruebas funcionales pendientes. Sin CI registrado para SHA auditado, no declarar PASS técnico. No Codex, MSI, implementación, contratos, workflows, fusión ni nueva fase. Se autoriza retomar S05 SEG-05 en #288, sin esperar implementación S22.
Esta resolución prevalece sobre estados históricos de propuesta o espera de ratificación, sin reabrir S01–21. El diseño auditado permanece inalterado salvo la resolución de decisiones pendientes aquí registrada.

## Consolidación documental S22 — 16/12/2026
La PR [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320) reúne alta y diseño ratificados en #321 con la revisión de LEG y complementos posteriores. [Expediente final S22](../../../sistemas/catalogo_sistemas/S22_Legislacion_Disciplina_Justicia/EXPEDIENTE_CIERRE_S22_20261216.md). Catálogo de 22 conceptos intacto; propuesta consolidada del 16/12 pendiente de dictamen y fusión; no integración funcional ni cambio de otros sistemas. No fusionar la #321 como entrega duplicada.

## DO-01–10 — entrega doctrinal del 16/12/2026
La [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320) fue fusionada en [00ff9ce18500c4342e093812671e9713cbd83b9a](https://github.com/robdor80/Videojuego_StarTrek/commit/00ff9ce18500c4342e093812671e9713cbd83b9a); LEG-01–06 y justicia ratificados, #321 sustituida. S22 continúa **ABIERTO EN DISEÑO, DO ENTREGADO PARA AUDITORÍA** en PR sucesora, conforme a orden adjunta. [Doctrina](../../../mundo/lore/federation/starfleet/protocols/DOCTRINA_OPERATIVA_FLOTA_ESTELAR_DO01_DO10.md) · [Inventario](../../../sistemas/catalogo_sistemas/S22_Legislacion_Disciplina_Justicia/DO_INVENTARIO_Y_PRECEDENCIA.md) · [Matriz, escenarios y expediente de cierre](../../../sistemas/catalogo_sistemas/S22_Legislacion_Disciplina_Justicia/DO_INTEGRACION_ACEPTACION_Y_CIERRE.md). 10/10 bloques desarrollados, 50 entradas de inventario, 12 conciliaciones, 20 casos de escritorio (12 obligatorios +8), sin pruebas funcionales. Nuevas reglas [G] pendientes de dictamen único, no se modifican LEG ni autoridades ratificadas. La [#325](https://github.com/robdor80/Videojuego_StarTrek/pull/325) mantiene CL-05 cerrado en alcance LEG; actualizar alcance DO y cierre global S22 solo tras ratificación y fusión real de la sucesora. No modificar S01–21, S05, CoreRPG, HOST, UE ni contratos; no Codex/MSI.
