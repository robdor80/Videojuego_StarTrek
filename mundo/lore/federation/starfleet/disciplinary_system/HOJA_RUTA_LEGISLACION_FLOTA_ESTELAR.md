# LORE — Legislación de la Flota Estelar: hoja de ruta LEG-01–12

**Fecha:** 12/12/2026 | **Profundidad exigida:** MUY ALTA | **Estado:** PLANIFICACIÓN PROPUESTA, pendiente de evaluación de Control Maestro General. **LEG-01–12 no iniciados.**
**Orden del propietario:** desarrollar legislación y régimen disciplinario de Flota aplicables al jugador y NPC durante toda su carrera, con relevancia jugable demostrable; primero publicar hoja de ruta y esperar autorización. LORE define normas; Sistemas y CoreRPG desarrollarán su aplicación funcional en trabajos posteriores autorizados.

## 1. Alcance y límites
- Carrera completa: cadete (régimen académico diferenciado), alférez a capitán y oficiales de bandera NPC; destinos, guardias, departamentos, vida a bordo, misiones, contacto exterior y mando institucional. Considerar instalaciones de Flota y jurisdicciones externas sin legislar toda la Federación. Civiles y visitantes: proteger sus derechos, distinguir su jurisdicción y no someterlos automáticamente a disciplina de oficiales.
- Un solo marco normativo para jugador y NPC, sin privilegios por protagonismo ni inmunidad por graduación; conocimientos y autoridad contextuales. La norma permite decisiones, errores y conflictos reales, no obliga a repetir la trama televisiva.
- Exclusiones: delitos o regulaciones sin relevancia jugable, código civil/penal enciclopédico, instrucciones reales de intervención coercitiva, nuevos motores, esquemas, API, contratos, runtime, cambios de dotación, workflows, Codex y MSI. No fusionar esta PR sin autorización.
- La aprobación de la planificación no equivale a aprobación de legislación, ni a ejecución de LEG-01. Cada bloque exige luz verde expresa, entrega en esta rama, revisión, subsanación y ratificación antes de iniciar el siguiente. Los identificadores LEG son propuesta organizativa, no IDs runtime.

## 2. Recuperación efectuada y fuentes internas
Consulta realizada en main y en la revisión fijada de #288 (a7252da4a8418300b8458f0df5971be07edc6045). Las referencias de main identifican archivos realmente consultados, no certifican su implementación. Los enlaces a #288 conservan la revisión ratificada aunque esa rama aún no esté integrada en main.

| Fuente | Hallazgo y obligación de reutilización |
|---|---|
| [LORE-04D04](../../../../../proyecto/docs/roadmap/lore_04_d/D04_justicia_seguridad.md) | Candidato documental: autoridad, materia, territorio, norma, procedimiento y hecho; privacidad, versiones y verdad separadas, jurisdicciones no universales. No promoverlo a ley ratificada por mera cita. |
| [Modelo disciplinario](./discipline_model.json) y [README](./README.md) | v0.1.1, diez entradas: warning, negative_note, restriction, formal_reprimand, remove_from_position, disciplinary_transfer, demotion, brig_confinement, court_martial, stripped_of_rank_or_commission. Revisión y autoridad obligatorias; no equivalencia universal falta-castigo. Preservar catálogo e identificadores hasta traspaso técnico. |
| [Sucesión](../command_structure/succession.md), [cualificaciones](../qualifications/README.md), [F04-P03](../../../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md) | Rango, cargo, destino, guardia, aptitud, cualificación, delegación y mando efectivo independientes; escalado y sucesión válida, no autoridad por presencia. |
| [F04-P04](../../../../../proyecto/docs/roadmap/master/fases/F04/LIMITES_MEDICOS_NORMATIVOS_P04.md), [autoridad médica](../regulations/medical_command_authority.md), [Primera Directriz](../prime_directive/README.md) | Límites por ámbito; apartamiento médico no sancionador; Primera Directriz contextual y no bloqueo físico universal; autonomía y consentimiento no anulables por mando. |
| [Autoridad F11](../../../../../sistemas/gameplay/chain_of_command/f11_p01_personnel_authority_contract_v0.1.json), [autoridad capitán](../../../../../sistemas/gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), [F11-P01](../../../../../proyecto/docs/roadmap/master/fases/F11/F11-P01_JERARQUIA_CADENA_MANDO_V1.md) | Referencia offline F11 no concede autoridad; política operativa del capitán no equivale a jurisdicción judicial ni poder disciplinario ilimitado. |
| [F11-P03](../../../../../proyecto/docs/roadmap/master/fases/F11/F11-P03_EVALUACIONES_ASCENSOS_Y_OPORTUNIDADES_V1.md), [evidencia profesional](../../../../../sistemas/gameplay/careers/starfleet_service/professional_evidence_model.json), [ascensos](../promotions/README.md), [expediente](../service_record.md) | Evaluación basada en evidencia, afinidad separada, log no asigna notas, contradicciones conservadas; sanciones legítimas pueden condicionar ascenso, con revisión y recuperación cuando procedan; no XP ni bloqueo artificial. |
| [Academia](../../../../../sistemas/gameplay/careers/academy_path/life/academy_obligation_consequence_contract_v0.1.json) | Obligación previa, evidencia confirmada, ausencias sin culpa, recuperación académica no punitiva; jugador no confiesa ni recurre automáticamente. No duplicar F10. |
| [Disciplina gameplay](../../../../../sistemas/gameplay/careers/disciplinary_actions/README.md), [ley civil](../../law/README.md), [habilitaciones de seguridad](../security_clearances/README.md) | Directorios reservados en main. No acreditan motor jurídico ni regulación detallada; no rellenarlos en esta entrega. |
| [Política de canon](../../../../sources/canon_policy.md) | Priorizar material en pantalla TNG/DS9/VOY; TOS y era Pike como antecedentes históricos; otras obras según alcance aprobado. Diferenciar SCREEN_CANON, OFFICIAL_REFERENCE, LICENSED, RELIABLE_SECONDARY, INFERRED y GAME_ADDITION. |

### S05: revisión de seguridad ratificada
[PR #288 y dictamen 12/12/2026](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7649659695). SEG-01–04 ratificados en diseño, no runtime. No modificar esta PR, #274 ni su dotación. Fijar referencia en a7252da4a8418300b8458f0df5971be07edc6045.
- [SEG-01](https://github.com/robdor80/Videojuego_StarTrek/blob/a7252da4a8418300b8458f0df5971be07edc6045/sistemas/catalogo_sistemas/S05_NPC_Tripulacion/SEG-01_ORGANIZACION_AUTORIDAD_JEFATURA.md): comandante Charles Brixon, Jefe de Seguridad y Segundo Oficial institucional; mando de guardia y sucesión institucional diferentes; no adquirir poder por rango.
- [SEG-02](https://github.com/robdor80/Videojuego_StarTrek/blob/a7252da4a8418300b8458f0df5971be07edc6045/sistemas/catalogo_sistemas/S05_NPC_Tripulacion/SEG-02_SEGURIDAD_INTERIOR_PATRULLAS_VIGILANCIA.md): prevención, observación, asistencia y registro; Seguridad no omnisciente.
- [SEG-03](https://github.com/robdor80/Videojuego_StarTrek/blob/a7252da4a8418300b8458f0df5971be07edc6045/sistemas/catalogo_sistemas/S05_NPC_Tripulacion/SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md): identidad, permiso, apertura, entrada, operación y custodia diferenciados; privacidad y excepciones de emergencia legítimas. S18 no se sustituye.
- [SEG-04](https://github.com/robdor80/Videojuego_StarTrek/blob/a7252da4a8418300b8458f0df5971be07edc6045/sistemas/catalogo_sistemas/S05_NPC_Tripulacion/SEG-04_INCIDENTES_INVESTIGACION_DETENCION_CUSTODIA.md): atención, investigación, detención provisional, custodia, decisión disciplinaria y adjudicación separadas; evidencia, contradicciones, protección, revisión y entrega. Necesita norma sustantiva y procedimental de LORE. No conferir facultad sancionadora a Seguridad por investigar.
- [Autoridad verificable y relevo](https://github.com/robdor80/Videojuego_StarTrek/blob/a7252da4a8418300b8458f0df5971be07edc6045/sistemas/gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md): decisión de diseño 10/12, disponible en rama #288, no localizada en main. Relevo efectivo y autenticado; no autoridad por presencia o rango. Reconciliar al integrar S05.
- No asumir que SEG-05–08 estén finalizados; cualquier cambio posterior se coteja en LEG-12, no se predetermina su diseño.

### Conciliaciones identificadas (pendientes, sin cambio contractual)
C1. court_martial aparece en measures con severidad 5: LEG-10 lo tratará como procedimiento, no sanción; LEG-12 registrará adaptación propuesta al consumidor del modelo sin cambiar IDs ni JSON aquí.
C2. brig_confinement sancionador no equivale a detención provisional, custodia de protección ni aislamiento médico. LEG-09/10 definirán fundamentos y efectos distintos.
C3. remove_from_position puede parecer relevo operativo, médico o provisional: distinguir sanción definitiva de necesidad de servicio, no registrar culpabilidad por relevo legítimo.
C4. restriction y negative_note requieren distinguir anotación factual, evaluación y medida formal; no convertir restricciones operativas/seguridad en castigo automático.
C5. loss of rank/commission frente a demotion, traslado operativo vs disciplinario, acceso suspendido vs pérdida de habilitación: diferenciar efectos, autoridad, revisión y persistencia.
C6. Los documentos F04/F11 y SEG no acreditan motor legal en vivo; LEG-12 distinguirá capacidad constatada, referencia, propuesta y pendiente. No se realizó auditoría integral de CoreRPG en esta planificación.

## 3. Invariantes de diseño y plantilla común
Cada artículo futuro tendrá referencia documental estable (no ID técnico nuevo), título, finalidad, ámbito personal/material/territorial, origen/proveniencia, conducta y elementos necesarios, exclusiones y justificaciones, autoridad competente/remisión, evidencia exigible e incertidumbre, relación con gravedad y medidas (sin sentencia automática), garantías, efecto profesional posible, dependencias, al menos un escenario plausible con resultado esperado y un contraejemplo que no constituya infracción. Si no tiene aplicación jugable demostrable, excluir o justificar aplazamiento. Las decisiones dudosas quedan etiquetadas como pendientes, no como ley aprobada.
Para cada caso: hechos del mundo ≠ observación ≠ alegación ≠ evidencia disponible ≠ conclusión ≠ decisión válida ≠ ejecución. No fabricar testimonios o antecedentes, ni sancionar con conocimiento omnisciente, afinidad, especie, rango o resultado adverso por sí solos. El error honesto, discrepancia profesional, relación consentida, ausencia justificada, decisión razonable con información incompleta y fracaso sin culpa tienen tratamiento diferenciado. Estado de necesidad y órdenes legítimas se evaluarán con contexto; obediencia no excusa automáticamente orden manifiestamente ilegítima. Evitar doble castigo por el mismo fundamento y duplicación de expedientes; estudiar concurrencia entre vía disciplinaria, judicial y profesional. La norma no debe impedir físicamente toda conducta ilícita representable: respetar bloqueos técnicos/seguridad del dominio existente y consecuencias válidamente adjudicadas.
Cada bloque entrega un documento Markdown principal y anexos solo si aportan valor, matriz de cobertura/relevancia, fuentes precisas, decisiones abiertas, casos de aceptación documental y dependencias; ninguna prueba runtime se afirmará ejecutada. Estado de entrega: propuesto → autorizado → desarrollado → revisión → ratificado (o devuelto). El documento final consolidará sin duplicar capítulos. Mantener una sola fuente normativa y referencias cruzadas.

## 4. Secuencia propuesta

### LEG-01 — Fundamentos, jurisdicción y fuentes
**Objetivo:** establecer arquitectura normativa, sujetos, competencia por materia, lugar y tiempo, vigencia de la norma, jerarquía y conflictos; distinguir Flota, Academia, autoridades civiles, anfitriones, tratados y unidades externas. Definir qué puede regularse sin inventar toda legislación federal.
**Canon:** inventario de evidencias y metodología; escena/episodio, contexto, era, afirmación mínima sustentada y límites. Referencias iniciales a verificar, no investigación cerrada: TOS *Court Martial* (antecedente histórico); TNG *The Drumhead*, *The Measure of a Man*, *The Pegasus*, *Chain of Command*; DS9 *Dax*, *Rules of Engagement*, *Homefront*, *For the Uniform*; VOY *Thirty Days*, *Equinox*, *Latent Image*. Contrastar las referencias retenidas del JSON, no inferir por un episodio una competencia universal. Separar canon acreditado, inferencia y adición propia; numeración reglamentaria conflictiva no se fija sin evidencia. Aplicar política de canon vigente y elevar cualquier tensión de cronología/alcance.
**Escenarios:** incidente con visitante civil a bordo; oficial destacado en mundo aliado; discrepancia entre norma de misión y disposición local.
**Entregable/aceptación:** mapa jurisdiccional, matriz fuentes/afirmaciones/lagunas, jerarquía y alcance propuestos; casos con autoridad territorial conocida y desconocida sin atribuir poderes universales.

### LEG-02 — Derechos, deberes y obligaciones
Dignidad, igualdad, intimidad, descanso y aptitud, asistencia/protección, expresión profesional y denuncia de buena fe, acceso a defensa, deber de diligencia, fidelidad a la misión y verdad en informes. Obediencia a órdenes legítimas, aclaración de órdenes ambiguas, rechazo de manifiestamente ilegítimas, escalado y responsabilidad personal; conflicto de interés y represalias. Diferenciar deber de servicio de disponibilidad ilimitada y autonomía personal. Cadetes: preservar contrato de obligaciones.
**Escenarios:** alférez rechaza orden manifiestamente abusiva; ausencia médica autorizada; subordinado comunica riesgo sin ser castigado por discrepancia.
**Entregable/aceptación:** carta de derechos y deberes con excepciones justificadas y ámbito; matriz orden legítima/ambigua/ilegítima/imposible y deber de comunicación.

### LEG-03 — Disciplina profesional y servicio
Obligaciones previas válidas; retrasos/ausencias injustificadas, abandono, incumplimiento, negligencia, desobediencia, insubordinación (diferenciar discrepancia), protocolos, informes falsos, ocultación deliberada, abuso de autoridad e incumplimiento de obligaciones de mando. Distinguir incapacidad técnica, falta de recursos, fallo sistémico, error honesto y dolo; no sancionar por una orden imposible ni por defecto de cobertura de la institución. Referir responsabilidad de mando a LEG-07.
**Escenarios:** relevo ausente sin autorización; oficial omite aviso por negligencia; fallo de sensor no imputable al operador; informe intencionadamente falseado.
**Entregable/aceptación:** catálogo de conductas con elementos positivos/negativos, pruebas, supuestos excluidos y casos contrastados; no fijar sanción por etiqueta.

### LEG-04 — Convivencia, dignidad y privacidad
Agresiones, amenazas, acoso, discriminación, alteración grave de convivencia, daños intencionados, sustracción relevante a bordo, privacidad, entrada no autorizada a camarotes, conflictos de interés y abuso de dependencia. Distinguir conflicto interpersonal, rivalidad, crítica, atracción y relación consentida de coerción, hostigamiento, represalia, favoritismo o interferencia en el servicio. No tipificar antipatía o ruptura sentimental. Protección frente a represalia y medidas de apoyo no sancionadoras. Diferenciar hallazgo/pérdida de apropiación y autorización de emergencia de acceso abusivo (S18/SEG-03).
**Escenarios:** denuncia de acoso por superior; disputa verbal sin amenaza; acceso sanitario de emergencia legítimo frente a invasión de intimidad; sustracción de un objeto persistente.
**Entregable/aceptación:** normas de convivencia y privacidad con casos positivos y negativos, límites de acceso a información y vía de atención imparcial.

### LEG-05 — Seguridad de nave y Federación
Sabotaje, espionaje, traición, revelación clasificada, accesos restringidos, uso no autorizado de sistemas/armamento, apropiación de tecnología restringida, puesta en peligro de tripulación, vulneración de protocolos. Distinguir intento, consumación, accidente, autorización vigente y emergencia; distinguir información clasificada de rumor y acceso permitido de divulgación indebida. Alcance Flota/exterior, S18, custodia de evidencia e inventario S15; no especificar métodos de intrusión, sabotaje ni procedimientos reales de coerción.
**Escenarios:** manipulación intencional de sistema crítico; credencial caducada detectada antes del acceso; transmisión accidental vs deliberada de dato clasificado; autorización extraordinaria válida.
**Entregable/aceptación:** catálogo de seguridad, condiciones y límites, remisión disciplinaria/judicial como propuesta; casos que no confundan alerta, sospecha, incidente y delito.

### LEG-06 — Misiones, exploración y diplomacia
Órdenes de misión, abandono injustificado, Primera Directriz, interferencia ilegítima (no solo pre-warp), fuerza injustificada, obligaciones diplomáticas, abuso sobre población civil, responsabilidad de decisión, estado de necesidad y emergencia. Distinguir riesgo autorizado, decisión razonable, incumplimiento culpable y alternativas disponibles; revisar decisiones con información contemporánea, no retrospectivamente por el resultado. Diferenciar sanción, consecuencia diplomática y reputación.
**Escenarios:** rescate con riesgo de contaminación cultural; uso de fuerza sin fundamento; orden superior incompatible con obligación normativa; capitán que se aparta de orden por necesidad y documenta razones.
**Entregable/aceptación:** catálogo con excepciones y revisión, matriz misión/autoridad/jurisdicción, casos compatibles con Primera Directriz como norma y no barrera universal.

### LEG-07 — Responsabilidad del mando y competencias
Matriz por función, no por rango aislado: jefe de equipo, oficial de guardia, jefe departamental/divisional, Primer Oficial, Segundo Oficial, capitán/CO efectivo, oficiales de bandera, autoridad de personal, autoridad judicial competente, Seguridad y autoridad médica en su ámbito; cadetes y Academia. Descomponer corrección, aviso, propuesta, apertura, investigación, medidas provisionales, sanción, revisión/recurso, remisión y convocatoria/adjudicación judicial. Para cada facultad: fuente/nombramiento, ámbito, delegabilidad, límite, sustitución, conflicto de interés, revocación y escalado. Estudiar qué puede hacer el jugador por etapa y cargo, incluso como capitán; no confundir facultad operativa con potestad sancionadora o judicial. Responsabilidad por decisiones propias, supervisión, delegación, omisión culpable, encubrimiento y abuso, no culpabilidad objetiva por toda falta subordinada.
**Escenarios:** Brixon investiga denuncia contra el XO; capitán es denunciado por subordinado y requiere autoridad independiente; oficial de guardia de rango inferior conserva autoridad; superior solicita medida que excede su potestad.
**Entregable/aceptación:** matriz autoridad × acto × ámbito × límites/recurso, casos de sucesión y recusación, propuesta expresa de competencias sin crear nuevos cargos runtime. Contrastar F04/F11 y SEG-01–04.

### LEG-08 — Clasificación y responsabilidad
Leve/grave/muy grave con criterios de intención, previsibilidad y deber de cuidado, riesgo/daño, reiteración acreditada, historial pertinente, circunstancias de misión, atenuantes/agravantes, estado de necesidad, órdenes legítimas, cargo y capacidad real. Distinguir falta disciplinaria de posible ilícito judicial por elementos y competencia, no mera etiqueta de severidad. No duplicar agravantes ni usar sospechas previas como antecedentes sancionadores; examinar prescripción, no retroactividad desfavorable y concurrencia sin fijar plazos sin justificación.
**Escenarios:** mismo retraso con distinto contexto; negligencia con y sin riesgo serio; reincidencia tras resolución firme vs denuncia no probada; orden legítima razonablemente ejecutada.
**Entregable/aceptación:** rúbrica razonada (no puntuación mecánica vinculante), criterios de remisión y exclusión; pares de casos con distinta gravedad y justificación.

### LEG-09 — Medidas, proporcionalidad y ejecución
Recuperar advertencia, anotación negativa, restricción servicio/movimientos, reprimenda formal, relevo del puesto, traslado disciplinario, descenso de rango, confinamiento disciplinario y pérdida de rango o comisión. Consejo de guerra se deriva a LEG-10 como procedimiento. Por cada medida: finalidad, naturaleza, órgano competente, requisitos, audiencia/revisión, límites/duración justificada, inicio/cese, ejecución, expediente, efectos y recurso; medidas compatibles/incompatibles, alternativas correctivas, protección de derechos y recuperación. Diferenciar corrección, formación, medida provisional, sanción y consecuencia administrativa; no privación automática ni ilimitada. Precisar alcance de potestad del capitán frente a Flota/jurisdicción judicial, sujeto a ratificación; no asignar facultad definitiva por un precedente aislado.
**Escenarios:** advertencia vs reprimenda; apartamiento médico sin sanción; traslado ordinario vs disciplinario; restricción caduca; degradación requiere autoridad competente.
**Entregable/aceptación:** catálogo conciliado con diez IDs históricos, matriz de competencias cruzada con LEG-07 y límites, ejemplos alternativos proporcionados. No editar JSON.

### LEG-10 — Investigación, garantías, procedimiento y jurisdicción judicial
Circuito: denuncia/sospecha → competencia y protección inicial → investigación legítima → eventual medida provisional revisable → evaluación de suficiencia → archivo, vía disciplinaria o remisión judicial → notificación y defensa → resolución motivada → revisión/recurso → firmeza/ejecución y cierre, sin presuponer condena. Separar hechos, prueba, testimonios, versiones, cadena de custodia conceptual, acceso legítimo, contradicción, confidencialidad, rectificación e imparcialidad/recusación. Estudiar estándares diferenciados de decisión según fase, carga de fundamentación, límites y revisión de detención, bienestar y liberación, protección de testigos, derecho a no autoincriminarse y asistencia de defensa; plazos y mecanismos de emergencia a proponer y justificar. Consejo de guerra: competencia, remisión, constitución imparcial, defensa, prueba, resolución, recurso y ejecución por autoridad competente; no tribunal automático a bordo ni sanción en sí. Considerar ausencia de comunicaciones y revisión posterior, sin convertir emergencia en licencia de sancionar. SEG-04 aporta atención/investigación/custodia, no juicio. Medicina conserva independencia.
**Escenarios:** acusación falsa archivada; evidencias contradictorias; capitán implicado; custodia provisional termina sin condena; revisión revoca sanción; remisión externa con jurisdicción dudosa.
**Entregable/aceptación:** flujo documental y matriz de roles/garantías/estados, expedientes de ejemplo completos (incluidos absolución/archivo y recurso), separación de court_martial de sanciones en propuesta de conciliación.

### LEG-11 — Expediente, consecuencias profesionales y persistencia
Impacto proporcional y autorizado sobre historial, evaluaciones, ascensos, destinos, cargos, habilitaciones, continuidad en Flota. Diferenciar hecho, investigación pendiente, sanción no firme, firme, cumplida, revocada, cancelada o revisada; acceso restringido, correcciones trazables y no reproducir efectos anulados. Cadetes: enlazar evaluación, recuperación y expediente académico existente. Distinguir daño reputacional/social de efecto oficial y no inventar conocimiento común. Rango, puesto, destino y habilitación actualizados por autoridad y proceso competentes, no por UI o rumor. Vías de rehabilitación y oportunidades coherentes F11 sin ascenso inmerecido, bloqueo interminable artificial ni borrado mágico de antecedentes; estudiar consecuencias de pérdida de comisión y opciones de continuidad narrativa para decisión del propietario, sin garantizar reincorporación ni game over automático.
**Escenarios:** investigación pendiente no crea condena; sanción firme condiciona candidatura; recurso estimado corrige efectos; NPC cambia de destino y expediente persiste; save/load futuro conserva estado sin duplicar castigo.
**Entregable/aceptación:** matriz resolución→efecto autorizado→revisión/cese, ejemplos completos para jugador y NPC, necesidades semánticas para futura integración, no contrato nuevo.

### LEG-12 — Auditoría, consolidación y traspaso
Conciliar todos los capítulos con sus fuentes y decisiones ratificadas, F04/F05/F10/F11, LORE-04D, SEG-01–04 y avances posteriores pertinentes, S18, evidencia/logs, autoridad médica, Primera Directriz, acceso y persistencia. Resolver solapamientos, conflictos de jurisdicción, competencias, gravedad y medidas; revisar casos positivos/negativos, proporcionalidad, derechos, simetría jugador/NPC y cobertura de todas las órdenes. Consolidar código normativo documental, índice y catálogo de escenarios; matriz de trazabilidad requisito→artículo→fuente→caso→dependencia, lista de adiciones de juego y decisiones explícitas del propietario. Entregar a Sistemas/CoreRPG necesidades y criterios de aceptación futuros, no esquema ni implementación. Contrastar capacidad real en revisión posterior autorizada: no certificar integración por existencia de Markdown/JSON.
**Escenarios transversales:** desde denuncia a absolución; capitán sancionado por autoridad externa; desobediencia legítima; misión con emergencia justificada; reincidencia y recuperación profesional; misma conducta jugador/NPC con hechos iguales y distinta autoridad por cargo real.
**Entregable/aceptación:** informe de auditoría, marco consolidado sin duplicados, registro de lagunas y propuestas de cambios de contratos para fase posterior, acta de cierre documental para Control Maestro. No cerrar con conflictos sustantivos no resueltos salvo excepción expresa documentada.

## 5. Matriz de cobertura y dependencias
| Orden | Bloques primarios |
|---|---|
| Derechos y deberes A | 02, 07, 10 |
| Disciplina B | 03, 07, 08 |
| Convivencia C | 04, 02, 10 |
| Seguridad D | 05, 01, 10 |
| Misiones E | 06, 01, 07 |
| Responsabilidad F | 07, 03, 06 |
| Clasificación | 08 |
| Medidas | 09, 10 |
| Competencias | 07, 09, 10 |
| Garantías | 02, 10, 11 |
| Carrera y persistencia | 11 |
| Canon | 01 y cada bloque |
| Relevancia jugable | todos, auditoría 12 |

La secuencia 01→02→03→04→05→06→07→08→09→10→11→12 es propuesta; las normas sustantivas 03–06 referencian las matrices pendientes 07–10, no las anticipan como aprobadas. Si una revisión posterior altera una premisa ratificada, elevar enmienda trazable, no cambiarla en silencio.

## 6. Entrega futura a otras áreas
| Área | Responsabilidad, no implementación ahora |
|---|---|
| LORE | Norma, alcance, autoridades, garantías, clasificación, medidas, fuentes y ejemplos. |
| S05 / Seguridad | Atención, asignación, investigación, registro, custodia, ejecución de decisiones legítimas y continuidad según SEG; no órgano judicial por defecto. |
| F04/F05 y S18 | Autoridad vigente, delegación, órdenes, sucesión, acceso y autorización según contratos existentes. |
| F10/F11 | Régimen académico compatible, carrera, expediente, evaluación, nombramiento y consecuencias profesionales autorizadas. |
| CoreRPG | Fuente de verdad, identidad, reloj, acciones válidas, persistencia, conocimiento y mutaciones; decidir diseño técnico posterior, sin motor paralelo en LORE. |
| HOST/UE y UI | Presentar información y opciones autorizadas; materializar tareas y escenas, nunca resolver culpabilidad ni conceder permisos. |

## 7. Control Maestro: solicitud de dictamen
Solicitamos aprobar/modificar la estructura LEG-01–12, el prefijo LEG y la ubicación junto al modelo disciplinario existente; confirmar límites de canon, procedimiento judicial separado y relevancia jugable como puerta de aceptación. No se fija todavía la autoridad exacta de cada sanción, plazos, tribunal, artículos, códigos de delitos ni duración de medidas: son decisiones de los bloques correspondientes. Esta entrega es únicamente planificación; no contiene legislación sustantiva nueva ni certificación funcional. Si se aprueba, solicitar autorización explícita de LEG-01. Mantener PR Draft hasta que Control Maestro determine otra cosa.
