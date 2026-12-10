# S21 — Generación procedural de nombres de NPC · CONTROL

**Control operativo iniciado:** 10-12-2026. **Responsable del seguimiento:** conversación SISTEMAS (Control Maestro).  
**Conversación de desarrollo:** S21 — Generación procedural de nombres (asignada 10-12-2026).  
**Entregas de datos cerradas:** [PR #269](https://github.com/robdor80/Videojuego_StarTrek/pull/269), [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) y [PR #272](https://github.com/robdor80/Videojuego_StarTrek/pull/272), fusionadas. Generador y pruebas de integración transferidos a [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56).

## Situación verificable

| Dimensión | Estado | Evidencia / condición de actualización |
|---|---|---|
| Sistema catalogado y concepto | Aprobado conceptualmente | Ficha original enlazada más abajo. |
| Creación independiente | **TERMINADA (alcance SISTEMAS: datos JSON S21.01–S21.03)** | Control Maestro General acepta el traspaso de los tres JSON; sin implementación runtime. |
| Creación terminada | **ACREDITADA para el proveedor de datos S21** | PR #269/#270/#272 fusionadas; auditoría estructural y aceptación superior 10-12-2026. **No equivale a generador funcional.** |
| Integración CoreRPG | **PENDIENTE — backlog CoreRPG #56** | S21.04 generador nominal genérico y persistente; no iniciado. |
| Integración Star Trek | **PENDIENTE — backlog CoreRPG #56** | S21.05 pruebas de integración con consumidor/HOST/UE5 futuro; sin funcionalidad acreditada. |

## Referencias oficiales y trabajos previos

- [Ficha conceptual aprobada](../../../proyecto/docs/sistemas/S21_GENERACION_PROCEDURAL_NOMBRES_NPC_2026-12-09.md).
- [Catálogo y precedencia S01–S21](../../../proyecto/docs/sistemas/README.md).
- [Control Maestro de todos los sistemas](../CONTROL_MAESTRO.md).

- **Antecedente verificado:** [PR #267](https://github.com/robdor80/Videojuego_StarTrek/pull/267), fusionada 09-12-2026; concepto y contratos propuestos, bibliotecas y porcentajes pendientes; no implementación acreditada.

## Alcance de creación

El trabajo de esta carpeta consistirá en desarrollar el sistema respetando su ficha aprobada, las decisiones del propietario y los límites CoreRPG / Star Trek / HOST / UE5. Código, configuraciones, contratos, datos y pruebas permanentes se añadirán aquí **solo cuando corresponda**. No duplicar sin necesidad implementaciones existentes.

## Registro cronológico de TODO el trabajo

**Obligatorio por cada intervención efectiva:** añadir una entrada en orden temporal con fecha, persona/conversación o agente, qué se hizo realmente, rutas/PR/commit, decisión o pruebas y asuntos pendientes. Las modificaciones de otros archivos del sistema deben actualizar este control en la misma PR.

| Fecha | Responsable | Trabajo realizado / decisión | Evidencia (archivo, PR, commit o prueba) | Resultado / pendientes |
|---|---|---|---|---|
| 09-12-2026 (antecedente) | Diseño S21 | Formalización conceptual de reglas por cultura y especie y propuesta de contrato CoreRPG. | [PR #267](https://github.com/robdor80/Videojuego_StarTrek/pull/267) | Diseño incorporado; desarrollo efectivo pendiente. |
| 10-12-2026 | Control Maestro SISTEMAS | Alta de la ficha operativa de seguimiento. No se modifica la funcionalidad del sistema. | [PR #268](https://github.com/robdor80/Videojuego_StarTrek/pull/268) | Registro abierto y estructura #268 fusionada; desarrollo e integraciones por verificar. |
| 10-12-2026 | Propietario / conversación S21 | S21.01: aprobación de especies y los seis bloques culturales, con 42 perfiles nominales (referencias geográficas históricas). España reducida a 5%; anglosajones 50% y resto de Europa 20%. | [poblaciones.v1.json](./poblaciones.v1.json) · commit `370341143cda1a5beff35fccdf5a172ee75da1c1` | PASS: sumas de cada nivel y 42 códigos únicos; sin prueba runtime. |
| 10-12-2026 | Propietario / conversación S21 | Aclaración de Lore: Tierra unificada; no estados nacionales actuales. Los 42 perfiles solo determinan la tradición de nombres y apellidos. | [poblaciones.v1.json](./poblaciones.v1.json) · commit `1118cd7b5f9a02ec24dccaee00ea90239efcdccf` | PASS: pesos originales preservados, 42 estilos únicos; sin cambio funcional. |
| 10-12-2026 | Propietario / conversación S21 | S21.02 autorizado y dimensionamiento A/B/C/D aprobado: 50/50/100, 30/30/60, 20/20/40, 15/15/30 respectivamente (masculinos/femeninos/apellidos). Primer lote editorial A: US, GB, CA, AU, IE, NZ. | [bibliotecas_humanas.v1.json](./bibliotecas_humanas.v1.json) · commit `d283ea7be177407d523d8db8055f41b0a50be2d1` | PASS: 42 códigos objetivo coinciden con S21.01; 6×200 entradas sin duplicados internos por lista. Pendientes 36 estilos, revisión editorial y contrato runtime. |
| 10-12-2026 | Conversación S21 | Nivel B: ES, FR, DE, IT, RU, MX, AR, CN, JP, IN; 1.200 entradas editoriales adicionales. RU: formas femeninas explícitas de 60 familias; CN/JP: apellido primero; IN: alcance norte de India. | [bibliotecas_humanas.v1.json](./bibliotecas_humanas.v1.json) · commit `716c26d3d259e500eebbfbfc3f42407562771625` | PASS: cantidades y unicidad por lista comprobadas al escribir y releer JSON; A+B = 16 estilos, 2.400 entradas base. Pendientes C/D, revisión editorial y consumo runtime. |
| 10-12-2026 | Conversación S21 | Nivel C: CO, BR, CL, PT, NL, SE, NO, PL, GR, UA, KR, ZA; 960 entradas editoriales adicionales. PL/GR: formas femeninas explícitas; UA: selección de apellidos invariantes; KR: apellido primero; NL: partículas preservadas; ZA: subperfiles afrikáans y nguni. | [bibliotecas_humanas.v1.json](./bibliotecas_humanas.v1.json) · commit `aded70f24f95f640df086ec283a956691c418625` | PASS: relectura y validación de cobertura exacta A+B+C, cantidades, unicidad por lista, cobertura de mapas femeninos y coherencia de subperfiles CA/ZA. 28 estilos, 3.360 entradas base. Pendientes D, revisión editorial y consumo runtime. |
| 10-12-2026 | Control Maestro SISTEMAS, autorización del propietario | Nivel D: PE, VE, CU, PH, VN, TH, NG, EG, KE, MA, ET, IL, TR, IR; 840 entradas adicionales. NG/KE separados en subperfiles nominales sin pesos; VN apellido primero; ET segundo nombre paterno, no apellido heredado. | [bibliotecas_humanas.v1.json](./bibliotecas_humanas.v1.json) · commit `0af6223468d4dd0cadb0f9b8deb27a59b2608f58` · [PR #270](https://github.com/robdor80/Videojuego_StarTrek/pull/270) | PASS: 14×(15/15/30), 42/42 estilos, 4.200 entradas base, unicidad interna y NFC; pendiente examen editorial integral, variantes, reglas de composición, reservas y aprobación de contrato runtime. |

| 10-12-2026 | Propietario / conversación S21 | S21.03: aprobados dos formatos, pesos simple/compuesto M 80/20 y F 20/80, ocho prefijos con pesos por perfil, 100 bases masculinas y 100 femeninas. Elaboradas listas y semilla de 40 reservas conocidas. | [bibliotecas_vulcanas.v1.json](./bibliotecas_vulcanas.v1.json) · commit `5d01f9bf09ed531001537cdfa7c2ecc43ec22016` | PASS: JSON releído; cantidades, sintaxis, pesos, 1.800 combinaciones únicas y cero coincidencias con semilla de reservas. No valida toda identidad de canon/Lore ni ejecución CoreRPG. |

## Decisiones, bloqueos y próximos pasos

- **Aprobado:** existencia y propósito conceptual S21, según su ficha oficial.
- **Por comprobar:** componentes previos, pruebas, dependencias e integraciones reales; no asumir vacío ni finalización.
- **S21.01:** datos aprobados por propietario: Enterprise y Federación por defecto 95% humanos/5% vulcanos; localizaciones vulcanas 100% vulcanos. Otras especies desactivadas por defecto. Los pesos se aplican a nuevas identidades, no a personajes existentes o predefinidos.
- **Precedencia autoral 10-12-2026:** los términos «país», «nacionalidad» y «origen» de la ficha histórica #267 se interpretan, para el generador humano S21, exclusivamente como referencias a tradiciones nominales. Tierra unificada y Federación; no modelar estados actuales ni deducir ciudadanía, lugar de nacimiento, apariencia, idioma, personalidad o capacidades del estilo. CoreRPG conserva la autoridad sobre la identidad y demás datos. Todos los porcentajes se mantienen.
- **Formato técnico provisional:** JSON versionado con pesos relativos al padre y códigos históricos ISO alfa-2 como identificadores editoriales de estilos nominales, no de ciudadanía. No es aún contrato de CoreRPG; los bloques son agrupaciones de diseño, no categorías étnicas ni inferencias de apariencia. Las localizaciones pueden sobrescribir las plantillas.
- **S21.02:** objetivo 4.200 entradas (1.050 masculinas, 1.050 femeninas, 2.100 apellidos) distribuidas entre 42 estilos. Lotes A+B+C+D: 4.200 entradas base para los 42 estilos, selección editorial sin frecuencias estadísticas. El catálogo base está completo y ACEPTADO PARA EL ALCANCE DE DATOS S21.02 por decisión expresa del propietario del 10-12-2026. No se exige auditoría cultural exhaustiva, revisión lingüística individual ni perfección de emparejamientos culturales como criterios de cierre. Las 60 variantes femeninas rusas no cuentan como nuevas familias. Se documentan órdenes nominales CN/JP y transliteraciones latinas editoriales, e IN se limita a tradición norteña de nombre y apellido; ampliar subtradiciones solo si se acuerda. Combinaciones teóricas brutas 127.800 antes de restricciones, coincidencias y reservas. Canadá tiene subperfiles en/fr y Sudáfrica afrikáans/nguni, pesos internos pendientes (no deducirlos de los tamaños); estilos de AU/NZ cubren tradición anglófona, no todas las tradiciones de esos lugares. Las búsquedas GitHub `surname`, `nombres`, `name_generator` no devolvieron coincidencias; no prueban ausencia de código anterior. README de CoreRPG confirma frontera Core/Content Pack; no se modificó el núcleo.
- **S21.03:** 200 bases ficticias, formato simple o letra + apóstrofo ASCII + base, sin apellidos por defecto; reglas aprobadas en JSON. Pesos de prefijo condicionales al formato compuesto. Selección uniforme de base como propuesta técnica por defecto, sin pesos adicionales aprobados. Reserva inicial no exhaustiva de 38 nombres del canon y 2 de Lore; el consumidor deberá respetar identidades manuales y reservas autoritativas, además de gestionar colisiones en su contexto. Las 1.800 combinaciones son capacidad estática antes de otras reservas o restricciones futuras.
- **Cierre y próximo paso:** Control Maestro General ACEPTA el proveedor de datos S21.01–S21.03 y CIERRA su trabajo en SISTEMAS. S21.04 (generador) y S21.05 (pruebas/integración) se transfieren a [CoreRPG #56](https://github.com/robdor80/CoreRPG/issues/56) como backlog diferido, sin Codex ni implementación inmediata. Cuando exista el modelo nominal persistente de NPC, CoreRPG consumirá los JSON desde Content Packs sin incorporar nombres específicos al núcleo. HOST/UE5 solo representarán el resultado autorizado. Los matices culturales editoriales se mantienen opcionales. No acreditar integración funcional sin evidencia.

- **Protecciones nuevas del nivel D:** NG/KE tienen tres subperfiles nominales cada uno y pesos sin aprobar; Vietnam conserva orden apellido-nombre, pero falta definir nombre intermedio; Tailandia distingue apodo y nombre oficial. Etiopía exige nombre del padre, no un apellido hereditario: CoreRPG debe decidir filiación autoritativa. Ningún estilo prueba origen, ciudadanía, religión, etnia, lengua o personalidad del NPC.

## Decisión autoral posterior — criterio pragmático de aceptación (10-12-2026)

Por indicación expresa del propietario, **quedan levantadas como bloqueos las tres reservas de auditoría cultural individual, combinaciones onomásticas imperfectas y convenciones particulares de los países**. Es un videojuego personal, no un producto académico ni una enciclopedia de nombres. Las 42 bibliotecas humanas y sus 4.200 componentes nominales son **suficientes y aceptados como base de S21.02**; no es necesario revisar 4.200 entradas una por una ni perfeccionar sus tradiciones para avanzar.

**Alcance del proyecto SISTEMAS:** suministrar bibliotecas JSON válidas, configuraciones de porcentajes y metadatos de composición utilizables. Las reglas culturales existentes quedan como orientación opcional para el consumidor, no como nuevas tareas obligatorias. Se preservarán las advertencias semánticas útiles para que el consumidor no invente parentescos ni mutaciones del estado del universo, ya que eso sí afecta a CoreRPG.

**Única dependencia de integración:** el mecanismo genérico que elija nombres, los atribuya a NPC reales, los vincule a EntityID y los persista será responsabilidad del desarrollo de **CoreRPG**, coordinado por Control Maestro General cuando corresponda. La ausencia actual de ese generador **NO bloquea la aceptación del alcance documental/datos S21.02**; sí impide afirmar integración runtime o S21 completo como funcionalidad jugable.

**Comprobaciones técnicas que permanecen:** JSON legible/válido, claves y cantidades acordadas, ausencia de errores de estructura graves y contrato de traspaso claro. Esta decisión posterior prevalece sobre referencias históricas a auditoría editorial/cultural «pendiente» de la PR #270, que se conservan como evidencia de su estado al fusionarse.

## Acta de aceptación y traspaso — Control Maestro General (10-12-2026)

**Dictamen:** S21 queda **TERMINADO Y CERRADO EN EL PROYECTO SISTEMAS para su alcance de bibliotecas/reglas JSON**. No hacen falta nuevos datos ni auditoría cultural exhaustiva. Se acepta el informe de traspaso recibido.

**Entregables oficiales de la rama `main`:**
- [poblaciones.v1.json](./poblaciones.v1.json) — especies y pesos por población; 42 estilos de nombres humanos.
- [bibliotecas_humanas.v1.json](./bibliotecas_humanas.v1.json) — 42 bibliotecas, 4.200 componentes nominales.
- [bibliotecas_vulcanas.v1.json](./bibliotecas_vulcanas.v1.json) — 200 bases, 8 prefijos y 1.800 combinaciones únicas de catálogo.

**Verificaciones:** PR #269, #270 y #272 fusionadas; coherencia de las sumas y estructuras JSON documentada en sus revisiones previas. La suma de 129.600 combinaciones es **capacidad bruta teórica** (127.800 humanas + 1.800 vulcanas), no promesa de igual número de identidades válidas/únicas tras restricciones y colisiones. Ningún código de CoreRPG, HOST o UE5 modificado por estas entregas.

**Responsabilidad trasladada:** [CoreRPG issue #56](https://github.com/robdor80/CoreRPG/issues/56) recoge S21.04 y S21.05 como una sola iniciativa de backlog diferida. CoreRPG implementará el generador genérico, el vínculo de nombre con EntityId, la persistencia y el contrato de consumo de Content Packs cuando haya un primer consumidor y modelo de NPC preparados. SISTEMAS no debe crear otro generador paralelo. Las integraciones **CoreRPG y Star Trek siguen PENDIENTES** hasta pruebas funcionales reales.

El cierre del **alcance SISTEMAS** no certifica que el sistema de nombres esté operativo en el videojuego; la responsabilidad de aceptación técnica de esas integraciones permanece en Control Maestro General.

## Avisos al Control Maestro absoluto del videojuego

Registrar aquí las decisiones o bloqueos que afecten a CoreRPG, HOST, Unreal, Lore, otras fases Fxx u otros sistemas. Cada actualización relevante se resumirá en el `CONTROL_MAESTRO.md` de la carpeta madre. No atribuir automáticamente a CoreRPG acceso en ejecución a estos documentos: son referencias de desarrollo consultables desde GitHub.
