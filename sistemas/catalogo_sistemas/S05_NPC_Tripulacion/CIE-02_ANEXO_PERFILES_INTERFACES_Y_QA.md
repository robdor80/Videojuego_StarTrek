# CIE-02 — Anexo B: perfiles, interfaces y QA futuro

[Expediente](./CIE-02_SENSORES_CIENCIA_APOYO_OPERATIVO.md) | [Cuadrante](./CIE-02_ANEXO_CUADRANTE_RELEVOS_Y_CARGA.md). 14/12/2026. Etiquetas documentales, no nuevos IDs técnicos ni CSV.

## A. Censo y perfiles

Ocho CSV completos, cabecera18 campos,1170 filas,24 exactas,1146 únicas, 12 titulares BR exactos, mínimos6 A y6 T. Fuentes preservadas. Ratificación CIE-01 +1 no exportada:1147; A2 +18 propone1165. 
| Perfil | Mínimo | R | SG | Requisitos |
|---|---|---:|---:|---|
| BR-Tn-06 | Alférez |6|0| SENSORES vigente, Valhalla, aptitud, asignación, permiso |
| BR-Tn-07 | Teniente |6|0| Ciencia vigente, experiencia operativa pertinente, evaluación F11 favorable |
| RS-A/B/G1..3 | Alférez |0|9| Relevo pleno SENSORES con mismos requisitos, apoyo instrumental y familiarización |
| RCI-A/B/G1..3 | Teniente |0|9| Relevo pleno CIENCIA con mismos requisitos, análisis y asesoramiento |
| Jefe científico | Comandante obligatorio |0|0| Agenda propia, 1 aparte, no reserva |

RS puede aspirar a carrera científica y otras habilitaciones, no automáticamente CIENCIA ni suplencia TÁCTICA/COM. RCI no RS pleno por rango; CIENCIA→SENSORES técnico breve existente, pleno sólo con todos requisitos. Coordinador funcional T mínimo designado, no plaza; preferencia RCI con experiencia de coordinación y agenda válida, no autoridad de mando por grado. Interinidad TC mínimo, no crear grado/identidad. Uniforme azul y PIP real. F11 evidencia, no años, XP o titulación como sustituto de competencia. CIE-07 preservará 12 filas BR exactas y mapas orgánicos sin alterar identificadores. 

## B. Fronteras e interfaces

| Dueño existente | Encaje | Límite |
|---|---|---|
| CoreRPG / agenda / conocimiento | Identidad, estado, permisos, competencia, actividad, resultados, persistencia | No estado paralelo, no IA que invente hechos; integración futura. |
| F04/F05, MANDO, XO | Autoridad, relevo, órdenes, informes y prioridades | MANDO operativo, jefe científico orgánico, roles distintos. |
| F06, DEC-0021, PUESTO06/07 | Observación, transferencia y análisis autorizado | No alterar contrato, respuesta ordinaria fiable, no grind/verdad oculta. |
| S09/S11/S18, TAC/CONN/COM | Amenazas, navegación, comunicación y límites | Apoyo técnico no mando/fuego/pilotaje por rango. |
| OPS/ING/GDO/S15 | Potencia, recursos, mantenimiento, traslado | Solicitud distinta de asignación, origen protegido. |
| CIE-03/04 e ING-04 | Especialistas e investigación | No duplicar equipos/descubrimientos ni proyectos técnicos. |
| F11/S14 | Experiencia, formación, mentoría | Cualificación vigente y evidencia, no licencia automática. |
| S12/HOST/UE/S02/S19 | Ubicación/tránsito, proyección, voz/LCARS | Presencia real y conocimiento autorizado, no actores duplicados. |
| Medicina/LEG/S22 | Aptitud, privacidad, derechos | No diagnóstico ni acceso por rango. |

Referencias de diseño, no implementación auditada. Reutilizar fichas y contratos citados, no crear motor, IDs o nomenclatura técnica. 

## C. 30 oráculos futuros — NOT_RUN

| Caso | Criterio |
|---|---|
|01|12 titulares exactos, 18 SG propuestos, 30 subdepartamento+1 jefe; 1165 proyección.|
|02|8 CSV intactos, no export anticipado ni nombres/IDs reales inventados.|
|03|6 SENSORES A y6 CIENCIA T/F11, filas exactas y destino único.|
|04|RS habilitación plena, aptitud, permiso, no licencia por rango.|
|05|RCI experiencia pertinente y evaluación F11, no acceso por antigüedad.|
|06|126 guardias y 42d, Gamma civil correcto.|
|07|30 agendas, descanso y frontera real, no solape.|
|08|108 guardias2+2 y18 3+3 antes de ausencias.|
|09|Pausa prevista titular crítico, sustitución y entrega efectiva.|
|10|Dos titulares críticos, dos relevos distintos.|
|11|Dos titulares ausentes, cuatro reservas independientes y medios reales.|
|12|Baja súbita: hueco hasta transferencia, contingencia válida.|
|13|Titular+una reserva mismo perfil ausentes: déficit explícito.|
|14|Permiso semanal, replanificar sin llamar libres.|
|15|CIENCIA→SENSORES técnico sólo habilitado y origen protegido.|
|16|SENSORES→TAC/COM técnico, no fuego/mando ni doble destino.|
|17|CIENCIA→OPS técnico, no segundo mando automático.|
|18|Ambos críticos y préstamo: no abandono, elevar.|
|19|DEC-0021 resultados ordinarios fiables, no error artificial.|
|20|Fenómeno excepcional por causa autorizada, no verdad oculta.|
|21|Informe directo al mando efectivo, recepción distinta de emisión.|
|22|Fronteras observación/interpretación/amenaza/navegación.|
|23|Recurso exclusivo y solicitud no autorización.|
|24|Apoyo en punta, cola sólo legítimamente diferible.|
|25|Formación, mentoría y rol coordinador consumen agenda.|
|26|Jefe no reserva, interino TC legítimo y origen protegido.|
|27|Personal laboratorio/PED no reserva ni doble censo.|
|28|Autonomía sin jugador, no tareas o hallazgos ficticios.|
|29|SAVE/LOAD y HOST/UE preservan hechos, identidad y relevos.|
|30|Dictamen independiente, CIE-03/CSV sólo cuando autorizados.|

Ejecución documental: lectura CSV, correspondencia de turnos, cálculo 30 agendas, alternativas, testigo minuto a minuto; oráculos runtime NO ejecutados. Sin suficiencia/aforo/N-1/N-2 ni integración certificada. 
