# MDO-05 — Cuadrante, ausencias y cargas
[Expediente](./MDO-05_AUDITORIA_INTEGRAL_SUFICIENCIA_MANDO.md). Lectura CSV puente30 plazas Mando reales; reconstrucción 51 plazas de diseño por etiquetas de MDO-01..03. No identidad nueva. D1 lunes08, A08–16/B16–24/G00–08 civil siguiente. T=1+((6−(d−1) mod6+f) mod6). RM/RC/RV/PA SG por franja:1 libre L/M,2 X/J,3 V/S. CO/XO/JCV testigo A L–V, no obligación permanente. Celda turno/reservas índices/número jefes/total Mando programado:
|D|A|B|G|
|---:|---|---|---|
|1|1/23/3/18|2/23/0/15|3/23/0/15|
|2|6/23/3/18|1/23/0/15|2/13/0/15|
|3|5/13/3/18|6/13/0/15|1/13/0/15|
|4|4/13/3/18|5/13/0/15|6/12/0/15|
|5|3/12/3/18|4/12/0/15|5/12/0/15|
|6|2/12/0/15|3/12/0/15|4/123/0/19|
|7|1/123/0/19|2/123/0/19|3/23/0/15|
|8|6/23/3/18|1/23/0/15|2/23/0/15|
|9|5/23/3/18|6/23/0/15|1/13/0/15|
|10|4/13/3/18|5/13/0/15|6/13/0/15|
|11|3/13/3/18|4/13/0/15|5/12/0/15|
|12|2/12/3/18|3/12/0/15|4/12/0/15|
|13|1/12/0/15|2/12/0/15|3/123/0/19|
|14|6/123/0/19|1/123/0/19|2/23/0/15|
|15|5/23/3/18|6/23/0/15|1/23/0/15|
|16|4/23/3/18|5/23/0/15|6/13/0/15|
|17|3/13/3/18|4/13/0/15|5/13/0/15|
|18|2/13/3/18|3/13/0/15|4/12/0/15|
|19|1/12/3/18|2/12/0/15|3/12/0/15|
|20|6/12/0/15|1/12/0/15|2/123/0/19|
|21|5/123/0/19|6/123/0/19|1/23/0/15|
|22|4/23/3/18|5/23/0/15|6/23/0/15|
|23|3/23/3/18|4/23/0/15|5/13/0/15|
|24|2/13/3/18|3/13/0/15|4/13/0/15|
|25|1/13/3/18|2/13/0/15|3/12/0/15|
|26|6/12/3/18|1/12/0/15|2/12/0/15|
|27|5/12/0/15|6/12/0/15|1/123/0/19|
|28|4/123/0/19|5/123/0/19|6/23/0/15|
|29|3/23/3/18|4/23/0/15|5/23/0/15|
|30|2/23/3/18|3/23/0/15|4/13/0/15|
|31|1/13/3/18|2/13/0/15|3/13/0/15|
|32|6/13/3/18|1/13/0/15|2/12/0/15|
|33|5/12/3/18|6/12/0/15|1/12/0/15|
|34|4/12/0/15|5/12/0/15|6/123/0/19|
|35|3/123/0/19|4/123/0/19|5/23/0/15|
|36|2/23/3/18|3/23/0/15|4/23/0/15|
|37|1/23/3/18|2/23/0/15|3/13/0/15|
|38|6/13/3/18|1/13/0/15|2/13/0/15|
|39|5/13/3/18|6/13/0/15|1/12/0/15|
|40|4/12/3/18|5/12/0/15|6/12/0/15|
|41|3/12/0/15|4/12/0/15|5/123/0/19|
|42|2/123/0/19|3/123/0/19|4/23/0/15|
81 agendas,2052 jornadas,16416h; histograma total programados {"15":78,"18":30,"19":18} (no presencia simultánea). R descanso24–72h, SG/jefes16–64h nominal cíclico. 30 CSV puente en agenda, sin duplicados. 90 jornadas jefatura no reserva. 
## A. Pérdidas y vacaciones
M=MANDO+RM, N=CONN+RC, C=CV/RV, P=PL/PA. Criterio M/N≥2, C≥4 y≥2T, P≥3 y≥2 doble. Piso M/N≥1, C≥2 y≥1T, P≥2 (par supuesto). Barrido de todos actores de cada guardia (pérdida completa), pares no ordenados; carga de pérdida única CV/PL adicional calculada 415×remanente−960.
|Perfil|Pérdidas únicas|Bajo criterio|Pares mismo perfil|Bajo criterio|Bajo piso|Pérdidas únicas con déficit carga ordinaria/punta/prolongada (CV/PL)|
|---|---:|---:|---:|---:|---:|---|
|M|396|0|432|324|0|0/0/0|
|N|396|0|432|324|0|0/0/0|
|C|648|0|1350|1080|0|0/540/540|
|P|522|0|828|648|0|432/522/522|
1962 pérdidas únicas operativas y 14418 pares incluyendo cruces; 2376 pares bajo criterio; cero individual bajo criterio nominal. Jefes90 jornadas excluidas de barrido técnico, cada pérdida requiere interinidad/autoridad real, no reserva matemática. Las cifras de déficit carga cuentan actor-guardia, no guardias distintas; no son demanda medida. 
Vacaciones testigo14 días civiles, todos inicios D1–29 y todos actores por perfil y régimen, sin cruzar final del ciclo (D1 no incluye Gamma de D0, por ello algunos extremos de frontera cuentan sólo la parte observada):
|Perfil|Régimen|Escenarios|Jornadas retiradas mín–máx|Máx guardias bajo criterio por vacaciones solas|
|---|---|---:|---:|---:|
|M|R|174|6–8|0|
|M|SG|261|9–10|0|
|N|R|174|6–8|0|
|N|SG|261|9–10|0|
|C|R|522|6–8|0|
|C|SG|261|9–10|0|
|P|R|348|6–8|0|
|P|SG|261|9–10|0|
Dos vacaciones simultáneas mismo intervalo y perfil, barrido de todos pares e inicios: máximos guardias bajo criterio {"M":{"max":4,"example":["BR-RM-Alpha-2","BR-RM-Alpha-3",1]},"N":{"max":4,"example":["BR-RC-Alpha-2","BR-RC-Alpha-3",1]},"C":{"max":8,"example":["CV-T2-01","CV-T2-02",24]},"P":{"max":8,"example":["PL-T2-01","PL-T2-02",24]}}. No política anual ni razón para impedir vacaciones; si coincide otra baja, replanificar prioridad/cobertura. D8–14 A1 SG afecta D10–14A cinco jornadas por RM/RC/RV/PA; si simultáneos en cuatro servicios distintos, quedan M/N2/3, CV4/5, PL3/4, no préstamo cruzado. D8–21 14 días A1 diez jornadas; titular T1 vacaciones D1–14 civil afecta8 guardias (D1A,D2B,D3G,D7A,D8B,D9G,D13A,D14B; Gamma por civil); si RM-A2 además ausente D1–14 en D1A/D7A/D13A, verificar candidato real de guardia (A2 programado domingo, todos; D13 sábado A2 sí): D1A y D13A baja dotación dejan un solo M, D7A alta deja2. No afirmar relevo físico. D3G noche T1, CV01 y RV-G1 ausentes: civil jueves, RV-G1/G3 presentes, queda un T, sin relevo normal de dirección; PL01 y PA-G1 bajas simultáneas dejan2, sin ordinarias. MANDO y OPS simultáneos: RM y RO distintos, OPS incapacitado no toma MANDO, Brixon origen SEG protegido. 
## B. Cargas de referencia y recuperación
415min por actor=480−45 pausa−20 preparación, tránsito/traspaso fuera de bloque resta. Para CV/PL dos roles continuos=960min, sólo hipótesis estricta; saldos:
|Perfil/personas|Adicional disponible|Tranquila|Ordinaria|Punta|Prolongada|
|---|---:|---:|---:|---:|---:|
|CV3|285|+5 (280 testigo)|−95|−495|−555|
|CV4|700|+420|+320|−80|−140|
|CV5|1115|+835|+735|+335|+275|
|CV6|1530|+1250|+1150|+750|+690|
|PL2|−130|−200|−460|−840|−1000|
|PL3|285|+215|−45|−425|−585|
|PL4|700|+630|+370|−10|−170|
|PL5|1115|+1045|+785|+405|+245|
CV tranquila280 nuevo supuesto, ordinaria380/punta780/cont840 MDO-02; PL70/330/710/870 MDO-03. No promedio para tapar hueco. PL3 déficit45 ordinaria completa: si 60min revisión es realmente diferible, 150+120=270 y queda15, ejemplo serializado (minutos desde inicio): A briefing0–20, B20–40, C40–60; A doble misión150 de60–210, A pausa45 de210–255, B pausa45 de255–300, C pausa45 de300–345, A Workbee120 de345–465, 15 margen. Dos candidatos protegidos nominales en cada bloque, briefing escalonado antes de sus tareas; sólo viable si la entrega previa y la habilitación permiten que dos estén disponibles desde minuto0, si no hay déficit inicial. Tránsito/transferencia/preparación específicos incluidos en bloques de misión; handoff adicional descuenta margen, no mover briefing gratis fuera de turno. No garantiza continuidad física ni credenciales. Con 3 actores no se puede mantener simultáneamente par+vuelo durante cualquier pausa del par; serializar, diferir Workbee o revisión antes que comprometer continuidad. Si 60 no diferibles, déficit45 y escala. P4+6 se justifica si esa carga se confirma recurrente y no se puede escalonar.
CV4 con 2T: testigo de pausa/brief alternado 0–65 T1,65–130 T2,130–195 TJ1,195–260 TJ2; otro T dirige y controlador distinto, relevo previo válido (si requiere solape/transición fuera bloque, descontar); 380 adicionales se distribuyen en terceros actores según tareas/competencia, saldo320 no prueba empaquetado. Ventana pico tres tareas externas a dos roles requiere5 y con4 no cabe. M/N2 tras una ausencia, 830−480=350 adicionales; si 1 restante 415−480=−65, no cobertura continua incluyendo pausas; no sumar OPS/RO sin delegación y origen. Testigo de puente anterior tránsito5+entrega3, pausas35+18 transferencia=53min por crítico; 10min de llegada/entrega por frontera de puesto, 2×126×10=42h M/N hipotéticas; CV2 y PL2 ×126×10 cada=42h adicionales por familia, total126h hipotéticas para seis funciones, no incluidas, no solape gratis; otros titulares y jefes aparte. Pérdida súbita con tránsito5+entrega3 deja8min posibles de hueco si no interino inmediato; bloqueo30+3=33min. No certificar SLA. Cambio D21G/D22A: Gamma civil D22, RC/RM G2/G3 y A2/A3 distintos, relevo real antes de salida, retraso implica extensión autorizada y descanso revisado, no duplicación.
## C. Jefatura y misión larga
XO355 ordinario,535 punta déficit120; JCV290/490 déficit75; absorción600>415 déficit185. Revisión 24×30=720min en42d, si íntegramente incremental a 30 jornadas JCV promedio24, no prueba de ventana; distribuir 2 revisiones60min en12 agendas con saldo65 si tareas compatibles, no duplicar evaluación incluida65. Curso270 deja145 frente290, déficit145; mentor300 deja115 déficit175; CO no carga medida, no inventar agenda de Flota. JCV vacante D8–14 cinco jornadas testigo, XO coordina administrativamente pero no suplencia profesional por rango; interino TC acreditado con origen protegido, si no, declarar laguna de autoridad. CO/XO simultáneamente ausentes: Brixon único SEG, sólo sucesión autorizada y origen cubierto; MANDO efectivo conserva competencia delegada, decisiones reservadas escalan. 
MDO-03 casos 10h D1A hasta18, descanso22h antes D2B frente24 nominal; bloquear/replanificar. Pareja T1 misión48h D1A→D3 08: D1A y D2B pierden ambos; D3G civil D4 descanso16h bloquea ambas agendas si criterio24; sólo dos PA en cada una, par sin ordinarias; no certificar dos pilotos capaces48h. PA-A2 48h consume D1/D2A, D5A siguiente, retorno D5 00 deja8h frente16, bloquear. Urgencia dos pilotos con dos ordinarios fuera deja0 en guardia4; informar, restringir nuevos vuelos, recuperación real, no convocar libre. 
## D. Resultado
PASS enumeración; CONDICIONADO criterio nominal y actividades diferibles. DÉFICIT de carga/pico, doble pérdida, misión larga, autoridad, pausas/frontera y medios si no se satisfacen condiciones. Restricciones legítimas, prioridad y escalado son resultados jugables, no declaración de suficiencia efectiva.
