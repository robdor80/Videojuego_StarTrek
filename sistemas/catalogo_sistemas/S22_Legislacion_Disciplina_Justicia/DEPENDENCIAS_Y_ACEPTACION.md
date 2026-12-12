# S22 — Dependencias, reutilización y criterios de aceptación

12/12/2026 · Inventario documental de capacidades, no auditoría exhaustiva de código ni planificación técnica. Repositorio Trek base c5223b235905c50b49e0244e22166a494b08d43a; CoreRPG main consultado 3b54596e860b58853894f8b1242b053e995a5f12. Las dos ramas fuentes #320 y #288 se mantienen sin modificar ni fusionar, con referencias a sus SHA. Se consultaron documentos LEG 01–06, README, control y hoja de ruta, SEG 01–04 y anexos, dictámenes, índices y piezas pertinentes F04/F11; no se certifica lectura de cada archivo histórico de las fases/PR ni auditoría integral de código. No se repite investigación de canon.

## 1. Inventario de componentes y estado máximo respaldado

| Componente / fuente | Evidencia y reutilización | Carencia / límite a acreditar |
|---|---|---|
| CoreRPG [README](https://github.com/robdor80/CoreRPG/blob/3b54596e860b58853894f8b1242b053e995a5f12/README.md) fases 4.5–4.10 | Identidad WorldState, bindings a definiciones, relaciones dirigidas, conocimiento persistente, Visibility/ObserverView, acciones tipadas y Simulation::step; snapshots exactos v1–v3 | No confundir EntityId local con identidad global. Hechos estructurales no son prueba judicial; RuleCheck no es motor legal; no acreditar acciones jurídicas genéricas ni agenda autónoma completa por estos componentes |
| CoreRPG [#13](https://github.com/robdor80/CoreRPG/pull/13) fusionada | Historial autoritativo por segmentos, hechos originales inmutables, consultas, checkpoints/publicación transaccional y recuperación; 1.948.872 hechos reconstruidos en campañas F04 según evidencia | Expediente, confidencialidad, efectos y plazos de caso requieren semántica y consumidor específicos, no nueva base de historial |
| CoreRPG [#60](https://github.com/robdor80/CoreRPG/pull/60) fusionada UD-03.04-I2 | Vencimiento, revalidación, intentos durables, interrupción/checkpoint, acontecimientos terminales y cursor durable; 670 pruebas y 12/12 CI reportadas | No afirmar que ya ejecuta procedimientos LEG ni que exista emisor de Flota; compatibilidad del reloj/ciclo con rama Trek y plazos legales por validar, certificación física pendiente |
| F04 [acta](../../../proyecto/docs/roadmap/master/fases/F04/ACTA_CIERRE_ADMINISTRATIVO_2026-10-31.md) y [Trek #76](https://github.com/robdor80/Videojuego_StarTrek/pull/76) | Autoridad por puesto, dotación, guardias y campañas 365/730 días; P03/P04 delegación, revocación, sucesión, límites médicos y normativos | REFERENCIA_PROBADA histórica, no UE5 jugable ni censo Enterprise-D moderno; competencia judicial y autoridad de Flota a conectar; no modificar censos |
| F05 / [autoridad CO](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json) / [tasking](../../gameplay/orders/starfleet_mission_tasking_order.json) | Modos, orden superior, orden de misión con emisor/receptor, prioridad, restricciones, recepción, aclaración, imposibilidad y sustitución | Reusar órdenes/delegaciones; no segundo motor. Validar emisor real, autenticidad, permisos, comunicación y ejecución por dominio |
| F11 [P01–P04](../../../proyecto/docs/roadmap/master/fases/F11/README.md), P05 A02-00 | Grado, cargo, plaza, destino, identidad profesional, mérito, elegibilidad, evaluación, vacante, oferta y trayectoria causal NPC; autoridad de personal diferenciada | Diseños y referencias offline no carrera jugable; identidad interunidades y sucesiones reales pendientes |
| Trek [#106](https://github.com/robdor80/Videojuego_StarTrek/pull/106), [#107](https://github.com/robdor80/Videojuego_StarTrek/pull/107), [#109](https://github.com/robdor80/Videojuego_StarTrek/pull/109) fusionadas | Ascenso 1101→1102 nativo con autorización institucional verificable, transacción, expediente, idempotencia y save/load; certificación independiente y lector HOST solo lectura | No otros ascensos, democión, traslados, comisiones, nombramientos completos, emisor real o juego UE5 por inferencia |
| Trek [#110](https://github.com/robdor80/Videojuego_StarTrek/pull/110) abierta no fusionada | Diseño de emisor institucional, 33 casos NOT_RUN, frontera de confianza y prohibición de credencial de fixture | Myers es actor funcional propuesto para esa autoridad; no crear emisor paralelo ni habilitar fixture; falta acreditar origen, principal, save y producto |
| [Expediente LORE](../../../mundo/lore/federation/starfleet/service_record.md), [evidencia F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) | Historial profesional, hechos y evaluaciones separados; afinidad no equivale a mérito; evidencia contradictoria preservada | Registrar solo consecuencias legítimas, correcciones y relevancia; no otro expediente de carrera |
| [Logs](../../gameplay/records_and_logs/log_entry_contract.json), [privacidad](../../gameplay/records_and_logs/access_and_privacy_rules.json), [conocimiento](../../gameplay/knowledge/character_knowledge_state.json) | autor, tiempo, procedencia, referencias, correcciones, visibilidad, hechos/rumores/hipótesis por observador, permisos temporales | Contratos de diseño no runtime acreditado; expediente no es log plano; no publicar Inspector/WorldState privilegiado; protección de defensa y metadatos |
| [Disciplina gameplay](../../gameplay/careers/disciplinary_actions/README.md), modelo LORE histórico | Directorio reservado sin procedimiento funcional acreditado; catálogo LEG conciliado documentalmente | Aplicación de medidas, competencia, procedimiento, custodia, recursos, firmeza, vencimiento, idempotencia y rehabilitación no acreditadas integralmente; no editar JSON |
| [S05 #288](https://github.com/robdor80/Videojuego_StarTrek/pull/288) | SEG-01 jefe/sucesión, SEG-02 atención y patrullas, SEG-03 accesos, SEG-04 investigación/custodia; +60 SEG-04 dentro de 271 ratificados | No asumir brig disponible, cobertura efectiva ni servicio especializado nocturno; SEG-06/07, S12/Medicina validan; no alterar plantilla, ni SEG-05 |
| [S18](../../gameplay/access_control/README.md), [S15](../../gameplay/inventory/persistent_unique_object_contract.json) | Identidad, autorización de accesos y permisos temporales; objeto único, custodia/propiedad/ubicación separados | S18 diseño, no evaluador runtime certificado; no convertir autorización legal en apertura física ni clonar evidencia |
| [Matriz S01–S19](../../../proyecto/docs/sistemas/MATRIZ_TRANSVERSAL_Y_PENDIENTES_S01_S19_2026-11-19.md) | Rutas autoridad y separación Core/Trek/HOST/UE; controles operativos S03/S04/S05/S06/S07 | Madurez transversal a acreditar; sin duplicar S01/02/03/04/05/06/07/12/15/16/18/19/20 |

## 2. Propiedad de funciones transversales

| Dominio | Produce / conserva | S22 consume o solicita |
|---|---|---|
| CoreRPG | Identidad, reloj/acción válida, estado real, eventos y persistencia genéricos, proyección de conocimiento autorizada | Validación de solicitudes, decisiones, efectos y reapertura; conservar referencias y resultado único, sin hardcode Star Trek en núcleo |
| Content Pack Trek / LORE | Personajes, normas LEG ratificadas, ámbitos y reglas declarativas | Resolución semántica de legislación y cargo; no escribir WorldState directo |
| F04/F05, S05 | Puestos/mandos, delegación, órdenes, cobertura, intervención e investigación/custodia | Autoridad efectiva, informe SEG-04 y ejecución legítima; no otro organigrama de nave ni patrullas |
| F10/F11, S04 | Academia, expediente profesional, rango, cualificación, ascensos, destinos/nombramientos y oportunidades | Acto de Myers competente, sanción firme como evidencia, rehabilitación, carrera simétrica |
| S03 | Universo vivo, actividad lógica y disponibilidad | Almirantes y otros actores persistentes sin escena; evitar tick/LLM por NPC |
| S06/S16 | Relaciones, convivencia, memoria social | Reacciones según conocimiento permitido; no usar simpatía/antipatía como culpa ni falsear desempeño |
| S07/S08/S09/S10/S11/S13 | Misión, navegación, combate, sensores, cartografía y exploración | Solicitud de misión/tecnología, órdenes, evidencias operativas reales; no duplicar dominios físicos |
| S12/S15/S18 | Ubicación física, objetos/custodia, identidad/autenticación/acceso | Protección y ejecución real con guardas y medios, sin teletransporte ni acceso omnisciente |
| S01/HOST/S02/S19/S20/UE | Interpretación, transporte, interfaz, sonido, voz y materialización | Presentar opción/resultado visible, acto estructurado a ruta confiable; nunca emitir autoridad desde texto ni UI |

No nueva base de datos de S22 ni reloj judicial separado. Una solicitud, caso y acto son conceptos distintos que referencian fuentes existentes; su representación exacta deberá acordarse con CoreRPG y Fxx. La unidad de autorización debe verificar actor, principal, jurisdicción, norma, revisión actual y permisos; no confiar en IDs de interfaz ni texto firmado visualmente. Reintento por duplicado devuelve resultado existente o rechazo coherente; concurrencia incompatible requiere revalidación; ante fallo no quedan efectos parciales no autorizados. Estas son propiedades requeridas, no implementación propuesta. No seleccionar API, códec, scheduler o estrategia de migración hasta decisión posterior.

## 3. Escenarios de aceptación futura (todos NOT_RUN)

| Caso | Entrada / resultado esperado |
|---|---|
| A01 | CO pide misión dentro de potestad propia: no trámite innecesario; fuera de orden vigente Janeway emite acto válido, no mueve nave por mera respuesta |
| A02 | Janeway concede recurso no disponible: no materializar; aprobación parcial/alternativa con inventario real; GDO entrega solo acto ejecutado |
| A03 | T’Vaen autoriza proyecto restringido: S18/seguridad y tratados siguen vigentes; no conceder acceso universal |
| A04 | Rourke recibe caso penal: investiga/remite, no condena; Picard tampoco puede anular sentencia |
| A05 | Myers recibe propuesta apta de ascenso: usar F11 y autorización de personal, conservar grado/puesto separados; no usar credencial de fixture ni XP |
| A06 | Vacante futura aún ocupada: preparar oportunidad F11, no nombrar antes del cese/incorporación real ni borrar NPC |
| A07 | CO implicado, Brixon investigador principal: remitir a externo imparcial, no autojuzgar ni pérdida de mando por denuncia |
| A08 | Almirante no disponible, mandato revocado entre solicitud y decisión: revalidar, derivar al competente o mantener pendiente; no privilegio por rango |
| A09 | Rumor falso y evidencia contradictoria: mantener conocimiento parcial, no crear culpa; archivo sin antecedente sancionador |
| A10 | Denuncia de buena fe, relación consentida, desacuerdo profesional: no sanción por asociación/simpatía ni represalia; actos ilícitos separados si se acreditan |
| A11 | Falta leve simple: revisión proporcional, notificación/defensa y recurso; sin consejo de guerra automático |
| A12 | Orden superior manifiestamente ilegítima o imposible: cauce de aclaración/rechazo legítimo; no convertir éxito físico en legalidad ni incumplimiento en culpa por defecto |
| A13 | Protección urgente: 2/8/24 h según LEG-05, revalidación, cese inmediato al faltar riesgo; no reinicio por guardia, traslado o carga |
| A14 | Comunicaciones caídas: contingencia protectora estricta y revisión; no democión ni juicio inventados; sincronizar cuando se restablezcan |
| A15 | Custodia sin plazas/relevo reales: escalar déficit y alternativa legítima, no crear instalación ni mantener por conveniencia |
| A16 | Solicitud/expediente clasificado: solo proyección autorizada por observador, no títulos/fragmentos secretos, defensa efectiva o no fundar sanción en material inaccesible |
| A17 | Decisión no firme con recurso: no ejecutar sanción irreversible, protección separada; no agravar por recurrir |
| A18 | Absolución o revocación: cese y rectificación, preservar historia restringida, no sanción activa ni restauración arbitraria de plaza ocupada |
| A19 | Democión ejecutable competente: revisar habilitación/mando/PIPs y puesto, conservar identidad/relaciones/habilidades, no doble mutación |
| A20 | Sanción cumplida y requisitos F11: reevaluar y preparar oportunidad; no bloqueo perpetuo ni ascenso automático |
| A21 | Civiles/cadetes/territorio externo: aplicar jurisdicción y F10 apropiados, no disciplina universal |
| A22 | Guardar/cargar con solicitud pendiente, recurso y custodia: mismos actores/tiempos/refs; reintento no duplica; historial y vista filtrada correctos |
| A23 | Dos solicitudes competidoras por un recurso/plaza: revalidar y solo compromiso viable; aprobación y ejecución se distinguen |
| A24 | Almirantes fuera de escena y NPC CO en otra unidad: decisiones persisten, mismo circuito y permisos; sin actor 3D ni LLM periódico |
| A25 | Orden o decisión de IA sin autoridad real: no mutación; representación HOST/UE no acredita ejecución |
| A26 | Judicial resuelve pérdida de comisión: Myers ejecuta solo acto firme, sin borrar identidad; autoridad judicial de revisión distinta |
| A27 | Recurso contra resolución de Picard o conflicto judicial: no autorrevisión, escalar a instancia legítima independiente; si no existe mandato, pendiente sin inventar potestad |
| A28 | Caso con varios hechos y circunstancias: no doble conteo de elemento agravante ni tabla pena automática; razón trazable por decisor legítimo |

Revisión documental: escenarios contrastados con LEG, SEG, F04/F11 y fronteras Core, no ejecutados. Para acreditar integración habrá que identificar contrato y versión reales, prueba funcional determinista, negativas, persistencia, casos multiactor/interunidad, privacidad y representación jugable en el entorno acordado. No se fijan fases, orden, recursos de implementación, CI ni calendario.

## 4. Pendientes para Control General Maestro

1. Ratificación del texto LEG-01–06 final de #320 y de la matriz propuesta de cinco autoridades; delimitar reservas estratégicas de Picard y competencia de Myers, sin doble firma universal.
2. Ratificar independencia judicial, designación/suplencia y revisión de resolución administrativa de Picard. Identidad de juez, mecanismo superior y número de jueces no definidos: no inventar personas ni estructura política.
3. Conciliar F11 emisor de producto (#110), autoridad de personal y transición interunidad, compatibilidad del estado Trek con Core UD-I2; definir propietarios técnicos de caso y efectos sin duplicación. No implementar ahora.
4. Acreditar capacidad efectiva de custodia y continuidad SEG-06/07, y privacidad/expediente y efectos de carrera. No reducir cobertura ni revisar censo S05 aquí.
5. Decidir posteriormente planificación de implementación, criterios de validación técnica y pruebas UE5; conciliación catálogo histórico court_martial y norma versionada sin modificar legislación en S22.
