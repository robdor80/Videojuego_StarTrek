# S05 — GDO-03: Megahangar II — operaciones de tierra, carga, descarga y pasajeros

**11/12/2026. Estado:** ratificado y cerrado en diseño por Control Maestro General (véase resolución final); profundidad ALTA. GDO-01/02 ratificados y cerrados en diseño según [dictamen oficial #288](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628094203); 26 profesionales GDO (20 fuera puente) aprobados. GDO-03 autorizado oficialmente por propietario y Maestro. **+54 plazas SG ratificadas**. Publicación exclusiva #288, rama documental; #274 integración por hitos. Sin implementación.
**Ámbito:** Enterprise-D modernizada (Valhalla/Galaxy Refit A2).
**Base:** [GDO-01](./GDO-01_ORGANIZACION_JEFE_DEPARTAMENTAL.md), [GDO-02](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md), [orden megahangar](./PENDIENTE_GESTION_OPERACIONES_MEGAHANGAR.md), [hoja de ruta](./HOJA_RUTA_GESTION_OPERACIONES_GDO01_GDO08.md), [vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md), [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md). Fuente inicial e349a43706f9f1f694f954a015651733a8e0b829.

## 1. Misión y fronteras

Ejecutar físicamente servicios de tierra del megahangar y transferencias autorizadas: preparación de plazas, recepción y despacho de pequeñas naves, manipulación y tránsito local de mercancías, equipajes, suministros, embarque/desembarque, orientación, registro y entrega de pasajeros/visitantes, preparación logística de misión, cierre de servicios y comunicación de incidencias. Actuar por necesidad real sin jugador. No inventar tráfico, mercancía, visitantes ni trabajo para llenar escenario.

H01–03 del centro de control y responsable institucional ya aprobados; GDO-03 es fuerza ejecutora bajo esa organización, no nueva jefatura. H02 asigna/reserva plaza y confirma estado; H03 coordina solicitudes y preparación; H01 dirige servicio local y prioriza conforme alcance. Responsable institucional fija directrices, no dirige simultáneamente guardia sin relevo. Los equipos confirman hechos de su ejecución, no autorizan vuelo, cambian capacidad o declaran entrega por iniciativa narrativa. Control de vuelo/Mando conserva tráfico, autorización profesional de maniobra y pilotos; CONN maniobra Enterprise; OPS recursos globales; MANDO misión/prioridad; Ingeniería mantiene y certifica parte técnica (291 ya aprobados); Seguridad identidad/acceso/protección y custodia restringida; Comunicaciones canales; Medicina aptitud y pacientes. Defiant y Marines excluidos de megahangar y plantilla ordinaria, recinto propio y autoridad especial.

GDO-03 incluye **recepción, zona temporal y entrega al servicio receptor** de carga/pasajeros, no gestión de todo almacén o suministro de nave. GDO-05 conserva aprovisionamiento, almacenamiento general, distribución posterior, reposición y personal asociado. No duplicar equipos, inventario, custodia, tránsito, ni reservar mercancía dos veces. GDO-04 operadores de transporte y condiciones de transportador; no crear operadores aquí. GDO-06 preparación de misión transversal, no duplicar coordinación de H03.

## 2. Automatización y límites del siglo XXIV

Reusar [capacidad tecnológica](../../gameplay/technology/technology_capability_contract.json), [computación/automatización/replicación](../../gameplay/technology/computation_holography_replication_contract.json), [transporte](../../gameplay/transporters/transporter_operation_contract.json), [inventario](../../gameplay/logistics/resource_inventory_state.json). No trasladar ratios de aeropuertos terrestres actuales. La computación puede ayudar a cotejar manifiestos autorizados, sugerir plazas/itinerarios, detectar discrepancias y planificar; operadores validan decisiones de su ámbito y Core verifica estado. Medios asistidos compatibles (plataformas/carros, elevación, ayudas de manipulación, transporte de carga autorizado) son capacidades a comprobar, no catálogo de activos existentes. Si existen, reducen acarreo manual repetitivo, no eliminan preparación, comprobación, vigilancia, tránsito, protección y entrega. Transportador requiere plataforma/era, patrón/destino, energía, autorización, interferencia, campos y estado; no sustituye automáticamente todos los movimientos, ni duplica entidades. Replicación limitada por patrones, energía, materia, capacidad y permisos; no crea toda pieza, medicación, carga única ni stock gratuito.

Ejemplos: contenedores compatibles se trasladan con medios disponibles por dos operarios según requisitos reales; sin medio apto, no simular levantamiento arbitrario ni añadir trabajadores como sustituto de capacidad física. Manifiesto digital puede reducir registro repetido, pero discrepancia de identidad, autorización o destino exige verificación competente. Pasajero puede ir solo por ruta permitida o ser acompañado si condición/protocolo lo exige; no asignar escolta individual a todos. Sin automatización válida, replanificar/limitar y medir carga antes de aumentar plazas. No robots/hologramas ubicuos, nuevos medios, stock, velocidad, masa o tiempos de servicio inventados.

## 3. Dotación propuesta: 54 profesionales de Servicio General

| Franja fija | Equipos adscritos | Personas en plantilla |
|---|---:|---:|
| Alpha 08–16 | 3 | 18 |
| Beta 16–00 | 3 | 18 |
| Gamma 00–08 | 3 | 18 |
| **TOTAL** | **9** | **54** |

Cada equipo estable de seis, SG 5×8 como hipótesis de diseño y dos descansos escalonados; no pertenencia a seis turnos 3×3 ni multiplicación posterior. Mantener servicio 24/7 por llegadas/salidas justificadas, transferencias urgentes, atención a nave dañada o entrega médica en cualquier franja. No afirmar demanda idéntica en las tres; distribución inicial simétrica antes de medir. No crear equipo de atención al pasajero independiente ni mando intermedio permanente. H01 dirige servicio, H03 coordina encargos y medios; responsable institucional conserva gestión del personal. Jefes locales son parte de equipos, no nueve jefaturas orgánicas.

Alternativas: +18 (un equipo por franja) a 5 jornadas deja 2 días/franja sin equipo, sin concurrencia; +36 (dos por franja) aporta 10 equipos-jornada/semana/franja frente a 14 necesarios para dos diarios; puede cubrir al menos uno con descansos disjuntos, pero no dos cada día. +54 (3 por franja) aporta 15 frente a 14, cubre dos completos programados todos los días y un tercer equipo una jornada de ejemplo. +72 (4 por franja) aporta 20 frente a 21 necesarios para tres diarios; aporta margen de seis jornadas sobre mínimo de dos, pero no justificar antes de conocer carga y automatización. Alternativa rotatoria: dos equipos completos de seis por guardia ×6=72; evita patrón SG pero no aporta sustitutos extra por sí misma. SG +54 protege continuidad de referencia con menos plazas y flexibilidad de tareas diferibles; +54 es hipótesis a ratificar, no ratio ni suficiencia medida. Revisar concentración de demanda por franja en GDO-07/08, no cerrar techo.

## 4. Composición de cada equipo y habilitación

| Función por equipo | Rango mínimo | Por equipo | Total | Cometido |
|---|---|---:|---:|---|
| Jefe de equipo de tierra | Teniente júnior | 1 | 9 | Dirigir ejecución, verificar condiciones y asignaciones, coordinar con H03, detener trabajo inseguro, registrar cierre/entrega y relevo; experiencia F11 y evaluación favorable |
| Operador de manipulación de carga | Alférez | 2 | 18 | Preparar, comprobar condición, manejar medios habilitados y asegurar/entregar mercancía y equipaje conforme tarea |
| Operador de medios y traslado local | Alférez | 1 | 9 | Organizar material, operar medios internos habilitados, transitar, recibir/entregar físicamente y devolver equipo; no piloto/remolque de nave sin competencia |
| Operador de registro y recepción | Alférez | 1 | 9 | Contrastar manifiestos e identidad en ámbito permitido, registrar hechos y discrepancias, informar/derivar a Seguridad o receptor |
| Operador de atención y tránsito de pasajeros | Alférez | 1 | 9 | Orientar, gestionar embarque/desembarque, apoyo y acompañamiento autorizado, equipaje y entrega a receptor; no guardia de seguridad ni sanitario |
| **TOTAL** | | **6** | **54** | |

Todos GDO/Operaciones; 9 TJ +45 A como rangos mínimos, superiores si elegibles. Cualificación OPR según función, evidencia F11, aptitud y familiarización con instalación/medios y reglas de acceso; no curso equivale a habilitación. Los cinco operadores pueden formarse cruzadamente en carga, recepción o medios; no licencia universal de transporte, maquinaria, seguridad ni vuelo. Jefe habilitado y designado, experiencia relevante, liderazgo y comunicación; no ascenso automático. Suplencia jefe por profesional de rango/competencia exigidos, designación y cobertura; si no disponible, H01 reorganiza/asigna jefe apto de otro equipo solo si origen preservado o reduce capacidad. No ascender alférez ni declarar equipo completo por ausencia. No imponer años/XP, nuevos cargos runtime, IDs ni catálogo universal.

Equipos polivalentes: referencia de trabajo conjunto seis; pueden distribuir bloque de tres técnicos físicos + dos de pasajeros/registro + jefe que coordina, siempre que riesgos/ubicaciones, competencia, supervisión y condiciones permitan; jefe no presente simultáneamente en dos ubicaciones incompatibles. Si tarea requiere equipo completo, no dividirlo. Operador de registro puede atender recepción en terminal y dejar paso a otro cualificado, no estar a la vez en almacén. Si pasajeros y carga exigen supervisiones distintas, asignar dos equipos o secuenciar. No obligar a que cada llegada consuma seis profesionales si trabajo sencillo permite menos, ni asumir que toda operación se resuelve con seis. Ningún operador se asigna a una nave por mera plaza estacionada.

## 5. Cuadrante, cobertura efectiva y descansos

Ejemplo por franja civil, no calendario definitivo: equipo 1 descansa L/M, equipo 2 X/J, equipo 3 V/S. Domingo los tres programados. Puede desfasarse entre franjas, preservando mínimo de diseño de dos equipos programados antes de ausencias.

| Día civil | L | M | X | J | V | S | D | Total semanal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Equipos programados por franja | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 15 |
| Personas de tierra programadas | 12 | 12 | 12 | 12 | 12 | 12 | 18 | 90 jornadas-persona |

Gamma 00–08 corresponde al día civil siguiente al día operativo Alpha/Beta; consultar fecha de calendario correcta. 54×40=2160 horas-persona/semana nominales (360 horas-equipo); no horas útiles netas. Margen por franja una jornada-equipo frente a 14; si un equipo falta sus cinco jornadas, quedan 10 frente a 14, déficit 4 incluso redistribuyendo. Si falta un operador, equipo puede quedar incompleto para tareas de seis o licencia exigida; no contar 12 efectivos libres ni dos equipos completos disponibles por calendario. Cobertura nominal de megahangar GDO: 3 control +12–18 tierra =15–21 por franja antes de ausencias y agendas; jefe institucional no mínimo. Incluyendo OPS del puente, cuatro de control GDO (3 locales +1 puente) más tierra, 16–22; no son todos personal del hangar. Controladores Mando, Seguridad/Ingeniería/Comunicaciones/Medicina no contados.

Descansos protegidos, 5×8 SG fijo, relevos, bajas, permisos y formación replanificados según agenda/aptitud; sin usar libres como reserva habitual. GDO-07 define reserva, no anticiparla ni tomar ING-06 como propia. H03 organiza trabajos compatibles; H01 prioriza y comunica huecos; si un equipo se desplaza fuera de zona, no simultáneamente atiende otro frente. Relevo registra tareas abiertas, ocupación, permisos, manifiestos, cantidades, ubicaciones/custodia, medios, condiciones y riesgos; no reiniciar transferencias. Urgencia puede requerir movilización legítima, registrar orden/tiempo/fatiga y recuperación; no disponibilidad instantánea. Si carga lo permite, preparación, revisión de medios, formación, comprobación de reservas y apoyo diferible; no rondas o carga inventadas.

## 6. Flujo de operaciones de tierra

| Fase | Ejecuta y verifica | Resultado / condición |
|---|---|---|
| Solicitud de servicio | H03 recibe necesidad y estado de vuelo/servicio; jefe de equipo comprueba capacidad y plan | Orden/tarea válida, medios, personal y ventana; no inicio automático |
| Preparación de plaza | Equipo revisa zona y rutas, retira obstáculos autorizados, prepara medios/recepción y notifica a H03 | Confirmación real o impedimento; H02 mantiene reserva; no operar puerta/campo fuera de competencia |
| Llegada | Control de vuelo/piloto realizan maniobra; equipo permanece en área autorizada y segura | Solo tras aseguramiento efectivo y permiso, iniciar trabajo; H02 confirma ocupación |
| Recepción | Registro verifica conjunto autorizado, condición, discrepancias; pasajeros y mercancías se separan por flujo y riesgo | Manifiesto cotejado, entrega parcial o pendiente; Seguridad/Medicina restricciones |
| Descarga y traslado | Operadores usan medios válidos, registran entrega/ubicación/custodia; jefe coordina riesgos y tránsito | Material realmente en destino intermedio o receptor; no modificar propiedad por mover |
| Embarque/carga | Verificar personas/mercancías autorizadas, compatibilidad de carga, condición, espacio, medios y confirmación de receptor/piloto competente | Estado parcial/completo real, equipajes vinculados, no aprobación de vuelo |
| Preparación salida | Equipo termina tareas, entrega manifiesto confirmado y despeja ruta cuando corresponde | H03 confirma preparación real; H02 conserva ocupación; controlador Mando autoriza maniobra |
| Cierre/relevo | Entrega a receptor, devuelve medios, comunica incidencias y pendientes, revisa zona tras liberación efectiva | H02 libera solo tras salida verificada y aptitud, H03 cierra servicio comprobado; stock/custodia reconciliados |

La asignación de plaza sigue GDO-02, no otro registro local. Servicio puede interrumpirse por alerta, fallo, acceso, medio, prioridad o solicitud revocada; conservar estado parcial, no reinicio automático. Preparación terrestre no incluye reparación técnica, reabastecimiento de sistemas sensibles o pilotaje sin habilitación: GDO suministra/coordina, operador/Ingeniería realiza intervención técnica conforme autorización. No procedimientos reales de vuelo/carga peligrosa ni especificaciones ficticias de activos.

## 7. Mercancías, equipajes y custodia

Reusar [facility_transfer_job](../../gameplay/logistics/facility_transfer_job.json), [resupply_job](../../gameplay/logistics/resupply_job_model.json), [inventario](../../gameplay/logistics/resource_inventory_state.json), [objetos únicos](../../gameplay/inventory/persistent_unique_object_contract.json), [support_request](../../gameplay/logistics/support_request_model.json). Diferenciar pedido, manifiesto, reserva, recepción efectiva, ubicación temporal, tránsito, entrega y consumo. No acreditar recepción por solicitud ni consumir por traslado. Identidad de objeto único persiste (equipaje, equipo singular); mercancías intercambiables pueden quedar agregadas según contrato, con materialización contable y sin duplicidad. Registrar conjunto/quantities/condición real, procedencia, destino, autorización, custodio/usuario temporal y discrepancias cuando exista representación; no inventar campo nuevo ahora.

| Flujo | GDO-03 | Entrega y límite |
|---|---|---|
| Repuestos y componentes | Recibir, comprobar cantidad/condición aparente, proteger y trasladar | Ingeniería acepta compatibilidad técnica; GDO-05 organiza almacén/distribución general. ING-05 custodia técnica permanece |
| Suministros ordinarios | Descargar, clasificar, zona temporal y entrega autorizada | GDO-05 registra abastecimiento y receptor real; no doble entrada stock |
| Material médico | Gestionar transporte autorizado y condiciones requeridas | Medicina valida prioridad/aptitud y custodia especializada |
| Material restringido o peligroso | Preparación/traslado solo con competencia, protección, permiso y servicio receptor; segregar si discrepancia | Seguridad, Ingeniería/Táctica/Medicina según ámbito; no acceso por cargo ni manipulación improvisada |
| Equipaje personal/objetos únicos | Vincular al titular y manifiesto, preservar identidad, condición y ubicación, entregar a receptor legítimo | No declarar propiedad transferida por depósito/entrega; no acceso al contenido sin autorización |
| Carga de misión y devolución | Preparar conforme orden, cantidad, destino y capacidad, registrar parcialidad/sobrantes | GDO-06 planifica necesidad; GDO-05 custodia general, operador/autoridad acepta embarque; consumos solo efectivos |

Si 10 unidades hipotéticas solicitadas y 7 verificadas entregadas, registrar 7, tres pendientes; no inventar stock ni declarar todo completo. Si 2 de las 7 se dañan durante traslado, conservar historia, condición y cantidades efectivas conforme transacción; no deducir dos veces ni devolverlas como aptas. Discrepancia de manifiesto, sello/condición o identidad: bloquear parte afectada, comunicar autoridad y conservar custodia; permitir resto compatible solo si autorizado. No fijar volúmenes o límites físicos sin geometría/medios. GDO-03 responde hasta entrega efectiva a receptor, no gobierna después todo almacén o custodia clínica/táctica. Reservas de misión y reposición siguen política; conciliar en GDO-05 y carencia de préstamo/reserva por trabajo de ING-05; no crear otro inventario.

## 8. Pasajeros, visitantes y transferencias de personal

[crew_manifest_model](../../gameplay/ship_operations/crew_manifest_model.json) distingue tripulantes, civiles, pasajeros y asignaciones; [visitor_model](../../gameplay/facilities/facility_residency_tenancy_visitor_model_v0.1.json) aporta principios de llegada, razón, acceso, itinerario y no regeneración (modelo de instalación, verificar adaptación a nave); [S18 acceso](../../gameplay/access_control/s18_access_decision_contract_v0.1.json) propuesta no runtime, identidad, permiso, revisión y estado físico separados. No crear registro de residentes paralelo ni NPC por rellenar hangar. Visitante no se convierte en tripulante/residente por entrar; tripulante trasladado cambia asignación solo por sistema y autoridad apropiados; pasajeros no cuentan como plantilla. Manifiesto, presencia física, permiso de paso, condición médica y destino son distintos.

Recepción: cotejar identidad y conjunto autorizado con medios/datos permitidos, solicitar resolución de discrepancia por Seguridad; verificar destino/itinerario y capacidad, orientar/acompañar cuando autorizado. Embarque: verificar autorización vigente y conjunto real, registrar entrada/entrega a responsable de nave y manifiesto efectivo; pasajero ausente no sube virtualmente. El responsable de nave acepta condiciones de embarque y carga dentro de su competencia; control vuelo conserva permiso de maniobra. Transferencia de personal actualiza ubicación solo tras resolución real, asignación/manifest según sistemas existentes. Acompañamiento no concede autorización de puerta ni permite seguir a visitante a zonas restringidas; S18 separa ALLOW de apertura efectiva, seguir ruta autorizada; si ruta bloqueada, alternativa legítima o espera. No retener por voluntad de operador GDO; Seguridad decide medidas legítimas. Información personal, médica y diplomática por necesidad y permiso; no divulgar detalles ni omnisciencia. Medicina recibe pacientes y determina aptitud; personal GDO ayuda traslado dentro de orden sin diagnosticar.

Ejemplos: delegación diplomática recibida por responsable pertinente, GDO organiza llegada, equipajes y tránsito, Seguridad verifica acceso; familia de pasajero no genera cama o residencia sin capacidad y autorización; tripulante transferido va a destino real y no se añade automáticamente a cuadrante; paciente urgente requiere entrega clínica efectiva y prioridad válida, sin saltar comprobaciones. Pasajero que pierde salida mantiene identidad/ubicación y nueva planificación; no desaparecer al cerrar misión. Sin jugador, itinerarios y consecuencias persistentes.

## 9. Concurrencia, contingencias y dimensionamiento

| Escenario hipotético | Respuesta / límite |
|---|---|
| Una llegada con pasajeros y carga sencilla | Un equipo si competencias, supervisión y medios lo permiten; bloque físico + recepción/atención, H03 coordina. Si no compatible, secuenciar |
| Una llegada y una salida simultáneas | Dos equipos programados pueden asignarse uno a cada frente si rutas, permisos, medios y personal aptos; controlador Mando decide compatibilidad de maniobra. No asumir simultaneidad de vuelo |
| Dos llegadas y tercera petición urgente | H01/H03 repriorizan según riesgo y órdenes, aplazan tarea ordinaria en parada segura, usan tercer equipo solo si realmente programado/libre; no inventar capacidad |
| Carga voluminosa requiere dos equipos | Ambos pueden cooperar bajo dirección local explícita, sin contar otra llegada como cubierta; si falta medio o capacidad, alternativa autorizada, no compensar con fuerza arbitraria |
| Fallo de transportador/medio de carga | H03 coordina Ingeniería/GDO-04, usa alternativa compatible con capacidad y permiso o pausa; no teleportar material |
| Discrepancia de pasajero o carga restringida | Suspender parte, comunicar Seguridad/autoridad y conservar estado/custodia, no declarar acceso aprobado |
| Paciente de urgencia o evacuación | Prioridad autorizada, Medicina y Seguridad; adaptar medio/ruta y entrega efectiva, no sustituir atención clínica ni estimar capacidad de evacuación |
| Alerta, puerta o campo dañados, salida abortada | H01 limita uso, H02 conserva ocupación/bloqueo, control vuelo/CONN/MANDO actúan, equipo interrumpe seguro; preservar mercancía/personas realmente transferidas |
| Receptor/almacén sin capacidad | Zona temporal solo si apta y autorizada, o mantener origen/transferencia parcial y solicitar GDO-05; no volcar stock en pasillo |
| Dos operadores ausentes, jefe en descanso | Verificar perfiles/rangos, redistribuir si cobertura real o limitar servicio; no inventar equipo completo ni usar jefe H01 como operador de rutina |
| Cambio de guardia con equipo y equipaje pendientes | Transferir tarea, ubicación, custodia, permisos y medios reales; no duplicar objetos, reservas ni pasajeros |
| Defiant solicita operación | Derivar a recinto/autoridad especial, no usar megahangar ni contar personal PED |

No asignar número de naves/hora, tiempos de descarga, tasa de incidencias, cantidad de plazas ni aforos sin datos. GDO-07/08 medir o definir verificación de demanda por franja, simultaneidad, especialidades, ausencias, tiempo de preparación/tránsito/recepción/relevo, medios y rutas, conflictos con almacenamiento y controlador; justificar ajuste o redistribución, no automatizar plazas. Escenarios documentales, no pruebas runtime.

## 10. Instalaciones, medios y vestuario

Continuidad megahangar–Ingeniería y referencias B/C/G de [PR #265](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), envolvente histórica 140,81×210×25 m no superficie útil ni capacidad. No modificar modelos. Programa funcional, no plano: posiciones de nave y zonas de maniobra separadas de circulación terrestre; recepción/embarque, espera con capacidad y acceso, punto de registro/manifiestos, entrega de equipajes y mercancía, preparación y zona temporal segregada por condición/riesgo, rutas hacia almacenes y servicios autorizados, acceso técnico y vías de evacuación; medios de manipulación compatibles y puntos de retorno/custodia. No fijar número de mostradores, salas, muelles, puertas, vehículos, stock, cotas o rutas verificadas. No convertir pasillo o zona de vuelo en depósito. J hangar y tránsito/recepción relevantes según arquitectura, A/L resto según prioridad, representación lógica mantiene ubicaciones/tiempos y consecuencias. GDO-05 dimensionará almacenamiento general; GDO-04 transportadores, GDO-07 medios/cobertura. Validar escala, acceso, rutas alternativas, protección, visibilidad, tránsito, colisiones y disponibilidad real posteriormente.

| Función/actividad | Vestuario ratificado aplicable |
|---|---|
| Jefe de equipo en coordinación administrativa | Mostaza reglamentario |
| Jefe y operadores en trabajo físico, carga/descarga, traslado y manipulación | Mono mostaza #BF952F y negro (referencia #242424), variante material del mono naranja, sin alterar original |
| Registro/recepción, atención y orientación sin manipulación física | Reglamentario mostaza |
| Operador que alterna recepción y tarea física | Vestir según actividad prevista, preparación y cambio real cuando proceda; no cambio instantáneo por animación |
| Mando/pilotos | Granate reglamentario |
| Ingeniería colaboradora | Mostaza ordinario, naranja mantenimiento físico |
| Seguridad/Medicina/Comunicaciones | Vestuario propio; protección conforme riesgo y misión |

Mono no protección universal. Habilitación, rango, autoridad, adscripción y plaza no cambian por vestuario. Validar MetaHuman, materiales, máscaras, PIP/comunicador, LOD, colisiones/cloth, equipar/retirar y persistencia; variante mostaza/negro aún no creada/certificada, sin MSI/Codex. No nuevos assets aquí.

## 11. Integración y actividad profesional de NPC

Reusar agenda, F04/F11, OPR, cualificaciones, autoridad, [docking_service_flow](../../gameplay/facilities/docking_service_flow.json), S18, transferencias, inventario y objetos únicos. Contratos existentes ya contemplan origen/destino, manifiesto, método, acceso/seguridad/medicina, parcialidad y consumo/transferencia; no demuestran transacción de custodia temporal, exclusividad de medio y zona, reserva de trabajo, movimiento por tramos, vínculo de equipaje/manifiesto a titular, entrega de receptor o protección de privacidad en todos los casos. Conciliar mínimos con CoreRPG y mecanismos existentes en UD-03.06 I2/I3 y futuros expedientes; no nuevos enums, IDs, contratos, bases de datos, cola/inventario o motor de tráfico/traslado paralelo. Core autoritativo de entidad, propiedad, ubicación, permisos, disponibilidad, tiempo, acciones y consecuencias. HOST consultas/comandos/eventos/vistas; UE animación, interacción, locomoción y representación; S12 navegación y S18 acceso. LOD conserva causalidad y persistencia sin NPC visibles; no crear trabajo, carga, visitante o diálogo como verdad por entrar jugador.

Mapa práctico: jefe recibe orden/relevo, confirma equipo/medios, asigna operadores, verifica hechos, informa a H03 y reprograma; manipuladores se desplazan a zona, preparan herramienta, recogen, trasladan, entregan y devuelven; operador de medios revisa estado, prepara ruta, conduce solo recurso habilitado, transfiere custodia; recepción coteja conjunto, registra autorización/resultado real y discrepancias; atención orienta/acompaña y entrega a receptor, verifica embarque dentro de ámbito. Las tareas tienen identidad, lugar, recursos, duración y permisos, movimiento y descanso reales; ningún NPC permanece estático artificialmente ni se duplica. Jugador puede ver llegada/descarga, solicitar traslado o servicio, recibir a visitantes o desempeñar función según destino, competencia y autoridad; no minijuego obligatorio ni LLM continuo.

Aceptación futura (no ejecutada): dos equipos concurrentes con medio único; ausencia de licencia; carga parcial y daño/pérdida; reserva exclusiva de zona; pasajero sin permiso y puerta bloqueada; equipaje único conserva propietario; transferencia interrumpida/guardado-carga sin doble consumo; tripulante cambia asignación por autoridad; emergencia y relevo; transporte no disponible; vestuario por actividad; trabajo autónomo con jugador ausente; Defiant excluida. No certificar pruebas funcionales ni capacidad.

## 12. Recuento, entrega y dependencias

| Adscripción | Profesionales únicos |
|---|---:|
| GDO-01 jefe | 1 SG/agenda |
| OPS puente | 6 rotatorios, ya dentro de 48 |
| GDO-02 jefe megahangar | 1 SG/agenda |
| GDO-02 centro de control | 18 rotatorios |
| **Base GDO ratificada** | **26** |
| GDO-03 nueve equipos de seis | **+54 SG propuestas** |
| **Subtotal GDO condicionado** | **80** |
| Fuera puente condicionado | 74 |
| Régimen condicionado | 24 rotatorios +56 SG/agenda |
| Unión Ingeniería + puente + GDO fuera puente (no total nave) | 407 (353+54) |

Mínimos por rango condicionados: 1 TC, 13 T, 15 TJ (6 previos+9), 51 A (6 previos+45) =80. Megahangar GDO condicionado 73 (19+54), 15–21 programados/franja antes de ausencias y agendas; no total del centro (faltan Mando y colaboradores). Seis OPS ya contados en 48; no sumar nuevamente Ingeniería 291, jefatura divisional, ayudantes, técnicos prestados, pilotos, otros departamentos, visitantes ni PED. No contar equipo que transfiere carga también en GDO-05/06 por tarea compartida. No fijar plantilla total.

**Dictamen solicitado:** ratificar/corregir +54, nueve equipos, perfiles/rangos, SG fijo, cobertura nominal y fronteras, automatización condicionada, flujo de carga/pasajeros y vestuario. Pendientes geometría, medios, demanda, cualificaciones, reserva, capacidad y futura QA. No iniciar GDO-04 hasta dictamen ni Seguridad antes de GDO-08. Incorporar [orden específica Mando](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628297327): tras Ciencias, expediente Control de vuelo/Timón/Navegación, seis CONN preexistentes (+0), controladores megahangar, pilotos, competencia, cobertura y resto de Mando/ficha Capitán; GDO-08 registra interfaz sin anticipar plantilla Mando, validación transversal antes cierre S05. Operaciones → Defiant → Ciencias → complemento Mando ordinario. Publicación exclusiva #288, #274 por hitos; no workflows, fusión, MSI/Codex, runtime ni cambios de contratos.


### Resolución oficial Control Maestro — 11/12/2026

[Dictamen vigente](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628771621): GDO-03 aprobado y cerrado en diseño, +54 SG, nueve equipos de seis, 80 GDO (74 fuera puente), megahangar GDO 73 y unión 407. No suficiencia certificada. GDO-04 autorizado. Prevalece sobre estados históricos de propuesta. Principio transversal: identidad, agenda, actividad, ubicación y consecuencias persistentes independientes de actor UE; representación según relevancia, visibilidad, continuidad y presupuesto CPU/GPU/VRAM, LOD sin desapariciones visibles, duplicación ni pérdida de estado. No reducir plantilla por coste gráfico ni inventar límites; QA MSI posterior. Aplicar a todo S05 y consolidar GDO-08/cierre S05, sin implementación ni nueva fase CoreRPG.
