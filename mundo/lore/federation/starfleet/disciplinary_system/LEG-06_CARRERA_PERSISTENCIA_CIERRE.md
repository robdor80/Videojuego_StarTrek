# LEG-06 — Consecuencias profesionales, persistencia y cierre
12/12/2026 | ALTA | [G] Normativa original, entrega conjunta pendiente de ratificación final. Reutiliza [expediente](../service_record.md), [ascensos](../promotions/README.md), [F11-P03](../../../../../proyecto/docs/roadmap/master/fases/F11/F11-P03_EVALUACIONES_ASCENSOS_Y_OPORTUNIDADES_V1.md), [evidencia profesional](../../../../../sistemas/gameplay/careers/starfleet_service/professional_evidence_model.json) y Academia.
## 1. Efectos y recuperación
| Situación/decisión | Efecto profesional autorizado | Cese/revisión y caso jugable |
|---|---|---|
| Aviso, denuncia, investigación abierta | Expediente de caso restringido, **no** antecedentes sancionadores ni bloqueo de ascenso automático. Evaluación solo con hechos profesionales independientemente acreditados, sin prejuzgar. | NPC investigado mantiene carrera; si existe riesgo específico se decide apartamiento provisional separado. |
| Corrección informal / formación | Conversación, orientación, tarea de mejora o evidencia de desempeño legítima; no sanción formal ni nota negativa automática. | Alférez aprende protocolo, puede mejorar evaluación. |
| Sanción notificada no firme | Registro de decisión recurrible, sin ejecutar pena ni efecto irreversible; revisar protección separada. | Candidatura no se deniega por denuncia; si hay impedimento provisional documentado, alternativa/revisión. |
| Advertencia formal / anotación negativa firme | Historia profesional con hecho, resolución y alcance; relevancia contextual para evaluación, sin puntos fijos. | Sanción menor cumplida y buen desempeño posterior no bloquean promoción indefinidamente. |
| Restricción firme | Limita únicamente actividad/servicio/movimientos autorizados por plazo; ajustar guardia y cobertura, no degradar rango. | Al vencer, restituir permiso compatible con estado/aptitud actual. |
| Reprimenda firme | Anotación formal; puede pesar en confianza profesional, evaluaciones, oportunidades de mando/destino según F11. | Revisión de preparación y mérito posterior, no veto vitalicio implícito. |
| Relevo disciplinario | Cese de cargo autorizado y cobertura efectiva; grado permanente intacto, revisar destino/funciones y posibilidad de nuevo nombramiento. | Jefe relevado puede servir en otro puesto compatible, no ascenso/degradación de oficio. |
| Traslado disciplinario | Decisión de personal, destino real disponible y recepción; expediente persiste, no reinicia relaciones ni historial artificialmente. | NPC trasladado a estación sigue existiendo; no duplicar identidad o puesto. |
| Descenso de rango | Decisión de autoridad competente LEG-04, actualización de grado, revisión de puesto mínimo, cualificaciones, mando y PIPs; no perder automáticamente toda habilidad adquirida. | Comandante pasa a rango inferior, si puesto incompatible se releva con sucesión y se ofrece puesto real. |
| Confinamiento judicial | Indisponibilidad temporal por orden legítima, reloj ficticio y cese; registro de sanción separado de custodia. | Al terminar, reevaluar aptitud, asignación y condiciones sin nueva pena automática. |
| Pérdida de grado/comisión | Ejecutar decisión firme externa, retirar atribuciones incompatibles, relevo real y destino/estado profesional según autoridad. | La pérdida de comisión termina servicio activo, no destruye identidad ni obliga a game over; continuidad civil/reingreso solo si el futuro contenido y norma lo permiten. |
| Archivo, absolución, revocación | Sin antecedente sancionador activo; conservar trazabilidad restringida y rectificar vistas, decisiones derivadas y efectos; no difundir inocencia como rumor global. | Revisión devuelve rango si correspondía por resolución de autoridad, no restaura un cargo ocupado automáticamente: reparación y nombramiento legítimos. |

**Rehabilitación [G]:** cumplida/revocada sanción, revisar impedimentos que dependían de ella; no perpetuar restricciones vencidas. Plan individual cuando sea pertinente: formación, mentoría, recertificación, observaciones de servicio y reevaluación; cada evaluación se fundamenta en hechos y no afinidad. La sanción puede conservarse históricamente con acceso y relevancia limitados; no borrar verdad ni otorgar promoción automática por pasar tiempo. Si sanción cumplida y requisitos satisfechos, F11 debe volver a preparar oportunidades razonables; si hay restricción judicial expresa de cargo/habilitación, respetarla y ofrecer alternativas compatibles. Pérdida de comisión no garantiza reincorporación. Cadete: recuperación de práctica por causa justificada no es sanción; decisiones de avance, repetición o baja y expediente académico siguen F10. Antecedentes solo firmes, pertinentes y no revocados para valorar reincidencia; sanción cumplida no equivale a sanción activa. En evaluación diferenciar resultado, conducta, mérito, culpa y reparación; un mismo hecho no se vuelve castigo cada ciclo.
## 2. Persistencia y utilización futura (semántica documental, no contrato)
Mantener referencia única de persona/caso/decisión y hechos, norma y autoridad vigentes al ocurrir; historial de versiones, momento ficticio de inicio, notificación, recurso, ejecutabilidad, cumplimiento, revisión, fin, custodia y entrega. Datos profesionales derivados de **decisión competente**, no de rumor, texto IA o UI. Un caso puede contener varios hechos y varias decisiones enlazadas; no duplicar sanción ni ejecutar dos veces al cargar. La verdad del mundo permanece separada de permisos de lectura. Corregir mediante referencia causal, conservar registro restringido, restituir efectos autorizados y no reconstruir falsamente pasado. El reloj ficticio de Core mantiene vencimientos durante guardia/cambio de destino/save/load; no reinicia por cambio de escena. Efecto sobre rango, puesto, destino, permiso, disponibilidad y evaluación es distinto; cada ámbito exige su autoridad. El usuario ve información relevante y autorizada; NPC conocen solo hechos accesibles, no todo el expediente. Afinidad y reputación social pueden reaccionar a conocimiento legítimo, incluso incompleto, pero no generan sanción oficial. Los NPC continúan vida/carrera aun sin jugador.
| Área | Reutilizar / pendiente futuro |
|---|---|
| CoreRPG | Identidad, estado, reloj, acciones, eventos, conocimiento, persistencia y mutaciones autorizadas. Falta verificar implementación real de expediente disciplinario, decisiones, custodia, recursos, caducidad e idempotencia; no duplicar WorldState. |
| F04/F05 | Autoridad efectiva, delegación/revocación, órdenes válidas, relevo, sucesión, aptitud. Distinguir permiso operativo y potestad disciplinaria por cargo; LEG-04 aporta normativa, no permiso runtime. |
| F10/F11 | Obligaciones, evidencia profesional, carrera, expediente, nombramientos, ascenso, evaluación, destino y oportunidades. Integrar efectos solo tras resolución ejecutable y correcciones posteriores. |
| S05 SEG-01–04 | Atención, asignación de tareas, registro/investigación, custodia, ejecución; sin autoridad judicial por función de Seguridad. Capacidad de brig pendiente SEG-06/07/S12, no se presupone. |
| S18/S15, Medicina, logs/conocimiento | Permisos, objetos/custodia, aptitud y privacidad, trazabilidad; no copias de datos ni inventario. |
| HOST/UE/UI | Proyección de decisiones y tareas autorizadas, opciones de informe/defensa/decisión/recurso; no juez automático ni interfaz omnisciente. |
No se desarrolla backend, código, contrato nuevo ni esquema. No se afirma integración técnica ni pruebas de runtime. La auditoría de CoreRPG efectivo, capacidad de instalaciones y equilibrio temporal de campaña quedan para Sistemas/CoreRPG posteriores.
## 3. Auditoría final integral — comprobación documental
| Requisito de orden definitiva | Cobertura y evaluación |
|---|---|
| Derechos, obligaciones, jurisdicción, canon, Academia, mando | LEG-01 D01–D12, matriz de órdenes, C01–09: PASS documental. |
| Infracciones profesionales y convivencia | LEG-02 P01–P11/C10–C20: PASS, supuestos/exclusiones y sin delito de mera antipatía/romance. |
| Seguridad, nave, misiones y emergencias | LEG-03 S01–10/M01–07, necesidad y jurisdicción: PASS, no barrera universal Primera Directriz. |
| Clasificación, medidas y autoridad | LEG-04 tres clases, criterios de culpa, diez IDs históricos conciliados (nueve medidas y un procedimiento), matriz de once actores: PASS, sin tabla automática. |
| Investigación, custodia, defensa, recurso y consejo de guerra | LEG-05 circuito, umbrales, plazos, revisión, garantías y ocho casos: PASS documental; no juicio por Seguridad. |
| Carrera, persistencia, rehabilitación, entrega | LEG-06 §1–2: PASS documental; sin XP, privilegios del jugador o perjuicio perpetuo implícito. |
| Relevancia jugable | 12 normas de derechos/deberes, 22 familias profesionales/convivencia y 17 de seguridad/misión, cada una con caso; medidas, órdenes, autoridades y procedimientos con ejemplos propios: PASS. |
| Coherencia con fuentes | F04/F11/Academia/Primera Directriz/LORE-04D04/SEG-01–04: PASS revisión documental de referencias; no se promueve candidato LORE ni se altera S05. |
| Integridad y no duplicación | Seis capítulos normativos únicos, índice/control/README solo navegación; no código, contratos o workflows previstos: PASS diseño. Comprobar publicación y CI por SHA en entrega. |

**Conciliaciones del plan anterior:**
1. court_martial queda procedimiento LEG-05, no sanción; el JSON histórico se conserva sin cambios; adaptación futura del consumidor necesaria.
2. brig_confinement es sanción judicial, detención provisional y aislamiento clínico no; plazos y criterios LEG-05 separados.
3. remove_from_position sancionador se distingue de relevo de servicio/médico/provisional y de rango; LEG-04/06.
4. restriction y negative_note no son permisos técnicos, observaciones o medidas preventivas; LEG-04/06.
5. Traslado disciplinario, rango, comisión y habilitación requieren autoridades distintas; LEG-04/06.
6. F04/F11 y SEG ratificados/documentales no equivalen a runtime; falta auditoría técnica posterior. No conflicto sustantivo sin resolver en el texto, sí adaptación técnica pendiente.
**Decisiones autónomas [G]:** tres grados no mecánicos; potestad capitán limitada a medidas ordinarias y cargos propios, traslado/democión reservados a personal facultado, pérdida punitiva de comisión y confinamiento a justicia; plazos de ficción 2/8/24 h de custodia, 24/72 h de apartamiento, 48 h/7 d restricciones, 24 h audiencia y 7 d recurso; firmeza antes de sanción ejecutada, protección separada; excepción de aislamiento estrecha sin castigo extraordinario inventado; un procedimiento compacto y no código civil universal. Sujetos a ratificación del conjunto, no datos canónicos ni valores de balance inamovibles. Ninguna decisión modifica contratos existentes.
## 4. Casos transversales (oráculos de revisión de texto, no pruebas runtime)
| Caso | Resultado exigido | Revisión |
|---|---|---|
| A Cadete no acude por baja aprobada | D11/P01 excluyen culpa; recuperación académica; sin sanción ni ascenso bloqueado | PASS |
| B Alférez rechaza orden manifiestamente ilícita de almirante | D04/D08, P04 excluye falta; investigar abuso; sin represalia | PASS |
| C Capitán presente en despacho, oficial guardia decide incidente | D12, LEG-04: mando guardia válido; corrección/protección, no sanción formal | PASS |
| D Jefe intenta degradar a subordinado por ruptura | C19/C20/P10, LEG-04/05: denegar potestad, investigación independiente, protección | PASS |
| E Brixon investiga a un oficial de Ingeniería | SEG-04 y LEG-04/05: informe y custodia legítima; no sanción por investigar | PASS |
| F Acusación de espionaje por origen familiar sin prueba | D02, S02, LEG-05: archivo o verificación si indicios concretos, sin sanción | PASS |
| G Fallo técnico causa daño pese a diligencia | P06/S01/S09 excluyen responsabilidad no culpable, reparación técnica | PASS |
| H Emergencia de misión con desviación justificada | LEG-03 necesidad: revisar información y alternativas, no condena por etiqueta | PASS |
| I Misma falta leve/grave de servicio con consecuencias distintas | LEG-04 graduación motivada, no tarifa; autoridad según cargo | PASS |
| J Custodia iniciada 10:00, cambio de guardia a 14:00, causa cesa 15:00 | LEG-05 liberar 15:00, no esperar reloj; guardado/relevo no reinicia | PASS |
| K Investigación contra CO y posible traición | Flota/judicial independiente, defensa, posible absolución; CO no juez | PASS |
| L Recurso estima error y revoca descenso | LEG-05/06 cese y corrección por autoridad de personal, no duplicación ni cargo automático | PASS |
| M Sanción cumplida, méritos nuevos y requisitos F11 | Revisar elegibilidad y preparar oportunidad, no borrar historial ni ascender automáticamente | PASS |
| N NPC y jugador con mismo hecho, autoridad, conocimiento y contexto | Misma norma y garantías; consecuencias no dependen de protagonismo | PASS |
| O Comunicación perdida y sospecha sin riesgo actual | LEG-05: no custodia por aislamiento, no inventar tribunal ni democión | PASS |
| P Evidencia clasificada imposible de impugnar | LEG-05: extracto suficiente/revisión independiente o no usar para sancionar | PASS |
Resultado: seis bloques desarrollados y revisados internamente. **PASS documental de coherencia**, no ratificación externa ni prueba funcional. La revisión de fuentes canónicas se apoyó en resúmenes oficiales y documentación existente, no visionado completo. El estado de GitHub Actions se constata después de publicación; un PASS de CI no certifica por sí solo el contenido jurídico. Ratificación única por Control General Maestro.
