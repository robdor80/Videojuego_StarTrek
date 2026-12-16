# S05 — TAC-07: consolidación, catálogo CSV y expediente final de Táctica

**13/12/2026 | MUY ALTA | Ratificada y cerrada en diseño.** TAC-01–06 ratificadas; [acta TAC-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7670492106), [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49008076204), base `2173d3c773bda62c61e31df0ff2b00b47e938f7b`. Autorización expresa del propietario para TAC-07. **+0 nuevas plazas: 22 Táctica y 1053 plazas únicas parciales ratificadas.** [CSV individualizado](./TAC-07_CATALOGO_PLAZAS_TACTICA.csv) y [anexo de perfiles, interfaces y verificación](./TAC-07_ANEXO_PERFILES_INTERFACES_Y_QA.md). No autoaprobar TAC-07 ni iniciar Comunicaciones hasta dictamen; no se declara S05 cerrado.

## 1. Decisiones vigentes y fuentes

| Bloque | Decisión ratificada | Evidencia |
|---|---|---|
| TAC-01 | +1 jefe TC mínimo, cargo existente chief_tactical_officer, agenda propia, seis BR conservadas | [Ficha](./TAC-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7654313482) |
| TAC-02 | +9 T RT, sustitución plena y apoyo compatible, 3 por franja | [Ficha](./TAC-02_SERVICIO_OPERATIVO_COBERTURA_Y_APOYO.md), [acta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7655627796) |
| TAC-03 | +0, preparación y disponibilidad profesional, recursos y estado técnico separados | [Ficha](./TAC-03_DISPONIBILIDAD_DEFENSAS_RECURSOS_COORDINACION.md) |
| TAC-04 | +0, evaluación, conocimiento, alertas, misiones y autonomía NPC, DEC-0021 | [Ficha](./TAC-04_EVALUACION_ALERTAS_MISIONES_COORDINACION.md) |
| TAC-05 | +0, preparación S14/F11, Centro Táctico como apoyo compartido, mostaza | [Ficha](./TAC-05_PREPARACION_MEDIOS_INSTALACIONES_APOYO.md) |
| TAC-06 | +6 T RT A2, 5 por franja, 22 plazas, no A0/A1/A3 | [Ficha](./TAC-06_AUDITORIA_INTEGRAL_SUFICIENCIA_RELEVOS_RESERVAS.md), [calendario](./TAC-06_ANEXO_CUADRANTE_42_DIAS.md), [escenarios](./TAC-06_ANEXO_ESCENARIOS_Y_FORMACION.md) |
| TAC-07 | +0, consolidar sin alterar diseño, censo ni autoridad | Este expediente y CSV |

TAC-03–05 [ratificación conjunta](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7657020351). Las decisiones posteriores prevalecen sobre cifras anteriores de expedientes, que se conservan como trazabilidad. No sumar 9 RT anteriores y 15 finales: son los mismos nueve más seis. No añadir Brixon, SENSORES, ayudantes divisionales, mentores, Seguridad ni PED.

## 2. Organigrama y autoridad

```text
Capitán / CO institucional efectivo
 ├─ Primer Oficial: dirección ejecutiva transversal
 └─ Jefe de Ingeniería y de la división Operaciones (C)
     ├─ Ingeniería
     ├─ Gestión de Operaciones
     ├─ Seguridad (Charles Brixon, C y Segundo Oficial institucional)
     ├─ Táctica — jefe TC mínimo (1, agenda propia)
     │   ├─ Titulares TÁCTICA del puente (6 T R; uno por guardia)
     │   └─ RT: relevos plenos y apoyo (15 T SG)
     │       ├─ Alpha: 5
     │       ├─ Beta: 5
     │       └─ Gamma: 5
     └─ Comunicaciones (desarrollo posterior)
```

Jefe orgánico dirige preparación, asignaciones internas, evaluación y prioridades profesionales; reporta al jefe divisional y coopera con MANDO. No adquiere autoridad del CO ni del oficial al mando de puente por rango, presencia o cargo. Durante guardia, el titular efectivo responde a MANDO; RT solo adquiere responsabilidad de estación por asignación, habilitación y aceptación de entrega. Cinco por franja no son cinco jefes o cinco operadores de puente; no se crea coordinador permanente ni segundo puesto. Primer Oficial y Brixon no son plazas TAC. Interino de jefatura T mínimo, competencia directiva acreditada y acto formal de nombramiento, vigencia, entrega y origen protegido; descontar su agenda incompatible, no ascender ni conceder mando institucional automáticamente. Sucesión del CO conforme F04, no se modifica. Jefe titular por asignar; no identidad, rango personal, retrato ni historial inventado.

## 3. Censo reconciliado

| Servicio | TC mín. | T mín. | R | SG 5×8 | Agenda propia | Total |
|---|---:|---:|---:|---:|---:|---:|
| Jefatura |1|0|0|0|1|1|
| Puente |0|6|6|0|0|6|
| RT Alpha |0|5|0|5|0|5|
| RT Beta |0|5|0|5|0|5|
| RT Gamma |0|5|0|5|0|5|
| **Total** |**1**|**21**|**6**|**15**|**1**|**22**|

Seis BR-T1-04…BR-T6-04 ya estaban en 48 titulares puente; quedan literalmente iguales (18 campos y referencias existentes). 16 altas netas en unión documental (1 jefe+15 RT), 10 por TAC-01/02 y6 por TAC-06, TAC-07 +0. Catálogos: puente66 (48+18 reservas Mando), ING348, GDO151, SEG484, TAC22; suma1071 filas, 18 repetidas exactas (6 OPS,6 ING,6 TAC), **1053 plazas únicas**. También 1037+16=1053. Seguridad484, Ingeniería348, Gestión151 y 48 titulares intactos. Cargos especiales Riker/Data siguen tratamiento anterior; no incorporar ni duplicar PED ni estimar población final.

CSV UTF-8, cabecera 18 campos idéntica a SEG-08, una fila por plaza. TAC-JEFE etiqueta de exportación nueva, no ID runtime; enlaza ING-JEFE existente. RT-A1…A5, RT-B1…B5, RT-G1…G5 reutilizan etiquetas del cuadrante. Supervisor TAC-JEFE para RT, sin coordinador por franja inventado. BR conserva responsable_ref vacío por igualdad exacta; vínculo orgánico explícito en anexo (seis BR → TAC-JEFE), no autoridad viva ni alteración de fuente. No reemplazar datos existentes en portal, no publicar el CSV como manifiesto de personas reales; los 22 nombres son Por asignar, grado personal e historial vacíos. Las etiquetas de especialidad/perfil son objetivos, no licencias. No añadir campo 19.

## 4. Servicio, cobertura y vida del NPC

| Función | Titular R | RT SG | Jefatura |
|---|---|---|---|
| Recepción y continuidad | Revisa asignación, órdenes, estado conocido y pendientes, acepta entrega | Comprueba disponibilidad, ubicación, cualificación y prioridad | Revisa incidencias y cobertura, no toma la consola por rango |
| Jornada tranquila | Supervisa e informa solo hechos pertinentes | Apoyo documental, coordinación y familiarización compatibles; relevos | Dirección profesional, agenda, evidencias, coordinación divisional |
| Preparación | Comprueba disponibilidad conocida, solicita información y recursos | Contrasta datos permitidos y sigue solicitudes | Prioriza necesidades y comunica restricciones |
| Cambio de situación/alerta | Evalúa información conocida y asesora a MANDO, actúa dentro de autoridad y capacidad | Releva o apoya según agenda y permiso | Coordina preparación, no ordena por defecto alertas ni decisiones del CO |
| Misión | Recibe órdenes y tareas, informa resultado conocido y pendientes | Briefing/debrief y apoyo autorizado | Revisa evidencia profesional separada del éxito de misión |
| Pausa/ausencia | Entrega efectiva antes de salida prevista; incapacidad puede producir hueco | Acepta relevo pleno y deja tarea incompatible | Gestiona carencias y sustituciones sin usar libres como reserva |
| Final | Transfiere asuntos persistentes y responsabilidad | Cierra o entrega apoyo, recupera agenda | Seguimiento y replanificación conforme autoridad |

No crear actividad artificial para ocupar ocho horas: en guardia tranquila cabe supervisión lógica, comunicación relevante y actividad personal compatible. No se ordena a todos los RT estar permanentemente en puente o Centro Táctico. Core valida ubicación, tránsito, disponibilidad, tareas, permisos y consecuencias. HOST/UE muestra conductas derivadas con animaciones, desplazamientos, diálogos y LCARS pertinentes cuando se materialicen; no fija rutas o animaciones sin activos/navmesh, no genera hechos ni cambia resultados por cámara. No se implementan árboles de comportamiento, controladores ni contratos aquí. Véase mapa de tareas y oráculos del anexo.

## 5. Agenda y suficiencia consolidada

R 3×3 seis titulares, ciclo de seis días y 21 jornadas/42 días cada uno; guardias Alpha08–16, Beta16–00, Gamma00–08 del día civil siguiente. RT 5×8 fijo, cinco por franja, descansos civiles RT1 L/M, RT2 X/J, RT3 V/S, RT4 D/L, RT5 M/X, según TAC-06. Jefe agenda propia, no capacidad RT. Las 126 guardias tienen 54×3 RT y72×4 RT (4–5 efectivos nominales incluyendo titular). 450 jornadas RT/3600h,126 jornadas R/1008h,4608h nominales sin jefe. Descanso nominal cíclico mínimo R24h/RT16h; no acredita fronteras, presencia, aptitud o transferencia. Si hipótesis de agenda propia 240h, total4848h ilustrativo, no reserva.

Carga integrada 518h/42 días (260/300/180 min por A/B/G), reemplaza 392h TAC-03. 425min netos RT por jornada bajo supuesto 55min propios; 83min relevo de pausas titular y490min testigo ausencia completa con transferencia interna. No sumar ambas cargas del mismo titular. 0 guardias con déficit crítico aritmético en inyección titular ausente+1 RT indisponible; 36/126 con déficit agregado si además apoyo doble, 54/126 con déficit crítico al perder dos RT y titular. No son tasas observadas ni certificación N-1/N-2 física. Carga diferible solo con prioridad/plazo/autoridad legítima, preservar cola y escalar necesidades. A3 +9 no ratificada, revisar si ventanas/carga real lo exige. No usar libres, saliente, SEG, Marines o jefe como reserva ordinaria, ni duplicar SENSORES con Comunicaciones. Relevo técnico breve SENSORES primera opción condicionada a competencia suficiente, origen liberable y alcance; si no, RT pleno; rango por sí solo no habilita. Incapacidad súbita: hueco hasta llegada y aceptación real, Medicina y MANDO gestionan; no ordenar permanecer a incapaz.

## 6. Formación, instalaciones y uniforme

Reusar SEC y F11, objetivos según perfil, mentoría individual/colectiva con autoridad y evidencias; no licencia, XP, ascenso o sanción automática. S14 holocubiertas compartidas: 22×4h =88h actividad, 99h agenda con tránsito hipotético. Cuatro sesiones teóricas (18h sala/20h instructor) frente testigo conservador 12 (54h sala/60h instructor); no sumarlas ni afirmar reservas aprobadas. Instructor como función compatible, no plaza; evitar doble agenda y registrar interrupción, evaluación y recuperación. No modificar estado operativo por simulación ficticia. Capacidad y número global al cierre S05; conservar permisos, agenda y ocupación real.

Centro Táctico de Control apoyo compartido A/L, envolvente histórica 5,71×11,69×3,95m; no cubierta, activo, acceso, geometría útil, aforo o equipamiento instalado acreditados. No segunda guardia ni asignación permanente. Reutilizar puente, espacios comunes autorizados y holocubiertas; medios bajo ING/GDO/SEG/S15. Uniforme reglamentario Operaciones mostaza, PIP por grado real, protección según actividad; QA UE posterior (anclaje, materiales, LOD, continuidad). No nuevos activos ni armamentos por documento.

## 7. Integración y cierre

Táctica gestiona personas y preparación profesional; no duplica S09, estado técnico ING, inventario GDO, protección interior SEG, recursos OPS, conocimiento SENSORES/Ciencias, canales Comunicaciones, autoridad MANDO o PED. CoreRPG autoritativo en estado, identidad, agenda, ubicación, competencia, órdenes, conocimiento, resultados y persistencia; HOST/UE representan, no deciden. F04/F05/F11, LEG/S22, S18, S12, S14 y S02 se reutilizan según sus competencias. DEC-0021 identificación/análisis inmediato completo de contactos ordinarios detectables; incertidumbre de intención no justifica ocultación artificial. No nuevas alertas, ni permiso automático por alerta/clasificación. Táctica no decide justicia, ascenso, recursos ni consecuencias fuera de su competencia.

Entregables: expediente, anexo y CSV, CONTROL, hoja de ruta, orden departamental y norma de catálogos. Validación documental reproducida sobre las cinco fuentes y cuadrante; QA runtime NOT_RUN. Pendientes: habilitaciones, rutas/fronteras, pausas, política anual, demanda/carga simultánea, disponibilidad técnica, mentor, holocubiertas, evaluación, instalaciones, representación, integración global S05. No se ocultan con cierre de diseño. No cambio de contratos, workflow, runtime, portal, otras PR o sistemas; sin Codex/MSI ni fusión.

**Dictamen solicitado: ratificar TAC-07 +0 y cerrar Táctica en diseño con 22 plazas, 1053 unión parcial; no certificación física/funcional.** Solo tras resolución y autorización específica podrá abrirse Comunicaciones.


### Ratificación TAC-07 y cierre documental de Táctica — 13/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7670700308). **TAC-01–07 ratificadas (7/7), Táctica cerrada en diseño, sin subsanaciones.** TAC-07 +0; 22 plazas:6 titulares puente,15 RT SG (5/franja),1 jefe TC agenda propia, mínimos21 T/1 TC. **1053 plazas únicas parciales Enterprise =1071−18**, 16 nuevas fuera del puente respecto a1037. CSV 22 filas/18 campos, seis BR idénticas, cero duplicidades indebidas, ciclos o huérfanos; cuatro CSV previos intactos; nombres Por asignar, grado real e historial vacíos. Ratificados organigrama, tareas NPC, autoridad, formación, medios, vestuario e interfaces. Cuadrante reproducido desde CSV:126 guardias,54 de3 RT/72 de4; déficits residuales A2 preservados. 16 oráculos TAC-07 y anteriores NOT_RUN; sin suficiencia efectiva/N-2. [CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49098372411). Incorporación a Portal Enterprise autorizada por nueva orden expresa del propietario, trabajo separado del cierre, preservar identidades y datos existentes. No fusionar #288 ni iniciar Comunicaciones sin autorización específica; sin Codex/MSI. Prevalece sobre estados históricos de entrega; no alterar evidencias.
