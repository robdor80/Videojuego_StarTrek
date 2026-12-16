# S22 / LEG-01–06 — Expediente integral de cierre documental
**16/12/2026 · ALTA · orden de Control Maestro · PR #320 · ENTREGADO PARA AUDITORÍA, RATIFICACIÓN Y FUSIÓN.** No autoaprobación. Base normativa y de diseño del 12/12 ratificadas; esta revisión añade precisiones y corrige desactualizaciones, y requiere dictamen conjunto. No implementación, Codex, MSI, nueva investigación, contratos, JSON, workflows o fusión.

## 1. Fuentes, historial y estrategia de consolidación
| Fuente | Revisión y alcance |
|---|---|
| [#320](https://github.com/robdor80/Videojuego_StarTrek/pull/320) | HEAD anterior 67a5c6d2d633860f675800cbf5a7fd2d810e1941; lectura de los nueve Markdown, LEG-01–06 completos, JSON histórico v0.1.1 y dictamen del 12/12. Versión sustantiva ratificada 50f0ac468d6927ee4c68af56a861bb903374067d; conservar íntegro historial. |
| [#321](https://github.com/robdor80/Videojuego_StarTrek/pull/321) | HEAD 688563e8c8dbf755a20d5f6fb26548ac021050e1, siete Markdown recuperados y dictamen vinculante. Incorporados a #320, con actualizaciones de estado y desarrollo. No duplicar fusión; #321 permanece abierta como antecedente hasta decisión de Control Maestro. |
| [#288](https://github.com/robdor80/Videojuego_StarTrek/pull/288) | HEAD 457702e38e0ee02481f347608932b4a5e4734370; SEG-06/07/08, AG-01 y anexo de autoridad, CONTROL contrastados. Seguridad 484 ratificada, unión 1282 plazas verificadas en AG-01 (dictamen pendiente en fuente). No tocar censo. |
| Trek main | 45bf6d6c5391e11e2f7d1ac16acfbdd5f910bcdc; catálogos base aún sin S22, coinciden blobs previos a #321; Operación LORE 23/11 consultada. No mezclar cambios de otras ramas. |
| [#325](https://github.com/robdor80/Videojuego_StarTrek/pull/325) | 73874af6915793e5bcd848f6cc5bdd618b6396e6; control íntegro y orden de Academia. CL-05 requiere ratificación y fusión efectiva #320; CL-06/07 independientes. |
| CoreRPG main | 9a5495debda399d99b902f8000a9c7b999f6c890; [mapa de transferencia](https://github.com/robdor80/CoreRPG/blob/9a5495debda399d99b902f8000a9c7b999f6c890/docs/control/ud-roadmap-id-transfer.md), PR #65–76 metadata y contrato I3 #75, requisito #71 incorporado por #72. F04/F11/logs/identidad y evidencias previas de #321 conservadas. No auditoría exhaustiva de código ni ejecución. |

Fuente única normativa: [directorio LEG](../../../mundo/lore/federation/starfleet/disciplinary_system/README.md). Diseño de aplicación en los archivos S22. PR #320 será única entrega final; no copiar textos LEG a #325, no reabrir SEG ni repetir investigación canónica. La integración con main se reserva al dictamen y fusión; no hacer merge de #321 ni modificar #288/#325.

## 2. Hallazgos, subsanación y cobertura
| ID | Hallazgo de revisión | Resolución y localización | Estado documental |
|---|---|---|---|
| C01 | Dos PR ratificadas históricas, no fusionadas; referencias antiguas de propuesta | Recuperar #321 en #320, conservar actas, diferenciar nuevo dictamen y no duplicar fusión; índices/CONTROL y este expediente | Resuelto |
| C02 | LEG 01–06 no concretan obligación de declarar vínculos formales (Core 14/12) | LEG-01 §4: categorías, sujetos, siete días ficticios, excepciones, Personal y delegación, datos mínimos, confirmación/cese, privacidad; LEG-02 §3 y LEG-05/06 | Resuelto, regla propuesta |
| C03 | Transferencia G3 de Core requiere atribuciones/plazos/selección y continuidad | LEG-01 §4, LEG-02 §3, LEG-03 §3 y LEG-04 §5: voluntarios aptos primero, designación motivada, 72 h/24 h, acreditación, restricciones, relevo y revisión | Resuelto, regla propuesta |
| C04 | Referencia 43 R y 271 Seguridad histórica, brig y SEG-06/07 como fases pendientes | LEG-05 §3/6, LEG-06 §2/5, matriz S22: SEG-08 484 y 57 R/guardia, 26 investigación, reservas; AG-01 1282, no suficiencia | Resuelto |
| C05 | Reloj 8 h/24 h de continuación y notificación ambiguos en práctica | LEG-05 §6: necesidad local <=8 h, autoridad externa <=24 h, término finito, no reinicio, recepción efectiva, cese y revisión de incomunicación | Resuelto, aclaración propuesta |
| C06 | Expediente y decisiones necesitaban concreción de vistas, cierre y reparación | LEG-05 §6, LEG-06 §5, S22 Aplicación §8: caso/aviso/prueba/resolución/recibo, imputación individual, expediente único y rectificación, recursos y no ejecución duplicada | Resuelto |
| C07 | Autoridad de alto mando, justicia y revisión de Picard dispersas | LEG-04 §5 y S22 Alto Mando §7: reservas explícitas, no doble firma, autoridad judicial/administrativa independiente, no juez inventado, sustitución legítima | Resuelto en alcance funcional |
| C08 | Academia antigua puede contradecir decisión 16/12 | LEG-01 §4 y LEG-06 §5: graduación/Alférez/Enterprise garantizados en prólogo, notas condicionan puesto, no revocar garantía por textos históricos; CL-06 resolver requisitos concretos de puente | Resuelto en S22; traspaso CL-06 |
| C09 | Inventario Core anterior a .05/.06 | Matriz S22 §5: #67–76 y transferencias, sin extrapolar integración, no pin ni guardado nuevo | Resuelto |
| C10 | Catálogo JSON conserva court_martial como medida histórica | LEG-04 y README/LEG-06: procedimiento, no pena; JSON intacto, consumidor futuro debe conciliar explícitamente | Resuelto semánticamente; deuda técnica transferida |
| C11 | Riesgo de sanción por mero déficit, resultado didáctico, rumor, sanción no ejecutable | LEG-02/04/05/06; trato simétrico, derechos, garantía de carrera y prueba | Resuelto |
| C12 | Puerta CL-05 debía referenciar cierre real, no confundir ratificación/fusión | Este expediente y CONTROL_LEG/S22 enlazan #325; no registrar RATIFICADO allí hasta dictamen y fusión | Resuelto en alcance de entrega |

| Bloque LEG | Resultado del 16/12 (revisión de escritorio, no runtime) |
|---|---|
| 01 | 12 normas conservadas; D01/D03/D05/D06/D09/D10/D11 complementadas; no nueva familia normativa numerada. |
| 02 | 22 familias conservadas; declaración, formación, conflicto, culpa, exclusiones y concurrencia concretadas. |
| 03 | 17 familias conservadas; mando externo, continuidad y jurisdicción conciliados. |
| 04 | 3 grados, 9 medidas y 1 procedimiento conservados; poderes ejecutivos/judiciales, formación y atribuciones precisadas. |
| 05 | Circuito ocho pasos, expediente individual, defensa, recursos, protección/custodia y relojes conciliados con SEG-08. |
| 06 | Efectos profesionales, persistencia, no doble pena, reparación, rehabilitación y precedencia Academia. |
**S22:** [Alto Mando](ALTO_MANDO_Y_SOLICITUDES.md), [Aplicación](APLICACION_LEG_Y_JUSTICIA.md), [Dependencias](DEPENDENCIAS_Y_ACEPTACION.md), [CONTROL](CONTROL.md) y ficha conceptual recogen el diseño entero. 22 sistemas en catálogo; un expediente institucional, sin motor paralelo. Matriz de autoridad por materia y cargo; solicitud≠orden≠ejecución; investigación≠adjudicación≠sanción; relación≠registro≠consentimiento; evaluación≠licencia≠ascenso.

## 3. 24 casos adicionales de revisión de escritorio
Se cotejó cada resultado exigido con los párrafos nuevos y reglas anteriores. PASS-D significa coherencia del texto, no prueba ejecutada. Los 16 casos normativos históricos y 28 oráculos S22 de #321 se conservan; todos los escenarios requieren validación funcional futura NOT_RUN.
| ID | Entrada / resultado esperado | Referencia / dictamen |
|---|---|---|
| C-A01 | Dos oficiales se gustan sin vínculo formal: no deber de registro, ni coerción, ni acceso a afecto | LEG-01 §4 / PASS-D |
| C-A02 | Pareja formal entre dos unidades: ambos obligados, una declaración y confirmación; una sola identidad de vínculo, fechas separadas | LEG-01 §4 / PASS-D |
| C-A03 | Declara una parte y otra discrepa: pendiente, no confirmación por rumor; derecho a rectificar | LEG-01 §4 / PASS-D |
| C-A04 | Incomunicación o riesgo de represalia durante plazo: suspensión justificada, canal protegido, no infracción automática | LEG-01 §4 / PASS-D |
| C-A05 | Pareja con evaluación jerárquica inminente: abstención y aviso mínimo antes de decidir; no traslado disciplinario automático | LEG-01 §4, LEG-02 §3 / PASS-D |
| C-A06 | Cese unilateral de vínculo: actualización válida, no permiso de pareja ni reescritura histórica | LEG-01 §4, LEG-06 §5 / PASS-D |
| C-A07 | Mando no autorizado consulta declaración ajena: ninguna vista íntima ni revelación por metadatos | LEG-05 §6, S22 Aplicación §8 / PASS-D |
| C-A08 | Falta declaración, vínculo no acreditado: no condena; posible revisión solo por indicios concretos y norma previa | LEG-02 §3, LEG-05 §6 / PASS-D |
| C-A09 | Convocatoria con voluntarios aptos: criterios publicados, selección motivada, no designación arbitraria | LEG-04 §5 / PASS-D |
| C-A10 | Faltan voluntarios: designación obligatoria solo si mandato, notificación y cobertura; negativa justificada por aptitud no es falta | LEG-04 §5, LEG-02 §3 / PASS-D |
| C-A11 | Curso suspendido por alarma y medio no disponible: reprogramar, no acreditar ni sancionar automáticamente | LEG-04 §5, LEG-06 §5 / PASS-D |
| C-A12 | Persona completa curso sin evaluación favorable: no licencia ni ascenso, plan de mejora | LEG-04 §5 / PASS-D |
| C-A13 | Guardia crítica sin relevo cualificado: parte registra déficit, escalada, no cubrir con persona ausente ni crear licencia | LEG-03 §3, LEG-04 §5 / PASS-D |
| C-A14 | Brixon asume CO por sucesión válida: origen protegido, cargo de seguridad no confiere juez ni segunda identidad | LEG-01 D12, S22 Alto Mando §7 / PASS-D |
| C-A15 | Riker dirige Enterprise por encargo Picard; relevo del jugador solo por F11/nombramiento real, no rango de bandera automático | LEG-03 §3, LEG-04 §5 / PASS-D |
| C-A16 | Picard acusado/recurrente: instancia independiente según materia, si falta mandato no decidir, protección limitada | LEG-04 §5, LEG-05 §6 / PASS-D |
| C-A17 | Custodia 2 h sin ratificación y sin supuesto excepcional: cesar; una revisión 8 h no prorroga | LEG-05 §3/6 / PASS-D |
| C-A18 | Continuación expresa después de máximo inicial: acto finito previo, revisión local 8 h y externa 24 h, sin reinicio | LEG-05 §6 / PASS-D |
| C-A19 | Brig saturado y paciente detenido: MED aptitud/atención, SEG custodia, GDO medio; no ingreso ficticio, revisar fundamento y entregar/liberar conforme norma | LEG-05 §6, AG-01 I10 / PASS-D |
| C-A20 | Notificación enviada sin acceso: audiencia/recurso no corren; no firmeza ficticia | LEG-05 §6 / PASS-D |
| C-A21 | Caso con dos imputados y evidencia desigual: decisión individual, archivar la no acreditada, no sanción colectiva | LEG-05 §6 / PASS-D |
| C-A22 | Revisión extraordinaria posterior revoca democión ejecutable ya cumplida, o descubre ejecución indebida: corregir por autoridad, no duplicar efectos ni restaurar cargo ocupado por fiat | LEG-06 §5, S22 Aplicación §8 / PASS-D |
| C-A23 | Jugador termina prólogo con notas bajas: Alférez y Enterprise garantizados, puesto compatible; sin cambio automático de rama ni rebaja de mínimos | LEG-01 §4, CL-06 / PASS-D |
| C-A24 | Guardado durante declaración pendiente, recurso y formación: tres actos independientes con reloj, permisos, causas y recibos, sin duplicados al restaurar | S22 Aplicación §8, LEG-06 §5 / PASS-D |
**Resultado de revisión interna:** 24/24 coherentes con el diseño textual tras subsanaciones. No se ejecutó Core, CI funcional ni juego. No se acredita garantía de capacidad, latencia, seguridad de implementación o persistencia real por esta matriz.

## 4. Decisiones de diseño del 16/12 para ratificación
- Declaración de relaciones de pareja formales entre integrantes sujetos al estatuto de servicio (cadetes si su estatuto los incluye), no intimidad, amistad o atracción; siete días ficticios, transición para vínculos preexistentes sin retroactividad, canal protegido y suspensión por impedimento real; abstención inmediata ante conflicto. Categorías y plazo son propuesta propia de juego, no canon ni derecho real.
- Formación: 72 h ordinarias de solicitudes y 24 h de preparación de designación, prioridad voluntarios aptos, designación obligatoria competente y motivada si falta cobertura, sin excepción que fabrique acreditación. Plazos propuestos para balance; el resto de duraciones depende del curso/acto legítimo.
- Reserva estratégica expresa Picard, Myers autoridad de personal/registro, justicia y revisión de Picard independientes; no nombre de juez ni nueva jerarquía. Clarificar revisión de custodia local <=8 h y externa <=24 h; no ampliar plazo 2/24 ni autorizar detención por silencio.
- No se cambia decisión sobre Academia ni composición S05. Se propone que el prólogo garantizado no incluya bifurcaciones de expulsión definitiva del protagonista; legislación común para hechos representados. CL-06 debe resolver puesto compatible y mínimos de puente, no se fijan aquí. No se decide una nueva relación narrativa de ningún personaje.

## 5. Transferencia y límites de la aceptación
| Destino | Obligación futura, no abierta por esta PR |
|---|---|
| CoreRPG / Content Pack | Convertir solo legislación ratificada a semántica declarativa ejecutable; resolver estado tipado/expediente y referencias, emisor/mandatos auténticos, conocimiento por actor, validación de actos y recibos, reloj, autorización de consulta, migración y pruebas de restauración. Reutilizar .04/.05/.06; .07 almacenamiento y .08 integración; no hardcode Star Trek en Core. |
| F04/F05/F11/S04 | Reusar emisor institucional de F11 #110, carrera/nombramiento, plaza y destino reales, sucesión, revisión y rehabilitación. Validar autoridad interunidad y efectos de las nueve medidas; resolver compatibilidad de Academia con plazas y progresión. |
| S05/S12/S18/S15/Medicina | Aplicar expediente único, guardias/cobertura, prevención, medios y relevo, permisos, brig física, objeto único, atención médica, custodia y transferencia; no crear celdas, policías o juez adicionales. Censo 484/1282 no certifica disponibilidad. |
| S06/S16/S03 | Relación real/consentimiento, conocimiento y registro separados; actores autónomos y consecuencias fuera de escena; no inspección global de parejas. |
| HOST/S02/S01/UE/S19/S20 | Vistas protegidas de solicitudes, expediente, avisos, formación, defensa y recurso; diálogo opcional, datos autorizados, acto estructurado y respuesta Core; no juez por LLM ni actor 3D permanente. |
| CL-05 #325 | Tras dictamen favorable, ratificación y **fusión real de #320**, actualizar CL-05 con enlace al merge y expediente. #321 no fusionar aparte; cerrar o marcar sustituida por Control Maestro, preservando acta. CL-06/07/08 no se cierran aquí. |

No queda bloque de diseño funcional solicitado sin especificación a nivel documental. Las identidades concretas de titulares judiciales, mandatos y parámetros técnicos no se inventan: instanciación y credenciales futuras se deberán acreditar. No se han leído cada archivo histórico de S05/Fxx ni todo el código Core; se ha contrastado la documentación relevante y estado de fusiones. La verificación del diff, enlaces y CI se registra en la descripción de #320 después de publicar. **Dictamen propuesto: entrega documental completa, pendiente exclusivamente de auditoría, ratificación y fusión por Control Maestro.** No declarar ratificación de las adiciones por el dictamen del 12/12 ni certificación funcional.