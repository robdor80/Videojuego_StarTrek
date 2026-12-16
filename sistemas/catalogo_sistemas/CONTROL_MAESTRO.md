# CONTROL MAESTRO — Sistemas S01–S22

**Actualización 16/12/2026 — orden integral de Control Maestro:** base del 12/12 ratificada y conservada; complementos y subsanaciones del 16/12 entregados para auditoría y ratificación conjunta en #320. No hay fusión ni implementación. Las nuevas precisiones [G] no se consideran ratificadas por el dictamen anterior.

**Proyecto:** Star Trek RPG / Star Trek Legends · **Inicio del control:** 10-12-2026  
**Repositorio:** `robdor80/Videojuego_StarTrek` · **Rama inicial:** `sistemas/control-maestro-s01-s21-20261210` · **PR inicial:** [#268](https://github.com/robdor80/Videojuego_StarTrek/pull/268) (fusionada)

## Autoridades y propósito

- **Control Maestro absoluto del videojuego (conversación de CoreRPG):** coordinación general del juego, prioridades y decisiones transversales. Este archivo sirve de informe consultable; no sustituye ese control general.
- **Control Maestro de SISTEMAS (conversación SISTEMAS):** inventario y seguimiento de los 22 sistemas, creación independiente, evidencias, integración y avisos al control general.
- **Conversación de cada Sxx:** elaboración y ejecución de su sistema, con historial en su propio `CONTROL.md`.
- **CoreRPG:** núcleo genérico reutilizable y autoridad sobre los datos/estado que le correspondan. **Star Trek:** reglas, contenidos y presentación propios. HOST y UE5 no se convierten en fuentes alternativas del estado autorizado.

## Estado del control (alta S22: 12-12-2026; restantes estados históricos del 10-12-2026)

| Indicador | Estado registrado |
|---|---|
| Sistemas del catálogo conceptual | **22** (S01–S22; alta S22 en esta PR) |
| Carpetas independientes con `CONTROL.md` | **21** creadas en PR #268 y fusionadas; **+1 S22** propuesta en esta PR |
| Sistemas cerrados en su **alcance SISTEMAS** | **1: S21 (datos JSON terminados, no generador funcional)**; los otros 20 siguen por verificar. |
| Sistemas en creación **asignados a una conversación activa** | S05 en desarrollo documental en #288 (SEG-01–04 ratificados); S22 propuesta documental para evaluación, sin implementación. Otros estados sin reauditoría. |
| Integraciones CoreRPG **acreditadas por este control** | **0** (pendiente de conciliación) |
| Integraciones Star Trek **acreditadas por este control** | **0** (pendiente de conciliación) |

**Importante:** «Por verificar»/«Por acreditar» no significa «no existe». Hay diseños, contratos, PR e implementaciones parciales anteriores. Se comprobarán antes de afirmar que un sistema está completo o integrado. La fusión de este control documental no certifica ningún sistema funcional.

## Matriz de los 22 sistemas

| Sistema | Nombre aprobado | Creación / cierre | CoreRPG | Star Trek |
|---|---|---|---|---|
| [S01](./S01_IA_Central/CONTROL.md) | IA central | Por verificar | Por acreditar | Por acreditar |
| [S02](./S02_Interaccion_LCARS/CONTROL.md) | Interacción e interfaces LCARS | Por verificar | Por acreditar | Por acreditar |
| [S03](./S03_Universo_Vivo/CONTROL.md) | Universo Vivo | Por verificar | Por acreditar | Por acreditar |
| [S04](./S04_Personaje_Carrera/CONTROL.md) | Protagonista y carrera | Por verificar | Por acreditar | Por acreditar |
| [S05](./S05_NPC_Tripulacion/CONTROL.md) | NPC y tripulación | Por verificar | Por acreditar | Por acreditar |
| [S06](./S06_Relaciones/CONTROL.md) | Relaciones sociales | Por verificar | Por acreditar | Por acreditar |
| [S07](./S07_Misiones_Narrativa/CONTROL.md) | Misiones y narrativa | Por verificar | Por acreditar | Por acreditar |
| [S08](./S08_Vuelo_Navegacion/CONTROL.md) | Vuelo y navegación | Por verificar | Por acreditar | Por acreditar |
| [S09](./S09_Combate_Espacial/CONTROL.md) | Combate espacial | Por verificar | Por acreditar | Por acreditar |
| [S10](./S10_Sensores_Exploracion/CONTROL.md) | Sensores y exploración | Por verificar | Por acreditar | Por acreditar |
| [S11](./S11_Astrometria/CONTROL.md) | Astrometría 360° | Por verificar | Por acreditar | Por acreditar |
| [S12](./S12_Interiores/CONTROL.md) | Interiores, desplazamiento y geolocalización | Por verificar | Por acreditar | Por acreditar |
| [S13](./S13_Exploracion_Planetaria/CONTROL.md) | Exploración de escenarios planetarios | Por verificar | Por acreditar | Por acreditar |
| [S14](./S14_Holocubierta/CONTROL.md) | Holocubierta | Por verificar | Por acreditar | Por acreditar |
| [S15](./S15_Objetos_Equipamiento/CONTROL.md) | Objetos, equipamiento, capacidades y custodia | Por verificar | Por acreditar | Por acreditar |
| [S16](./S16_Vida_Bordo/CONTROL.md) | Vida a bordo | Por verificar | Por acreditar | Por acreditar |
| [S17](./S17_Minijuegos/CONTROL.md) | Minijuegos | Por verificar | Por acreditar | Por acreditar |
| [S18](./S18_Identidad_Accesos/CONTROL.md) | Identidad, autenticación y control de accesos | Por verificar | Por acreditar | Por acreditar |
| [S19](./S19_Audio_Musica/CONTROL.md) | Audio, música y ambientación dinámica | Por verificar | Por acreditar | Por acreditar |
| [S20](./S20_Voces_NPC/CONTROL.md) | Voz de NPC y gestión dinámica de recursos | Por verificar | Por acreditar | Por acreditar |
| [S21](./S21_Generacion_Nombres/CONTROL.md) | Generación procedural de nombres de NPC | **CERRADO EN SISTEMAS (datos S21.01–S21.03)** | Pendiente, [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) | Pendiente, [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) |
| [S22](./S22_Legislacion_Disciplina_Justicia/CONTROL.md) | Legislación, régimen disciplinario y justicia | LEG-01–06 y justicia (#320), DO-01–10 (#326) ratificados; cierre documental efectivo con fusión #326 | No acreditada | No acreditada |

## Fuentes históricas obligatorias

- [Catálogo conceptual oficial S01–S21](../../proyecto/docs/sistemas/README.md).
- [Fichas S01–S10](../../proyecto/docs/sistemas/FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md).
- [Fichas S11–S19](../../proyecto/docs/sistemas/FICHAS_S11_S19_FORMALIZADAS_2026-11-19.md).
- [Gobierno y dependencias transversales](../../proyecto/docs/sistemas/MATRIZ_TRANSVERSAL_Y_PENDIENTES_S01_S19_2026-11-19.md).
- [S20](../../proyecto/docs/sistemas/S20_SISTEMA_VOZ_NPC_Y_GESTION_DINAMICA_RECURSOS_2026-11-20.md) y [S21](../../proyecto/docs/sistemas/S21_GENERACION_PROCEDURAL_NOMBRES_NPC_2026-12-09.md).

La documentación histórica **no se duplica ni sustituye**. Los archivos nuevos son el registro operativo de creación, pruebas, decisiones y traspaso.

## Normas de trabajo y actualización

1. **Una conversación por sistema.** Antes de modificarlo, leer su `CONTROL.md` y la ficha oficial; recuperar trabajo previo relevante.
2. **Cada entrega registra su actividad en la misma PR:** fecha, objetivo, acción efectuada, archivos definitivos, decisiones aprobadas, pruebas (PASS/FAIL/SKIP), commit/PR, pendientes y siguiente paso. No registrar como ejecutadas tareas solo propuestas.
3. **Actualizar simultáneamente este índice maestro** al cambiar estado, asignar un sistema en trabajo, cerrar entregas o acreditar una integración. Conservar enlaces y evidencia; evitar resúmenes inflados.
4. **Ramas necesarias, no 21 ramas vacías.** Esta rama inicial crea el catálogo. Cada desarrollo podrá tener rama corta por sistema o entrega y PR propia. No fusionar hasta revisión y comprobaciones aplicables; el propietario puede decidir la fusión.
5. **Estados separados:** concepto aprobado, creación en curso/terminada, integración en CoreRPG e integración en Star Trek son hitos diferentes. Ninguna PR documental equivale a integración funcional. Una integración solo pasa a «Acreditada» con referencia exacta de código, prueba y aceptación.
6. **Registro de conflictos y dependencias:** lo que afecte CoreRPG, HOST, Fxx, Lore u otros Sxx se comunica al Control Maestro absoluto; no se modifican autoridades ajenas por inferencia.
7. **Sin megaburocracia:** mínimo un `CONTROL.md` por sistema; código, datos, contratos y resultados permanentes solo cuando sean necesarios. Laboratorios temporales siempre según `AGENTS.md`.
8. **GitHub es la fuente compartida:** las conversaciones no se sincronizan entre sí automáticamente. La coordinación debe quedar publicada y enlazada en el repositorio.

## Bitácora del Control Maestro

| Fecha | Actuación | Evidencia | Resultado |
|---|---|---|---|
| 09-12-2026 | Registro conceptual S21 previo a esta estructura. | [PR #267](https://github.com/robdor80/Videojuego_StarTrek/pull/267) | Ficha S21 fusionada; no implementación acreditada. |
| 10-12-2026 | Preparar 21 carpetas operativas y sus controles, sin alterar los diseños previos. | [PR #268](https://github.com/robdor80/Videojuego_StarTrek/pull/268) · rama `sistemas/control-maestro-s01-s21-20261210` | Estructura documental fusionada; sin certificación funcional. |
| 10-12-2026 | Activar S21 y consolidar las distribuciones aprobadas: 42 estilos nominales humanos y dos especies (humanos y vulcanos). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [datos](./S21_Generacion_Nombres/poblaciones.v1.json) · rama `sistemas/s21-poblaciones-20261210` | S21.01 definido; S21.02 pendiente; integración no acreditada. |
| 10-12-2026 | Aclaración autoral S21: los perfiles humanos son tradiciones de nombres y apellidos, no nacionalidades políticas; Tierra unificada. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) | Pesos intactos; comunicar criterio a CoreRPG y Lore; sin cambio runtime. |
| 10-12-2026 | S21.02 autorizado; dimensiones aprobadas y primer lote A de seis estilos nominales humanos (1.200 entradas). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | 6/42 estilos; 36 pendientes, sin integración runtime. |
| 10-12-2026 | S21.02: completar lote B (10 estilos y 1.200 entradas base adicionales). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | A+B: 16/42 estilos, 2.400/4.200 entradas; C/D y revisión editorial pendientes. Sin integración runtime. |
| 10-12-2026 | S21.02: completar lote C (12 estilos y 960 entradas base adicionales). | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) | A+B+C: 28/42 estilos, 3.360/4.200 entradas; D y revisión editorial pendientes. Sin integración runtime. |
| 10-12-2026 | S21.02: completar nivel D (14 estilos, 840 entradas) con subperfiles NG/KE y cautelas de nombre paterno ET. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas humanas](./S21_Generacion_Nombres/bibliotecas_humanas.v1.json) · [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) | A+B+C+D: **42/42 estilos, 4.200/4.200 entradas base** (validación estructural PASS). Datos fusionados PR #270; revisión editorial declarada opcional por decisión autoral posterior. Contrato CoreRPG pendiente; sin integración runtime. |
| 10-12-2026 | Decisión autoral posterior de S21: retirar los bloqueos editoriales/culturales de la PR #270. Alcance SISTEMAS limitado a suministrar datos JSON utilizables; generador runtime será responsabilidad de CoreRPG. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) (fusionada) | S21.02 aceptado para datos; integración CoreRPG y Star Trek todavía por acreditar. |
| 10-12-2026 | S21.03: 200 bases vulcanas y reglas de formato/prefijos aprobadas; 1.800 combinaciones estáticas únicas. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [bibliotecas vulcanas](./S21_Generacion_Nombres/bibliotecas_vulcanas.v1.json) | PASS de estructura y reservas iniciales; revisión superior y traspaso a CoreRPG pendientes. Sin integración runtime. |
| 10-12-2026 | Control Maestro General acepta el traspaso de S21 y cierra sus datos (S21.01–S21.03) en SISTEMAS; transfiere generador S21.04 y pruebas S21.05 a CoreRPG. | [S21 CONTROL](./S21_Generacion_Nombres/CONTROL.md) · [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) · PR #269/#270/#272 fusionadas | **1 sistema terminado en alcance de datos**, 0 integraciones acreditadas por este control; siguiente apertura preliminar autorizada: S05. |
| 12-12-2026 | Alta S22 por orden de Control General Maestro; propuesta de Alto Mando y aplicación LEG-01–06, dependencias y aceptación. | [S22 CONTROL](./S22_Legislacion_Disciplina_Justicia/CONTROL.md) · [ficha](../../proyecto/docs/sistemas/S22_LEGISLACION_REGIMEN_DISCIPLINARIO_JUSTICIA_2026-12-12.md) | 22 sistemas conceptuales; propuesta pendiente de evaluación, sin ejecución ni implementación. S05 sigue su cauce #288. |

## Próxima coordinación

- Estructura inicial #268 ya fusionada. Revisar cada entrega nueva por su alcance, evidencias y dependencias con CoreRPG antes de autorizar su fusión.
- **S21 CERRADO EN SISTEMAS**: las tres bibliotecas/configuraciones JSON están fusionadas y aceptadas. CoreRPG [#56](https://github.com/robdor80/CoreRPG/issues/56) recibe S21.04–S21.05 como backlog diferido; no certificar integración runtime hasta evidencias reales.
- **Siguiente sistema autorizado para apertura acotada: S05 (NPC y tripulación)**, por su relación con el desarrollo actual de NPC. Primero inventario de diseños/contratos existentes y fronteras con CoreRPG, Fxx, INV-10, S03/S06/S16 y HOST. No comenzar implementación, duplicar personalidad o generar otra planificación enorme sin revisión de Control Maestro General.
- Conciliar progresivamente evidencias anteriores sin repetir auditorías generales.

- Alta S22 registrada el 12-12-2026: evaluar propuesta de organización y alcance, sin plan de implementación todavía. La apertura preliminar histórica de S05 no autoriza avanzar sus bloques pendientes ni modifica #288.

## Ratificación definitiva de Control General Maestro — 12/12/2026
[Acta de ratificación del propietario y dictamen final](https://github.com/robdor80/Videojuego_StarTrek/pull/321#issuecomment-7652601942). El propietario ratifica expresamente S22 y las decisiones propuestas tras la auditoría del HEAD `5fd1fe68935d19c0bd4db4e2f7bd4e9b219d9658`. **S22 CERRADO EN DISEÑO DOCUMENTAL, 22 sistemas conceptuales ratificados en catálogo; implementación aplazada hasta nueva orden.** Fuente normativa LEG-01–06 ratificada en [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7652591142), versión sustantiva `50f0ac468d6927ee4c68af56a861bb903374067d`, registro de cierre `67a5c6d2d633860f675800cbf5a7fd2d810e1941`. Se aprueba Alto Mando de cinco NPC persistentes: Picard máxima autoridad ejecutiva, Janeway operaciones/exploración, Rourke seguridad/defensa, T’Vaen ciencia/tecnología, Myers personal/carrera. Picard resuelve asuntos estratégicos, nombramientos de especial relevancia expresamente reservados y conflictos de competencias, sin doble firma universal ni anular resoluciones judiciales. Myers representa autoridad de personal facultada, reutilizando F11 y su futuro emisor institucional #110; no crea ascensos, destinos o degradaciones por mero texto. Justicia independiente de cadena ejecutiva, designación y suplencia legítimas bajo marco institucional de Federación; revisión de decisiones de Picard por instancia competente independiente administrativa o judicial según materia. No inventar juez, identidad, tribunal, sucesor ni nueva burocracia: concreción de titulares, mandatos y reservas operativas exactas en implementación futura, sin poder por defecto si falta competencia. Se aprueban circuito de solicitudes, límites por cargo, aplicación LEG, dependencias y 28 escenarios NOT_RUN. CoreRPG conserva autoridad y persistencia, no segundo motor ni duplicación F04/F05/F11/SEG. Auditoría exhaustiva de código, conciliación de contratos históricos, equilibrio temporal, infraestructura y pruebas funcionales pendientes. Sin CI registrado para SHA auditado, no declarar PASS técnico. No Codex, MSI, implementación, contratos, workflows, fusión ni nueva fase. Se autoriza retomar S05 SEG-05 en #288, sin esperar implementación S22.
Esta resolución prevalece sobre estados históricos de propuesta o espera de ratificación, sin reabrir S01–21. El diseño auditado permanece inalterado salvo la resolución de decisiones pendientes aquí registrada.

## Consolidación documental S22 — 16/12/2026
Por orden posterior, [PR #320](https://github.com/robdor80/Videojuego_StarTrek/pull/320) es el expediente único final de S22/LEG; recupera sin pérdida el alta ratificada en #321. [Control S22](./S22_Legislacion_Disciplina_Justicia/CONTROL.md) y [expediente](./S22_Legislacion_Disciplina_Justicia/EXPEDIENTE_CIERRE_S22_20261216.md). 22 sistemas; no cambio de madurez S01–21. S05 AG-01 y sus 1282 plazas de diseño se consultan como dependencia, no se ratifica ni se modifica S05. Revisión S22 pendiente de auditoría/ratificación/fusión; implementación aplazada. #321 antecedente histórico, no fusionar como segunda entrega. CL-05 #325 se registrará tras fusión real de #320.


## Dictamen de Control Maestro — 16/12/2026
[Acta vinculante de auditoría y ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7768684178). **LEG-01–06 (6/6) y bloque legislativo, disciplinario y judicial de S22 RATIFICADOS EN DISEÑO. S22 permanece ABIERTO EN DISEÑO para DO.** Prevalece sobre cualquier cierre global histórico de S22 y sobre estados de espera anteriores. 12 subsanaciones revisadas, 24 casos adicionales PASS-D, 16 casos LEG históricos y 28 oráculos S22 NOT_RUN; no certificación funcional. #320 es entrega única; #321 se sustituye tras fusión comprobada, conservando su acta histórica. CL-05 se registra cerrado en #325 exclusivamente tras confirmar la fusión. DO (Primera Directriz, reglas de enfrentamiento, protocolos de contacto, actuación diplomática y demás normas operativas de Flota) pendiente de desarrollo posterior, sin duplicar ni reabrir LEG salvo hallazgo justificado. No iniciar implementación, Codex/MSI ni nuevos contratos.

## DO-01–10 — entrega doctrinal del 16/12/2026
La [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320) fue fusionada en [00ff9ce18500c4342e093812671e9713cbd83b9a](https://github.com/robdor80/Videojuego_StarTrek/commit/00ff9ce18500c4342e093812671e9713cbd83b9a); LEG-01–06 y justicia ratificados, #321 sustituida. S22 continúa **ABIERTO EN DISEÑO, DO ENTREGADO PARA AUDITORÍA** en PR sucesora, conforme a orden adjunta. [Doctrina](../../mundo/lore/federation/starfleet/protocols/DOCTRINA_OPERATIVA_FLOTA_ESTELAR_DO01_DO10.md) · [Inventario](S22_Legislacion_Disciplina_Justicia/DO_INVENTARIO_Y_PRECEDENCIA.md) · [Matriz, escenarios y expediente de cierre](S22_Legislacion_Disciplina_Justicia/DO_INTEGRACION_ACEPTACION_Y_CIERRE.md). 10/10 bloques desarrollados, 50 entradas de inventario, 12 conciliaciones, 20 casos de escritorio (12 obligatorios +8), sin pruebas funcionales. Nuevas reglas [G] pendientes de dictamen único, no se modifican LEG ni autoridades ratificadas. La [#325](https://github.com/robdor80/Videojuego_StarTrek/pull/325) mantiene CL-05 cerrado en alcance LEG; actualizar alcance DO y cierre global S22 solo tras ratificación y fusión real de la sucesora. No modificar S01–21, S05, CoreRPG, HOST, UE ni contratos; no Codex/MSI.


## Dictamen final de Control Maestro — 16/12/2026
[Acta vinculante de ratificación DO y cierre S22](https://github.com/robdor80/Videojuego_StarTrek/pull/326#issuecomment-7770679243). **DO-01–10 (10/10) ratificados; S22 CERRADO DEFINITIVAMENTE EN DISEÑO DOCUMENTAL al fusionarse #326 en main.** LEG-01–06 y justicia conservan ratificación y fusión #320 (`00ff9ce18500c4342e093812671e9713cbd83b9a`). Prevalece sobre estados históricos de propuesta, espera de dictamen y apertura para DO. 9 documentos, 50 fuentes recuperadas, 12 conciliaciones aceptadas, 20/20 casos PASS-D; 16 históricos LEG +24 adicionales LEG +20 DO =60 revisiones documentales, no pruebas runtime. Los 28 escenarios S22 previos y 20 DO futuros permanecen NOT_RUN. No modificar LEG, contratos, código, S05 ni otros sistemas; no nueva tipificación, sanción, plazo ni motor. Las reglas G son propias del RPG. CoreRPG única autoridad, HOST/UE proyección; pendientes de integración y aceptación funcional futuras, sin Codex/MSI. CL-05 #325 se consolida con evidencia de fusión efectiva #326, sin duplicar contenidos, reabrir LEG ni modificar otros CL.
