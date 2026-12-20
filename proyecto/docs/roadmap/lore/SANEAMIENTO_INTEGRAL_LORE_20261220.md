# Saneamiento integral LORE — precedencia y cierre documental

**Orden vinculante:** [Control Maestro, #332 comentario 7881653312](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7881653312). **Informe de inspección:** [Data, #331 comentario 7881636933](https://github.com/robdor80/Videojuego_StarTrek/pull/331#issuecomment-7881636933). Corte auditado `9c9790ee6f945a9d7117a38dffb8c64525d056a2`. Este expediente **no modifica runtime, fixtures, IDs, guardados ni contratos**; las notas de precedencia no convierten una propuesta en funcionalidad integrada.

## LORE-01 — Personajes y precedencia

- **Data original:** fallecimiento en 2379; **recuperación en 2386**; **reincorporación regular en 2387 como comandante y primer oficial (XO) de la Enterprise-D**, conforme a la decisión posterior C12/B03 y AG-02. Las previsiones históricas «2390–2395», «capitán», «director de IA» y «sin destino permanente» en la ficha LORE-05B y el handoff quedan **superadas**, no son decisiones vigentes. No inventar mecanismo, nuevos sucesos ni cambios de estado en CoreRPG.
- **Siete de Nueve:** **comandante**, edad aproximada **35 años hacia 2393** en la continuidad propia, sin fijar nacimiento exacto ni encuentro obligatorio. «Capitana» y dirección de Operaciones Especiales de la ficha histórica no prevalecen frente a C12. Preservar su autonomía, primer encuentro condicionado y relación opcional.
- **Geordi La Forge:** **contraalmirante** y dirección técnica ratificados para la etapa correspondiente; conservar su rango histórico de capitán en 2383 y **no inventar fecha exacta de ascenso**. Su recuperación de Data debe remitir al hito 2386, sin borrar el papel técnico anterior.

Fuentes de autoridad: `proyecto/docs/roadmap/operacion_lore_20261122/C12_LEGENDARIOS_ARCOS.md`, `proyecto/docs/roadmap/operacion_lore_20261122/DECISIONES_RATIFICADAS_20261123.md`, AG-02. Las fichas antiguas permanecen como historia editorial, no como oráculos actuales.

## LORE-02 — Enterprise-D y población

- **Identidad actual:** **USS Enterprise NCC-1701-D, clase Galaxy modernizada**. Las menciones de «primera unidad de clase nueva», «NCC-1701-G» o `valhalla` como clase en DEC-0013–0016, `playable_eras`, VAL-TEC y cronología son **propuestas históricas superadas**, no instrucciones para el Content Pack. No renombrar rutas, IDs ni activos; no trasladar prestaciones de clase de aquel concepto a la Galaxy.
- **Dotación:** **1.282 plazas militares** (1.192 ordinarias + 90 PED: 43 Defiant embarcables, 5 sala de control Enterprise, 42 Infantería) **más 20 profesionales civiles de restauración, incluida Guinan**, total nominal **1.302**. No son familias residentes ni menores. Los civiles no ejercen mando naval. El estado «Guinan única civil con personal de Flota» es histórico y queda superado por #343.
- **#343:** integración **técnica parcial**; conservar reservas T05/T06/T07, destinos y credenciales productivos y T14-B Unreal físico **NOT_RUN**. No equiparar perfiles de diseño, plazas y ocupación efectiva. Conservar perfil 6 y template 5 histórico de 1.800+400 y compatibilidad de guardados, sin reinterpretarlos.
- **Cronología:** Odyssey operativa en 2383; el flujo cuántico no está instalado en Enterprise-D al alta de 2387.

Autoridad: [S05 AG-02](../../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/S05_AG-02_CONSOLIDACION_GENERAL_CIERRE_DOCUMENTAL.md), [#343](https://github.com/robdor80/Videojuego_StarTrek/pull/343), `mundo/lore/starships/individual_ships/project_valhalla_enterprise_d_v0.1.json` y DEC-0020.

## LORE-03 — CL-06, decisión autoral y capacidad

Decisiones **P-CL06-02A y P-CL06-02B aprobadas por el propietario** en [#325 comentario 7786171576](https://github.com/robdor80/Videojuego_StarTrek/pull/325#issuecomment-7786171576). Su aprobación **no ratifica REV-02, no integra #325 en main y no resuelve S05/F11**.

Garantías de la ruta CL-06: graduación, comisión de **Alférez**, rama elegida y destino **Enterprise**. No garantiza consola, puesto censado, vacante, credencial, mando ni privilegio. La nota académica abre acceso al curso conforme a la matriz aprobada; superarlo y acreditar requisitos es independiente. Las ramas no impiden cursar cualificaciones cruzadas. **Rechazada adscripción tutelada automática**. En Mando las 15 plazas mínimas de Alférez son 6 CONN + 9 RC, con habilitación plena; **conciliación de trabajo ordinario/capacidad S05/F11 pendiente**. No inventar plaza 1.283, puesto ni tareas, no cambiar censo.

La PR #325 queda **abierta, sin fusionar**, para sus puertas de aceptación propias; este saneamiento no importa su contenido en bloque. Las referencias antiguas de Academia opcional, destino condicionado a vacante o «IN PROGRESS» deben interpretarse bajo la decisión posterior sin falsificar integración.

## LORE-04 — Enlaces relativos

En `mundo/lore/starships/operational_doctrine/README.md`, las dos referencias a `proyecto` requieren subir cuatro niveles desde `mundo/lore/starships/operational_doctrine`; no se altera doctrina.

## LORE-05 — Estados y límites

Separar expresamente: **M1 del anexo narrativo S04 integrado en su alcance**, propuesta/decisión documental **CL-06 en #325 pendiente de ratificación e integración**, y **puertas físicas F10/HOST/UE o formularios** aún no acreditadas donde corresponda. Ningún índice de diseño sustituye una prueba física ni la aceptación de runtime. Mantener **Rise, Naveen Rise, T'Ralis**, 45 años en 2383 y descendencia paterna de Khan según C11; no resucitar «Naveen Vale», no fijar genealogía no aprobada.

## Ramas y puertas

Única candidata condicional: `control/val-cor-02-lore` @ `e1a402cd3443e3fb02cd19cc3c5d62e171b08797`. Data observó ascendencia, cero commits exclusivos, #341 fusionada, ausencia de PR abierta asociada y protección falsa en su corte. **No borrar sin reconfirmar SHA actual, reglas, PR, referencias vivas, checkouts, automatizaciones y dependencias locales**. Si no puede acreditarse todo, conservar motivadamente. **Otras 26 ramas LORE: conservar íntegramente**, incluida `lore/legislacion-flota-estelar-20261212` y rama de #325.

**Alcance de verificación:** lectura documental y comprobaciones focales; CI automática si GitHub la dispara. **NO** Codex, pruebas funcionales, MSI, recertificaciones, fusiones ni desarrollo nuevo. Una sola auditoría final DOT tras fijar HEAD y disposición de rama; Control Maestro ratifica/fusiona.
