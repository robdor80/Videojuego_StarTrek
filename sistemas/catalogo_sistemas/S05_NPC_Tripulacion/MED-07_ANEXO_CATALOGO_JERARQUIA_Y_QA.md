# MED-07 — Anexo: catálogo, jerarquía, calendario y QA
[Expediente](./MED-07_CONSOLIDACION_CIERRE_MEDICINA.md) | [CSV](./MED-07_CATALOGO_PLAZAS_MEDICINA.csv). UTF-8, cabecera exacta común18 campos; una fila por plaza. Campo rango_minimo_para_su_puesto separado de rango personal; nombres Por asignar, grado personal e historial vacíos. Etiquetas MED- prefijadas de estudio, no IDs runtime. Especialidades descriptivas sin credenciales inventadas. Régimen SG5×8 para45 y agenda propia para jefe; franja fija Alpha/Beta/Gamma o patrón flexible literal por día civil, turno/equipo_ref vacíos deliberadamente (no grupo rotatorio ni jefe inventado). El portal deberá interpretar los cuatro perfiles flexibles mediante equivalencia documentada, no como franja fija ni turno de puente; no se ha probado su importador. Los perfiles objetivo son descriptivos, no licencias. MC-A1 TC candidato interino, EN y DG responsables designados por competencia, no nueva jefatura. Todas las45 referencias directas a MED-JEFE; dependencia institucional externa al CO.
| Plaza | Rango mínimo | Servicio | Franja | Descanso | Origen | Responsable |
|---|---|---|---|---|---|---|
|MED-JEFE|Comandante|Jefatura|No fijada|No fijado|MED-01|Capitán efectivo (institucional)|
|MED-MC-A1|Teniente comandante|Medicina Clínica y Urgencias|Alpha|X/J|MED-02|MED-JEFE|
|MED-MC-A2|Teniente|Medicina Clínica y Urgencias|Alpha|V/S|MED-02|MED-JEFE|
|MED-MC-A3|Teniente|Medicina Clínica y Urgencias|Alpha|D/L|MED-02|MED-JEFE|
|MED-MC-A4|Teniente|Medicina Clínica y Urgencias|Alpha|M/X|MED-03|MED-JEFE|
|MED-MC-B1|Teniente|Medicina Clínica y Urgencias|Beta|V/S|MED-02|MED-JEFE|
|MED-MC-B2|Teniente|Medicina Clínica y Urgencias|Beta|D/L|MED-02|MED-JEFE|
|MED-MC-B3|Teniente|Medicina Clínica y Urgencias|Beta|M/X|MED-02|MED-JEFE|
|MED-MC-B4|Teniente|Medicina Clínica y Urgencias|Beta|J/V|MED-03|MED-JEFE|
|MED-MC-G1|Teniente|Medicina Clínica y Urgencias|Gamma|L/M|MED-02|MED-JEFE|
|MED-MC-G2|Teniente|Medicina Clínica y Urgencias|Gamma|X/J|MED-02|MED-JEFE|
|MED-MC-G3|Teniente|Medicina Clínica y Urgencias|Gamma|V/S|MED-02|MED-JEFE|
|MED-MC-G4|Teniente|Medicina Clínica y Urgencias|Gamma|D/L|MED-03|MED-JEFE|
|MED-MC-F1|Teniente|Medicina Clínica y Urgencias|G L / A M-X / B J-V|S/D|MED-03|MED-JEFE|
|MED-SM-1|Teniente|Medicina Clínica y Urgencias|Alpha|S/D|MED-04|MED-JEFE|
|MED-SM-2|Teniente|Medicina Clínica y Urgencias|Beta|L/M|MED-04|MED-JEFE|
|MED-EN-A1|Teniente|Enfermería y Cuidados|Alpha|L/M|MED-05|MED-JEFE|
|MED-EN-A2|Teniente júnior|Enfermería y Cuidados|Alpha|M/X|MED-05|MED-JEFE|
|MED-EN-A3|Teniente júnior|Enfermería y Cuidados|Alpha|X/J|MED-05|MED-JEFE|
|MED-EN-A4|Teniente júnior|Enfermería y Cuidados|Alpha|J/V|MED-05|MED-JEFE|
|MED-EN-A5|Teniente júnior|Enfermería y Cuidados|Alpha|S/D|MED-05|MED-JEFE|
|MED-EN-B1|Teniente|Enfermería y Cuidados|Beta|L/M|MED-05|MED-JEFE|
|MED-EN-B2|Teniente júnior|Enfermería y Cuidados|Beta|X/J|MED-05|MED-JEFE|
|MED-EN-B3|Teniente júnior|Enfermería y Cuidados|Beta|J/V|MED-05|MED-JEFE|
|MED-EN-B4|Teniente júnior|Enfermería y Cuidados|Beta|V/S|MED-05|MED-JEFE|
|MED-EN-B5|Teniente júnior|Enfermería y Cuidados|Beta|S/D|MED-05|MED-JEFE|
|MED-EN-G1|Teniente|Enfermería y Cuidados|Gamma|L/M|MED-05|MED-JEFE|
|MED-EN-G2|Teniente júnior|Enfermería y Cuidados|Gamma|M/X|MED-05|MED-JEFE|
|MED-EN-G3|Teniente júnior|Enfermería y Cuidados|Gamma|X/J|MED-05|MED-JEFE|
|MED-EN-G4|Teniente júnior|Enfermería y Cuidados|Gamma|V/S|MED-05|MED-JEFE|
|MED-EN-G5|Teniente júnior|Enfermería y Cuidados|Gamma|D/L|MED-05|MED-JEFE|
|MED-EN-F1|Teniente júnior|Enfermería y Cuidados|G L / A M-X / B J-V|S/D|MED-05|MED-JEFE|
|MED-EN-F2|Teniente júnior|Enfermería y Cuidados|G M-X / A J / B V-S|D/L|MED-05|MED-JEFE|
|MED-DG-A1|Teniente júnior|Diagnóstico y Apoyo Clínico|Alpha|X/J|MED-05|MED-JEFE|
|MED-DG-A2|Alférez|Diagnóstico y Apoyo Clínico|Alpha|V/S|MED-05|MED-JEFE|
|MED-DG-A3|Alférez|Diagnóstico y Apoyo Clínico|Alpha|D/L|MED-05|MED-JEFE|
|MED-DG-A4|Alférez|Diagnóstico y Apoyo Clínico|Alpha|M/X|MED-06|MED-JEFE|
|MED-DG-B1|Teniente júnior|Diagnóstico y Apoyo Clínico|Beta|V/S|MED-05|MED-JEFE|
|MED-DG-B2|Alférez|Diagnóstico y Apoyo Clínico|Beta|D/L|MED-05|MED-JEFE|
|MED-DG-B3|Alférez|Diagnóstico y Apoyo Clínico|Beta|M/X|MED-05|MED-JEFE|
|MED-DG-B4|Alférez|Diagnóstico y Apoyo Clínico|Beta|J/V|MED-06|MED-JEFE|
|MED-DG-G1|Teniente júnior|Diagnóstico y Apoyo Clínico|Gamma|L/M|MED-05|MED-JEFE|
|MED-DG-G2|Alférez|Diagnóstico y Apoyo Clínico|Gamma|X/J|MED-05|MED-JEFE|
|MED-DG-G3|Alférez|Diagnóstico y Apoyo Clínico|Gamma|V/S|MED-05|MED-JEFE|
|MED-DG-G4|Alférez|Diagnóstico y Apoyo Clínico|Gamma|D/L|MED-06|MED-JEFE|
|MED-DG-F1|Alférez|Diagnóstico y Apoyo Clínico|G L / A M-X / B J-V|S/D|MED-06|MED-JEFE|
## Censo y referencias
| Archivo histórico | Blob base | Filas | Tratamiento |
|---|---|---:|---|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|0c0f4ccdbbcf9ba5b94c5a92a9fb06b2afbaa16b|66|Intacto|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|c603f5b609e0278fa74cad240bc90143906866a1|348|Intacto|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|24f128c3359c77cb19b6cb942e0e00324b66ad8c|151|Intacto|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|e119835b9b3c3b294d2227a2083bbe3267f87ac3|484|Intacto|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|bb43cd7a380816568188ee9a463a6c12f54be65a|22|Intacto|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|f99f449363b6d8a7117902b413c4c2bc36707e89|9|Intacto|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|0a66b1a5dc8159c00bb8cb3825c2c712ebd76e04|48|Intacto|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|7cb8df3ea38c2622cf00004909ff1d953804bdc5|42|Intacto|
|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv|5c219571cc3ad33fb06011ba1e53bafb51376432|51|Sólo CIE-JEFE.responsable_ref|
Nueva unión1267−36=1231,1141 ordinarias+90 PED;36 BR exactos en dos catálogos, sin otros duplicados ni conflictos; MED46 disjuntas de1185 anteriores. Referencias explícitas1172, raíces59. Base1126/59; +45 MED subordinados, +1 CIE-JEFE, +1 raíz MED-JEFE y −1 raíz CIE-JEFE. Grafo completo acíclico y sin huérfanos. CIE-JEFE único campo14 (responsable_ref) de vacío→MED-JEFE; resto de línea y todas otras filas preservadas, cabeceras idénticas. 12 BR-Tn-06/07 equivalencia vista CIE-JEFE; preservada adscripción/servicio y las equivalencias de otros catálogos, no introducir nuevos enlaces a personas ficticias.
## Calendario exportado
D1 lunes08, A08–16/B16–00/G00–08 civil siguiente. Celdas MC/EN/DG/SM, índices de cada familia y franja; F1/F2 son flex únicos por familia. Jefe agenda propia testigo A L–V, no franja asignada.
| Día | Alfa | Beta | Gamma |
|---:|---|---|---|
|1|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|2|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|3|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|4|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|5|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|6|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|7|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
|8|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|9|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|10|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|11|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|12|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|13|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|14|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
|15|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|16|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|17|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|18|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|19|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|20|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|21|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
|22|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|23|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|24|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|25|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|26|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|27|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|28|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
|29|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|30|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|31|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|32|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|33|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|34|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|35|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
|36|1,2,4/2,3,4,5/1,2,4/SM-1|1,3,4/2,3,4,5/1,3,4/—|2,3,4/3,4,5,F2/2,3,4/—|
|37|1,2,3,F1/3,4,5,F1/1,2,3,F1/SM-1|1,2,4/2,3,4,5/1,2,4/—|1,3,4/1,4,5,F2/1,3,4/—|
|38|2,3,F1/1,4,5,F1/2,3,F1/SM-1|1,2,4/1,3,4,5/1,2,4/SM-2|1,3,4/1,2,4,5/1,3,4/—|
|39|2,3,4/1,2,5,F2/2,3,4/SM-1|1,2,3,F1/1,4,5,F1/1,2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|40|1,3,4/1,2,3,5/1,3,4/SM-1|2,3,F1/1,2,5,F1,F2/2,3,F1/SM-2|1,2,4/1,2,3,5/1,2,4/—|
|41|1,3,4/1,2,3,4/1,3,4/—|2,3,4/1,2,3,F2/2,3,4/SM-2|1,2,3/1,2,3,4/1,2,3/—|
|42|1,2,4/1,2,3,4/1,2,4/—|1,3,4/1,2,3,4/1,3,4/SM-2|2,3,F1/2,3,4,F1/2,3,F1/—|
JS reconstruyó desde las filas exportadas las126 celdas, comparación exacta MED-06,46 agendas de30 jornadas y1380 jornadas/11040h, descanso nominal16h mínimo, máximo64h fijos/48h flex. Combinaciones3/4/3=108,4/4/4=12,3/5/3=6. No horarios nuevos. Perfil flexible literal: MC-F1/EN-F1/DG-F1 G lunes civil, A martes-miércoles, B jueves-viernes, S/D libres; EN-F2 G martes-miércoles, A jueves, B viernes-sábado, D/L libres. SM-1 A L–V, SM-2 B X–D. Importación portal posterior: interpretar estas referencias sin inventar fecha de inicio real, respetar descanso y no sobrescribir identidades.
## 30 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|46 filas y18 campos, cabecera común, UTF-8.|
|02|46 claves nuevas disjuntas de1185, sin duplicados locales.|
|03|1267−36=1231 únicas,1141 ordinarias+90 PED.|
|04|36 BR coincidencias exactas, ningún conflicto.|
|05|Ocho CSV anteriores intactos.|
|06|Ciencia sólo responsable_ref de CIE-JEFE,51 plazas intactas.|
|07|MED-JEFE una persona dos funciones, C exacto, vínculo CO.|
|08|CIE-JEFE referencia MED-JEFE,45 MED subordinadas.|
|09|1172 referencias/59 raíces, sin ciclos/huérfanos.|
|10|12 BR equivalencia vista, no duplicación.|
|11|1 C/1 TC/17 T/17 TJ/10 A mínimos.|
|12|14 médicos,2 SM,17 EN,13 DG, sin jefe adicional.|
|13|Nombres Por asignar, rango personal e historial vacíos.|
|14|Preservar datos e IDs web confirmados por conciliación.|
|15|46 agendas/1380 jornadas/11040h,126 celdas exactas.|
|16|Flex día civil y descansos16/48/64 nominales.|
|17|Jefe agenda propia, no turno fijo.|
|18|Cinco PED no duplicados ni reserva gratuita.|
|19|Competencia, grado, autorización y disponibilidad distintos.|
|20|Tras baja mínimos2/3/2 nominales, no garantía clínica.|
|21|Déficits EN y punta conservados, no ocultar.|
|22|Fronteras y recursos no gratuitos, sin aforo.|
|23|Expedición sin excedente conjunto, replanificar.|
|24|46 ventanas de formación, no ejecución ni habilitación.|
|25|Privacidad y atención psicológica no24h.|
|26|Instalaciones funcionales6+2+2, no doble contar.|
|27|Core único, HOST/UE proyección y permisos.|
|28|Sin nuevo contrato, API, motor o identidad runtime.|
|29|Importador portal pendiente, no sobrescribir datos.|
|30|Control Maestro ratifica, DC-01 sólo orden posterior.|
Ejecución documental: lectura de los nueve catálogos, CSV generado y releído, unión, grafo, identidad, comparación campo por campo de Ciencia y calendario. Oráculos técnicos futuros no ejecutados; no prueba de portal, suficiencia efectiva, credenciales, geometría, medios o integración.
