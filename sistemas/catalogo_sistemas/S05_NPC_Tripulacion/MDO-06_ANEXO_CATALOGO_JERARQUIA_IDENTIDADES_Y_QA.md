# MDO-06 — Anexo de validación de catálogo, jerarquía, identidades y QA
[Expediente](./MDO-06_CONSOLIDACION_CIERRE_MANDO.md) · [CSV](./MDO-06_CATALOGO_PLAZAS_MANDO.csv). Lectura independiente JS, parser CSV de campos entrecomillados con escape doble, roundtrip literal y 18 campos, cabeceras idénticas, sin saltos embebidos en fuentes inspeccionadas. 
## A. Fuentes preservadas
| CSV | Filas | Blob comprobado en HEAD base |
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
|MDO-06_CATALOGO_PLAZAS_MANDO.csv|81|nuevo, ver commit de entrega|
1267 previas−36 coincidencias=1231; nuevo81 incluye30 exactas;1348−66=1282. Claves repetidas sólo las 36 BR-Tn-02/04/05/06/07/08 de seis turnos y 30 Mando (12 BR-Tn-01/03 y18 RM/RC), exactamente dos apariciones por clave. Cero conflicto de campo; 51 nuevas claves: MDO-CO/XO/JCV, CV-Tn-01..03, RV-A/B/G1..3, PL-Tn-01..02, PA-A/B/G1..3; etiquetas de catálogo, no ID runtime. No crear identidades de personas por estas claves. 
Distribución Mando por mínimos {"Teniente comandante":16,"Alférez":15,"Capitán":1,"Comandante":1,"Teniente":21,"Teniente júnior":27}; regímenes {"Rotatorio 3×3":42,"Servicio General 5×8":36,"Agenda propia":3}; departamentos {"Mando":17,"Control de vuelo y navegación":64}; grados personales conocidos CO Vicealmirante, XO Comandante; 79 vacíos, historial81 vacío, conservar datos personales confirmados en portal. Unión por división {"Mando":81,"Operaciones":1014,"Ciencias":97,"Defiant":48,"Infantería Estelar":42}. Identidades nombradas de toda unión: JEFE Charles Brixon (Comandante); MDO-CO William T. Riker (Vicealmirante); MDO-XO Data (Comandante). Verificar los tres nombres exactamente una vez, sin equiparar nombre a clave de identidad.
## B. Mapeo institucional y portal, no modificación del portal
Fuentes leídas en main: `Portal_Enterprise/web/assets/js/staff-data.mjs` blob f348d7c035246131c8fe36fdda89e44cf86c2ffb, `staff-model.mjs` 76e6614461ee090bb9e43b6d276c74568d933729, `Portal_Enterprise/docs/INTEGRACION_CSV_PLAZAS.md` fa6f180a2266957a0e1667810c249edc9145ce96.
| plaza_id | personId existente | Asignaciones/alias conservados | Rango real diseño | Rango mínimo/ref |
|---|---|---|---|---|
|MDO-CO|riker|cargo-capitan|Vicealmirante|Capitán (referencia ordinaria, excepción Riker)|
|MDO-XO|data|cargo-primer-oficial; alias-data|Comandante|Comandante|
|JEFE|brixon|JEFE; cargo-segundo-oficial|Comandante|Comandante|
Obligatorio antes de importar: vincular MDO-CO al personId riker y MDO-XO a data en las asignaciones/compatibilidad de IDs, conservar cargo-capitan/cargo-primer-oficial/alias-data y retratos/historial, no generar csv-MDO-CO/csv-MDO-XO. Modelo actual crea esos IDs genéricos si no encuentra asignación; NO se ha modificado ni ejecutado importación. Brixon conserva JEFE y cargo-segundo-oficial, sin segunda fila ni segundo expediente. Un cargo institucional es vista de la misma plaza/persona, no persona extra. Si jugador asume CO por nombramiento efectivo, misma plaza, Riker destino posterior legítimo; no duplicar titular. No imponer identidad real desde CSV, no nombres generados, no IDs runtime, no sobrescribir grado/historial/retrato. Preservar 553 IDs históricos y mapa de portal, ajustar manifiesto y pruebas sólo con orden separada. No fusionar.
## C. Grafo y organigrama
Grafo literal responsable_ref: 1222 referencias, 60 raíces, profundidad máxima 4; ninguna referencia inexistente ni ciclo. Las filas históricas se conservan idénticas incluso con responsable vacío. Equivalencia de vista orgánica para TODAS las raíces salvo MDO-CO, no cambios de CSV anterior ni asignación operativa por etiqueta:
| Clave o patrón | Destino de equivalencia | Alcance |
|---|---|---|
| BR-T1..6-01, BR-RM-Alpha/Beta/Gamma-1..3 | MDO-XO | 15 MANDO/RM |
| BR-T1..6-03, BR-RC-Alpha/Beta/Gamma-1..3 | MDO-JCV | 15 CONN/RC |
| BR-T1..6-04 | TAC-JEFE |6 Táctica |
| BR-T1..6-05 | COM-JEFE |6 Comunicaciones |
| BR-T1..6-06/07 | CIE-JEFE |12 Ciencias |
| ING-JEFE, MED-JEFE | MDO-CO |2 jefaturas de rama, XO coordinación ejecutiva no nueva subordinación |
| JEFE | MDO-CO |1 Seguridad y segundo oficial, origen protegido |
| DEF-MD-CO-1, INF-M-CO | MDO-CO |2 jefaturas especiales, mando directo CO efectivo |
59 equivalencias, 1281 referencias, raíz única MDO-CO, profundidad máxima 5; sin ciclos ni huérfanos. CIE-JEFE→MED-JEFE literal, GDO/TAC/COM jefes→ING-JEFE literal, CO→XO→JCV (aristas hijo a padre), 48 nuevos CV/PL subordinados a JCV, no subordinarlos a GDO. Jerarquía administrativa/institucional, no transferencia de autoridad de guardia, no alteración independencia clínica/judicial ni sucesión. MANDO efectivo, OPS segundo de guardia, Brixon segundo institucional condicionado y no puesto adicional. JCV no sucesor por rango. 
## D. Agenda reconstruida desde CSV
Parsear régimen, Turno n, franja y descanso_referencia: R 3×3 T=1+((6−(d−1) mod6+f) mod6), f0/1/2, A08–16/B16–24/G00–08 civil siguiente. SG fijo descansos L/M, X/J, V/S según fila y civil, no libre como reserva. Jefaturas Agenda propia fixture A L–V únicamente para contraste, no horario obligatorio. 42 R×21=882 jornadas/7056h,36 SG×30=1080/8640h,3 jefaturas×30=90/720h;2052/16416h. 126 celdas idénticas en total a MDO-05, histograma78×15/30×18/18×19 (incl jefaturas testigo); R descanso 24–72h, SG/jefes 16–64h incluida costura. Sin doble turno por plaza. MANDO/CONN cada3–4 con titular, CV5–6, PL4–5; no certificación física. 
## E. Pruebas y pendientes
PASS documental lectura, roundtrip, identidad por plaza, unión, grafos, rangos, regímenes y agenda, ninguna prueba runtime ni simulación efectiva. 44 oráculos MDO-05 NOT_RUN conservados y siguientes 20 para integración futura:
|1|81 plazas y 51 altas netas|NOT_RUN|
|2|30 BR/RM/RC idénticas|NOT_RUN|
|3|11 catálogos 1348−66=1282|NOT_RUN|
|4|10 fuentes previas intactas|NOT_RUN|
|5|18 campos y UTF-8|NOT_RUN|
|6|Riker único personId riker|NOT_RUN|
|7|Data único personId data y alias|NOT_RUN|
|8|Brixon único JEFE|NOT_RUN|
|9|sin csv-MDO-CO/XO duplicados|NOT_RUN|
|10|rango real y mínimo separados|NOT_RUN|
|11|historias/retratos existentes preservados|NOT_RUN|
|12|59 equivalencias sin ciclos|NOT_RUN|
|13|CO raíz institucional|NOT_RUN|
|14|CONN y CV/PL bajo JCV|NOT_RUN|
|15|no autoridad por CSV|NOT_RUN|
|16|turnos y Gamma civil|NOT_RUN|
|17|pausas/ausencias/retorno conservados|NOT_RUN|
|18|inventario operativo y medios no certificados|NOT_RUN|
|19|Core autoridad única HOST/UE proyección|NOT_RUN|
|20|ratificación independiente y auditoría global posterior|NOT_RUN|
No ocultar déficits MDO-05 ni convertir 1282 en máximo poblacional. Cierre documental sólo tras dictamen. Auditoría transversal S05 e integración portal por orden separada.
