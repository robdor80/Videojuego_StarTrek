# AG-02 — Validación, procedencia y equivalencias del catálogo general
[Expediente](./S05_AG-02_CONSOLIDACION_GENERAL_CIERRE_DOCUMENTAL.md) · [CSV derivado](./exportaciones/S05_CATALOGO_GENERAL_PLAZAS.csv). Fuente congelada `457702e38e0ee02481f347608932b4a5e4734370`. Reproducción documental, no nuevo código ni contrato.
## 1. Entradas y regla determinista
| Fuente (directorio S05) | Filas datos | Blob Git |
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
Leer UTF-8, cabecera literal común de18 campos, quitar sólo terminador de archivo, separar líneas CRLF/LF, parser de campos entrecomillados con escape doble (roundtrip literal; sin saltos embebidos en fuentes verificadas). Recorrer archivos en orden tabla, identificar plaza_id (no nombre/posición), exigir unicidad local y, si repetida, igualdad de los18 campos y línea literal. Ante divergencia detener, no escoger arbitrariamente. Ordenar claves ASCII ascendente (comparación lexicográfica por código de carácter, no locale); exportar cabecera común y línea original por clave, LF y LF final, UTF-8 sin BOM. 1348 entradas/66 repeticiones exactas/1282 salidas; cada compartida aparece exactamente dos veces. El derivado es una vista y no duodécima entrada, nunca sumar a los once. La procedencia de cualquier fila se recupera mediante plaza_id en fuentes fijadas arriba; índice de las 66 compartidas abajo (número de fila de datos, sin cabecera; primera fuente canónica sólo para reproducir, ambas iguales). No editar derivado a mano; cualquier variación ratificada de fuente requiere regenerar y verificar. 
| Clave compartida | Fuente 1 (fila) | Fuente 2 (fila) |
|---|---|---|
|BR-RC-Alpha-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 52|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 16|
|BR-RC-Alpha-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 53|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 17|
|BR-RC-Alpha-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 54|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 18|
|BR-RC-Beta-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 58|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 22|
|BR-RC-Beta-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 59|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 23|
|BR-RC-Beta-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 60|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 24|
|BR-RC-Gamma-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 64|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 28|
|BR-RC-Gamma-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 65|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 29|
|BR-RC-Gamma-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 66|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 30|
|BR-RM-Alpha-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 49|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 13|
|BR-RM-Alpha-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 50|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 14|
|BR-RM-Alpha-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 51|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 15|
|BR-RM-Beta-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 55|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 19|
|BR-RM-Beta-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 56|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 20|
|BR-RM-Beta-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 57|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 21|
|BR-RM-Gamma-1|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 61|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 25|
|BR-RM-Gamma-2|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 62|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 26|
|BR-RM-Gamma-3|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 63|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 27|
|BR-T1-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 1|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 1|
|BR-T1-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 2|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 1|
|BR-T1-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 3|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 2|
|BR-T1-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 4|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 1|
|BR-T1-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 5|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 1|
|BR-T1-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 6|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 1|
|BR-T1-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 7|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 2|
|BR-T1-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 8|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 1|
|BR-T2-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 9|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 3|
|BR-T2-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 10|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 2|
|BR-T2-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 11|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 4|
|BR-T2-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 12|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 2|
|BR-T2-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 13|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 2|
|BR-T2-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 14|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 3|
|BR-T2-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 15|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 4|
|BR-T2-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 16|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 2|
|BR-T3-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 17|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 5|
|BR-T3-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 18|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 3|
|BR-T3-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 19|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 6|
|BR-T3-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 20|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 3|
|BR-T3-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 21|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 3|
|BR-T3-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 22|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 5|
|BR-T3-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 23|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 6|
|BR-T3-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 24|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 3|
|BR-T4-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 25|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 7|
|BR-T4-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 26|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 4|
|BR-T4-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 27|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 8|
|BR-T4-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 28|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 4|
|BR-T4-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 29|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 4|
|BR-T4-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 30|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 7|
|BR-T4-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 31|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 8|
|BR-T4-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 32|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 4|
|BR-T5-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 33|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 9|
|BR-T5-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 34|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 5|
|BR-T5-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 35|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 10|
|BR-T5-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 36|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 5|
|BR-T5-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 37|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 5|
|BR-T5-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 38|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 9|
|BR-T5-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 39|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 10|
|BR-T5-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 40|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 5|
|BR-T6-01|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 41|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 11|
|BR-T6-02|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 42|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv · 6|
|BR-T6-03|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 43|MDO-06_CATALOGO_PLAZAS_MANDO.csv · 12|
|BR-T6-04|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 44|TAC-07_CATALOGO_PLAZAS_TACTICA.csv · 6|
|BR-T6-05|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 45|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv · 6|
|BR-T6-06|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 46|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 11|
|BR-T6-07|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 47|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv · 12|
|BR-T6-08|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv · 48|ING_CATALOGO_PLAZAS_INGENIERIA.csv · 6|
## 2. Validación independiente ejecutada
Relectura de11 blobs idénticos, conteo de cabeceras/filas y parseo18 campos, roundtrip literal, unicidad local/global, conflictos=0, 66 coincidencias exactas, comprobación línea por línea del derivado generado. División {"Operaciones":1014,"Mando":81,"Ciencias":97,"Defiant":48,"Infantería Estelar":42}; departamentos {"SEG":484,"MDO":81,"GDO":151,"TAC":22,"COM":9,"CIE":51,"ING":348,"DEF":48,"INF":42,"MED":46}; mínimos/referencias {"Teniente júnior":394,"Teniente":324,"Teniente comandante":63,"Alférez":493,"Comandante":7,"Capitán":1}; regímenes {"Servicio General 5×8":589,"Rotatorio 3×3":576,"Agenda propia":22,"Servicio General 5×8 flexible":2,"SG y misión según agenda":57,"SG y guardia de misión variable":24,"Agenda propia y misión":4,"SG y seguimiento de misión variable en Enterprise":4,"Agenda propia en Enterprise":1,"SG 5×8 flexible":3}. Nombres confirmados JEFE: Charles Brixon / Comandante; MDO-CO: William T. Riker / Vicealmirante; MDO-XO: Data / Comandante; 1279 sin nombre confirmado, rango real vacío, conservar historial de fuentes y datos web existentes. Reproducción desde las filas del derivado de1192 agendas ordinarias,30.576 jornadas/244.608h,126 celdas,212–277 programados, descanso cíclico mínimo24h R/16h resto. Regímenes flexibles COM operativo, ING AY referencia y MED civil; jefes fixture A L–V. PED no recreado, preservar agenda ratificada PED-03. No certifica ejecución.
## 3. Jerarquía y equivalencias
Grafo literal 1222 enlaces/60 raíces, profundidad4; grafo con59 equivalencias 1281 enlaces, raíz MDO-CO, profundidad5; sin ciclos ni huérfanos. No rellenar responsable_ref histórico para no falsear fuente. Equivalencias de vista, no competencias de guardia.
| Plaza | Responsable de vista |
|---|---|
|BR-RC-Alpha-1|MDO-JCV|
|BR-RC-Alpha-2|MDO-JCV|
|BR-RC-Alpha-3|MDO-JCV|
|BR-RC-Beta-1|MDO-JCV|
|BR-RC-Beta-2|MDO-JCV|
|BR-RC-Beta-3|MDO-JCV|
|BR-RC-Gamma-1|MDO-JCV|
|BR-RC-Gamma-2|MDO-JCV|
|BR-RC-Gamma-3|MDO-JCV|
|BR-RM-Alpha-1|MDO-XO|
|BR-RM-Alpha-2|MDO-XO|
|BR-RM-Alpha-3|MDO-XO|
|BR-RM-Beta-1|MDO-XO|
|BR-RM-Beta-2|MDO-XO|
|BR-RM-Beta-3|MDO-XO|
|BR-RM-Gamma-1|MDO-XO|
|BR-RM-Gamma-2|MDO-XO|
|BR-RM-Gamma-3|MDO-XO|
|BR-T1-01|MDO-XO|
|BR-T1-03|MDO-JCV|
|BR-T1-04|TAC-JEFE|
|BR-T1-05|COM-JEFE|
|BR-T1-06|CIE-JEFE|
|BR-T1-07|CIE-JEFE|
|BR-T2-01|MDO-XO|
|BR-T2-03|MDO-JCV|
|BR-T2-04|TAC-JEFE|
|BR-T2-05|COM-JEFE|
|BR-T2-06|CIE-JEFE|
|BR-T2-07|CIE-JEFE|
|BR-T3-01|MDO-XO|
|BR-T3-03|MDO-JCV|
|BR-T3-04|TAC-JEFE|
|BR-T3-05|COM-JEFE|
|BR-T3-06|CIE-JEFE|
|BR-T3-07|CIE-JEFE|
|BR-T4-01|MDO-XO|
|BR-T4-03|MDO-JCV|
|BR-T4-04|TAC-JEFE|
|BR-T4-05|COM-JEFE|
|BR-T4-06|CIE-JEFE|
|BR-T4-07|CIE-JEFE|
|BR-T5-01|MDO-XO|
|BR-T5-03|MDO-JCV|
|BR-T5-04|TAC-JEFE|
|BR-T5-05|COM-JEFE|
|BR-T5-06|CIE-JEFE|
|BR-T5-07|CIE-JEFE|
|BR-T6-01|MDO-XO|
|BR-T6-03|MDO-JCV|
|BR-T6-04|TAC-JEFE|
|BR-T6-05|COM-JEFE|
|BR-T6-06|CIE-JEFE|
|BR-T6-07|CIE-JEFE|
|DEF-MD-CO-1|MDO-CO|
|INF-M-CO|MDO-CO|
|ING-JEFE|MDO-CO|
|JEFE|MDO-CO|
|MED-JEFE|MDO-CO|
CO sobre ramas; Data XO dirige Mando; JCV dirige CONN/RC/CV/PL. Brixon vínculo institucional CO, adscripción Seguridad/Operaciones intacta, no autoridad automática ni doble plaza. Defiant/INF mando directo CO efectivo. Jefes ramas preservan autoridad profesional, incluida independencia clínica y judicial. CIE-JEFE bajo MED-JEFE. 
| Plaza | Identidad web existente | Vistas/alias preservados |
|---|---|---|
| MDO-CO | riker | cargo-capitan |
| MDO-XO | data | cargo-primer-oficial; alias-data |
| JEFE | brixon | JEFE; cargo-segundo-oficial |
No crear csv-MDO-CO/XO; importador actual necesita mapeo previo (MDO-06). Preservar 553 IDs históricos, retratos, nombres, grados e historial confirmados. Plaza no persona; relevo del jugador misma plaza CO y Riker conserva identidad. No importación ni cambio de portal. 
## 4. Aceptación documental
PASS controles anteriores en generación; relectura de archivo publicado y once blobs obligatoria antes de solicitar DOT. CI propia de #288 no valida CSV ni funcionalidad. Revisión externa y ratificación pendientes.
