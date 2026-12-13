# S05 — COM-07: perfiles, interfaces, verificación CSV y QA

13/12/2026 | [Expediente](./COM-07_CONSOLIDACION_CIERRE_COMUNICACIONES.md), [CSV](./COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv), [norma](./CATALOGOS_PLAZAS_WEB_CONTROL.md) | base `729cc6ce4af175326ab44cad81daacb87392b2d2`. Contraste documental, no implementación.

## A. Diccionario y equivalencias

Cabecera exacta18 campos: `plaza_id`, `nombre`, `rango`, `rango_minimo_para_su_puesto`, `division`, `departamento`, `servicio`, `puesto`, `especialidad`, `regimen`, `turno`, `franja`, `equipo_ref`, `responsable_ref`, `perfil_objetivo`, `descanso_referencia`, `bloque_origen`, `historial`. Nombre Por asignar, grado real e historial vacíos. Rango mínimo separado, no nueva identidad. Etiquetas locales de exportación, no IDs runtime; responsable_ref indica organigrama, no permiso vivo; equipo_ref vacío cuando no existe equipo formal. Especialidad/perfil son objetivos, no licencia. BR conserva campo especialidad y responsable_ref vacíos por igualdad literal, requisitos en PUESTO_05/COM-01. Franja Variable A/B/G y turno R1/R2 en SG flexible son patrón de referencia de COM-06, no guardia permanente ni código runtime. Descanso S/D o L/M se refiere a día operativo; Gamma 00–08 civil siguiente. Jefe agenda propia sin horario fijo certificado.

| Plaza | Origen | Dependencia orgánica | Régimen / nota |
|---|---|---|---|
| COM-JEFE | COM-01 | ING-JEFE existente | Teniente mínimo, Agenda propia; cargo técnico pendiente |
| BR-T1-05…BR-T6-05 | PUESTO_05 | COM-JEFE por equivalencia | Alférez mínimo, Rotatorio 3×3, fila original literal |
| COM-RT1 | COM-06, R1 | COM-JEFE | Teniente mínimo, SG5×8 flexible; patrón L–V, descanso S/D operativo |
| COM-RT2 | COM-06, R2 | COM-JEFE | Teniente mínimo, SG5×8 flexible; patrón X–D, descanso L/M operativo |

Equivalencias orgánicas explícitas: `BR-T1-05 → COM-JEFE`; `BR-T2-05 → COM-JEFE`; `BR-T3-05 → COM-JEFE`; `BR-T4-05 → COM-JEFE`; `BR-T5-05 → COM-JEFE`; `BR-T6-05 → COM-JEFE`. No modificar responsable_ref de BR ni inventar superior efectivo; MANDO conserva autoridad durante guardia. ING-JEFE raíz catalogada según fuente. Vista transversal Puente y adscripción Comunicaciones comparten ficha. COM-RT1/2 son nuevas etiquetas de exportación únicas para R1/R2 ratificados, no nueva plaza adicional ni cambio de perfil técnico. COM-JEFE no inventa chief_communications_officer. Reutilizar perfil communications_officer, conciliación de jefatura y exacta cualificación con Dirección Técnica pendiente. El portal debe reconocer régimen flexible distinto de SG fijo, usar las etiquetas de patrón y COM-06 para calendario; no inventar franja fija ni cambiar el dato si consumidor aún no interpreta la variante. No afirmar integración web ejecutada. Mantener identidad y datos confirmados, nunca sobrescribir nombre/grado/historial con placeholder.

## B. Verificación ejecutada

Lectura de cinco catálogos fuente fijados a `729cc6ce4af175326ab44cad81daacb87392b2d2` con analizador CSV de campos entrecomillados, comillas escapadas y terminación LF/CRLF, generación UTF-8 de nueve registros, análisis posterior del texto exportado, indexación y recorrido de jerarquía. No recuento por líneas únicamente.

| Control | Resultado |
|---|---|
| Cabecera exacta y18 campos por fila de seis CSV | PASS |
| Filas fuente puente/ING/GDO/SEG/TAC |66/348/151/484/22 |
| Unicidad dentro de cada catálogo | PASS |
| Coincidencias en unión previa |18 exactas:6 OPS+6 ING+6 TAC |
| Filas COM |9,9 claves distintas,6 BR copiadas literalmente |
| Tres nuevas claves sin colisión | COM-JEFE, COM-RT1, COM-RT2 |
| Unión seis CSV |1080 filas−24 compartidas exactas=1056 únicas |
| Referencias supervisor explícitas | 1000 con supervisor y 56 raíz sin supervisor en unión; cero ciclos/huérfanos |
| Equivalencias orgánicas COM BR |6; recorrido adicional sin ciclos/huérfanos |
| Rango mínimo |6 Alférez,3 Teniente |
| Régimen |6 Rotatorio 3×3,2 Servicio General 5×8 flexible,1 Agenda propia |
| Servicio |6 Puente de mando,2 Relevos y apoyo de Comunicaciones,1 Jefatura |
| Origen |6 PUESTO_05,1 COM-01,2 COM-06 |
| Nombre, grado personal e historial |9 Por asignar;9 vacíos en grado e historial |
| Regeneración calendario |42 filas iguales a COM-06,126 guardias,60 con RT/66 sin RT,20 con RT por franja |
| Descanso nominal cíclico | R24h, SG16h; sin solapes |
| Inyecciones ausencias | T1 D1–14 8,2 con RT; T1/T2 16,4 con RT; no tasa |
| Formación |9 alumnos distintos, seis R con RT nominal, dos RT en jornada, jefe D39; ventanas mentor no solapadas |
| Cinco CSV anteriores | No modificados por este commit; verificar lectura del HEAD publicado |

Método reproducible: leer UTF-8 con analizador CSV estricto, comprobar cabeceras/longitud, claves locales y campos desconocidos; indexar por plaza_id, exigir igualdad literal de repetidos, lista exacta BR-Tn-02/04/05/08. Seguir responsable_ref hasta raíz, comprobar existencia y ausencia de ciclos, repetir con equivalencias BR COM solo en vista orgánica. Agrupar por rango mínimo, régimen, servicio y origen; regenerar cuadrante de42 días: titular n=1+mod(f−d+1,6), f0/1/2, semana w=floor((d−1)/7), q=mod(d−1,7), R1 q0…4 franja mod(w,3), R2 q2…6 franja mod(w+1,3), inicio=((d−1)×3+f)×480. Leer turnos R1/R2 de filas COM-RT, comprobar descansos con borde cíclico; no interpretar Gamma por día civil erróneo. Reproducir ventanas de formación de COM-06, validar alumno/RT programado y ausencia de solape de mentor; disponibilidad física y habilitación no demostradas. Conservar CSV base. No crear unión permanente hasta cierre global S05.

## C. Interfaces y actividad profesional

| Dominio existente | Consumidor/responsabilidad COM | Límite |
|---|---|---|
| CoreRPG / agenda / duty_assignment / watch_handoff | Asignación, aptitud, autoridad, aceptación, ubicación, pendientes, registro | No segundo estado ni reloj, no efecto por animación. |
| communications_model / subspace_communication_contract | Solicitud/entrada, enlace automático y excepciones pertinentes | No tercer vocabulario ni simulador de paquetes; separar envío, recepción y negativa. |
| language_runtime / bootstrap / primer contacto | Traducir automáticamente, informar incertidumbre, solicitar apoyo | No matriz inventada, cultura o idioma por especie, no permiso diplomático. |
| F04/F05/MANDO / alert_state_model | Autoridad, órdenes, decisiones, avisos y criticidad | COM no decide por mero enlace ni activa alerta sin mandato/regla. |
| S18 / SEG / LEG/S22 / conocimiento / visibilidad | Identidad, permiso, confidencialidad, recepción, informe y evidencia | No escucha global, acceso por rango ni expediente duplicado. |
| SENSORES/CIENCIA/CONN/GDO/ING/OPS/TAC/S09/Medicina/PED | Coordinación autorizada y apoyo de dominio | No usurpar detección, vuelo, recursos, reparación, combate, atención clínica, despliegue. |
| F11 / OPR / S14 | Preparación, evidencia individual y mentoría | No XP ni licencia automática; REAL/HOLÓGRAFO aislados. |
| S12/S15/S18 / HOST / UE / S02 | Recinto, medio, acceso, proyección de actividad y avisos | Sin activo/aforo acreditado por nombre, sin estado por cámara, sin UI técnica obligatoria. |

Titular acepta guardia y supervisa; si llega solicitud ordinaria, automatismo la gestiona sin trabajo por mensaje. Ante excepción que exige juicio profesional, titular atiende según permiso, informa y conserva pendiente. RT cubre estación cuando legitimado o realiza apoyo compatible; jefe organiza dirección y evidencia. Si no hay tarea pertinente, disponibilidad/supervisión/actividad personal autorizada, no incidentes de relleno. Pausa no crítica legítima no corta servicio; ante criticidad nueva o emergencia, cobertura efectiva/contingencia, registrar hueco si procede. Relevo preserva información autorizada, no verdad oculta ni conversaciones privadas. Interino/mentor/curso no se cuenta simultáneamente como RT disponible. Core conserva continuidad y resultado, HOST/UE representan solo lo ocurrido. No modificar contratos o sistemas en este cierre.

## D. Carga, contingencias y formación consolidadas

COM-06 A2 ratificada. 126 guardias/1008h R,60 jornadas SG/480h,20/franja,66 sin RT nominal; no tasa de ausencia ni interrupción del automático. T1 D1–14 ocho guardias, fijo2; reasignar R1 a21 jornadas espejo en vez de30 bajo condiciones; dos ausencias16, fijo4, dos espejos sin apoyo independiente restante. Semana1 interino R1 quita5 jornadas, R2 conserva5. 245h/42 días carga hipotética integrada, no sumar126/196 de nuevo; neto1286,5h, formación retira37h, neto1249,5h/saldo1004,5h antes de cobertura exclusiva. Sensibilidad970,2h tras28h+6,3h de cobertura, no disponibilidad real. Punta495>415, ventana60/25 déficit35 con1 y10 con2 como mínimo, 40/20 déficit20 con1. Frontera +10 puede romper margen R de7. Sin suficiencia efectiva/N-1/N-2. Nueve sesiones testigo40,5h sala/45h mentor,40,5h agenda alumno, mínimo teórico2 grupos9h sala/10h mentor, no sumar alternativas ni prueba de aforo. Jefe agenda propia, curso+mentoría adicional déficit1h05. Conservar fuentes y supuestos; COM-07 no modifica dimensionamiento ni redefine turnos.

## E. Criterios de aceptación funcional futura — 16 NOT_RUN

1. Conciliar seis CSV por plaza_id con1056 únicas y seis BR compartidas, preservar identidades/expedientes web y grados reales.
2. Interpretar SG flexible R1/R2 y día operativo/civil sin turno fijo inventado; jefe agenda propia.
3. Habilitación y autoridad efectiva de titular, RT, jefe/interino; origen protegido y sin doble actor.
4. Servicio automático saliente/entrante autorizado, acceso directo sin consola/minijuego, incluso jugador destinado a COM.
5. Continuidad durante pausa, cambio, ausencia/offscreen/SAVE-LOAD sin duplicar hecho o inventar corte.
6. Negativa, retraso, pérdida, capacidad y recepción reales, conocimiento por canal autorizado.
7. Traducción automática, seis estados y matrices persistentes, incertidumbre, no cultura ni acceso por traducción.
8. Autenticidad, privacidad, revocación y evidencia, S18/SEG/S22 competentes.
9. Socorro/alertas/primer contacto, MANDO y demás autoridades, DEC-0021 preservada.
10. Criticidad, relevo real, fronteras, tránsito, pausas, baja, SENSORES/TAC/CONN y ausencia múltiple.
11. Carga residual no por mensaje, ventanas, plazos, colas, déficits, revaluación ante evidencia real.
12. Formación S14/F11, nueve participantes, mentor/sala/agenda, aislamiento y evidencia, no licencia automática.
13. Medios y espacios compartidos, sin centro/segunda consola, acceso real, uniforme mostaza y PIP real.
14. NPC profesional visible/offscreen, no tareas artificiales, Core autoritativo y HOST/UE proyección.
15. Integración transversal S05 con otros departamentos y PED separado, sin préstamo ni censo duplicado.
16. Dictamen independiente COM-07, autorización separada portal/PED y cierre global posterior; no confundir diseño con runtime.

Conservar todos los oráculos COM-01–06. PASS solo verificación documental CSV, jerarquía, calendario y aritmética. No ejecución funcional ni integración portal. Solicitar cierre de diseño COM-07 +0, 9 COM/1056 parciales; no autoaprobar ni avanzar PED.


### Ratificación COM-07 y cierre documental de Comunicaciones — 13/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7675500809). **COM-01–07 RATIFICADAS (7/7), Comunicaciones cerrada en diseño, sin subsanaciones.** COM-07 +0; nueve plazas:6 BR-Tn-05 alférez mínimo compartidas exactas,COM-JEFE T agenda propia,COM-RT1/2 T SG5×8 flexible planificado R1/R2. **1056 plazas únicas parciales=1080−24**, tres netas respecto1053, cinco CSV anteriores intactos. Validación independiente:18 campos, nueve claves únicas, duplicados exactos BR-Tn-02/04/05/08,1000 referencias explícitas y56 raíces, cero ciclos/huérfanos incluso con equivalencia orgánica BR-Tn-05→COM-JEFE, sin alterar filas; nombres Por asignar, grado real e historial vacíos. Régimen flexible conserva patrón y descanso de día operativo, Gamma civil siguiente; no inferir franja fija. Cuadrante42 días/126 R/1008h,60 SG/480h,20/franja,66 sin RT no son cortes del servicio; descansos24/16h; nueve alumnos,40,5h agenda,40,5h sala/45h mentor testigo condicionado. Carga245h hipotética, déficits y contingencias preservados, sin suficiencia efectiva/N-1/N-2. Servicio automático permanente, NPC autónomos sin micromanejo ni tareas artificiales; autoridad, privacidad, competencias, medios compartidos, mostaza/PIP real, S14/F11 e interfaces ratificados. 16 oráculos nuevos y anteriores NOT_RUN. [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49122293470). CSV listo; incorporación a Portal Enterprise autorizada por orden expresa separada del cierre, conservar datos e identidades y reconocer SG flexible. Prevalece sobre estados históricos, preservar evidencias. Sin Codex/MSI, runtime, contratos, fusión #288 ni inicio PED/Ciencias sin autorización específica.
