# S05 — TAC-07: perfiles, interfaces, verificación CSV y QA

13/12/2026. [Expediente](./TAC-07_CONSOLIDACION_CIERRE_TACTICA.md), [catálogo](./TAC-07_CATALOGO_PLAZAS_TACTICA.csv), [norma](./CATALOGOS_PLAZAS_WEB_CONTROL.md). Evidencia documental, no implementación ni prueba de ejecución.

## A. Diccionario de exportación y equivalencias

Se conserva cabecera de18 campos y orden exacto: `plaza_id`, `nombre`, `rango`, `rango_minimo_para_su_puesto`, `division`, `departamento`, `servicio`, `puesto`, `especialidad`, `regimen`, `turno`, `franja`, `equipo_ref`, `responsable_ref`, `perfil_objetivo`, `descanso_referencia`, `bloque_origen`, `historial`. Nombre Por asignar, rango personal e historial vacíos. Mínimo T o TC no es grado real; división Operaciones, departamento Táctica. Etiquetas son locales, no IDs runtime; responsable_ref es organigrama, no autorización vigente; equipo_ref vacío cuando no existe equipo formal, turno vacío en SG fijo. Especialidad Táctica+Seguridad de RT representa objetivo y no acredita permiso; BR conserva campo vacío por exactitud, sus requisitos están en PUESTO_04/TAC-01. Perfil objetivo TAC-RT es rótulo exportable, no un cargo técnico nuevo.

| Etiqueta | Origen | Dependencia orgánica | Régimen / notas |
|---|---|---|---|
| TAC-JEFE | TAC-01, cargo existente chief_tactical_officer | ING-JEFE (referencia resuelta en ING) | Agenda propia, TC mínimo, sin horario fijo certificado |
| BR-T1-04…BR-T6-04 | PUESTO_04, puente, TAC-01 | TAC-JEFE por equivalencia documental | R3×3, conservar responsable_ref vacío y fila literal; MANDO efectivo durante guardia |
| RT-A1…A3 / B1…B3 / G1…G3 | TAC-02 | TAC-JEFE | SG5×8, T, descansos L/M, X/J, V/S |
| RT-A4…A5 / B4…B5 / G4…G5 | TAC-06 A2 | TAC-JEFE | SG5×8, T, descansos D/L, M/X |

Equivalencias explícitas para las seis BR: `BR-T1-04 → TAC-JEFE`; `BR-T2-04 → TAC-JEFE`; `BR-T3-04 → TAC-JEFE`; `BR-T4-04 → TAC-JEFE`; `BR-T5-04 → TAC-JEFE`; `BR-T6-04 → TAC-JEFE`. Aplicables a vista orgánica del portal por adscripción, no editar las filas compartidas ni inventar un supervisor efectivo. Puente es vista transversal. No mutar portal: integrar posteriormente preservando nombres/retratos/expedientes previos confirmados y claves de conciliación. ING-JEFE → raíz catalogada según fuente. No vínculo de sucesión institucional inferido.

## B. Verificación ejecutada

Lectura de los cuatro catálogos fuente fijados a `2173d3c773bda62c61e31df0ff2b00b47e938f7b` con analizador CSV de campos entrecomillados (comillas escapadas y saltos LF/CRLF), generación UTF-8 de22 filas y análisis posterior del texto exportado. No inferir recuento por número de líneas únicamente.

| Control | Resultado |
|---|---|
| Cabecera exacta y 18 campos en cada fila de los cinco CSV | PASS |
| Filas fuente puente/ING/GDO/SEG | 66 / 348 / 151 / 484 |
| Unicidad dentro de cada catálogo | PASS |
| Coincidencias en unión previa | 12 exactas: 6 OPS +6 ING |
| Filas TAC | 22, 22 claves distintas, 6 BR copiadas literalmente |
| 16 nuevas claves sin colisión en unión previa | PASS |
| Unión por plaza_id de cinco CSV | 1071 filas −18 compartidas exactas =1053 únicas |
| Referencias supervisor explícitas, cadenas sin ciclo ni huérfano | PASS en unión; equivalencia BR documentada, raíces vacías no se inventan |
| Rango mínimo | 21 Teniente,1 Teniente comandante |
| Régimen | 6 Rotatorio 3×3,15 Servicio General 5×8,1 Agenda propia |
| Franja SG | Alpha5, Beta5, Gamma5 |
| Servicio | Puente6, Reservas y apoyo táctico15, Jefatura1 |
| Procedencia | PUESTO_04:6; TAC-01:1; TAC-02:9; TAC-06:6 |
| Nombre, rango personal, historial | 22 Por asignar; 22 vacíos en grado e historial |
| Regeneración del cuadrante desde CSV | 126 guardias,54 de3 RT y72 de4; 21 jornadas/R y30/RT, mínimo descanso cíclico R24h/SG16h, sin solapes |
| Reproducción de inyecciones clave | titular ausente+1 RT:0 déficits críticos aritméticos; +doble apoyo:36 déficits agregados; +2 RT:54 déficits críticos |
| No cambios de los cuatro catálogos preexistentes | Se preservan en el commit; verificar lectura del HEAD publicado |

Método reproducible: abrir UTF-8 con lector CSV estricto, comprobar cabeceras/longitudes, unicidad local y campos de desconocidos; indexar por plaza_id y exigir igualdad de todos los campos para repetidos; comprobar lista exacta BR-Tn-02/04/08; seguir responsable_ref hasta raíz, verificando existencia y ausencia de ciclos; incorporar equivalencias BR solo en vista orgánica; agrupar por rango mínimo, régimen, franja, servicio y origen; regenerar 42 días con fórmula titular 1+mod(f−d+1,6), f=0/1/2, día civil=(d−1+(f=2?1:0)) mod7, RT disponible nominalmente si día no pertenece al descanso; no inferir disponibilidad efectiva. Comprobar resultados con TAC-06 y no actualizar CSV base.

## C. Mapa funcional de tareas y condiciones de proyección

| Perfil / tarea | Disparador y requisitos | Acción profesional lógica y evidencia | Proyección UE futura |
|---|---|---|---|
| Titular recibir guardia | Asignación, aptitud, permiso y llegada | Aceptar entrega vigente, conservar referencias de órdenes, contactos conocidos y pendientes | Desplazamiento válido, interacción de relevo, LCARS según conocimiento |
| Titular supervisar | Guardia aceptada, puesto habilitado | Vigilar información relevante, informar cambios, mantener continuidad sin inventar incidente | Presencia y actividad compatible en consola; no clics de relleno |
| Titular consulta/asesora | Dato o solicitud pertinente, alcance legítimo | Separar observación e hipótesis, solicitar a dominio competente y registrar informe | Comunicación/LCARS si visible, sin revelar estado oculto |
| Titular transición de alerta/misión | Estado y órdenes existentes | Revalidar autoridad, capacidad, conocimiento y tareas; informar restricciones, resultado por Core/S09 | Mostrar alerta y respuestas existentes, no estado paralelo |
| RT apoyo | Agenda compatible, ubicación y competencia | Preparación profesional, contraste, seguimiento de solicitudes, briefing/debrief | Centro compartido/ubicación válida según disponibilidad, sin consola permanente |
| RT relevo pleno | Necesidad, origen protegido, aceptación y trayecto | Suspender/entregar apoyo incompatible; asumir estación solo tras transferencia | Traslado y relevo visible si relevante, sin teletransporte |
| Jefe dirige | Agenda/autoridad orgánica, informes | Priorizar preparación, cobertura, recursos solicitados, evaluar evidencia y comunicar necesidades | Despacho/espacio autorizado por diseño validado, reuniones/diálogos pertinentes |
| Jefe/interino continuidad | Nombramiento formal y competencia | Delegar, revalidar alcance, entregar y descontar origen; no duplicar actor | Representar función efectiva no rango aparente |
| Formación | Reserva real, mentor, relevo, descanso, competencia | Ocupa tiempo, registra contribución y evaluación, no XP/licencia automática | Lógica offscreen o actividad visible si autorizada |
| Pausa y recuperación | Necesidad, entrega y agenda válida | Pausa real, retorno y aceptación; si falta relevo registrar déficit | Actividad cotidiana y tránsito por lugares válidos, no desaparecer ante jugador |

No fijar rutas, segundos de animación, posiciones, frecuencia de gestos, coordenadas ni nueva máquina de estados. El mapa son objetivos de integración, no comportamiento implementado. S05 no prescribe procedimientos de combate real.

## D. Interfaces y propiedad de datos

| Dominio | Aporta / conserva | Táctica no duplica |
|---|---|---|
| CoreRPG | Identidad, estado, ubicación, tiempo, agenda, conocimiento, autoridad, acciones y consecuencias persistentes | Ningún estado paralelo; reusar referencias y permisos existentes |
| S09 | Resolución de combate espacial ficticio y efectos | No motor táctico adicional |
| F04/F05, LEG/S22 | Mando, delegación, legalidad, responsabilidad y justicia | No autoridad por alerta/cargo ni sanción propia |
| F11/S14 | Evidencia, cualificación, mentoría y formación lógica compartida | No licencia automática ni reserva de sala ficticia |
| SENSORES/Ciencias y Comunicaciones | Información y canales autorizados; relevo técnico breve solo condicionado | No sensor, inteligencia omnisciente o relevista ajeno automático |
| ING/OPS/GDO/S15 | Condición técnica, recursos, inventario y coordinación | No reparar, crear stock ni imponer disponibilidad por informe |
| SEG/Medicina | Protección interior y custodia, aptitud médica | No apropiarse de reservas ni obligar a incapaz |
| MANDO/CONN/PED | Decisión legítima, navegación, Defiant y Marines independientes | No pilota, no manda PED por jefatura ni duplica censo |
| S12/S18/S02, HOST/UE | Tránsito, accesos, interacción LCARS, representación y LOD | No crear permisos/efectos en interfaz ni perder continuidad offscreen |

## E. Pendientes y oráculos de aceptación — TODOS NOT_RUN

| ID | Criterio de aceptación futura |
|---|---|
| Q01 | Importar cinco catálogos en prueba de integración, conciliar sin regenerar NPC, respetar rango real/historial y vistas compartidas. |
| Q02 | Identidad única, asignación, calendario real, 126 guardias y descansos; probar frontera cíclica y traspasos. |
| Q03 | Titular/RT habilitados y aptos, permiso efectivo y origen cubierto; SENSORES técnico breve no pleno. |
| Q04 | Pausas previstas y baja súbita: tránsito medido, entrega y hueco registrado, no abandono ni obligación de permanecer a incapaz. |
| Q05 | Inyecciones de 1 y2 RT indisponibles más titular ausente; déficits y recuperación sin ocultarlos por horas agregadas. |
| Q06 | Carga ordinaria y doble, apoyo simultáneo/no diferible, prioridades, cola, vencimiento y continuidad de guardia. |
| Q07 | Jefatura/interinidad, agenda real, nombramiento y cese, sin segunda autoridad ni doble tarea. |
| Q08 | Formación S14/F11 y evaluación individual/colectiva; mentor/sala/agenda, interrupción, recuperación y persistencia. |
| Q09 | Capacidad y acceso del Centro Táctico, uso compartido sin segunda plaza; holocubiertas dimensionadas globalmente. |
| Q10 | Estado, capacidad técnica, recursos, autoridad, ejecución y resultado separados; sin inventario o motor duplicado. |
| Q11 | DEC-0021 y conocimiento autorizado, cuatro alertas existentes, informe corregible sin borrar historia, no combate forzado. |
| Q12 | Integración LEG/S22 y F04/F05: orden revocada, autoridad, consecuencias legítimas, sin sanción ni ascenso automático. |
| Q13 | Interfaces interdepartamentales, coincidencia de ausencias, origen protegido, PED independiente. |
| Q14 | HOST/UE: representación visible, offscreen, LOD, rutas y continuidad con estado Core, no cambios por cámara ni duplicación al cargar. |
| Q15 | Uniforme mostaza, PIP por grado real, materiales/anclajes/LOD/vestuario pertinente. |
| Q16 | Auditoría transversal S05, demanda real, política anual, reserva global y reconsideración A3 solo con evidencia. |

Todos los oráculos de TAC-01–06 permanecen íntegros en sus fuentes, sin convertir un PASS documental en PASS funcional. Cierre TAC-07 requiere dictamen; próximos departamentos no iniciados.


### Ratificación TAC-07 y cierre documental de Táctica — 13/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7670700308). **TAC-01–07 ratificadas (7/7), Táctica cerrada en diseño, sin subsanaciones.** TAC-07 +0; 22 plazas:6 titulares puente,15 RT SG (5/franja),1 jefe TC agenda propia, mínimos21 T/1 TC. **1053 plazas únicas parciales Enterprise =1071−18**, 16 nuevas fuera del puente respecto a1037. CSV 22 filas/18 campos, seis BR idénticas, cero duplicidades indebidas, ciclos o huérfanos; cuatro CSV previos intactos; nombres Por asignar, grado real e historial vacíos. Ratificados organigrama, tareas NPC, autoridad, formación, medios, vestuario e interfaces. Cuadrante reproducido desde CSV:126 guardias,54 de3 RT/72 de4; déficits residuales A2 preservados. 16 oráculos TAC-07 y anteriores NOT_RUN; sin suficiencia efectiva/N-2. [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49098372411). Incorporación a Portal Enterprise autorizada por nueva orden expresa del propietario, trabajo separado del cierre, preservar identidades y datos existentes. No fusionar #288 ni iniciar Comunicaciones sin autorización específica; sin Codex/MSI. Prevalece sobre estados históricos de entrega; no alterar evidencias.
