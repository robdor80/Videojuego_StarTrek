# DC-01 — Anexo B: interfaces, riesgos y QA
[Expediente](./DC-01_AUDITORIA_TRANSVERSAL_CIERRE_RAMA_CIENCIAS.md) | [Censo y agendas](./DC-01_ANEXO_CENSO_AGENDAS_CONCURRENCIA.md). Diseño de RPG, no implementación.
## 1. Contrastes de interdependencia y propiedad de información
| Caso | Responsabilidad primaria | Colaboración y límites |
|---|---|---|
| Anomalía biológica y posible afectación de tripulación | Ciencia observa fenómeno; Medicina atiende caso | CIE obtiene muestra autorizada y evidencia no clínica, DG prueba clínica según indicación, médico interpreta/actúa, no diagnóstico por Ciencia; SEG acceso legal, ING/GDO medios |
| Incidente radiológico/ambiental ficticio | Ciencia caracteriza riesgo conocido; Medicina aptitud y salud | MANDO decide operación, ING controla medios técnicos, SEG protección; evidencia y permiso por receptor, no exposición universal automática |
| Lesión en expedición | Medicina profesional competente y autoridad de misión | Ciencia mantiene objetivo y datos de entorno, CONN transporte/entrega, PED sólo apoyo legítimo origen protegido, no médico en dos sitios |
| Investigación de muestra clínica | Médico/autoridad legítima controla acceso y finalidad | CIE sólo muestra/datos autorizados, custodia y compatibilidad, no historial psicológico ni memoria completa |
| Equipo científico y clínico compiten por instrumento compatible | Autoridades de dominio priorizan necesidad y elevan conflicto | Reserva exclusiva real en Core, urgencia legítima y trabajos no interrumpibles, no doble contar equipo ni crear recurso; ING mantiene y GDO suministra |
| Investigación produce propuesta tecnológica | Ciencia evidencia y revisión, Ingeniería viabilidad | Flota y CO autorizan conforme B06, astillero y ensayo, no mejora directa ni cura por investigación |
| Incapacidad de un jefe | Continuidad por autoridad e interino acreditado | No confundir dirección orgánica, autoridad clínica/científica, mando de nave, permiso y competencia |
| Informe al capitán | Informe funcional pertinente por autoridad | Aptitud/restricción/alerta, no historial íntegro o dato científico no recibido; IA sólo proyección permitida |
## 2. Recursos funcionales separados, no geometría
CIE-05 conserva sala ciencia J (4 posiciones análisis hipotéticas), tres zonas especialistas A (2 posiciones cada una), cartografía integrada, recepción/custodia y banco técnico ING compartido según permiso. MED-05 enfermería J 6 ordinarias+2 críticas+2 aislables, dos consultas generales y una privada, intervención única y zona DG dos posiciones. No equivalencia de 4+6 científicos con 10 biocamas; consulta, banco, cama y persona no intercambiables. Posible compartir instrumento compatible sólo con reserva, seguridad, custodia, disponibilidad y tiempo de entrega. No duplicar clínica PED, laboratorio, mantenimiento, inventario ni autoridad. Ubicación/aforo/activos y trayectos no certificados; acceso, segregación clínica, privacidad, aislamiento y medio real como puertas. Vestuario Ciencias azul #297C9A, variantes sanitarias blanco/azul, protección por actividad; PIP real, sin nuevo activo.
## 3. Registro de riesgos y validaciones obligatorias posteriores
| Riesgo / déficit ratificado | Evidencia y límite | Puerta futura / responsable funcional |
|---|---|---|
| Jefaturas | CIE350/520, MED340/550 frente415 cada uno; MED80 Rama incluido; interinos no acreditados | S05/autoridad/Core: agenda única, acto reservado, elegibilidad, continuidad; si carencia elevar al CO, no nuevo jefe por defecto |
| Sensores/Ciencia | CIE-06 ordinario 0 en252 perfil-guardias, pérdida BR+SG216, punta+BR ausente144; competencia y ventana no universal | Puente/Ciencia: relevo efectivo, cualificación, origen y fronteras; no N-1/N-2 |
| Especialistas | 240/420 equipo-franjas A/B con uno; Gamma sin especialista; un T global en36/84 franjas A/B, no T de cada equipo | Ciencia/F11: revisar competencia de acto, reprogramar/derivar, no transferir por rango |
| Clínica y cuidados | MED-06 ordinario nominal0, una pérdida EN78/126 (7590min), punta + baja por perfil72/120/72 y126 con algún déficit; dos bajas bajo mínimo114/120/114 | Medicina: demostrar demanda no diferible y medios, preservar mínimos, elevar refuerzo/derivación; 21 EN alternativa no autorizada |
| Salud mental | 2 SM diario programado, Gamma sin; ausencia semanal2 días sin especialista, no psiquiatría exclusiva | Medicina: competencia/privacidad/agenda, urgencia por médico en ámbito, derivar carencia |
| Relevos y descanso | CIE 42h hipotéticas por12 BR (252 entregas10min), MED84h por4 funciones; 126h combinadas si ambos supuestos, no gratuitas ni exigencia decidida | Core/S05: agenda, caso y frontera real, medir tránsito, no llamada de libres ni pérdida oculta de descanso |
| Flex | 4 MED flex, 16h mínimo nominal/48h tras libres; elegibilidad pendiente | S05/F11/Medicina: aptitud, descanso real y regla; alternativas15 MC/18 EN/15 DG fijos sólo autorización |
| Expedición | Cero4/5/4; préstamo múltiple pierde margen | MANDO/CONN/Ciencia/Medicina/PED: manifiesto y origen, riesgo, retorno, escalonar antes de ampliar si recurrente |
| Formación | 33 sesiones Rama, 48 con PED, déficit y mentor no acreditados, global no conciliado | S14/S05/GDO: reserva real de medio e instructor, prioridad, replanificar sin inventar ejecución |
| Instalaciones y recursos | CIE/MED capacidad funcional candidata; 14 solicitudes incompatibles en punta MED dejan4 sin posición; único medio exclusivo no se duplica | HOST/UE/Valhalla/GDO/ING/Core: ubicación, aforo, equipo, energía, acceso, reserva y transferencia efectivos |
| Confidencialidad y evidencia | Clínica, conocimiento científico y hechos reales separados | Core/F11/S18/S22: permiso por finalidad, receptor, custodia, recibo, acceso legítimo, no historial por rango |
| Portal | 10 CSV, flex literal, BR vista transversal, nombres Por asignar | Portal posterior orden independiente: importar por clave/equivalencia, preservar identidades y datos, comprobar jerarquía, horarios y 1231 únicos |
| Integración y rendimiento | Sólo documentación, no pruebas de runtime ni MSI | Dirección Técnica/Core/HOST/UE: pruebas de contrato existentes, paridad NPC/jugador, persistencia, permisos, carga y proyección; no nueva API ni motor |
No declarar estas puertas cumplidas por PASS documental ni cerrar déficit por promedio. Las alternativas de refuerzo ratificadas siguen disponibles sólo con nueva evidencia/orden. S05 no autoriza cambios de Core u otros sistemas. 
## 4. 36 oráculos técnicos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|97 plazas disjuntas, 51/46 y 1231 unión|
|02|85 altas netas desde1146,12 BR no duplicadas|
|03|18 campos y 10 blobs ratificados intactos|
|04|36 coincidencias exactas, sin conflictos|
|05|2 C/1 TC/37 T/27 TJ/30 A mínimos|
|06|MED-JEFE una persona/agenda, CIE-JEFE subordinado|
|07|Grafo1172/59 y BR vista sin ciclo|
|08|Capitán efectivo vínculo institucional no plaza inventada|
|09|Autoridad operativa y profesional separadas|
|10|Jefes carga conjunta sin duplicar80 Rama|
|11|Interinidad elegible y origen protegido|
|12|97 agendas,2802 jornadas/22416h|
|13|126 celdas por departamento exactas|
|14|Gamma civil y descansos correctos|
|15|4 flex sujetos a aptitud y disponibilidad|
|16|97 alumnos/33 ventanas sin choque nominal|
|17|PED15 días excluidos, 48 sesiones combinadas no reserva global|
|18|Mentor cualificado y medio real, curso pospuesto si déficit|
|19|14 pasos I+D sin choque de actor, ING fuera Rama|
|20|Expedición con origen protegido y sin doble ubicación|
|21|No usar PED como reserva ordinaria|
|22|CIE observación no diagnóstico|
|23|Muestra con custodia y permiso|
|24|DG prueba y médico interpretación según competencia|
|25|Laboratorios/medios no duplicados|
|26|Reserva de recurso exclusivo y prioridad legítima|
|27|Intervención/aislamiento no capacidad por cama|
|28|Aptitud y confidencialidad por finalidad|
|29|F11 evidencia permitida sin historial íntimo|
|30|I+D B06 autorizaciones y astillero|
|31|Core autoritativo, HOST/UE proyección|
|32|NPC/jugador paridad, no LOD causal|
|33|Déficits CIE/MED y fronteras explícitos|
|34|Portal preservar datos y validar flex/BR|
|35|Sin certificación efectiva o rendimiento|
|36|Ratificación independiente; Mando sólo orden posterior|
Ejecución documental: unión íntegra, grafo, rangos, 252 celdas de dos departamentos, agendas y ventanas, formación e I+D, expedición candidata. No oráculo técnico ejecutado. 
