# PED-03 — Anexo B: catálogos web, interfaces y aceptación

14/12/2026 | [Expediente](./PED-03_AUDITORIA_INTEGRAL_CIERRE_PROYECTO_ESPECIAL.md) | [Control CSV](./CATALOGOS_PLAZAS_WEB_CONTROL.md). Exportaciones de plazas de diseño, no personas ni implementación portal.

## A. Validación de catálogos

Se leyeron los seis CSV completos en HEAD base, se preservan exactamente (blobs abajo). Cabecera común de 18 campos:
```csv
"plaza_id","nombre","rango","rango_minimo_para_su_puesto","division","departamento","servicio","puesto","especialidad","regimen","turno","franja","equipo_ref","responsable_ref","perfil_objetivo","descanso_referencia","bloque_origen","historial"
```
| CSV | Filas | Blob base preservado |
|---|---:|---|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|66|0c0f4ccdbbcf9ba5b94c5a92a9fb06b2afbaa16b|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|348|c603f5b609e0278fa74cad240bc90143906866a1|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|151|24f128c3359c77cb19b6cb942e0e00324b66ad8c|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|484|e119835b9b3c3b294d2227a2083bbe3267f87ac3|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|22|bb43cd7a380816568188ee9a463a6c12f54be65a|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|9|f99f449363b6d8a7117902b413c4c2bc36707e89|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|48|Nuevo|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|42|Nuevo|
|Total filas|1170|24 duplicadas exactas|
|Unión|1146|1056 ordinarias +90 especiales|

Relectura con parser CSV de comillas, escapes, delimitadores y saltos; todos 18 campos. Unicidad local, 24 duplicadas exactas de los seis CSV (OPS, TAC, COM, ING de puente), ninguna nueva; 1088 referencias explícitas y58 raíces en unión, cero ciclos/huérfanos. Dos raíces nuevas son comandantes vinculados externamente al cargo institucional efectivo Enterprise, no ID de plaza ordinaria. `responsable_ref` vacío en DEF-MD-CO-1 e INF-M-CO, vínculo externo explícito a [cargo Capitán](./CARGO_ESPECIAL_CAPITAN.md) y autoridad F04, no nuevo ID, no Riker duplicado. Importador debe mantener vínculo semántico al cargo, no persona fija. Los otros 88 responsables internos de los dos CSV resuelven exactamente. No inferir autoridad de guardia por jerarquía orgánica ni usar rango como permiso. Las referencias de guardia a segundo naval son agrupación orgánica de exportación según DEF-01/03; CONN/PM-E/COM dependen de CO naval al no existir jefatura adicional ratificada. Sanidad bajo Mando administrativo, independencia clínica. No cambiar supervisores preexistentes ni resolver raíces ordinarias por imaginación. Equivalencias orgánicas de titulares de puente TAC/COM/ING conservadas, sin alterar filas.

`division` Defiant o Infantería Estelar = agrupación de portal especial, no cuarta división ordinaria ni nuevo rango. `turno` vacío, `franja` variable según misión y agenda, `regimen` descriptivo SG/guardia/agenda propia, `descanso_referencia` fuente de testigo 42d, no 3×3 ni 5×8 fijo. Equipos sólo INF-U1..U4 y DEF-SALA como rótulos, no crear equipo técnico ni guardias. ID local DEF- + etiqueta DEF-03; INF conserva etiqueta INF-03. Perfil objetivo y especialidad describen competencia requerida, no acreditada. Todos 90 `nombre` Por asignar, `rango` e `historial` vacíos. Reconciliar portal por ID/puesto/servicio y vínculo explícito; preservar identidades, retratos, nombres, grados e historial ya confirmados. No crear personas, ascensos, expedientes ni cambiar web aquí. No mostrar ID interno al jugador; no inventar datos pendientes.

## B. Correspondencia completa de perfiles

| Etiqueta fuente DEF-03 | Plaza CSV | Departamento | Mínimo | Responsable local o externo |
|---|---|---|---|---|
|MD-CO-1|DEF-MD-CO-1|Mando|Comandante|CO Enterprise (externo)|
|MD-XO-1|DEF-MD-XO-1|Mando|Teniente comandante|DEF-MD-CO-1|
|MD-G-1|DEF-MD-G-1|Mando|Teniente|DEF-MD-XO-1|
|MD-G-2|DEF-MD-G-2|Mando|Teniente|DEF-MD-XO-1|
|MD-G-3|DEF-MD-G-3|Mando|Teniente|DEF-MD-XO-1|
|MD-MED-1|DEF-MD-MED-1|Mando|Teniente|DEF-MD-CO-1|
|MD-AS-1|DEF-MD-AS-1|Mando|Teniente|DEF-MD-CO-1|
|NV-P-1|DEF-NV-P-1|CONN|Teniente|DEF-MD-CO-1|
|NV-P-2|DEF-NV-P-2|CONN|Teniente|DEF-MD-CO-1|
|NV-P-3|DEF-NV-P-3|CONN|Teniente|DEF-MD-CO-1|
|NV-N-1|DEF-NV-N-1|CONN|Teniente|DEF-MD-CO-1|
|NV-N-2|DEF-NV-N-2|CONN|Teniente|DEF-MD-CO-1|
|NV-N-3|DEF-NV-N-3|CONN|Teniente|DEF-MD-CO-1|
|PM-E-1|DEF-PM-E-1|Planificación y Control de Misiones|Teniente|DEF-MD-CO-1|
|PM-E-2|DEF-PM-E-2|Planificación y Control de Misiones|Teniente|DEF-MD-CO-1|
|IN-J-1|DEF-IN-J-1|Ingeniería|Teniente comandante|DEF-MD-CO-1|
|IN-G-1|DEF-IN-G-1|Ingeniería|Teniente|DEF-IN-J-1|
|IN-G-2|DEF-IN-G-2|Ingeniería|Teniente|DEF-IN-J-1|
|IN-G-3|DEF-IN-G-3|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-1|DEF-IN-T-1|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-2|DEF-IN-T-2|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-3|DEF-IN-T-3|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-4|DEF-IN-T-4|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-5|DEF-IN-T-5|Ingeniería|Teniente|DEF-IN-J-1|
|IN-T-6|DEF-IN-T-6|Ingeniería|Teniente|DEF-IN-J-1|
|IN-E-1|DEF-IN-E-1|Ingeniería|Teniente|DEF-IN-J-1|
|IN-P-1|DEF-IN-P-1|Ingeniería|Teniente|DEF-IN-J-1|
|IN-S-1|DEF-IN-S-1|Ingeniería|Teniente|DEF-IN-J-1|
|TA-J-1|DEF-TA-J-1|Táctica|Teniente|DEF-MD-CO-1|
|TA-O-1|DEF-TA-O-1|Táctica|Teniente|DEF-TA-J-1|
|TA-O-2|DEF-TA-O-2|Táctica|Teniente|DEF-TA-J-1|
|TA-O-3|DEF-TA-O-3|Táctica|Teniente|DEF-TA-J-1|
|TA-S-1|DEF-TA-S-1|Táctica|Teniente|DEF-TA-J-1|
|TA-S-2|DEF-TA-S-2|Táctica|Teniente|DEF-TA-J-1|
|TA-S-3|DEF-TA-S-3|Táctica|Teniente|DEF-TA-J-1|
|CO-O-1|DEF-CO-O-1|Comunicaciones|Teniente|DEF-MD-CO-1|
|CO-O-2|DEF-CO-O-2|Comunicaciones|Teniente|DEF-MD-CO-1|
|CO-O-3|DEF-CO-O-3|Comunicaciones|Teniente|DEF-MD-CO-1|
|MD-G-4|DEF-MD-G-4|Mando|Teniente|DEF-MD-XO-1|
|MD-G-5|DEF-MD-G-5|Mando|Teniente|DEF-MD-XO-1|
|MD-G-6|DEF-MD-G-6|Mando|Teniente|DEF-MD-XO-1|
|MD-MED-2|DEF-MD-MED-2|Mando|Teniente|DEF-MD-CO-1|
|IN-G-4|DEF-IN-G-4|Ingeniería|Teniente|DEF-IN-J-1|
|PCM-S-J|DEF-PCM-S-J|Planificación y Control de Misiones|Teniente comandante|DEF-MD-CO-1|
|PCM-S-C1|DEF-PCM-S-C1|Planificación y Control de Misiones|Teniente|DEF-PCM-S-J|
|PCM-S-C2|DEF-PCM-S-C2|Planificación y Control de Misiones|Teniente|DEF-PCM-S-J|
|PCM-S-C3|DEF-PCM-S-C3|Planificación y Control de Misiones|Teniente|DEF-PCM-S-J|
|PCM-S-C4|DEF-PCM-S-C4|Planificación y Control de Misiones|Teniente|DEF-PCM-S-J|

| Etiqueta fuente INF-03 / plaza CSV | Departamento | Mínimo | Responsable |
|---|---|---|---|
|INF-M-CO|Mando|Comandante|CO Enterprise (externo)|
|INF-M-S|Mando|Teniente comandante|INF-M-CO|
|INF-M-A1|Mando|Teniente júnior|INF-M-S|
|INF-P-R|Planificación de Operaciones|Teniente|INF-M-CO|
|INF-P-A1|Planificación de Operaciones|Teniente júnior|INF-P-R|
|INF-C-R|Combate e Intervención|Teniente comandante|INF-M-CO|
|INF-U1-R|Combate e Intervención|Teniente|INF-C-R|
|INF-U1-E1|Combate e Intervención|Teniente júnior|INF-U1-R|
|INF-U1-E2|Combate e Intervención|Teniente júnior|INF-U1-R|
|INF-U1-E3|Combate e Intervención|Teniente júnior|INF-U1-R|
|INF-U1-E4|Combate e Intervención|Teniente júnior|INF-U1-R|
|INF-U1-E5|Combate e Intervención|Teniente júnior|INF-U1-R|
|INF-U2-R|Combate e Intervención|Teniente|INF-C-R|
|INF-U2-E1|Combate e Intervención|Teniente júnior|INF-U2-R|
|INF-U2-E2|Combate e Intervención|Teniente júnior|INF-U2-R|
|INF-U2-E3|Combate e Intervención|Teniente júnior|INF-U2-R|
|INF-U2-E4|Combate e Intervención|Teniente júnior|INF-U2-R|
|INF-U2-E5|Combate e Intervención|Teniente júnior|INF-U2-R|
|INF-U3-R|Combate e Intervención|Teniente|INF-C-R|
|INF-U3-E1|Combate e Intervención|Teniente júnior|INF-U3-R|
|INF-U3-E2|Combate e Intervención|Teniente júnior|INF-U3-R|
|INF-U3-E3|Combate e Intervención|Teniente júnior|INF-U3-R|
|INF-U3-E4|Combate e Intervención|Teniente júnior|INF-U3-R|
|INF-U3-E5|Combate e Intervención|Teniente júnior|INF-U3-R|
|INF-U4-R|Combate e Intervención|Teniente|INF-C-R|
|INF-U4-E1|Combate e Intervención|Teniente júnior|INF-U4-R|
|INF-U4-E2|Combate e Intervención|Teniente júnior|INF-U4-R|
|INF-U4-E3|Combate e Intervención|Teniente júnior|INF-U4-R|
|INF-U4-E4|Combate e Intervención|Teniente júnior|INF-U4-R|
|INF-U4-E5|Combate e Intervención|Teniente júnior|INF-U4-R|
|INF-I-R|Reconocimiento e Inteligencia|Teniente|INF-M-CO|
|INF-I-E1|Reconocimiento e Inteligencia|Teniente júnior|INF-I-R|
|INF-I-E2|Reconocimiento e Inteligencia|Teniente júnior|INF-I-R|
|INF-I-E3|Reconocimiento e Inteligencia|Teniente júnior|INF-I-R|
|INF-I-E4|Reconocimiento e Inteligencia|Teniente júnior|INF-I-R|
|INF-E-R|Armamento y Equipamiento Táctico|Teniente|INF-M-CO|
|INF-F-R|Formación y Entrenamiento|Teniente|INF-M-CO|
|INF-E-A1|Armamento y Equipamiento Táctico|Teniente júnior|INF-E-R|
|INF-E-A2|Armamento y Equipamiento Táctico|Teniente júnior|INF-E-R|
|INF-F-I1|Formación y Entrenamiento|Teniente|INF-F-R|
|INF-M-MED|Mando|Teniente|INF-M-CO|
|INF-M-AS|Mando|Teniente júnior|INF-M-CO|

## C. Interfaces y dependencias de cierre

| Dominio dueño | Necesidad PED | Prueba futura / límite |
|---|---|---|
| CoreRPG / UD-03.06 I2/I3 | Identidad, agenda y autonomía, hechos, causalidad, persistencia | SAVE/LOAD, concurrencia, rendimiento; no estado paralelo; no integración acreditada. |
| F04/F05 | Autoridad, órdenes, sucesión, delegación, acuse | Dos mandos hermanos y reserva CO; aceptación no derecho general de desobediencia. |
| S09 | Objetivos, ejecución abstracta y consecuencias | Misiones conjuntas/independientes, dependencia y cancelación real. |
| COM, S02/S19 | Canal/recepción, conocimiento autorizado, voz/LCARS | Pérdida y retorno contacto, no audio omnisciente; automático no actor. |
| S12, HOST/UE | Ubicación, acceso físico, actores, medios, cinemática | Aforo, geometría, soporte vital, tránsito, LOD y QA MSI pendientes. |
| S15/GDO/ING | Inventario, reservas, recursos y mantenimiento | Exclusividad y origen, no stock por plantilla. |
| Medicina, SEG, S18 | Aptitud, privacidad, seguridad y accesos | Clínica independiente, apoyo legítimo, no patrulla INF automática. |
| F11/S14 | Formación, evidencia y competencia | 90 alumnos/15 sesiones testigo, disponibilidad/mentor/medio/aforo reales. |
| LEG/S22 | Límites, derechos y responsabilidad | No sanción/ascenso/premio automático, autoridad y garantía. |
| Portal Enterprise | Importación de dos catálogos | Orden separada, no alterar datos reales ni sumar compartidos dos veces. |

## D. 24 oráculos integrales futuros — NOT_RUN

| Caso | Criterio |
|---|---|
|01|Unión 1146, seis blobs intactos, 90 nuevas filas de exportación sin nueva plaza de diseño.|
|02|48 naval y42 INF, sala5 incluida una vez y 43 embarcables no manifiesto.|
|03|Rangos vigentes y selección por competencia; vacante no materializa novato.|
|04|Dos raíces externas vinculadas a CO efectivo y 88 referencias internas sin ciclos.|
|05|Importación portal conserva identidades, nombres, rangos, retratos, historial y no muestra ID interno.|
|06|Agenda 42d por actor, sin solapes, frontera y tránsito reales; no libre como reserva.|
|07|Cobertura ordinaria condicionada a cuatro funciones reales, relevo y habilitación.|
|08|Ausencias planificadas/súbitas, dos bajas, alta prolongada y noche: déficit explícito.|
|09|Capacidad 43/51/59 no inferida; manifiesto y soporte vital reales antes de salida.|
|10|Recursos exclusivos y apoyo origen protegido, sin doble conteo.|
|11|Clínica independiente, privacidad, asistencia no médico, aptitud real.|
|12|15 sesiones en días distintos, mentor no alumno, medio real y origen protegido.|
|13|Dos mandos hermanos, CO reserva, sucesión válida, sala no autoridad INF.|
|14|Misión conjunta o independiente, INF parcial, condiciones y dependencias verificadas.|
|15|Orden válida/recepción/acuse/aceptación/ejecución separados; no consentimientos inventados.|
|16|Voz autorizada desde puente/sala/despacho, incertidumbre, sin video ni micromanejo.|
|17|Pérdida enlace, informe retrasado y corrección: no hecho ficticio.|
|18|Jugador ausente o audio silenciado, universo sigue; reservado pendiente.|
|19|Regreso tardío, parcial o fallido: estado, descanso y recursos no reinician.|
|20|SAVE/LOAD y repetición de audio/cinemática no duplican consecuencias/identidades.|
|21|HOST/UE materializa por relevancia y QA, no crea estado ni elimina NPC persistente.|
|22|Uniformes propios, grado real, activos/licencias/MetaHuman y rendimiento a validar.|
|23|Evidencia F11 y garantías LEG/S22, no ascenso/sanción automática, no sistema paralelo.|
|24|Dictamen independiente cierre PED y autorización separada para Ciencias/portal/fusión.|

Resultados realmente ejecutados: lectura/conciliación CSV, jerarquía, rangos, reconstrucción 90 agendas, cobertura nominal minuto a minuto y reprogramación nominal de grupos. Los oráculos anteriores y de todas las fases DEF/INF/PED son requisitos de QA futuro, no PASS runtime ni certificación operativa. Pendientes: habilitaciones, demanda, horarios reales, recursos, aforo, tránsito, clínica, déficits, integración y QA MSI. Sin modificación de otros sistemas ni portal. 
