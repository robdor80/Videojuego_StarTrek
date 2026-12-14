# CIE-03 — Anexo B: capacidades de laboratorio, misiones, interfaces y QA

[Expediente](./CIE-03_EXPLORACION_CARTOGRAFIA_ANALISIS_LABORATORIOS.md) | [Anexo A](./CIE-03_ANEXO_ESPECIALIDADES_CUADRANTE_Y_CARGA.md) | Diseño, no geometría, assets ni implementación.

## A. Capacidades e instalaciones propuestas

| Medio funcional | Capacidad de contraste (no aforo) | Uso compartido y límite |
|---|---|---|
| Sala científica y cartografía | 4 puestos de análisis simultáneos hipotéticos | AST/PLA/FIS/BIO/MAT según datos, con CIENCIA operativa si recurso y origen protegidos; no 20 estaciones ni nuevo puesto permanente. |
| Zona física e instrumental | 2 posiciones de análisis/experimentación, una prueba aislable hipotética | FIS, AST, MAT, colaboración ING-05; no uso incompatible simultáneo. |
| Zona de biología/exobiología | 2 posiciones de análisis, una capacidad de aislamiento no clínico hipotética | BIO, PLA según competencia; no clínica/diagnóstico, aislamiento real pendiente y acceso restringido. |
| Zona química/materiales | 2 posiciones de análisis, una capacidad de ensayo controlado hipotética | MAT/FIS, ING colaboración; no duplicar banco técnico ni inventar equipo. |
| Recepción/almacenamiento de muestras | 1 flujo de recepción segregable hipotético | Custodia, ubicación, clasificación, recursos GDO/S15, condición y acceso; no volumen/capacidad real. |
| Computación/simulación compartida | según disponibilidad del medio existente | Computadora, holocubierta y banco ING-05 por reserva; no simulación que altere WorldState ni recursos ilimitados. |

Concepto espacial: sala científica J prioritaria, cartografía y laboratorios especializados A según distribución; F antecedente, no cubierta fijada, accesos, seguridad y rutas a transportadores a validar CIE-05. Tres zonas pueden estar en complejo modular con recursos compartidos; separación/contención real cuando riesgo lo exija. No uso de sala como laboratorio clínico; no afirmar que un puesto equivale a una plaza/aforo. Capacidad 4/2/2/2 es testigo de concurrencia, no compra/activo/obra aprobada. Ejemplo D3 A cinco equipos solicitan una estación de análisis cada uno: 5>4, uno debe esperar, reprogramar o usar otro medio compatible; si una estación fuera de servicio, capacidad3, dos pendientes. FIS/MAT/ING solicitan único ensayo aislable compatible en misma ventana: sólo uno si realmente es mismo recurso; otros esperar o validar alternativa. Dos muestras incompatibles y única capacidad de aislamiento: no coexistencia por etiqueta de laboratorio. Si no medio, conservar muestra/estado seguro según autoridad, derivar a instalación autorizada o bloquear trabajo; no inventar instrumento/resultado. No describir procedimiento real peligroso.

## B. Actividad, evidencia y expediciones

Ejemplos:
| Caso | Participantes candidatos | Flujo y límites |
|---|---|---|
| Nuevo sistema observado | AST + PLA | Usar observaciones legítimas; comparar cartografía, evaluar entornos; CONN decide navegación con mando, no mapa de verdad oculta. |
| Fenómeno subespacial existente | FIS + AST si pertinente | CIENCIA solicita análisis, especialista compara evidencia, pide medidas, informa riesgos y límites; no crear anomalía ni aplicar tecnología. |
| Planeta con bioseñal | PLA + BIO | Solicitar observación/expedición autorizada; comprobar aptitud, medio, riesgos; análisis de muestra si existe, no inferir especie por señal. |
| Material desconocido | MAT + FIS/ING si pertinente | Caracterización autorizada, observaciones y prueba segura; Ingeniería viabilidad, CIE-04 transferencia y doble autorización antes de mejora, astillero vigente. |
| Ruinas o artefacto cultural | PLA/AST y competencia pertinente de terceros | Registrar contexto, no inventar traducción, cultura ni experto; conservar restricciones y consulta Flota/COM. |
| Señal de riesgo sanitario | BIO informa Medicina | Medicina evalúa clínica/aptitud, datos protegidos; BIO no diagnostica ni accede a historial. |

Misión no grupo fijo: solicitud, objetivo, autoridad, perfiles y responsables, estado y permisos, transporte/seguridad/sanidad según evaluación, recurso y agenda reales, observaciones y retorno. No crear salida porque jugador entra en sala ni eventos artificiales; S09/autoridad Core resuelven misión y consecuencias. Sondas y muestras sólo si recursos/entidades preexistentes y acto válido. Muestras tienen referencia/ubicación/procedencia/condición/custodia dentro de mecanismos existentes; no crear un inventario científico ni nuevo ID por este documento. No transportar material no autorizado; pérdida, contaminación, indisponibilidad o contradicción conservadas según estado y evidencia. Investigación puede continuar con otra muestra o quedar bloqueada, no regenerarla gratis. La IA propone interpretación/diálogo desde hechos conocidos, nunca medidas ni certificación; comunicación y acceso autorizados, no conocimiento global.

## C. Fuentes contrastadas y propietarios de competencias

| Fuente | Reutilización |
|---|---|
| [Dominio científico](../../../mundo/lore/science/scientific_domain_contract.json) | Reglas sensors observe/domain interprets, evidencia, límites y capacidades, campos/IDs existentes a conciliar. |
| [B06](../../universe/generation/science_technology_discovery_reference_contract_v0.1.json) | Adaptador referencia no Core runtime; sujetos/instrumentos reales, evidencia aceptada, corroboraciones independientes, incertidumbre, recursos, crédito, revisión; no generar anomalías/crisis/misiones/tecnología universal ni viaje temporal jugable. |
| [F06-P03](../../../proyecto/docs/roadmap/master/fases/F06/MEMORIA_CIENCIA_EVENTOS_P03.md), [handoff](../../gameplay/ship_operations/interconsole/sensor_to_science_analysis_handoff.json) | Referencia observaciones del dossier, procedencia, cola/aceptación y resultado candidato; no persistencia efectiva acreditada. |
| [Conocimiento](../../gameplay/knowledge/character_knowledge_state.json) | World truth ≠ conocimiento, confidencialidad, fuente, vigencia y revisión. |
| [Inventario](../../gameplay/logistics/resource_inventory_state.json), [computación](../../gameplay/technology/computation_holography_replication_contract.json) | Reservas, ubicación, condición, energía y recursos finitos, simulación no cambia mundo. |
| [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md), [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md) | Seis I+D técnica, laboratorio aplicado y banco compartible propuestos, no duplicación; doble autorización y astillero. |
| [Distribución](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), [CIE-02](./CIE-02_SENSORES_CIENCIA_APOYO_OPERATIVO.md), [CIENCIA](./PUESTO_07_CIENCIA.md) | 30 operativos intactos; apoyo, origen, sala J y F antecedente; no certificar medios ni F11. |

Core autoritativo en identidades, estado, permisos, agenda, recursos, decisiones, hechos, consecuencias, persistencia. S05 perfiles y organización, F06 observación, F04/F05 autoridad, S09 misión, S11 conocimiento/interpretación según contratos a conciliar, F11/S14 carrera/formación, S12 ubicación, S15 inventario, S18 acceso/identidad, S02/S19/HOST/UE proyección y comunicación; Medicina clínica/aptitud, LEG/S22 límites. No declarar mapeo runtime verificado. Consultadas directamente las fuentes científicas, B06, handoff, conocimiento, inventario, computación, F06-P03, ING-04B/05, distribución, CIENCIA, hoja de ruta, CIE-01/02 y ocho CSV. No abrir otros sistemas o código.

## D. 32 oráculos futuros — NOT_RUN

| Caso | Resultado esperado |
|---|---|
|01|20 nuevos propuestos,8 exploración+12 laboratorio;51 Ciencia y1185 parcial condicionado.|
|02|8 CSV intactos,12 BR exactos, no doble censo.|
|03|5 equipos, no 5 departamentos/jefaturas ni plazas administrativas extra.|
|04|T/TJ/A mínimos según perfil, grado real e identidad no inventados.|
|05|A competente investiga, no titular CIENCIA automáticamente.|
|06|Coordinador T designado y agenda/origen protegido.|
|07|Interinidad TC conforme CIE-01, no promoción automática.|
|08|42d,600 jornadas,4800h, descanso16h nominal cíclico.|
|09|420 equipo-franjas A/B,240 de1 y180 de2; Gamma sin especialista.|
|10|Ausencia en franja1: déficit visible, no libres llamados.|
|11|Especialidad ausente pese a compañero: no competencia universal.|
|12|Punta indivisible, no resolver por saldo diario.|
|13|Dos estudios correlacionados conservan fuente y colaboración única.|
|14|AST/PLA informe cartográfico, CONN conserva navegación.|
|15|FIS no crea anomalía ni modifica capacidades.|
|16|BIO no diagnóstico clínico ni acceso por rango.|
|17|MAT no instala mejora ni duplica ING-04.|
|18|Handoff sólo observaciones legítimas y dossier preservado.|
|19|Hipótesis revisada sin borrar fuente ni verdad oculta.|
|20|Evidencia insuficiente: estado incierto o petición de datos.|
|21|Informe emitido no equivale a recepción/commit.|
|22|Misión autorizada, competencia, ubicación y recursos reales.|
|23|Salida de tres científicos, origen y revisión T explícitos.|
|24|Retorno retrasado, no disponibilidad por reloj ficticia.|
|25|Muestra sin medio/permiso: bloquear/derivar legítimamente.|
|26|Dos usos incompatibles del mismo recurso: reserva única.|
|27|Falta de instrumento/energía: no resultado fabricado.|
|28|Formación y mentoría consumen agenda, no licencia automática.|
|29|NPC sin jugador, no hallazgo ni misión artificial.|
|30|SAVE/LOAD preserva identidad, observaciones y estado aceptados.|
|31|HOST/UE proyección, sin mundo paralelo.|
|32|Ratificación independiente; no CIE-04/CSV/portal sin orden.|

Ejecución documental: ocho CSV completos, reconstrucción20 agendas, comparación de alternativas y testigo de disponibilidad nominal. 32 oráculos no ejecutados en runtime, sin suficiencia, medios, competencia real, N-1/N-2, aforo o integración certificada.
