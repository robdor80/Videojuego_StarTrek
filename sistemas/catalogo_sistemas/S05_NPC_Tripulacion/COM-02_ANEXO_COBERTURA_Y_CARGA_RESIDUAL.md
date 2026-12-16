# S05 — COM-02: anexo de cobertura y carga humana residual

13/12/2026. [Expediente](./COM-02_GUARDIA_COMUNICACIONES_INTERNAS_CONTINUIDAD_RELEVOS.md), [directriz vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767), base `dcc84ce185d4bc6bd10e78a49c518caf11cf69a1`. Contraste documental, no implementación, medición de demanda o simulación funcional.

## A. Censo y calendario comprobados

Lectura de los cinco CSV: 66 puente/348 ING/151 GDO/484 SEG/22 TAC, cabecera de18 campos común, filas válidas, claves únicas por archivo, 18 repeticiones literales, 1053 únicas. Las seis BR-T1-05…BR-T6-05 existen una sola vez, mínimo Alférez de Operaciones/Comunicaciones. Jefe T ratificado +1 no exportado hasta COM-07. Total ratificado1054. No tocar los cinco CSV.

D1 lunes08, A08–16, B16–00, G00–08 civil siguiente. Cada celda indica titular COM BR-Tn-05, no reserva. Fórmula n=1+mod(f−d+1,6), f=0/1/2. Tabla generada y comparada íntegramente con42 filas de PUENTE_AUDITORIA_ANEXO_CUADRANTE_42_DIAS.md; 126 jornadas,21 por titular,7 por franja,1008h, sin solapes, descanso nominal cíclico mínimo24h. Jefe fuera de R.
| D | Alpha | Beta | Gamma |
|---:|---|---|---|
|1|T1|T2|T3|
|2|T6|T1|T2|
|3|T5|T6|T1|
|4|T4|T5|T6|
|5|T3|T4|T5|
|6|T2|T3|T4|
|7|T1|T2|T3|
|8|T6|T1|T2|
|9|T5|T6|T1|
|10|T4|T5|T6|
|11|T3|T4|T5|
|12|T2|T3|T4|
|13|T1|T2|T3|
|14|T6|T1|T2|
|15|T5|T6|T1|
|16|T4|T5|T6|
|17|T3|T4|T5|
|18|T2|T3|T4|
|19|T1|T2|T3|
|20|T6|T1|T2|
|21|T5|T6|T1|
|22|T4|T5|T6|
|23|T3|T4|T5|
|24|T2|T3|T4|
|25|T1|T2|T3|
|26|T6|T1|T2|
|27|T5|T6|T1|
|28|T4|T5|T6|
|29|T3|T4|T5|
|30|T2|T3|T4|
|31|T1|T2|T3|
|32|T6|T1|T2|
|33|T5|T6|T1|
|34|T4|T5|T6|
|35|T3|T4|T5|
|36|T2|T3|T4|
|37|T1|T2|T3|
|38|T6|T1|T2|
|39|T5|T6|T1|
|40|T4|T5|T6|
|41|T3|T4|T5|
|42|T2|T3|T4|
No modelar frontera como solape gratuito; 10min extra por transferencia hipotética implicarían21h/42 días, no incluidas, medir y planificar en COM-06. El relevo de información no corta enlace automático. Una agenda de jefe no proporciona cobertura nocturna ni interinidad ilimitada.

## B. Demanda residual: hipótesis trazables, no frecuencia observada

Unidad min-persona de atención exclusiva; no minutos de duración de enlace ni de espera del interlocutor. Enlace automatizado cuenta 0 por operación ordinaria, independiente de si hay 10 o 1000 mensajes autorizados; no se presume capacidad técnica ilimitada. Solo sumar intervenciones distintas realmente necesarias; una excepción atendida aquí no se vuelve a sumar en COM-03/04 por ser externa o segura. Supervisión disponible durante el resto de jornada, no tiempo exclusivo adicional.

| Tarea interna de ejemplo | A | B | G | Alcance |
|---|---:|---:|---:|---|
| Revisión profesional de incidencias/pendientes pertinentes |20|25|15| No cada conversación, sin preparación/entrega ya descontada |
| Coordinación excepcional con otros servicios |20|30|15| Solo intervención propia COM, no tiempo de ING/OPS |
| Seguimiento/informe y resolución autorizada |20|25|10| Tareas separadas en fixture, no doble registro |
| Total ordinario hipotético |60|80|40| 42×180/60=126h |

Presupuesto nominal 480min; descontar como hipótesis 45min pausas/necesidades y20min preparación/entrega dentro de guardia (no acreditar frontera ni norma universal). 415min netos disponibles para tareas exclusivas/supervisión. 42 días:871,5h netas,126h carga ordinaria interna hipotética, saldo745,5h incluyendo supervisión/otros dominios; no personas libres ni tiempo continuo garantizado. Saldo por franja355/335/375min. Jornada tranquila ilustrativa:15min revisión pertinente y ninguna excepción; 400min resto disponible, sin fabricar trabajo. Punta aritmética B:80+160+180=420min; supera415 en5min si todas tareas son no diferibles dentro de guardia, aunque el tráfico automático sigue; si parte diferible, cola con plazo. No se asignan las cifras a tasas reales ni se garantiza que eventos ocupen esas duraciones. Contingencia prolongada: tres B de420min con 415 disponibles, 15min acumulados si diferibles y no recuperados, no déficit crítico automáticamente. Si no diferibles, 5min sin atender por guardia, no compensables a posteriori. Ventana crítica: dos tareas distintas de20min exclusivas dentro de una misma ventana de20min, un actor solo puede cubrir20 de40; déficit20min en ventana, aunque saldo diario335min. Escalar, reorganizar o solicitar candidato legítimo; no convertir tarea técnica/autoridad en automatización ficticia. Ejemplos de contraste, no nuevos procedimientos.

| Alternativa | Implicación | Decisión |
|---|---|---|
| A0 actual7 | Automatizar ordinario, supervisión y excepciones, liberación autorizada; huecos críticos posibles | Propuesta +0, no suficiencia |
| A1 agenda/cualificación | Priorizar, escalonar formación y preparación, suplencias reales si origen cubierto; no doble actor | Evaluar sin plazas nuevas, no licencia por curso |
| A2 reserva propia | Si hay demanda crítica residual o ausencia prolongada no cubierta, dimensionar perfil/franja con evidencia | No fijar cantidad aún; COM-06 |
| A3 préstamo regular de otros departamentos | Puede desplazar sus guardias, no equivale a reserva propia | No contar; solo excepcional autorizado y origen protegido |

## C. Casos de diseño (no ejecución funcional)

| Caso | Inyección | Resultado esperado / contraste |
|---|---|---|
| C01 | Jugador pide enlace interno con X | Acceso al intercambio autorizado sin consola, sin intermediación rutinaria. |
| C02 | Entrante de Y durante actividad ajena | Aviso pertinente y acceso directo; no teletransportar ni mostrar privado a terceros. |
| C03 | Conversación privada entre NPC | Automatizada, no conocimiento por defecto de COM. |
| C04 | 10 frente a1000 mensajes ordinarios hipotéticos | 0min manual por mensaje; capacidad técnica según dominio, sin contar volumen como carga humana. |
| C05 | Destino ambiguo | Aclarar solo lo necesario, sin inventar identidad. |
| C06 | Receptor rechaza/no responde | Informar estado real, no diálogo generado sin recepción. |
| C07 | Aviso autorizado de MANDO | Difusión automática según permisos, sin clic obligatorio. |
| C08 | Canal restringido, orden revocada | No entregar fuera de alcance; registro y conocimiento separados. |
| C09 | Titular offscreen / restauración | Servicio y hechos continúan coherentes con Core, sin repetir efecto. |
| C10 | D1 A T1 pausa autorizada no crítica, sin excepción | Servicio ordinario continúa; no déficit humano en esa hipótesis. |
| C11 | D1 A pasa a crítica durante pausa | Revalidar y cubrir realmente; registrar hueco si no candidato, no fallo artificial de red. |
| C12 | D1 B T2 indispuesto súbitamente | MANDO/Medicina y cobertura legítima; si no, hueco profesional, no obligar al incapaz. |
| C13 | T2 ausente D1–D6 | Afecta D1 B, D2 G, D6 A (también comprobar otras fechas del ciclo); cubrir cada asignación real. |
| C14 | D1 G T3 crítico y necesita pausa | No salida prevista sin relevo efectivo; no usar libres como reserva. |
| C15 | D2 A T6 solicita SENSORES ocupado en TÁCTICA | No doble actor; buscar otra solución, déficit si ninguna. |
| C16 | D2 B T1 cualificado CONN, ambos críticos | No cubrir CONN sin origen protegido; formación complementaria no basta. |
| C17 | D2 G T2 y jefe no disponible | Urgencia bajo titular/ MANDO competente; jefe no requisito de funcionamiento. |
| C18 | Frontera D42 G a D43 A | Pendientes persisten, relevo real, sin reiniciar enlaces; medir tránsito. |
| C19 | D3 B T6 dos excepciones20min en ventana20min | Déficit20min de atención, no escondido por saldo de guardia. |
| C20 | B punta420min neto415 | Déficit5min o cola legítima, según plazos, no fallo de mensajes automáticos. |
| C21 | Tres B consecutivas punta | Déficit5min cada una no diferible o cola15min acumulada si diferible sin recuperación. |
| C22 | Avería real del enlace interno | Alternativa válida, OPS/ING y aviso pertinente, no minijuego de reparación. |
| C23 | Formación COM con mentor necesario para guardia crítica | Posponer/reorganizar si origen no cubierto; S14/F11, no crédito por reserva. |
| C24 | Jefe/interino, RT Táctica o reserva CONN en organigrama | No computar como refuerzo automático ni asignar dos tareas incompatibles. |

C13 comprobación por calendario: T2 está D1 Beta, D2 Gamma, D6 Alpha; otras asignaciones no afectadas por esa ventana, ninguna cobertura automática plena demostrada. C19/C20/C21 aritmética de contraste PASS; huecos indicados DÉFICIT bajo hipótesis. C01–C24 criterios, no PASS runtime. La continuidad del servicio automático es requisito de diseño, no prueba de implementación ni garantía ante restricción legítima.

## D. Criterios de aceptación funcional futura — todos NOT_RUN

1. Solicitar contacto y recibir aviso con acceso directo sin manejo manual, incluso destinado el jugador a COM.
2. Continuidad ordinaria durante pausa, cambio, ausencia, offscreen y carga de partida, sin depender de animación ni generar efectos duplicados.
3. Separar estado de enlace, contenido recibido, respuesta, acceso y conocimiento; privacidad y revocación.
4. Informar restricciones reales sin crear averías, demoras, conversaciones ni tareas artificiales.
5. NPC autónomos supervisan y atienden excepción pertinente, evidencia y agenda reales, sin contabilizar cada mensaje.
6. Criticidad variable, liberación autorizada, transición durante pausa y hueco crítico registrado.
7. Relevos SENSORES y CONN con competencia, origen protegido, aceptación, tránsito y exclusividad; conflicto TÁCTICA sin duplicación.
8. Ausencia prolongada, bajas, descansos y suplencia plena real; interinidad sin reserva inventada.
9. Carga humana integrada, exclusividad, ventanas, cola/recuperación y déficit, sin confundir supervisión con segunda jornada.
10. Interfaces OPS/ING/GDO/SEG/MANDO/Medicina y F04/F05/S18; Core autoritativo, HOST/UE/S02 proyección.
11. Formación S14/F11, mentor, sala, agenda y cobertura sin licencias automáticas.
12. COM-06 suficiencia global y COM-07 CSV, censo único, dictámenes independientes.

Conservar todos los oráculos COM-01. COM-02 +0 pendiente ratificación; no afirmar cobertura efectiva, N-1/N-2, disponibilidad técnica, SLA o implementación. COM-03 no iniciado.


### Ratificación formal COM-02 — 13/12/2026
[Acta oficial del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671814722). **COM-02 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 2/7 bloques ratificados.** HEAD auditado `569fdaa63de51a066ce53d1c74deed9d4cd730ff` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49106810491)). A0 +0 exclusivamente en este bloque: 7 COM (6 BR-Tn-05 alférez mínimo ya en puente,1 jefe T agenda propia),1054 únicas parciales ratificadas; cinco CSV 1053 únicas más jefe1 no exportado hasta COM-07. Se cumple [directriz vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767): servicio automático permanente y funcional, solicitudes/avisos/acceso directo autorizado sin manejo manual incluso destinado el jugador a COM; no interrupción ordinaria por ausencia/pausa/animación, no averías ni tareas artificiales; negativa y restricciones legítimas gestionadas por juego. NPC profesionales autónomos, supervisión y excepciones pertinentes, privacidad, relevos, continuidad y Core autoritativo; distinguir servicio, atención profesional y criticidad. Criticidad variable, SENSORES breve condicionado, CONN habilitado y origen protegido, ausencia prolongada con sustitución plena real, sin duplicar actores ni usar libres como reserva. Auditoría independiente reproduce las42 filas del cuadrante puente,126 guardias/1008h,21 por titular y7 por franja, descanso nominal mínimo24h; cinco CSV1071−18=1053, seis COM ya en puente. Carga interna exclusivamente ilustrativa A/B/G60/80/40min=126h/42 días; neto hipotético415min/guardia=871,5h, saldo745,5h incluye supervisión y otros dominios, no capacidad garantizada. Punta420>415 déficit5min; tres puntas15min si diferibles sin recuperación, ventana20min con40min de tarea exclusiva déficit20min; no tasa observada, no ocultar déficit con saldo agregado. Tráfico ordinario automatizado 0min de intervención manual por mensaje sin presumir capacidad técnica ilimitada. Formación7×4h conservada, no agenda aprobada; no predeterminar reservas ni copiar Táctica. COM-03/04 integrar sin doble cómputo, COM-05 medios proporcionales, COM-06 suficiencia y demanda residual integrada; 24 casos y12 oráculos NOT_RUN, sin suficiencia efectiva/N-1/N-2 ni implementación. COM-03 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, runtime, contratos, workflows, fusión, portal ni otros sistemas.
