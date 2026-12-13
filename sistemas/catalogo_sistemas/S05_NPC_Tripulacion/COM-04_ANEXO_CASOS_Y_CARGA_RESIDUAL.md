# S05 — COM-04: anexo de casos y carga humana residual

13/12/2026 | [Expediente](./COM-04_TRADUCCION_SEGURIDAD_TRANSMISIONES_EMERGENCIAS.md) | [COM-03 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671912713) | base `01ecabee342588be323988ae0a7014bd7a0f0dd7`. Contraste documental, no implementación, medición ni prueba funcional.

## A. Censo y calendario

Cinco CSV fuente leídos:66 puente,348 ING,151 GDO,484 SEG,22 TAC; cabecera común18 campos, claves únicas por archivo y18 filas repetidas exactas.1071−18=1053. Seis BR-T1-05…BR-T6-05, mínimo Alférez Operaciones, intactas; jefe T agenda propia +1 ratificado, todavía no exportado, total1054. Sin CSV nuevos ni cambios. Regeneración del patrón de COM-02, D1 lunes08, A08–16/B16–00/G00–08 civil siguiente, n=1+mod(f−d+1,6), f=0/1/2, d=1…42; contrastadas42 filas del anexo COM-02.126 guardias,21/titular,7/franja,1008h nominales, sin solapes y descanso cíclico mínimo24h. Jefe aparte; no acreditar frontera, cobertura ni habilitación. No duplicar el cuadrante.

## B. Demanda residual integrada provisional

Unidad min-persona de ejecución exclusiva, solo acciones distintas. COM-03 ratificada90/125/65min A/B/G (196h/42 días) ya incluye COM-02. Neto hipotético415min (480−45 necesidades/pausas−20 preparación/entrega). No sumar espera de enlace, traducción automática, supervisión compatible ni trabajo manual por mensaje. No sumar tiempo de ING, SEG, CIENCIA, MANDO, Medicina u otros como COM.

| Tarea residual | A | B | G | Exclusión explícita |
|---|---:|---:|---:|---|
| Interna + externa COM-03 |90|125|65| Base única, no añadir COM-02 otra vez. |
| Interpretación excepcional y aclaración lingüística |5|10|5| Solo juicio COM adicional; excluir traducción automática y aclaración ya contada. |
| Revisión de anomalía de autenticidad/acceso e informe |5|10|5| Excluir coordinación o informe previo, y trabajo investigador SEG/S18. |
| Coordinación urgente adicional y seguimiento de socorro/aviso |10|10|10| Excluir aviso automático, coordinación interna/externa ya contada, handoff y decisión MANDO. |
| Incremento COM-04 hipotético |20|30|20| 49h/42 días. |
| **Integrado provisional** |**110**|**155**|**85**| **245h/42 días = 196+49**, sustituye subtotal anterior. |
| Neto hipotético |415|415|415| 871,5h/42 días. |
| Saldo aritmético |305|260|330| 626,5h incluye supervisión y demás tareas, no cobertura efectiva. |

Cómputo por actor, referencia causal, tarea y ventana existentes (sin nuevo esquema runtime). Ejemplo B: una revisión de10min de autenticidad ya incluida en aclaración externa COM-03 reduce incremento COM-04 de30 a20 en esa guardia, integrado145 en vez de155. Si hay una segunda acción distinta de10min, sumar esa acción, no duplicar la primera. Si el mismo NPC debe ejecutar dos tareas incompatibles a la vez, registrar déficit o pendiente por plazo, no asumir ejecución simultánea. No fijar valores como frecuencia observada, tasa, objetivos ni SLA.

Contrastes independientes, no sumar puntas a carga ordinaria como ocurrencias:

| Inyección | Demanda/capacidad | Resultado bajo hipótesis |
|---|---|---|
| 10 frente a1000 traducciones/validaciones ordinarias autorizadas |0min manual por mensaje| No incremento humano por volumen; capacidad técnica no demostrada. |
| B ordinaria |155≤415| Saldo260, no garantía. |
| Punta COM-03 465min +30 adicionales distintos COM-04 |495>415| Déficit80min si no diferible; o pendiente legítimo según plazo. No volver a sumar125. |
| Segunda punta COM-03 435 +30 distintos |465>415| Déficit50min agregado o pendiente. |
| Tres B de465min sin recuperación |50×3=150| Cola150 si diferible; déficit50 por guardia si no diferible. No tasa observada. |
| D3 B T6: ventana25min con tareas exclusivas20 interna +25 externa +15 nueva seguridad |60>25| Déficit35min en ventana, aunque total diario quepa; nuevo15 solo si independiente. Preservar déficit previo20 si no añade tarea. |
| D4 G T6: socorro y aclaración lingüística de20min cada una, ventana20 |40>20| Déficit20; aviso automático no consume esos minutos; priorizar/transferir legítimamente, no fingir resolución. |
| D1 A T1 ausente toda guardia, sin suplente |110min hipotéticos frente a0| Déficit/pendiente de tareas según plazos, criticidad; ordinario automático sigue si técnicamente viable. |
| Formación simultánea y estación elevada a crítica |1 actor no puede ambas tareas| Cubrir origen o posponer sesión; no utilizar libre como reserva. |

A0 +0 propuesta; A1 reorganizar prioridades/agenda, aprovechar automatización y capacitación real; A2 reserva propia únicamente si COM-06 acredita hueco persistente o de contingencia con perfil, franja y competencia justificados. Préstamo excepcional no es reserva propia; origen protegido. Jefe no segundo operador. No fijar dimensionamiento por saldo agregado. Formación7×4h/31,5h agenda hipotética mantenida, no curso añadido; COM-05 medios y testigo, COM-06 integración, COM-07 CSV.

## C. Casos de diseño (no ejecución funcional)

| Caso | Inyección abstracta | Criterio / resultado esperado |
|---|---|---|
| C01 | Idioma compartido | Intercambio directo sin traductor manual; conocimiento real. |
| C02 | Traducción de alta confianza | Presentar diálogo autorizado sin pasos técnicos; intención cultural no garantizada. |
| C03 | Traducción parcial | Mostrar solo comprensión acreditada e incertidumbre pertinente. |
| C04 | Traducción literal/metáfora | No inventar significado; solicitar aclaración legítima. |
| C05 | analysis_required | Informar limitación y analizar evidencia autorizada, sin minijuego obligatorio. |
| C06 | untranslated | No generar diálogo inteligible ficticio. |
| C07 | Nuevas muestras autorizadas | Mejora causal si dominio lo resuelve; no salto de estado por conveniencia. |
| C08 | Relevo/carga partida tras aprendizaje | Matriz e identidad de lengua persistentes, sin reroll. |
| C09 | Escritura desconocida e idioma hablado conocido | No desbloquear alfabeto/cultura automáticamente. |
| C10 | Oficial conoce idioma, traductor discrepante | Detectar según competencia/evidencia, no especie o rango. |
| C11 | Primer contacto sin permiso | No iniciar contacto oficial; detección DEC-0021 intacta. |
| C12 | Contacto inevitable ya producido | Aplicar protocolo al hecho real, no fingir que no ocurrió. |
| C13 | Comunicación privada automática | No lectura COM por defecto ni conocimiento universal. |
| C14 | Canal clasificado, traducción confiable, receptor sin acceso | Denegar contenido, traducción no concede permiso. |
| C15 | Voz/nombre familiar con autenticidad incierta | Separar afirmación y evidencia, no ejecutar orden por apariencia. |
| C16 | Permiso revocado antes de transmisión/presentación | Revalidar, restringir nueva acción, no borrar aprendizaje previo legítimo. |
| C17 | Registro de evento clasificado | Referencia y proyección autorizadas; no acceso indiscriminado ni duplicar log. |
| C18 | Sospecha de suplantación | Informar hechos; SEG/S18 gestionan investigación, no sanción COM. |
| C19 | Socorro con origen incierto | Aviso prioritario con incertidumbre, SENSORES y MANDO según competencias. |
| C20 | Rescate solicitado | COM transmite/coordina, MANDO decide, no misión automática por recepción. |
| C21 | Evacuación autorizada | Avisos reales, otros dominios ejecutan, sin inventar ruta/capacidad. |
| C22 | Alerta roja automática legítima | Presentar transición real; no otorgar acceso universal ni autoridad COM. |
| C23 | Alerta azul específica | Respetar clase/operación, no mayor nivel que roja ni estado inventado. |
| C24 | Rendición entrante | Informar MANDO, no aceptar por cargo COM. |
| C25 | Fallo técnico real y alternativa disponible | Juego gestiona enlace permitido, OPS/ING conservan competencias. |
| C26 | D3 B T6 tareas exclusivas60 en ventana25 | Déficit35 hipotético; no doble actor; distinguir aviso automático. |
| C27 | D4 G T6 socorro y traducción, ventana20 | Déficit20 si ambas exclusivas/no diferibles; escalar legítimamente. |
| C28 | Estación crítica durante pausa, SENSORES cubre TAC | No duplicar ni sacrificar origen; revalidar/cubrir o registrar hueco. |
| C29 | Oficial ausente/offscreen o guardia cambia | Servicio ordinario continúa si viable; atención humana y criticidad separadas. |
| C30 | Formación simulada de emergencia y permiso ficticio | S14/F11 evidencia individual, sin efecto real de alarma, autoridad o licencia. |

C26/C27 y cálculos B son contrastes aritméticos bajo hipótesis, no ejecución funcional. Casos restantes describen resultados requeridos; no certificación técnica.

## D. Criterios funcionales futuros — todos NOT_RUN

1. Traducción, protección y avisos automáticos sin micromanejo, incluso jugador destinado a COM.
2. Seis estados de idioma existentes y evidencia persistente; no traducción/cultura inventada ni salto sin causa.
3. Identidad, competencia lingüística, interpretación literal/parcial e incertidumbre pertinentes; castellano de presentación no lengua diegética.
4. Primer contacto y DEC-0021; autorización real, contacto inevitable y apoyo científico válido.
5. Autenticidad, acceso, cifrado, traducción, recepción y autoridad independientes; S18/Core, no permisos por voz/rango.
6. Privacidad, conocimiento por canal legítimo, revocación y registro/proyección autorizados; no segundo motor o expediente.
7. Señal de socorro incierta y aviso prioritario; MANDO decide actuación, SEG/Medicina/ING/GDO/CONN conservan competencias.
8. Cuatro alertas existentes, transiciones legítimas, azul específica, límites automáticos y autoridad; no alerta por mera recepción.
9. Continuidad ordinaria ante ausencia, pausa, cambio, offscreen y restauración; no fallo artificial ni duplicar hecho.
10. Criticidad, relevo suficiente, conflictos SENSORES/TAC/CONN, baja, interinidad y origen protegido.
11. NPC supervisión/análisis excepcional/seguimiento útil, sin trabajo artificial ni especialista predeterminado.
12. Carga residual integrada sin doble cómputo, ventanas, plazos, cola y déficits; COM-06 justifica alternativas.
13. Formación S14/F11, mentor/sala/cobertura, escenarios ficticios sin licencias automáticas; COM-05.
14. CoreRPG autoritativo, HOST/UE/S02 proyección, censo único, CSV COM-07, dictamen independiente.

Conservar oráculos COM-01/02/03. A0 +0 pendiente ratificación. Sin suficiencia efectiva, N-1/N-2, disponibilidad técnica ni implementación. COM-05 no iniciado.


### Ratificación formal COM-04 — 13/12/2026
[Acta oficial del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672017601). **COM-04 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 4/7 bloques ratificados.** HEAD auditado `fc7b93ae0ecae0d128cf84a14405c06338c3aa9d` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49108077847)). A0 +0: 7 COM (6 BR-Tn-05 alférez mínimo ya en puente,1 jefe T agenda propia),1054 plazas únicas parciales ratificadas. Cinco CSV intactos,1071 filas−18 compartidas exactas=1053; jefe1 pendiente export COM-07. Conforme a [directriz vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767): traducción, protección y avisos automáticos, sin manejo técnico ni minijuegos; NPC autónomos para supervisión y excepciones pertinentes, sin fabricar incidentes. Seis estados de idioma, ocho etapas de bootstrap y cuatro alertas contrastados con modelos fuente; traducción parcial e incertidumbre real sin inventar comprensión; castellano de interfaz no idioma diegético. Separar autenticidad, acceso, cifrado, traducción, recepción, conocimiento y autoridad; privacidad, revocación, evidencia y registro existentes. Socorro prioritario, MANDO decide rescate/rendición/evacuación en su ámbito, COM no investiga ni sanciona ni activa alertas por mera recepción; azul específica, DEC-0021 intacta. Relevos y criticidad COM-02 preservados, Core autoritativo. Auditoría independiente:42 filas calendario,126 guardias/1008h,21 por titular y7 por franja, descanso nominal24h. Carga residual hipotética nueva20/30/20min A/B/G=49h/42 días, integrada110/155/85=245h (126+70+49), sustituye subtotal196; neto871,5h, saldo626,5h incluye supervisión, no capacidad garantizada. Punta495>415 déficit80min, segunda465>415 déficit50min, tres puntas150min si diferibles sin recuperación, ventanas60>25 déficit35min y40>20 déficit20min; preservar déficits/plazos, no tasa observada. Formación7×4h conservada, no curso añadido; sin especialista, laboratorio o reserva predeterminados. 30 casos y14 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. COM-05 preparar medios/formación proporcionados, COM-06 auditar suficiencia y COM-07 consolidar/CSV. COM-05 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.
