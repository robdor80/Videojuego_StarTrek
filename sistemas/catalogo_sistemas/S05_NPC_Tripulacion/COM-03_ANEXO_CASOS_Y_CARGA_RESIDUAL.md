# S05 — COM-03: anexo de casos externos y carga humana residual

13/12/2026 | [Expediente](./COM-03_COMUNICACIONES_EXTERNAS_SUBESPACIALES.md) | [COM-02 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671814722) | base `b447107d8c6dcfd3dce302c78b04b0e986cfd497`. Evidencia documental y contraste hipotético, no simulador ni medición.

## A. Censo y calendario

Lectura de los cinco CSV de origen con cabecera común, 18 campos, claves únicas por archivo y filas compartidas exactas:1071−18=1053. Seis BR-T1-05…BR-T6-05 conservadas, mínimo Alférez Operaciones; jefe T ratificado +1 no exportado hasta COM-07. Total7 COM/1054 parciales. Sin cambios de CSV.

Regenerado el patrón COM-02 (D1 lunes08, A08–16, B16–00, G00–08 civil siguiente, titular n=1+mod(f−d+1,6), f=0/1/2 y d=1…42) y comparadas las42 filas del anexo COM-02. 126 guardias,21/titular,7/franja,1008h, sin solapes nominales, descanso cíclico mínimo24h; no se presupone frontera. Agenda jefe aparte. No duplicar cuadrante como nueva plantilla.

## B. Demanda residual integrada provisional

Hipótesis de contraste en min-persona de ejecución exclusiva, no tasa observada. Conservar 415min netos (480−45 necesidades/pausas−20 preparación/entrega, hipótesis COM-02). Intervenciones ordinarias automatizadas 0min manual por mensaje; duración de espera, conexión, traducción automática y conversación del interlocutor no equivalen a dedicación de COM. Si un oficial es participante legítimo de una conversación profesional, contar únicamente su propia tarea efectiva, no toda conexión ajena. Capacidad técnica y agenda no equivalentes.

| Tarea residual | A | B | G | Regla de cómputo |
|---|---:|---:|---:|---|
| Interna COM-02 (base ratificada) |60|80|40| Conservar una vez, incluye revisión/coord./seguimiento internos. |
| Externa: aclaración excepcional de destinatario/alcance o informe de limitación |10|15|5| Solo si requiere juicio humano, no solicitud ordinaria. |
| Externa: coordinación por incidencia real de enlace/recurso |10|15|10| Solo acción COM adicional; excluir la misma coordinación ya contada en COM-02 y tiempo OPS/ING. |
| Externa: seguimiento profesional y entrega de informe pendiente distinto |10|15|10| Excluir handoff descontado y el informe ya contado; no toda espera. |
| Incremento externo hipotético |30|45|25| 70h/42 días. |
| **Integrado provisional** |**90**|**125**|**65**| **196h/42 días**, sustituye total126h parcial, no sumar126 otra vez. |
| Neto hipotético |415|415|415| 871,5h/42 días. |
| Saldo aritmético |325|290|350| 675,5h, incluye supervisión y demás dominios. |

Regla de integración COM-04/06: identificar intervención por actor/tarea causal/referencia y ventana en fuentes existentes, no crear esquema runtime. Si una incidencia externa requiere una comunicación interna con ING, no contar la misma coordinación en ambos bloques; si hay acciones distintas, sumar solo duración exclusiva de cada una. Si se solapan para el mismo actor, no declarar dos ejecutadas. Ejemplo B: una intervención de15min de COM para gestionar enlace y comunicar incidencia a ING ya incluida en coordinación externa; no añadir otros15 por clasificarla interna. Si esos15 estaban en base interna, el incremento externo real de ejemplo sería30 en vez de45, integrado110 en esa guardia. No imponer 45 min en toda guardia real. Si COM-04 incluye la misma excepción de seguridad, marcarla incluida; solo agregar atención independiente. Si supervisor disponible durante espera, no contarla dos veces. No multiplicar por volumen de mensajes ni reetiquetar tiempo libre como tarea.

Contrastes independientes, no sumar puntas entre sí ni a 196h como frecuencia:

| Inyección | Demanda / capacidad | Resultado bajo hipótesis |
|---|---|---|
| Tráfico externo ordinario10 frente a1000 mensajes permitidos | 0min manual por mensaje | No incremento humano por volumen; capacidad técnica no demostrada. |
| B ordinaria |125≤415| Saldo290, no disponibilidad garantizada. |
| B: punta interna COM-02 420 y externa base45 distinta |465>415| Déficit50min si no diferible; o pendiente legítimo según plazo. No sumar80 otra vez. |
| B: dos intervenciones distintas adicionales de150 y160min sobre125 |435>415| Déficit20min agregado o cola legítima. |
| Tres guardias B con435min y415 disponibles |20×3=60| Cola60 si diferible y no recuperada; déficit20 cada guardia si no diferible. No tratar como tasa. |
| D3 B T6: excepción interna20 y externa25 dentro de misma ventana25 |45>25| Déficit20 en ventana, aunque demanda de jornada quepa. |
| D1 A T1 ausente toda guardia, sin suplente |90min hipotéticos humanos frente a0| Déficit/pendiente de tareas según plazos y criticidad; ordinario automático sigue si viable. No asumir que toda ausencia causa 480min de interrupción de servicio. |

A0 +0 recomendada, COM-04 integra tareas residuales, COM-05 prueba preparación/medios, COM-06 contrasta pausas, frontera, ausencias, habilitaciones, interinidad, demanda integrada, reorganización y reservas por necesidad. Formación7×4h/31,5h agenda conservada, no repetir. No declarar suficiencia, disponibilidad técnica ni cobertura efectiva.

## C. Casos de diseño (no ejecución funcional)

| Caso | Inyección abstracta | Criterio / resultado esperado |
|---|---|---|
| C01 | Jugador pide comunicación con nave conocida y autorizada | Juego establece automáticamente; acceso directo si receptor acepta, sin consola. |
| C02 | Entrante de estación conocida | Aviso pertinente al destinatario legítimo y acceso directo; no revelar a terceros. |
| C03 | Identidad ambigua de nave o persona | Aclarar solo lo necesario, sin inventar destino. |
| C04 | Destinatario no accesible por autorización | No contacto ilícito, informar restricción permitida. |
| C05 | Receptor ocupado | Informar disponibilidad conocida; si causa desconocida no inventarla. |
| C06 | Receptor rechaza/ignora | Sin diálogo forzado ni insistencia no autorizada. |
| C07 | Enlace abierto sin recepción acreditada | No conocimiento ni aceptación por mera apertura. |
| C08 | Transmisión retrasada | Continuar jugando, aviso cuando resultado real pertinente; no minijuego. |
| C09 | Almacenamiento/reenvío autorizado | Preservar pendiente bajo contrato existente, no entrega ficticia ni repetición tras carga. |
| C10 | Ruta directa no viable, relé real permitido | Sistema gestiona alternativa, no crea relé ni acceso. |
| C11 | Relé inexistente, sin alternativa | Comunicar limitación real, no conexión universal. |
| C12 | Enlace degradado o perdido por estado técnico real | Alternativa legítima o resultado negativo; ING/OPS conservan competencia. |
| C13 | Datos recibidos sin diálogo | Presentar datos autorizados, no interlocutor inventado. |
| C14 | Broadcast | No asumir recepción universal ni permiso de todos; solo recepciones reales. |
| C15 | Tight_beam existente | No presume confidencialidad, selección automática autorizada. |
| C16 | Primer contacto aún no autorizado | No confundir detección con permiso; conservar DEC-0021 y protocolo. |
| C17 | Mensaje oficial recibido y orden revocada antes de ejecución | Revalidar alcance, no borrar conocimiento previo legítimo. |
| C18 | Dato cifrado/traducción parcial | No conceder acceso o certeza por enlace; COM-04 profundiza. |
| C19 | Socorro externo | Aviso prioritario, MANDO decide actuación; no crear rescate automático. |
| C20 | Lanzadera solicita permiso de tránsito | COM transmite autorización real, no concede vuelo por cargo. |
| C21 | Defiant contacta Enterprise | Canal autorizado, PED independiente, no despliegue ni reserva por COM. |
| C22 | D1 A T1 pausa/ausencia autorizada | Ordinario continúa según estado, atención humana y criticidad separadas. |
| C23 | D3 B T6 dos excepciones en ventana25min | Déficit20 bajo hipótesis; no doble actor; escalar legítimamente. |
| C24 | Punta B interna420 + externa45 distinta | Déficit50 o pendiente por plazo, no cortar automáticamente servicio. |
| C25 | Enlace activo al relevo D42 G/D43 A o carga partida | Conservar estado, autoridad, pendientes y recepción; sin duplicar hecho. |
| C26 | 10/1000 mensajes ordinarios o NPC offscreen | No trabajo artificial por mensaje ni dependencia de cámara; NPC profesional atiende excepciones reales. |

Los casos son oráculos de diseño, no simulación funcional, ni especificación de técnicas de telecomunicaciones. C23/C24 son comprobaciones aritméticas y déficits hipotéticos, no PASS runtime. El contrato de comunicaciones y subespacio mantiene estados separados; no fijar equivalencias o eventos nuevos.

## D. Criterios de aceptación funcional futura — todos NOT_RUN

1. Solicitudes salientes y avisos entrantes, acceso directo al intercambio autorizado sin consola, incluso destinado el jugador a COM.
2. Continuidad del servicio ordinario sin depender de pausa, relevo, ausencia, cámara o animación; no averías ni demoras artificiales.
3. Identidad, destino, permisos, representación, negativa y disponibilidad real; aclarar incertidumbre y no inventar causa.
4. Canales/estados existentes, relés, retraso, pérdida, almacenamiento/reenvío legítimo, sin alcance/latencia inventados.
5. Separación de enlace abierto, envío, recepción, comprensión, respuesta y orden; IA solo conocimiento permitido.
6. Privacidad, revocación, autenticidad, traducción y presentación según acceso; sin duplicar registro.
7. Primer contacto/DEC-0021, socorro y MANDO, sin autoridad diplomática/operativa por cargo.
8. Interfaces CONN/GDO/PED/SENSORES/CIENCIA/OPS/ING/SEG/TAC/S09, no doble competencia ni reservas ajenas automáticas.
9. NPC supervisión, excepciones, informes, entrega y preparación útiles, visibles/offscreen y agenda persistente; no tareas por volumen.
10. Criticidad, relevos, pausas, ausencia, formación, origen protegido y exclusividad de actor/medio, conforme COM-02.
11. Carga residual integrada sin doble cómputo, ventanas, plazos, colas, déficits, alternativas y suficiencia en COM-06.
12. Core autoritativo y HOST/UE/S02 proyección; restauración, QA, CSV COM-07 y dictamen antes de avance.

Conservar oráculos COM-01/02. A0 +0 propuesta pendiente ratificación. Sin implementación, contratos, garantías N-1/N-2, disponibilidad técnica o certificación de suficiencia. COM-04 no iniciada.


### Ratificación formal COM-03 — 13/12/2026
[Acta oficial del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671912713). **COM-03 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 3/7 bloques ratificados.** HEAD auditado `3412e09b2c2d750cbbd8f0f2923646d5a2c96e56` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49107415704)). A0 +0 exclusivamente: 7 COM (6 BR-Tn-05 alférez mínimo ya en puente,1 jefe T agenda propia),1054 plazas únicas parciales ratificadas. Cinco CSV intactos,1071 filas−18 compartidas exactas=1053; jefe1 pendiente export COM-07. Conforme a [directriz vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767): comunicaciones externas/subespaciales automáticas, solicitudes y avisos entrantes, acceso directo autorizado, sin manejo técnico ni minijuegos; disponibilidad ordinaria independiente de pausa/ausencia/cámara, sin averías/demoras artificiales; negativa, retraso y pérdida legítimos gestionados por juego sin obligar a interlocutor ni bloquear al jugador en consola. NPC autónomos supervisan y atienden excepciones pertinentes; no intervención manual por mensaje. Canales y estados de communications_model y subspace_communication_contract contrastados con fuente, sin inventar equivalencias ni motor; distinguir enlace, envío, recepción, comprensión, respuesta, acceso y autoridad. Preservar DEC-0021, primer contacto, privacidad, competencias interdepartamentales, criticidad y relevos COM-02. Auditoría independiente:42 filas calendario COM-02,126 guardias/1008h,21 por titular y7 por franja, descanso nominal24h. Carga humana residual hipotética externa30/45/25min=70h/42 días; integrada90/125/65=196h (126+70), sustituye total anterior, no sumarlo otra vez. Neto871,5h, saldo675,5h incluye supervisión/otros dominios, no disponibilidad garantizada. Punta465>415 déficit50min; segunda punta435>415 déficit20min, tres puntas60min si diferibles sin recuperación, ventana45>25 déficit20min; preservar déficits según plazo, no tasa observada. Formación7×4h conservada, no nueva agenda/curso; sin reserva, equipo subespacial, lingüista ni sala predeterminados. 26 casos y12 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. COM-04 integrar solo tareas adicionales no duplicadas, COM-05 medios proporcionales, COM-06 dimensionamiento. COM-04 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.
