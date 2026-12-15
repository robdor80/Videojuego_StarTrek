# AG-01 — Censo, agendas y concurrencia
[Expediente](./S05_AG-01_AUDITORIA_GLOBAL_INTEGRACION_TRIPULACION.md). Auditoría independiente sobre los once catálogos ratificados.
| Fuente | Filas | Blob comprobado |
|---|---:|---|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|66|0c0f4ccdbbcf9ba5b94c5a92a9fb06b2afbaa16b|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|348|c603f5b609e0278fa74cad240bc90143906866a1|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|151|24f128c3359c77cb19b6cb942e0e00324b66ad8c|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|484|e119835b9b3c3b294d2227a2083bbe3267f87ac3|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|22|bb43cd7a380816568188ee9a463a6c12f54be65a|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|9|f99f449363b6d8a7117902b413c4c2bc36707e89|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|48|0a66b1a5dc8159c00bb8cb3825c2c712ebd76e04|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|42|7cb8df3ea38c2622cf00004909ff1d953804bdc5|
|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv|51|946917047e8135194472945a8beb4b3b288081c7|
|MED-07_CATALOGO_PLAZAS_MEDICINA.csv|46|af2b697919749ad4a949540e41a0f26899e0031b|
|MDO-06_CATALOGO_PLAZAS_MANDO.csv|81|eda92c6a8a352dc62496726b55c7be07bd29d278|
1348 filas,66 coincidencias exactas,1282 únicas,1192 ordinarias y90 PED. 66 duplicados legítimos (48 titulares BR compartidos y18 RM/RC), no sumar al censo. 1222 responsables literales/60 raíces,59 equivalencias orgánicas MDO-06, raíz CO única,1281 relaciones, cero ciclos/huérfanos; CO autoridad institucional, no autoridad de guardia por grafo. Riker/Data/Brixon son tres personas confirmadas, no 3 altas de identidad.
## A. Reconstrucción ordinaria
D1 lunes08, A/B/G, Gamma civil siguiente; R T=1+mod(6−mod(d−1,6)+f,6),21 guardias/168h; SG fijo descanso por día civil desde CSV; 4 MED flex por secuencia G L/A M-X/B J-V o G M-X/A J/B V-S; 2 COM flex por semana w y día operativo q (R1 q0–4 franja w mod3, R2 q2–6 franja (w+1) mod3); 3 ING AY fixture franja de referencia y descansos CSV, 22 jefaturas agenda propia fixture A L–V, no obligación. Sin duplicar calendario si reasignación. PED misión no usar SG fijo: conservar90 agendas PED-03 y restricciones,19363h40 nominales de fuente (9811h40 naval+9552h INF), sin nueva reconstrucción completa de misión.
| Unidad | R | SG fijo | Flex | Agenda propia | Horas/42d |
|---|---:|---:|---:|---:|---:|
| MDO |42|36|0|3|16416|
| ING |108|227|3|10|75744|
| GDO |60|87|0|4|31920|
| SEG |342|141|0|1|91536|
| TAC |6|15|0|1|4848|
| COM |6|0|2|1|1728|
| CIE |12|38|0|1|11376|
| MED |0|41|4|1|11040|
| Total |576|585|9|22|244608|
Cada uno de576 R 21 jornadas,594 SG/flex y22 testigo jefes30;30576 jornadas, sin duplicados/solapes y mínimo descanso24/16h cíclico. Jefes/AY no reserva automática. 42 días de agenda, no conteo de presencia ni obligación de ocupación; no sumar traspasos hipotéticos, curso ni misión como horas adicionales.
## B. Calendario ordinario simultáneo (42×3)
Cada celda MDO/ING/GDO/SEG/TAC/COM/CIE/MED = total.
| D | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|18/86/32/89/5/3/12/12 = 257|15/72/28/89/4/1/11/10 = 230|15/63/28/85/4/1/6/10 = 212|
|2|18/86/32/89/5/3/12/14 = 259|15/72/28/89/4/1/11/10 = 230|15/64/32/85/4/1/6/10 = 217|
|3|18/88/36/90/5/3/17/12 = 269|15/72/32/88/4/2/16/11 = 240|15/63/32/87/5/1/6/10 = 219|
|4|18/91/36/94/6/3/17/12 = 277|15/71/32/92/5/2/16/13 = 246|15/63/32/87/5/1/6/10 = 219|
|5|18/91/36/94/6/3/17/12 = 277|15/72/32/93/5/2/16/12 = 247|15/64/28/87/5/1/6/10 = 216|
|6|15/81/28/92/5/1/11/10 = 243|15/73/28/92/5/2/11/11 = 237|19/71/35/98/5/1/8/10 = 247|
|7|19/88/35/101/5/1/13/10 = 272|19/84/35/101/5/2/13/11 = 270|15/63/28/85/4/1/6/10 = 212|
|8|18/86/32/89/5/2/12/12 = 256|15/72/28/89/4/2/11/10 = 231|15/63/28/85/4/1/6/10 = 212|
|9|18/86/32/89/5/2/12/14 = 258|15/72/28/89/4/2/11/10 = 231|15/64/32/85/4/1/6/10 = 217|
|10|18/88/36/90/5/2/17/12 = 268|15/72/32/88/4/2/16/11 = 240|15/63/32/87/5/2/6/10 = 220|
|11|18/91/36/94/6/2/17/12 = 276|15/71/32/92/5/2/16/13 = 246|15/63/32/87/5/2/6/10 = 220|
|12|18/91/36/94/6/2/17/12 = 276|15/72/32/93/5/2/16/12 = 247|15/64/28/87/5/2/6/10 = 217|
|13|15/81/28/92/5/1/11/10 = 243|15/73/28/92/5/1/11/11 = 236|19/71/35/98/5/2/8/10 = 248|
|14|19/88/35/101/5/1/13/10 = 272|19/84/35/101/5/1/13/11 = 269|15/63/28/85/4/2/6/10 = 213|
|15|18/86/32/89/5/2/12/12 = 256|15/72/28/89/4/1/11/10 = 230|15/63/28/85/4/2/6/10 = 213|
|16|18/86/32/89/5/2/12/14 = 258|15/72/28/89/4/1/11/10 = 230|15/64/32/85/4/2/6/10 = 218|
|17|18/88/36/90/5/3/17/12 = 269|15/72/32/88/4/1/16/11 = 239|15/63/32/87/5/2/6/10 = 220|
|18|18/91/36/94/6/3/17/12 = 277|15/71/32/92/5/1/16/13 = 245|15/63/32/87/5/2/6/10 = 220|
|19|18/91/36/94/6/3/17/12 = 277|15/72/32/93/5/1/16/12 = 246|15/64/28/87/5/2/6/10 = 217|
|20|15/81/28/92/5/2/11/10 = 244|15/73/28/92/5/1/11/11 = 236|19/71/35/98/5/1/8/10 = 247|
|21|19/88/35/101/5/2/13/10 = 273|19/84/35/101/5/1/13/11 = 269|15/63/28/85/4/1/6/10 = 212|
|22|18/86/32/89/5/3/12/12 = 257|15/72/28/89/4/1/11/10 = 230|15/63/28/85/4/1/6/10 = 212|
|23|18/86/32/89/5/3/12/14 = 259|15/72/28/89/4/1/11/10 = 230|15/64/32/85/4/1/6/10 = 217|
|24|18/88/36/90/5/3/17/12 = 269|15/72/32/88/4/2/16/11 = 240|15/63/32/87/5/1/6/10 = 219|
|25|18/91/36/94/6/3/17/12 = 277|15/71/32/92/5/2/16/13 = 246|15/63/32/87/5/1/6/10 = 219|
|26|18/91/36/94/6/3/17/12 = 277|15/72/32/93/5/2/16/12 = 247|15/64/28/87/5/1/6/10 = 216|
|27|15/81/28/92/5/1/11/10 = 243|15/73/28/92/5/2/11/11 = 237|19/71/35/98/5/1/8/10 = 247|
|28|19/88/35/101/5/1/13/10 = 272|19/84/35/101/5/2/13/11 = 270|15/63/28/85/4/1/6/10 = 212|
|29|18/86/32/89/5/2/12/12 = 256|15/72/28/89/4/2/11/10 = 231|15/63/28/85/4/1/6/10 = 212|
|30|18/86/32/89/5/2/12/14 = 258|15/72/28/89/4/2/11/10 = 231|15/64/32/85/4/1/6/10 = 217|
|31|18/88/36/90/5/2/17/12 = 268|15/72/32/88/4/2/16/11 = 240|15/63/32/87/5/2/6/10 = 220|
|32|18/91/36/94/6/2/17/12 = 276|15/71/32/92/5/2/16/13 = 246|15/63/32/87/5/2/6/10 = 220|
|33|18/91/36/94/6/2/17/12 = 276|15/72/32/93/5/2/16/12 = 247|15/64/28/87/5/2/6/10 = 217|
|34|15/81/28/92/5/1/11/10 = 243|15/73/28/92/5/1/11/11 = 236|19/71/35/98/5/2/8/10 = 248|
|35|19/88/35/101/5/1/13/10 = 272|19/84/35/101/5/1/13/11 = 269|15/63/28/85/4/2/6/10 = 213|
|36|18/86/32/89/5/2/12/12 = 256|15/72/28/89/4/1/11/10 = 230|15/63/28/85/4/2/6/10 = 213|
|37|18/86/32/89/5/2/12/14 = 258|15/72/28/89/4/1/11/10 = 230|15/64/32/85/4/2/6/10 = 218|
|38|18/88/36/90/5/3/17/12 = 269|15/72/32/88/4/1/16/11 = 239|15/63/32/87/5/2/6/10 = 220|
|39|18/91/36/94/6/3/17/12 = 277|15/71/32/92/5/1/16/13 = 245|15/63/32/87/5/2/6/10 = 220|
|40|18/91/36/94/6/3/17/12 = 277|15/72/32/93/5/1/16/12 = 246|15/64/28/87/5/2/6/10 = 217|
|41|15/81/28/92/5/2/11/10 = 244|15/73/28/92/5/1/11/11 = 236|19/71/35/98/5/1/8/10 = 247|
|42|19/88/35/101/5/2/13/10 = 273|19/84/35/101/5/1/13/11 = 269|15/63/28/85/4/1/6/10 = 212|
Mín212/máx277 programados en fixture, no presencia física; rangos MDO15–19,ING63–91,GDO28–36,SEG85–101,TAC4–6,COM1–3,CIE6–17,MED10–14. No mínimo de servicio ni tiempos de llegada. 90 PED no se añaden a turnos ordinarios;43 embarcables,5 sala,42 INF. Si simultáneas las magnitudes de horas testigo,263971h40 sólo suma aritmética. No validar concurrencia real de PED ni localizaciones por ese total.
## C. Criterios integrados
48 puestos puente/6 turnos, no doble censo. MANDO/CONN/OPS/ING/TAC/SENSORES/CIENCIA/COM requieren suplencia según criticidad y habilitación, no puestos intercambiables. Relevo técnico corto no titularidad/autoridad. Si un actor se emplea en otro perfil, restar agenda origen y exigir entrega efectiva; el mismo actor no es recurso compartido simultáneo. Frontera 10min hipotética de ocho titulares×126=168h adicionales si todos requieren ese solape (no sumar a presupuestos anteriores sin descontar duplicidad de MANDO/CONN), sólo testigo, medir. MDO-05 126h de seis funciones incluye dos puente, no sumar íntegro; si añadir CV2/PL2 fuera de puente,84h, total252h testigo para12 funciones, no horas extra autorizadas. R/SG libres y salientes no disponibilidad, descanso y ocio reales. Vacaciones14d no política anual. Cada departamento conserva sus escenarios ratificados, ninguna cifra prueba N-1 global.
