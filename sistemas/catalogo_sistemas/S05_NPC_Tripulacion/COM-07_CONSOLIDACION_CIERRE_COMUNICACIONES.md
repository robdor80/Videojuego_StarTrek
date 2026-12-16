# S05 — COM-07: consolidación, catálogo CSV y expediente final de Comunicaciones

**13/12/2026 | MUY ALTA | Ratificada y cerrada en diseño por Control Maestro el 13/12/2026.** Autorización expresa del propietario para COM-07, nueve plazas y unión1056. [Ratificación COM-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672623966), [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49109920693), base `729cc6ce4af175326ab44cad81daacb87392b2d2`. **COM-01–06 ratificadas; COM-07 +0, 9 COM y1056 plazas únicas parciales ratificadas.** [CSV individualizado](./COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv), [anexo perfiles, conciliación y QA](./COM-07_ANEXO_PERFILES_INTERFACES_Y_QA.md), [norma catálogos](./CATALOGOS_PLAZAS_WEB_CONTROL.md). No autoaprobar COM-07, ni declarar S05 o división definitivamente cerrados antes de dictamen.

## 1. Decisiones y precedencia

| Bloque | Decisión ratificada | Evidencia |
|---|---|---|
| COM-01 | +1 jefe T mínimo, agenda propia, seis BR conservadas, competencia y autoridad diferenciadas | [Ficha](./COM-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671628811) |
| Directriz automática | Servicio automático, permanente y funcional, sin manejo técnico obligatorio ni incidentes artificiales | [Acta vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767) |
| COM-02 | +0, guardia, internas, continuidad, privacidad y criticidad variable | [Ficha](./COM-02_GUARDIA_COMUNICACIONES_INTERNAS_CONTINUIDAD_RELEVOS.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671814722) |
| COM-03 | +0, externas y subespacio automáticos, recepción real y negativa legítima | [Ficha](./COM-03_COMUNICACIONES_EXTERNAS_SUBESPACIALES.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671912713) |
| COM-04 | +0, traductor, protección y avisos automáticos, excepciones reales | [Ficha](./COM-04_TRADUCCION_SEGURIDAD_TRANSMISIONES_EMERGENCIAS.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672017601) |
| COM-05 | +0, preparación S14/F11, medios compartidos, mostaza | [Ficha](./COM-05_PREPARACION_MEDIOS_INSTALACIONES_APOYO.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672142664) |
| COM-06 | A2 +2 T mínimo, relevo pleno y apoyo SG5×8 flexible planificado; total9 | [Ficha](./COM-06_AUDITORIA_INTEGRAL_SUFICIENCIA_DIMENSIONAMIENTO.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7672623966) |
| COM-07 | +0, consolidar sin alterar diseño y exportar nueve plazas | Este expediente y CSV |

Últimas ratificaciones prevalecen sobre cifras/propuestas históricas, que se conservan como evidencia. COM-06 sustituye los testigos formativos de7 personas por9; no sumar cargas anteriores ni duplicar reservas. No modificar PUESTO_05, política puente, contratos, runtime, otros departamentos o sistemas.

## 2. Organización, plantilla y autoridad

```text
Capitán / CO institucional efectivo
 ├─ Primer Oficial: dirección ejecutiva transversal
 └─ Jefe de Ingeniería y de la división Operaciones (C)
     ├─ Ingeniería
     ├─ Gestión de Operaciones
     ├─ Seguridad
     ├─ Táctica
     └─ Comunicaciones — Jefe (T mínimo, agenda propia)
         ├─ 6 titulares COMUNICACIONES (A mínimo, R3×3)
         └─ 2 RT plenos y apoyo (T mínimo, SG5×8 flexible)
```

Jefe orgánico dirige preparación, asignaciones internas, evaluación y prioridades profesionales, reporta al jefe divisional. MANDO efectivo conserva autoridad durante guardia, determina criticidad y prioridades; CO/autoridades competentes conservan decisiones oficiales, diplomáticas, misión, rescate, rendición y alertas según reglas existentes. RT adquiere responsabilidad de estación solo por asignación, aptitud, competencia, permiso y aceptación efectiva de entrega. Interino de jefatura T mínimo y competencia directiva, nombramiento, vigencia y origen protegido; no rango/puesto automático. Jefe no segundo titular ni reserva por defecto. No duplicar ayudantes ING-07, RT Táctica, SENSORES, CONN, Seguridad, CIENCIA ni PED. No equipo de inteligencia, segunda consola o segunda guardia permanente. Cargos especiales Riker/Data mantienen tratamiento anterior; no nuevas plazas por ellos.

| Servicio | Alférez mín. | Teniente mín. | R | SG flexible | Agenda propia | Total |
|---|---:|---:|---:|---:|---:|---:|
| Puente |6|0|6|0|0|6|
| Jefatura |0|1|0|0|1|1|
| Relevo y apoyo |0|2|0|2|0|2|
| **Total** |**6**|**3**|**6**|**2**|**1**|**9**|

Seis BR-T1-05…BR-T6-05 están en los48 titulares del puente; tres altas netas de catálogo ya ratificadas (COM-01 +1, COM-06 +2). No nueve altas netas. Cinco CSV preexistentes 1071 filas−18 compartidas=1053; seis CSV1080 filas−24 compartidas exactas=**1056 únicas**. Puente66 (48+18 reservas Mando), ING348, GDO151, SEG484, TAC22, COM9. PED excluido. No población final de la nave.

CSV UTF-8, cabecera SEG-08 exacta18 campos. Seis filas BR literales, tres nuevas etiquetas locales COM-JEFE, COM-RT1/2, no IDs runtime. Nombres Por asignar, grado personal e historial vacíos, no identidades, retratos o expedientes inventados. COM-JEFE enlaza ING-JEFE, dos relevistas enlazan COM-JEFE. BR responsable_ref vacío preservado; equivalencia documental orgánica al jefe en anexo, no autoridad de guardia. Los campos nuevos de régimen, turno y descanso distinguen SG flexible planificado; R1/R2 son etiquetas de patrón, no turno permanente ni nuevo equipo. S/D y L/M son días operativos de referencia; Gamma corresponde al civil siguiente. No cambiar régimen a SG fijo o inferir horarios personales. El perfil técnico de jefe y cualificaciones exactas siguen pendientes; comunicaciones_officer existente no equivale por sí solo a cargo de jefe o licencia. No alterar catálogo técnico.

## 3. Servicio automático y actividad profesional

**El jugador solicita comunicación con X, recibe aviso de comunicación entrante de Y y accede directamente al intercambio autorizado.** El juego gestiona establecimiento, ruta, parámetros, traducción, seguridad, recepción y presentación sin minijuego, incluso si jugador destinado a COM. Negativa, retraso o limitación real se comunican automáticamente; no interlocutor obligado, entrega por envío, acceso universal o avería inventada. Puede continuar jugando ante espera legítima. Comunicaciones ordinarias no dependen de operador, animación, pausa, ausencia o cámara. Separar estado técnico, atención humana y criticidad; si falta profesional para tarea reservada, escalado/pendiente legítimo y hueco registrado, no fingir intervención ni cortar arbitrariamente el servicio. No equiparar tráfico con trabajo manual.

| Perfil | Actividad profesional autónoma | Límite |
|---|---|---|
| Titular R | Aceptar relevo, supervisar estado pertinente, atender excepciones, coordinar, asesorar, registrar e informar hechos reales y transferir pendientes | Sin tarea por cada mensaje, sin leer conversación privada por defecto; no mando ni especialista universal. |
| RT SG | Relevo pleno temporal, apoyo compatible, preparación e informes, seguimiento, formación, mentoría si designado | No doble ocupación, no segunda guardia por defecto; agenda y origen protegido, disponibilidad real. |
| Jefe | Organización, preparación, cualificación, evidencias F11, coordinación divisional, necesidades y evaluación | No segundo operador ni instructor automático, no potestad institucional por cargo. |

COM-02: liberación breve solo autorizada y segura cuando no crítica; si crítica, relevo efectivo antes de salida prevista. SENSORES técnico breve habilitado/liberable, no simultáneamente TÁCTICA ni para cubrir formación/guardia plena. COM→CONN solo habilitación vigente real y origen protegido; formación complementaria no obligatoria para titular COM. Baja súbita puede producir hueco profesional, gestionar con MANDO/Medicina sin forzar al incapaz. Ausencia prolongada mediante candidato pleno asignado, descanso y origen protegido. No libres/saliente, jefe o reserva ajena por organigrama.

COM-03: canales internal/direct_subspace/relay_subspace/tight_beam/broadcast/distress y estados existentes por dominio; no tercer vocabulario, fórmula física, latencia, cobertura técnica, repetidor o capacidad inventada. Distinguir identidad, enlace, envío, recepción, comprensión, respuesta, acceso y orden. Almacenamiento/reenvío cuando contrato y condiciones lo permiten. CONN dirige vuelo, GDO logística, ING confirma/repara, OPS recursos, SENSORES detección/DEC-0021, CIENCIA interpretación, PED independiente. MANDO decide primer contacto/representación dentro de protocolo; no crear poderes por abrir canal.

COM-04: seis estados de idioma existentes y ocho etapas de bootstrap, matrices persistentes, traducción parcial/literal e incertidumbre real; castellano de interfaz no idioma diegético. Cifrado/autenticidad/acceso/traducción/recepción separados. S18/SEG competencia de acceso/investigación, LEG/S22 jurídica; no sanción automática. Socorro prioritario incluso con origen incierto, avisos legítimos, alertas normal/yellow/red/blue según reglas; azul específica, no escala superior ni alerta por recepción. Medicina, ING, SEG, GDO, CONN, TÁCTICA/S09 y MANDO conservan decisiones. No técnicas reales de intrusión, cifrado, interferencia o combate.

CoreRPG mantiene verdad, tiempo, identidades, estado, permisos, agenda, conocimiento, consecuencias y persistencia. HOST/UE/S02 proyectan; actividad lógica y visible coherentes, no duplicar hechos al materializar o restaurar. Reusar modelos existentes y F04/F05/F11, S14/S18, S12/S15 y registro/handoff; no crear motor, contrato, cola, permiso o estado nuevo. [Anexo](./COM-07_ANEXO_PERFILES_INTERFACES_Y_QA.md) consolida interfaces y QA.

## 4. Cuadrante, suficiencia y contingencias ratificadas

Reproducido desde CSV y patrón COM-06:42 días/126 guardias,21 jornadas R por titular,7 por franja,1008h nominales y descanso cíclico mínimo24h; dos SG flexibles, cada uno30 jornadas/10 por franja,240h, descanso nominal mínimo16h; 60 guardias con RT (20 A/B/G cada una),66 sin RT (22/franja). 1488h nominales sin jefe; jefe240h de agenda hipotética separada. No disponibilidad efectiva por mero horario. A2 sustituye alternativas +0/+1/+3/+6, no segunda guardia permanente. Reasignación temporal a patrón R para baja conocida autorizada, sustituir agenda anterior y verificar bordes/descanso, no sumar calendarios.

T1 D1–14 ocho guardias, fijo2 con RT; espejo R1 de21 jornadas en vez de30 permite cubrir nominalmente ocho, R2 conserva30; T1/T2 D1–14 16 guardias distintas, fijo4, dos espejos cubren nominalmente16 sin reserva independiente restante. Interino R1 semana1 retira5 SG, R2 conserva5; no simultaneidad. 66 sin RT no equivale a fallo automático ni tasa real; baja imprevista crítica puede dejar déficit, incluido D3 Gamma. No N-1/N-2 ni suficiencia efectiva. Revalidar tránsito, frontera, entrega, pausas, criticidad, competencia, permisos y medios reales. Registrar intervalo y pendiente sin inventar cobertura. Revisión futura si demanda humana efectiva muestra necesidad persistente no resuelta; no techo arbitrario ni incremento automático.

Carga residual única hipotética245h/42 días (126 internas+70 externas+49 excepciones), A/B/G110/155/85min, no medir por mensajes. Neto415min/jornada supuesto, R871,5h+RT415h=1286,5h. Formación retira37h, neto1249,5h, saldo1004,5h antes de cobertura exclusiva; sensibilidad970,2h después de28h+6,3h de cobertura, no margen libre efectivo. Punta495>415 déficit80 sin RT; ventana60/25 déficit mínimo35 con1,10 con2; ventana40/20 déficit20 con1, posible cobertura con2 si realmente disponibles. Preservar déficits anteriores, no sumar escenarios como tasa ni ocultar ventanas con saldo agregado. Jefe27h/sem frente35h25 netas, curso+mentoría nueva36h30 déficit1h05, pico37h déficit1h35, +40%37h48 déficit2h23. Apoyo divisional compartido sujeto a agenda. No añadir supervisor, instructor, operador de relés ni lingüista por simetría.

## 5. Preparación, medios y representación

S14/F11: 9×4h=36h actividad,4,5h tránsito hipotético,40,5h agenda. Dos grupos teóricos 9h sala/10h mentor sin aforo; testigo conservador nueve individuales40,5h sala/45h mentor, seis R con RT programado, dos RT y jefe en jornada, sin solapes de ventanas. No agenda aprobada, mentor no identificado, no garantizar sala/competencia ni sustituir pausas por curso; reprogramar si origen no cubierto. Sesión R280min, RT270min, retirada total37h; intervalo de prueba R margen7, RT72, frontera+10 puede producir déficit3 en R. Simulación aislada REAL/HOLÓGRAFO, evidencia individual, no XP/licencia automática ni efectos de alerta, daño, traducción real o misión. Formación cruzada SENSORES/CONN y mentoría real según OPR/F11, no rango ni afinidad como habilitación.

Conservar puesto COM del puente, comunicadores/PADD/terminales autorizados, sistemas de enlace/traductor/registro y espacios de reunión/holocubiertas compartidos. No nuevo centro, despacho exclusivo, segunda consola ni laboratorio. Puente A, geometría final pendiente. Galaxy 6,08×10,76×4,90m envolvente histórica no aforo/activo integrado; hueco multicubierta, ubicación, acceso, tránsito y demanda conjunta ocio/formación pendientes al cierre S05. Voyager escala no validada. Uniforme Operaciones mostaza y PIP por grado real, equipo autorizado S15/S18, no prenda especial ni nombre/retrato inventado. HOST/UE representación según relevancia, estado y presupuesto medido, sin reducir plantilla por GPU.

## 6. Entrega y puerta de control

Catálogo validado de nueve plazas/18 campos, seis BR literales, tres nuevas claves sin colisión, unión1056, jerarquía sin ciclos/huérfanos en unión y equivalencias, perfiles/régimen/origen/rango mínimo comprobados, cinco CSV anteriores intactos. Regeneración del cuadrante y testigos de formación desde CSV/anexos, no prueba runtime. [Anexo](./COM-07_ANEXO_PERFILES_INTERFACES_Y_QA.md) aporta verificación y16 oráculos futuros NOT_RUN además de los previos. Pendientes: habilitaciones, mapeo cargo/credenciales, integración automática, acceso/privacidad, cobertura efectiva y tiempos, medios/mentor/agenda, demanda real, S14/F11, QA y auditoría transversal S05. No modificar portal sin orden separada, preservar nombres/rangos/retratos/historiales existentes y conciliar por plaza. **Solicitar dictamen independiente COM-07 y cierre departamental en diseño.** Después corresponde Proyecto Especial Defiant, solo tras ratificación y autorización específica. No iniciar PED/Ciencias, no fusión #288, sin Codex/MSI, runtime, contratos, workflows, portal ni otros sistemas.


### Ratificación COM-07 y cierre documental de Comunicaciones — 13/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7675500809). **COM-01–07 RATIFICADAS (7/7), Comunicaciones cerrada en diseño, sin subsanaciones.** COM-07 +0; nueve plazas:6 BR-Tn-05 alférez mínimo compartidas exactas,COM-JEFE T agenda propia,COM-RT1/2 T SG5×8 flexible planificado R1/R2. **1056 plazas únicas parciales=1080−24**, tres netas respecto1053, cinco CSV anteriores intactos. Validación independiente:18 campos, nueve claves únicas, duplicados exactos BR-Tn-02/04/05/08,1000 referencias explícitas y56 raíces, cero ciclos/huérfanos incluso con equivalencia orgánica BR-Tn-05→COM-JEFE, sin alterar filas; nombres Por asignar, grado real e historial vacíos. Régimen flexible conserva patrón y descanso de día operativo, Gamma civil siguiente; no inferir franja fija. Cuadrante42 días/126 R/1008h,60 SG/480h,20/franja,66 sin RT no son cortes del servicio; descansos24/16h; nueve alumnos,40,5h agenda,40,5h sala/45h mentor testigo condicionado. Carga245h hipotética, déficits y contingencias preservados, sin suficiencia efectiva/N-1/N-2. Servicio automático permanente, NPC autónomos sin micromanejo ni tareas artificiales; autoridad, privacidad, competencias, medios compartidos, mostaza/PIP real, S14/F11 e interfaces ratificados. 16 oráculos nuevos y anteriores NOT_RUN. [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49122293470). CSV listo; incorporación a Portal Enterprise autorizada por orden expresa separada del cierre, conservar datos e identidades y reconocer SG flexible. Prevalece sobre estados históricos, preservar evidencias. Sin Codex/MSI, runtime, contratos, fusión #288 ni inicio PED/Ciencias sin autorización específica.
