# CIE-07 — Anexo: validación del catálogo, jerarquía, calendario y QA

[Expediente](./CIE-07_CONSOLIDACION_CIERRE_CIENCIA.md) | [CSV](./CIE-07_CATALOGO_PLAZAS_CIENCIA.csv) | Base `f35f7778b0b9fd43f11fd9c46feda3eb8493b337`.

## 1. Esquema y conciliación independiente
CSV UTF-8, cabecera exacta común18 campos: `plaza_id`, `nombre`, `rango`, `rango_minimo_para_su_puesto`, `division`, `departamento`, `servicio`, `puesto`, `especialidad`, `regimen`, `turno`, `franja`, `equipo_ref`, `responsable_ref`, `perfil_objetivo`, `descanso_referencia`, `bloque_origen`, `historial`. 51 filas de datos, 18 campos cada una, claves locales únicas, 39 altas netas de exportación (no nuevas decisiones de plantilla). Los 12 BR se extrajeron como líneas literales de Puente, sin reconstrucción de sus campos. 51 nombres Por asignar, rango personal e historial vacíos. No sobrescribir nombres, rangos, retratos o expedientes confirmados en web; conciliar por plaza_id/equivalencia existente. Perfil objetivo descriptivo (chief_science_officer existente), no habilitación; equipo_ref de especialistas agrupa equipo, no persona/supervisor, las etiquetas CIE- prefijadas son exportación de las etiquetas documentales CIE-01/02/03/06, no IDs runtime. RS/RCI franja fija, descanso civil L/M X/J V/S; Gamma corresponde al día civil siguiente. Especialistas descansos S/D (trabajan L–V), L/M (trabajan X–D). Jefe sin franja ni descanso fijado; A L–V sólo fixture.
| Catálogo | Filas | Repetidas exactas al unir |
|---|---:|---:|
|[CSV](./PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv) — PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|66|0|
|[CSV](./ING_CATALOGO_PLAZAS_INGENIERIA.csv) — ING_CATALOGO_PLAZAS_INGENIERIA.csv|348|6|
|[CSV](./GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv) — GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|151|6|
|[CSV](./SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv) — SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|484|0|
|[CSV](./TAC-07_CATALOGO_PLAZAS_TACTICA.csv) — TAC-07_CATALOGO_PLAZAS_TACTICA.csv|22|6|
|[CSV](./COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv) — COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|9|6|
|[CSV](./PED-03_CATALOGO_PLAZAS_DEFIANT.csv) — PED-03_CATALOGO_PLAZAS_DEFIANT.csv|48|0|
|[CSV](./PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv) — PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|42|0|
|[CSV](./CIE-07_CATALOGO_PLAZAS_CIENCIA.csv) — CIE-07_CATALOGO_PLAZAS_CIENCIA.csv|51|12|
| Total |1221|36|

1185 claves únicas; 1095 ordinarias y90 especiales; 12 BR Ciencia ya en Puente, seis ING-ID ya en Ingeniería. 36 claves repetidas únicamente BR-T1..6-02/04/05/06/07/08, exactamente dos filas por clave; sin otro duplicado ni conflicto. Ocho blobs fuente verificados por SHA de fetch, no editados:
| Archivo | Blob original |
|---|---|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|0c0f4ccdbbcf9ba5b94c5a92a9fb06b2afbaa16b|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|c603f5b609e0278fa74cad240bc90143906866a1|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|24f128c3359c77cb19b6cb942e0e00324b66ad8c|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|e119835b9b3c3b294d2227a2083bbe3267f87ac3|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|bb43cd7a380816568188ee9a463a6c12f54be65a|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|f99f449363b6d8a7117902b413c4c2bc36707e89|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|0a66b1a5dc8159c00bb8cb3825c2c712ebd76e04|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|7cb8df3ea38c2622cf00004909ff1d953804bdc5|

## 2. Perfil y horarios de exportación
| Plaza | Mínimo | Servicio | Especialidad | Franja | Descanso | Responsable explícito |
|---|---|---|---|---|---|---|
|CIE-JEFE|Comandante|Jefatura|—|Agenda propia|No fijado|Institucional pendiente MED|
|CIE-RS-A1|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Alpha|L/M|CIE-JEFE|
|CIE-RS-A2|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Alpha|X/J|CIE-JEFE|
|CIE-RS-A3|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Alpha|V/S|CIE-JEFE|
|CIE-RS-B1|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Beta|L/M|CIE-JEFE|
|CIE-RS-B2|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Beta|X/J|CIE-JEFE|
|CIE-RS-B3|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Beta|V/S|CIE-JEFE|
|CIE-RS-G1|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Gamma|L/M|CIE-JEFE|
|CIE-RS-G2|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Gamma|X/J|CIE-JEFE|
|CIE-RS-G3|Alférez|Sensores y Apoyo Científico Operativo|Sensores e instrumentación|Gamma|V/S|CIE-JEFE|
|CIE-RCI-A1|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Alpha|L/M|CIE-JEFE|
|CIE-RCI-A2|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Alpha|X/J|CIE-JEFE|
|CIE-RCI-A3|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Alpha|V/S|CIE-JEFE|
|CIE-RCI-B1|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Beta|L/M|CIE-JEFE|
|CIE-RCI-B2|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Beta|X/J|CIE-JEFE|
|CIE-RCI-B3|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Beta|V/S|CIE-JEFE|
|CIE-RCI-G1|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Gamma|L/M|CIE-JEFE|
|CIE-RCI-G2|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Gamma|X/J|CIE-JEFE|
|CIE-RCI-G3|Teniente|Sensores y Apoyo Científico Operativo|Análisis científico operativo|Gamma|V/S|CIE-JEFE|
|CIE-AST-1|Teniente|Exploración y Cartografía|Astrometría y cartografía de sistemas|Beta|S/D|CIE-JEFE|
|CIE-AST-2|Teniente júnior|Exploración y Cartografía|Astronomía observacional y mapas estelares|Alpha|L/M|CIE-JEFE|
|CIE-AST-3|Teniente júnior|Exploración y Cartografía|Dinámica orbital y análisis espacial|Alpha|S/D|CIE-JEFE|
|CIE-AST-4|Alférez|Exploración y Cartografía|Reducción de datos cartográficos|Beta|L/M|CIE-JEFE|
|CIE-PLA-1|Teniente|Exploración y Cartografía|Planetología y evaluación de entornos|Alpha|L/M|CIE-JEFE|
|CIE-PLA-2|Teniente júnior|Exploración y Cartografía|Geología y geomorfología planetaria|Alpha|S/D|CIE-JEFE|
|CIE-PLA-3|Teniente júnior|Exploración y Cartografía|Atmósferas, clima y habitabilidad|Beta|S/D|CIE-JEFE|
|CIE-PLA-4|Alférez|Exploración y Cartografía|Geociencias, reconocimiento y muestras|Beta|L/M|CIE-JEFE|
|CIE-FIS-1|Teniente|Investigación y Laboratorios|Física de campos y subespacio|Alpha|S/D|CIE-JEFE|
|CIE-FIS-2|Teniente júnior|Investigación y Laboratorios|Astrofísica de fenómenos y radiación|Alpha|L/M|CIE-JEFE|
|CIE-FIS-3|Teniente júnior|Investigación y Laboratorios|Física aplicada y análisis de señales anómalas|Beta|S/D|CIE-JEFE|
|CIE-FIS-4|Alférez|Investigación y Laboratorios|Instrumentación y experimentación física|Beta|L/M|CIE-JEFE|
|CIE-BIO-1|Teniente|Investigación y Laboratorios|Exobiología y evaluación de vida|Beta|L/M|CIE-JEFE|
|CIE-BIO-2|Teniente júnior|Investigación y Laboratorios|Ecología y biología comparada|Alpha|L/M|CIE-JEFE|
|CIE-BIO-3|Teniente júnior|Investigación y Laboratorios|Bioquímica y microbiología no clínica|Beta|S/D|CIE-JEFE|
|CIE-BIO-4|Alférez|Investigación y Laboratorios|Análisis de muestras biológicas|Alpha|S/D|CIE-JEFE|
|CIE-MAT-1|Teniente|Investigación y Laboratorios|Ciencia de materiales y caracterización|Alpha|S/D|CIE-JEFE|
|CIE-MAT-2|Teniente júnior|Investigación y Laboratorios|Química analítica y composición|Alpha|L/M|CIE-JEFE|
|CIE-MAT-3|Teniente júnior|Investigación y Laboratorios|Materiales no biológicos y propiedades|Beta|S/D|CIE-JEFE|
|CIE-MAT-4|Alférez|Investigación y Laboratorios|Preparación y análisis de muestras|Beta|L/M|CIE-JEFE|

CIE-06 permuta sólo horarios AST-1↔3, PLA-1↔2, BIO-1↔4. Resto intacto. Reconstrucción JS del CSV leído: cada día D1–42, cada franja, titulares por ciclo T1..6, SG por descanso civil, jefe agenda testigo; contrastadas126 celdas del anexo CIE-06 sin discrepancia (turno, índices RS/RCI, especialistas, T). 51 agendas,12×21 y39×30=1422 jornadas,11376h, mínimo descanso cíclico R24h/SG16h, 84/84 A/B con T especialista. No fijar agenda jefe a partir del testigo, ni dos calendarios a la vez. No certificar disponibilidad real. 
## 3. Jerarquía explícita y equivalencias
Union parseada:1126 referencias responsable_ref no vacías,59 raíces, todas las referencias resueltas y recorrido de cadenas sin ciclos. Antes1088/58, +38/+1. Jefe Científico CIE-JEFE raíz temporal por dependencia futura, no huérfano. No autorizar mando ni interinidad por campo CSV.
| Claves | Equivalencia para vista |
|---|---|
| BR-T1..6-06 y BR-T1..6-07 | departamento histórico Ciencias → Ciencia; servicio Puente de mando preservado; adscripción funcional Sensores y Apoyo Científico Operativo; jefe orgánico CIE-JEFE |
| CIE-JEFE | Jefe de Medicina y de Rama Ciencias (cargo institucional aún no exportado, chief_medical_officer), a su vez Capitán efectivo; pendiente MED-07 |
| CIE-RS-A/B/G1..3, CIE-RCI-A/B/G1..3 | CIE-JEFE, coordinación funcional por asignación efectiva |
| CIE-AST/PLA/FIS/BIO/MAT-1..4 | CIE-JEFE, equipo y responsable funcional no equivalen a nueva plaza |

Validación de grafo con12 equivalencias Ciencia +12 TAC/COM previas, sin ciclo ni referencia no resuelta; vínculo institucional a futuro cargo no se codifica como ID inventado. Raíces históricas y vínculos externos PED conservados, no cambiar otras áreas. El portal debe deduplicar por plaza_id, conservar adscripción y vista transversal Puente, preservar nombres/rangos/historial/retratos existentes, no reemplazar por Por asignar. No publicar ID interno visible. No se ha tocado portal. MED-07 debe resolver vínculo jefe dual sin doble cuenta y comprobar jerarquía, previa ratificación.
## 4. QA futuro — 24 oráculos NOT_RUN
| Caso | Criterio |
|---|---|
|01|51 filas/18 campos/UTF-8,39 claves nuevas y12 BR literales.|
|02|Unión1221−36=1185,1095 ordinarias+90 especiales.|
|03|Ocho CSV y sus blobs previos intactos.|
|04|36 duplicadas exactas sólo BR previstos; ninguna ficha duplicada.|
|05|Mínimos 1 C exacto/20 T/10 TJ/20 A, no grado real inventado.|
|06|12 R,38 SG,1 agenda propia; horarios optimizados CIE-06.|
|07|42d/51 agendas/1422 jornadas/11376h, descanso nominal24/16h.|
|08|84/84 A/B T especialista programado, sin universalidad.|
|09|1126 refs/59 raíces, no huérfanos/ciclos.|
|10|CIE-JEFE vínculo institucional pendiente MED, no plaza médica ficticia.|
|11|BR responsable vacío literal y equivalencia orgánica sin cambiar identidad.|
|12|Ciencias→Ciencia sólo departamento en vista orgánica.|
|13|Dos comandantes, jefe médico dual, no tercero/Consejería.|
|14|No sobrescribir personas, nombres, grado e historial web.|
|15|RS/RCI competencia real, relevo pleno distinto de breve.|
|16|Especialistas y coordinación sin plazas de jefe por equipo.|
|17|I+D transversal, seis ING ya contabilizados, sin motor paralelo.|
|18|Doble autorización y astillero, no mejora automática.|
|19|Medios hipotéticos, F propuesta, azul/protección, no aforo.|
|20|Formación y vida cotidiana con origen protegido, no libres llamados.|
|21|Déficits CIE-06 explícitos, no N-1/N-2 ni suficiencia efectiva.|
|22|Core autoritativo/HOST/UE proyección, sin integración certificada.|
|23|Portal separado sólo orden expresa, conservar datos.|
|24|Ratificación independiente de cierre; MED-01 sólo autorización posterior.|
Validación de CSV/calendario/grafo ejecutada; oráculos runtime NO ejecutados. No certificar medios, competencia, suficiencia operativa, representación, integración o rendimiento.

### Resolución controlada del vínculo institucional — MED-07 (15/12/2026)
Conforme [acta MED-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725351272) y autorización MED-07, la referencia pendiente se materializa en [CSV Ciencia](./CIE-07_CATALOGO_PLAZAS_CIENCIA.csv): únicamente `CIE-JEFE.responsable_ref` pasa de vacío a `MED-JEFE`, plaza real de exportación en [CSV Medicina](./MED-07_CATALOGO_PLAZAS_MEDICINA.csv). Una persona comandante Jefe Médico y Jefe Rama, subordinada institucionalmente al Capitán efectivo; no tercera jefatura. Comparación campo a campo: un cambio de una celda, otras50 filas y12 BR exactas, mismos51 IDs, rango, horario y datos personales, sin otras modificaciones de Ciencia. El blob anterior `5c219571cc3ad33fb06011ba1e53bafb51376432` se conserva en historial. Equivalencia BR-Tn-06/07→CIE-JEFE de vista orgánica y departamento histórico Ciencias→Ciencia intacta. 1172 refs/59 raíces en unión1231, sin ciclos/huérfanos; [anexo MED-07](./MED-07_ANEXO_CATALOGO_JERARQUIA_Y_QA.md). No reapertura de Ciencia ni cambio de suficiencia, no importación portal. Dictamen MED-07 pendiente.
