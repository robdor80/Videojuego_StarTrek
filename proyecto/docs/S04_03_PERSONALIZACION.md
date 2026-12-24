# S04.03 — Personalización del protagonista
Estado: ratificado documentalmente REV-01, PASS_CON_RESERVAS, por orden de Control Maestro de 24/12/2026. PR #347. PGAD v1.0.
Autorización: https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-7994536278. Orden posterior: https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-7996094421.

## Decisiones autorales (8/8)
- [Registro 8029006620](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029006620): S04.03 PER-01 — aprobación expresa del propietario («Si»): personalización de rostro/facciones, ojos, pelo, peinado, barba, tono de piel, altura, complexión coherente y rasgos vulcanos visibles. Fijos sexo masculino, ascendencia híbrida, 45 años cronológicos, apariencia inicial ~30 y genética aprobada. La apariencia no altera capacidades genéticas. Rangos técnicos pendientes, sin implementación. Incorporar a expediente S04.03 y auditoría PGAD.
- [Registro 8029019256](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029019256): S04.03 PER-02 — aprobación expresa del propietario («Si»): nombre de pila libre, apellido Rise fijo, varón híbrido humano-vulcano, 45 años, nacimiento Vulcano, ciudadanía Federación; voz seleccionable entre voces masculinas disponibles, condicionada a viabilidad técnica. Nombre persistente en expedientes, comunicaciones y diálogos; tratamiento por nombre/apellido/rango según contexto, confianza y disciplina. Sin alterar personalidad ni capacidades. Incorporar a expediente S04.03 y auditoría PGAD.
- [Registro 8029094803](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029094803): S04.03 PER-03 — aprobado expresamente por propietario: Mando, Operaciones y Ciencias permiten alcanzar capitanía Enterprise en igualdad de requisitos, méritos, experiencia, evaluación y ascensos; sin privilegios ni requisitos exclusivos por rama. Elección en su momento durante Academia, no necesariamente en pantalla inicial. Mantener CL-06, sin Infantería ni destino permanente Defiant. S04 no desarrolla funciones, especialidades ni competencias de ramas: remisión a dominios responsables de organización, Academia y carrera; sin duplicar.
- [Registro 8029114701](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029114701): S04.03 PER-04 — aprobación expresa del propietario («Si»): biografía previa, familia, ascendencia, formación científica, conocimientos, artes marciales y dominio del piano no editables en creación. Evolución desde ingreso en Academia variable por decisiones y experiencias de campaña. Preservar DEC y GEN ratificadas; sin duplicar dominios de formación ni carrera. Incorporar a expediente y auditoría S04.03.
- [Registro 8029130042](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029130042): S04.03 PER-05 — aprobación expresa del propietario («Si»): personalidad y valores iniciales fijos conforme DEC-18/19, timidez social, liderazgo en crisis, disciplina, responsabilidad, empatía, protección y autocontrol; evolución natural por experiencias, relaciones y decisiones desde Academia. Sin selección de rasgos psicológicos, ventajas/desventajas ni reparto de puntos en creación. Incorporar a expediente S04.03 y auditoría PGAD.
- [Registro 8029172051](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029172051): S04.03 PER-06 — aprobación expresa del propietario («Si»): capacidades genéticas, físicas, intelectuales y conocimientos previos disponibles desde inicio según DEC/GEN ratificadas; sin reparto de puntos, ventajas genéticas seleccionables, clases RPG ni desbloqueo artificial de habilidades ya dominadas. Aprendizaje y perfeccionamiento posterior mediante CoreRPG autoritativo; sin duplicación ni certificación funcional anticipada. Incorporar a expediente y auditoría S04.03.
- [Registro 8029187797](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029187797): S04.03 PER-07 — aprobación expresa del propietario («Si»): durante campaña, peinado, barba y longitud del cabello modificables; complexión, edad aparente y cicatrices evolucionan según estado real, GEN y consecuencias; facciones no rediseñables salvo consecuencias físicas, color natural de ojos, altura y rasgos vulcanos no editables. Sin rediseño completo tras inicio. Remitir mecanismos de interacción y presentación a dominios correspondientes; CoreRPG autoritativo. Incorporar a expediente y auditoría S04.03.
- [Registro 8029201982](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8029201982): S04.03 PER-08 — aprobación expresa del propietario («Si»): revisión previa con vista 3D rotación/acercamiento, muestra de voz, nombre/apariencia, ficha biográfica y capacidades, retorno a opciones editables antes de confirmar. Confirmación crea identidad persistente autoritativa CoreRPG e inicia campaña; elección de rama posteriormente en Academia. Sin reabrir identidad original desde menú de creación tras inicio. Incorporar al expediente y auditoría S04.03; viabilidad técnica pendiente.

## Clasificación y recorrido
- Fijo: identidad biográfica, sexo, especie, origen, apellido Rise, edad inicial, genética, formación previa, personalidad y valores iniciales según S04.01/02.
- Elegible antes de confirmar: nombre de pila, apariencia dentro de límites coherentes, voz masculina disponible. No se asignan puntos ni clases. La ficha biográfica es de lectura; no revela automáticamente datos privados a NPC.
- Evolutivo: personalidad, habilidades, relaciones, carrera, salud y apariencia según hechos; peinado/barba modificables. Altura, color natural de ojos y rasgos vulcanos no se reeditan. Cicatrices y cambios físicos por consecuencias no son edición libre.
- Flujo: borrador local reversible → revisión de avatar 3D, voz, ficha y nombre → confirmación validada → identidad persistente única por campaña mediante infraestructura F10/CoreRPG → inicio de campaña conforme al prólogo vigente. La confirmación no equivale por sí misma a admisión, rango, plaza ni autoridad; conservar actos institucionales y garantías CL-06. La rama se elige posteriormente en Academia, no en el creador.
- Reutilizar identidad campaña/entidad, idempotencia y validación determinista existentes; restaurar la misma identidad y apariencia, no crear otra PERSON por recarga/reintento. El cliente no afirma hechos autoritativos. Fallos de validación no deben publicar una identidad parcial. Estos son criterios derivados de contratos existentes, no decisiones autorales nuevas.

## Competencias y dependencias
| Dominio | Responsabilidad |
|---|---|
| S04 | Perfil fijo, opciones permitidas, límites y criterios de presentación |
| CoreRPG | Identidad, estado, capacidades, evolución, decisiones autorizadas y persistencia |
| HOST H03/H04/H06 | Sesión, vínculo, validación e integración de perfil y proyecciones; sin autoridad paralela |
| Unreal Engine | UI, avatar, voz, previsualización y representación del estado |
| S05 | Organización, puestos y funciones; no duplicar censo ni departamentos |
| F10 / CL-06 | Admisión, Academia, elección de rama y garantías de graduación, alférez y destino Enterprise |
| F11 | Carrera, evaluación, méritos, ascensos y puestos; igualdad de requisitos entre ramas, capitanía no garantizada |
| S21 | Nombres NPC; no sustituir apellido fijo Rise |
| S22 | Disciplina y consecuencias; no excepciones por genética |

No diseñar aquí currículo, especialidades, funciones de ramas ni reglas de aprendizaje. Identificación de otros sistemas competentes pendiente de contraste del catálogo. CoreRPG/HOST general permanecen universales; adaptación específica en STL.

## Precedencia y deuda
- S04_PROTAGONISTA_IDENTIDAD_CARRERA_v2.md §§04.0–04.2, 04.6–04.8: conservar creador restringido, identidad persistente, prólogo e infraestructura; libertad histórica de apellido sustituida por DEC-05/PER-02; apariencia inicial y envejecimiento por GEN-07; garantías de Academia por CL-06; elección de rama en Academia por PER-03/08. No modificar retrospectivamente fuentes históricas.
- F10 contrato sistemas/gameplay/careers/academy_path/f10_fixed_candidate_factory_contract_v2.json (blob 4ce777bacac789364d7f2a47bcd0b90cd57d8952): actualmente solo display_name, fuentes fijadas por versión/digest, candidato sin admisión ni rango, replay/conflict. No acredita soporte de nombre separado, apellido fijo, apariencia, voz ni importación GEN. Reconciliación versionada F10/HOST P1 sigue pendiente; preservar guardados e identidad. No alterar JSON/runtime ahora.
- S04.02 delta 53ba91ccbc55a5698b2e2ea059a934135b8839f9…9482493faecd47b194c572a0a70dd95feeb54756: orden posterior elimina exclusivamente bloqueo de avance a otros sistemas tras diseño completo auditado y ratificado. GEN-06 sigue obligatorio para cierre funcional, con implementación, integración, evidencia diferencial jugable, auditoría y ratificación. No ampliar UD-03.06.
- Rangos morfológicos, catálogo de voces, recursos 3D, esquema de apariencia, adaptación/migración y pruebas de ejecución pendientes. No inventar límites numéricos ni títulos académicos.

## Criterios de aceptación futura (NOT_RUN)
| ID | Oráculo |
|---|---|
| P01 | Opciones PER-01 válidas no alteran genética ni edad inicial; intentos de cambiar sexo/especie rechazados |
| P02 | Nombre elegido + Rise persisten; voz no altera personalidad; tratamiento contextual |
| P03 | Tres ramas elegibles en Academia, mismas reglas de ascenso; garantías CL-06 intactas; sin destino permanente Defiant ni Infantería |
| P04 | Biografía fija íntegra; no campos libres que la sustituyan |
| P05 | Personalidad inicial ratificada sin puntos; evolución por hechos |
| P06 | Capacidades previas efectivas desde inicio; GEN-06 requiere prueba diferencial independiente |
| P07 | Cambios permitidos persisten sin alterar identidad; envejecimiento y lesiones según estado real |
| P08 | Vista previa reversible sin efectos de mundo; confirmación válida única; reintento/carga sin duplicar; sin reabrir creador ni conceder rango |
| P09 | Regresión NPC y guardados; separación CoreRPG/HOST/UE; sin filtración omnisciente de expediente |
| P10 | Delta GEN-06 respeta orden posterior y no rebaja aceptación funcional |

Verificación de esta entrega: contraste documental de registros PER, S04.01/02, S04 v2 y contrato F10; integración completa S05/F11/CoreRPG/HOST/UE no ejecutada ni certificada. Solicitar contraste independiente de dependencias a Data. Sin código, Codex, MSI, fusión ni avance de fase hasta acta de Control Maestro.

## Reservas vinculantes de ratificación
Acta: https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8031065034
- R01: igualdad de acceso desde las tres ramas iniciales, con iguales condiciones de acceso a competencias y oportunidades. Ninguna exime de habilitación, experiencia, méritos, evaluación ni nombramiento legítimo. Conciliación S05/F10/F11 pendiente, sin eliminar adscripciones vigentes ni imponer traslado por inferencia. P03 probará tres recorridos equivalentes y rechazo sin competencia en cualquiera.
- R02: ampliar P08/P09: mismo payload completo = replay; distinto nombre/voz/aspecto = conflicto para misma intención; dos campañas independientes; fallo sin PERSON parcial; restauración histórica sin migración silenciosa; rechazo de mutaciones fuera de UI. P01/P07: cambios visuales no alteran GEN ni reabren altura/color natural de ojos. Todo NOT_RUN.
- R03: cabecera S04.02 actualizada; ratificación documental distinta de aceptación funcional.
Sin REV-02 exclusiva; incluir delta en siguiente auditoría. GEN-06 y F10/HOST pendientes.
