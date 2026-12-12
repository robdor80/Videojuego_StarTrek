# S05 — GDO-08: consolidación y propuesta de cierre de Gestión de Operaciones

**Fecha:** 11/12/2026. **Estado:** entrega documental ALTA para dictamen de Control Maestro General. GDO-01–07 ratificados en diseño, GDO-08 pendiente de ratificación. **+0 nuevas plazas GDO-08; 148 GDO ratificados**, no certificación de suficiencia, no implementación ni cierre global S05. [Dictamen GDO-07 y autorización GDO-08](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630147997); [orden transversal de suficiencia](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630237822). Ámbito exclusivo USS Enterprise NCC-1701-D modernizada (Valhalla/Galaxy Refit A2), no otras naves ni Defiant. Solo PR #288; #274 integración por hitos.

## 1. Trazabilidad y decisiones vigentes

| Bloque | Entregable de referencia | Resolución vigente / incremento neto |
|---|---|---|
| GDO-01 | [Organización y jefe](./GDO-01_ORGANIZACION_JEFE_DEPARTAMENTAL.md) | +1 jefe TC, seis OPS preexistentes adscritos +0; 7 GDO |
| GDO-02 | [Megahangar: dirección, control, plazas y tráfico](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md) | +19, 26 acumulados, 3 rotatorios/guardia |
| GDO-03 | [Tierra, carga y pasajeros](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md) | +54 SG, 80 acumulados, nueve equipos de seis |
| GDO-04 | [Transportadores](./GDO-04_SERVICIO_TRANSPORTADORES.md) | +25, 105 acumulados, cuatro rotatorios/guardia, capacidad hipotética dos personas/una carga |
| GDO-05 | [Aprovisionamiento y almacenes](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md) | +31, 136 acumulados, dos rotatorios/guardia y seis equipos SG de tres |
| GDO-06 | [Apoyo logístico a misiones](./GDO-06_APOYO_LOGISTICO_MISIONES_COORDINACION_OPERATIVA.md) | +0, 136 acumulados; función transversal, sin centro propio |
| GDO-07 | [Auditoría de suficiencia](./GDO-07_AUDITORIA_COBERTURA_DIMENSIONAMIENTO.md), [cuadrante](./GDO-07_ANEXO_CUADRANTE_42_DIAS.md), [escenarios](./GDO-07_ANEXO_ESCENARIOS_CARGA.md) | +12 T SG ratificados (6 RO, 6 RL), 148 acumulados; cobertura residual condicionada |
| GDO-08 | Este expediente | +0; solicita cierre en diseño, no autoaprobar |

Dictámenes oficiales previos: [GDO-01/02](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628094203), [GDO-03](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628771621), [GDO-04/05](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7629224745), [GDO-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7629433693), [GDO-07](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630147997). Estos prevalecen sobre los estados históricos de propuesta. No se altera ninguna plaza ratificada ni se inicia revisión complementaria de puente/Ingeniería en esta entrega.

## 2. Organigrama y autoridades

Organización ordinaria (jerarquía orgánica, no cadena automática de mando efectivo):

```text
Capitán / titular institucional de Enterprise
  Jefe de Ingeniería y de la división Operaciones (comandante exacto, ya en ING)
    Jefe departamento Gestión de Operaciones (TC mínimo; 1 agenda)
      OPS: adscripción profesional (6 titulares en puente; 1 por turno)
      Responsable megahangar (T; 1 agenda)
        H01 dirección de guardia (T) -> H02 plazas (TJ), H03 servicios (A)
        Equipos tierra (9 x 6; H01 dirige servicio, H03 coordina encargos)
      Responsable transportadores (T; 1 agenda)
        TR01 dirección de guardia (T) -> TR02/03 personas, TR04 carga
      Responsable aprovisionamiento (T; 1 agenda)
        AL01 coordinación guardia (TJ) -> AL02 registro (A)
        Equipos distribución (6 x 3; AL01 coordina tareas)
      Reserva transversal SG: RO (6 T) y RL (6 T)
      Apoyo a misiones: función transversal, no unidad ni plaza
```

Durante guardia, OPS está bajo MANDO efectivo, coordina toda la nave dentro de autorización, segundo habitual de guardia si habilitado. Jefe GDO no es segundo oficial ni adquiere mando de puente por rango; Jefe de Seguridad conserva segundo oficial institucional conforme expediente, Primer Oficial jefe de Mando y coordinación ejecutiva sin ser intermediario orgánico obligatorio. Capitán/Primer Oficial pueden tomar/devolver mando solo mediante relevo válido. RO no es nuevo titular puente permanente ni segundo mando mientras no sea designado; relevo técnico breve no transfiere autoridad. H01, TR01 y AL01 dirigen su ámbito de guardia, no adquieren jefatura institucional por presencia. Responsables de agenda pueden asumir guardia solo con traspaso efectivo y cobertura de origen. Interinidad de jefatura por autoridad legítima y requisitos de rango/competencia; no ascenso automático. No ayudante adicional. Control de vuelo/Mando conserva pilotos, controladores, CONN y autorizaciones de maniobra; no subordinación orgánica al megahangar. Ingeniería certifica capacidad técnica, Seguridad acceso, Medicina condición clínica, Ciencias análisis/aceptación, Táctica defensa y Comunicaciones canales. PED dependencia institucional directa, no pertenece a GDO.

## 3. Censo único por plaza, régimen, rango y vestuario

R=rotatorio común seis turnos 3×3; S=SG fijo 5×8; J=SG agenda individual; TC teniente comandante, T teniente, TJ teniente júnior, A alférez. Rangos mínimos de plaza, no rangos reales de personajes ni nuevos IDs. Reg=reglamentario mostaza con insignias y comunicador; Mono=variante de mono logístico mostaza y negro, protección adicional cuando corresponda.

| Plaza / función | Rango | Régimen | Plazas únicas | Nominal/franja sin ausencias | Vestuario |
|---|---|---|---:|---|---|
| Jefe GDO | TC | J | 1 | 0 fijo | Reg |
| OPS | T | R | 6 | 1 | Reg |
| Responsable megahangar | T | J | 1 | 0 fijo | Reg |
| H01 dirección | T | R | 6 | 1 | Reg |
| H02 plazas | TJ | R | 6 | 1 | Reg |
| H03 servicios | A | R | 6 | 1 | Reg |
| Tierra jefe equipo | TJ | S | 9 | 2–3 | Mono |
| Tierra manipuladores (2/equipo) | A | S | 18 | 4–6 | Mono |
| Tierra operador traslado | A | S | 9 | 2–3 | Mono |
| Tierra registro/recepción | A | S | 9 | 2–3 | Mono si actividad física, Reg administración |
| Tierra pasajeros | A | S | 9 | 2–3 | Mono trabajo de tierra / Reg control según actividad |
| Responsable transportadores | T | J | 1 | 0 fijo | Reg |
| TR01 dirección | T | R | 6 | 1 | Reg |
| TR02 personas A | TJ | R | 6 | 1 | Reg |
| TR03 personas B | A | R | 6 | 1 | Reg |
| TR04 carga | A | R | 6 | 1 | Reg |
| Responsable aprovisionamiento | T | J | 1 | 0 fijo | Reg |
| AL01 coordinación | TJ | R | 6 | 1 | Reg |
| AL02 almacén/registro | A | R | 6 | 1 | Reg / Mono por tarea |
| Distribución jefe equipo | TJ | S | 6 | 1–2 | Mono |
| Distribución preparación | A | S | 6 | 1–2 | Mono |
| Distribución traslado | A | S | 6 | 1–2 | Mono |
| RO reserva OPS | T | S | 6 | 1–2 | Reg |
| RL reserva local | T | S | 6 | 1–2 | Reg |
| **TOTAL** | | | **148** | **27–38 envolvente potencial** | |

[Política vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md): mostaza #BF952F; mono logístico reutiliza geometría del mono naranja sin alterar original, variante de material mostaza/negro, no afirmar existente. Reservas RO/RL reglamentario mostaza conforme dictamen; protección específica por actividad si exigida y habilitada, no cambiar adscripción/rango por ropa. Pilotos/controladores Mando granate, Ingeniería mono naranja en reparación física, otros colaboradores su vestuario. Validar assets, MetaHuman, equipar/retirar, anclajes PIP/comunicador, LOD/cloth y persistencia en MSI/UE futuros.

| Régimen | TC | T | TJ | A | Total |
|---|---:|---:|---:|---:|---:|
| R (10 puestos por guardia ×6) | 0 | 18 | 18 | 24 | 60 |
| S equipos tierra/distribución | 0 | 0 | 15 | 57 | 72 |
| S reserva RO/RL | 0 | 12 | 0 | 0 | 12 |
| J jefaturas | 1 | 3 | 0 | 0 | 4 |
| **TOTAL** | **1** | **33** | **33** | **81** | **148** |

Conciliación: 7 dirección/OPS +73 megahangar (19+54) +25 transporte +31 aprovisionamiento +12 reserva =148. SG total 88 (72 equipos+12 reserva+4 agendas); rotatorios 60. De GDO, seis OPS ya dentro de los 48 del puente, 142 fuera. Ingeniería 291 incluye seis ingenieros puente, 285 fuera. Unión parcial única: 48 puente +285 Ingeniería fuera +142 GDO fuera =475; también 291+48−6+148−6=475. Las tres personas ayudantes de jefatura divisional y 24 refuerzos ING ya están dentro de 291; no sumar. No contar Capitán/Primer Oficial/Consejero, otros cargos, futuros departamentos, visitantes o PED en esta unión salvo si su plaza constase ya incluida de forma verificable. No es total nave ni objetivo de población.

## 4. Horarios, cobertura, reserva y déficits residuales

D operativo 08–08; Alpha 08–16 D, Beta 16–00 D, Gamma 00–08 D+1. Seis turnos estables M→T→N→S→L→L, 21 guardias/42 días, 168h nominales por rotatorio; descanso nominal 24/24/72h. No tiempo libre como reserva. SG tierra: tres equipos por franja, 15 jornadas-equipo/semana frente a 14 para dos diarios; distribución dos equipos por franja, 10 frente a 7 para uno diario; 30 jornadas/persona en 42 días. Cada perfil reserva dos T por franja, 10 jornadas/semana frente a 7 para uno diario; 1–2 programados por perfil, 2–4 total. Jefaturas por agenda, nunca mínimo fijo.

| Componente por franja | Nominal potencial | Cobertura y restricciones |
|---|---:|---|
| OPS | 1 | Crítico permanente, relevo efectivo, técnico breve limitado o titular pleno para prolongado |
| H01/02/03 | 3 | Dirección local, plazas/servicios según actividad; restringir si falta capacidad/autoridad |
| Tierra | 12–18 | Dos–tres equipos nominales completos, disponibilidad real por rol y medio |
| TR01–04 | 4 | Dirección y transporte prioritario de personas; carga a demanda, criticidad contextual |
| AL01/02 | 2 | Coordinación y registro, respuesta crítica compatible |
| Distribución | 3–6 | Uno–dos equipos nominales, ruta y receptor |
| RO/RL | 2–4 | Uno–dos por perfil, no personal libre ni puestos críticos adicionales |
| **Total** | **27–38** | Envolvente de diseño, no garantía simultánea |

Fixture concreto A4: cada franja, 18 guardias de 27, 18 de 32, 6 de 33 (126 en total: 54/54/18). Comprobación: (54×27+54×32+18×33)×8=30240 horas-persona/42 días; base 27360+reserva 2880, 5040h/semana. No agendas ni horas útiles. Gamma se calcula por fecha civil D+1. Máximo 33 del fixture, no sumar máximos incompatibles. Fuente [GDO-07](./GDO-07_AUDITORIA_COBERTURA_DIMENSIONAMIENTO.md), [Anexo A](./GDO-07_ANEXO_CUADRANTE_42_DIAS.md). El cuadrante nominal no acredita relevo, pausa, ausencia ni disponibilidad.

RO: mínimo T, OPS pleno y mando temporal, seis candidatos adscritos, dos por franja. RL: mínimo T, competencia específica H01/TR01/AL01, triple acreditación para garantía indistinta, no rango como licencia. Si no se acredita, registrar mapa real y brecha por perfil, reevaluar reserva específica. Ubicación autorizada próxima a dependencias, trabajo normal diferible (revisión, formación, previsión, inspección); ninguna nueva consola, sala o cargo permanente. Activación por autoridad competente → comprobar Core identidad/competencia/aptitud/agenda/ubicación/exclusividad → orden → tránsito y relevo → asumir → relevo de retorno y recuperación. Tiempo hipotético de anexo B 15+15 min, no plazo real ni llegada automática. Si reserva está ocupada, ausente, en descanso o no habilitada, no disponible. Planificar vacaciones y formación con cobertura; imprevistos pueden generar hueco antes de llegada. No disponer de 24 ING ni profesionales de otros departamentos como reserva propia.

### 4.1 Pausas fisiológicas y cobertura residual

Nueva [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md) obliga a incluir aseo, comida, hidratación y atención médica. Para GDO se incorporan estos microcasos documentales complementarios al anexo B, sin modificar 148 ni atribuir suficiencia:

| Caso hipotético | Asignación / tiempo de ejemplo | Resultado documental |
|---|---|---|
| OPS necesita aseo durante jornada tranquila, 10 min | CIENCIA u otro habilitado para consola OPS si origen liberable, autorización y relevo técnico limitado; si no, RO titular pleno programado llega y releva antes de pausa; al regresar traspaso efectivo. No alterar autoridad MANDO/segundo mando por cobertura técnica. | CONDICIONADO a licencia, llegada y origen; no dejar consola crítica vacía |
| H01 y TR01 necesitan pausa breve a la vez, lunes con un RL | Escalonar 10+10 min más tránsito/relevos; RL solo cubre uno si acreditado y libre, otro titular espera dentro de límites razonables o restringe servicio autorizado; urgencia médica no se difiere por comodidad. | CONDICIONADO; si simultaneidad inaplazable sin sustituto, DÉFICIT residual |
| Equipo tierra/distribución, comida e hidratación | Pausas escalonadas durante intervalo seguro; si tarea requiere equipo completo, detener en punto seguro, pasar a otra ventana o usar relevo realmente habilitado. No operar medio crítico sin competencia. | CONDICIONADO a ventanas, no 6 personas disponibles continuamente |
| OPS enferma y AL01 requiere atención médica simultánea | RO y RL distintos, acreditados, tránsito y relevo reales; si un perfil falta o está comprometido, declarar hueco y escalar; asistencia clínica competente, no retener enfermo indefinidamente. | CONDICIONADO / DÉFICIT si no hay relevo, no cobertura automática |

Los tiempos son supuestos no prescripción de descanso. No usar técnico de consola como sustitución prolongada. El anexo B demuestra A PASS documental; B–E condicionados, F–H déficit base sin sustituto, I condicionado/déficit de medios. +12 protege un hueco OPS y otro local independientes solo si requisitos reales. Doble ausencia del mismo perfil, operador especializado o equipo incompleto y medios bloqueados siguen pudiendo producir déficit. +6 A ejecución adicional no aprobado; alternativa futura si evidencia y dictamen, no formar plantilla fantasma. No más plazas ahora sin evidencia diferenciada; si auditoría posterior lo exige, aumentar sin techo autoral.

## 5. Funciones, mapa de tareas NPC y localización

No motor nuevo ni agenda ficticia de animaciones. Cada fila es familia de tareas de diseño, no ID runtime. Disparador real, preparación, ejecución y resultado autoritativo; cualificación, tiempo, ubicación, acceso, recursos, receptor y exclusividad. Relevo transmite pendientes/estado/autoridad, no reinicia efectos. Trabajo sin jugador y jugador sometido a mismas reglas.

| Actor / tarea | Disparador y secuencia profesional | Destino/medios y evidencia | Límites y contingencia |
|---|---|---|---|
| Jefe GDO | Revisar demanda y estado → coordinar responsables → planificar prioridades/agenda → informar jefe divisional/OPS → inspeccionar/formar | Despacho o terminal autorizada, reuniones y visitas con tránsito real; órdenes/decisiones registradas | No MANDO por rango, no cargo extra |
| OPS | Relevo → revisar sistemas/recursos → gestionar solicitudes y conflictos → coordinar energía/servicios → informar MANDO | Puente, LCARS según permisos; estado, órdenes y prioridades reales | Cobertura crítica, no manipulación física; si asume MANDO, relevo técnico breve/pleno según política |
| Responsable megahangar / H01 | Planificación/inspección (agenda) o relevo/dirigir guardia → coordinar plazas y equipos → resolver incidentes | Centro megahangar, informes, disponibilidad, autoridad local | No permiso de vuelo, H01 no carga por defecto |
| H02 | Petición de llegada/salida → cotejar compatibilidad/ocupación → reservar plaza/ventana → confirmar ocupación/liberación | Centro, estado espacial real y control de vuelo | No asignar plaza ocupada ni liberar por reloj |
| H03 | Recibir solicitud → preparar servicio/manifiesto → asignar equipos → confirmar zona/entrega → relevo | Centro y enlace con equipos; resultados de receptor | No estibar simultáneamente, no confirmar por enviar orden |
| Equipos tierra (jefe, manipuladores, operador traslado, registro, pasajeros) | Preparar plaza/medios → esperar aseguramiento autorizado → recepción/cotejo → carga/descarga/embarque → entrega → retorno y revisión | Megahangar, áreas espera/preparación, rutas válidas; manifiesto/estado/custodia y receptor | Exclusividad de equipos/medio, detener en seguro, no reparar ni pilotar |
| Responsable TR / TR01 | Planificar servicio, formación y revisión (agenda) o coordinar demanda/operadores, riesgos y relevo | Sala/terminal autorizada; solicitud, permisos y estado | No saltar interlocks ni ejecutar operación incompatible simultánea |
| TR02/03 | Solicitud de personas → verificar permiso/destino/patrón/energía → operar → confirmar llegada/contingencia | Plataforma apta, operador y receptor; resolución Core | No materializar por animación, no diagnóstico clínico |
| TR04 | Preparar carga → validar manifiesto, condición, destino → transportar → cotejar parcialidad y receptor | Capacidad carga compatible, registros | No transportar personas por defecto; no consumir stock por traslado |
| Responsable AL / AL01 | Prever consumo, suministro/inspección (agenda) o coordinar pedidos, reservas y entregas → priorizar → resolver discrepancia | Almacén/terminal, estado real, custodia competente | No modificar inventario fuera de resolución, no certificar material técnico |
| AL02 | Cotejar registro/condición → preparar/recibir → registrar entrega/devolución → segregar discrepancia | Punto recepción, almacén, medios válidos; cantidades/identidades | No doble control sin dos personas aptas; no manipular restringido sin permiso |
| Equipos distribución | Recoger orden → preparar soporte y material → desplazarse → entregar al custodio → devolver medios/sobrantes | Almacenes, corredores, puntos entrega y receptor; tránsito y transferencia reales | No duplicar carga ni completar por reloj |
| RO/RL | Revisar agenda/estado, formación/inspección diferible → activación → tránsito/relevo → función autorizada → retorno/descanso | Base funcional autorizada, puesto de destino, transferencia efectiva | No doble puesto, no relevo instantáneo, sin habilitación no sustituye |
| GDO-06 transversal | Misión/estado cambia → evaluar viabilidad con fuentes competentes → reservas/apoyo → preparación → seguimiento → retorno/conciliación | Despacho/OPS/servicios existentes, referencias a misión y recursos | No centro propio, no decidir misión, no rebasar Defiant |

Ejemplo integrado: orden de misión válida → GDO-06 reúne necesidad de lanzadera y equipo → GDO-05 reserva stock apto → ING/Ciencias valida compatibilidad → Mando confirma piloto/control vuelo → H02 reserva plaza, H03 y equipo preparan → autoridad autoriza maniobra → Core resuelve movimiento → recepción/consumo/retorno reales. Si emergencia médica compite, OPS eleva conflicto y MANDO prioriza, TR01 coordina alternativa, H01 y AL01 mantienen servicios; si falta recurso, queda bloqueado o diferido, no inventar resultado. NPC puede caminar, consultar consola, hablar con otro autorizado y transportar objetos, pero cada actividad nace de trabajo real y tiene tiempo, consecuencias y estado; no generar tráfico de relleno.

## 6. Instalaciones, medios y representación

Recuperar [distribución interior](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), inventario histórico y fichas GDO-02–05. J = dependencia jugable prioritaria, A = accesible/representación según arquitectura, L = lógica; no geometría aprobada ni reparto definitivo por cubierta.

| Función | Programa consolidado | Pendiente |
|---|---|---|
| Despacho/gestión y reserva | Reutilizar espacio autorizado y terminales, base cercana según rutas; no nuevo centro GDO-06 | Ubicación, acceso y tiempos de tránsito |
| Megahangar | Centro, plazas y zonas separadas de vuelo/tierra, carga, pasajeros, recepción y preparación | Envolvente histórica 140,81×210×25 m no útil; compatibilidad, rutas, aforo y plazas sin certificar |
| Transportadores | Dos capacidades funcionales personas y una carga como hipótesis; sala histórica 21,28×10,10×3,13 m envolvente | Número físico, independencia, energía, acceso, capacidad, ruta médica y fallos |
| Aprovisionamiento | Recepción/expedición, almacén central, depósitos locales, cuarentena y reservas, rutas/medios | G antecedente, no cubierta ratificada; stock, espacio y custodia real; ING-05 conserva depósitos técnicos |
| Interfaces exteriores | Atraque/pasarela, lanzadera/transportador según compatibilidad y autoridad | No asumir toda nave entra; Defiant excluida y recinto propio |

Separar objetos de inventario agregado/entidad única, stock/ubicación/custodia/condición; medios físicos o lógicos con tiempo y capacidad real. No cargar todos los activos/actores por plantilla. No certificar dimensiones útiles, rutas, colisiones, capacidad ni activos por antecedente. No tocar modelos.

## 7. Interfaces con otros departamentos y sistemas

| Interfaz | Responsabilidad / condición de integración |
|---|---|
| MANDO y cadena de mando | Autoriza misión, prioridad y riesgo dentro de autoridad, relevo/nombramiento real. GDO propone y ejecuta delegación, no duplica mando institucional. |
| Mando ordinario / Control de vuelo y navegación | **Pendiente después de Ciencias**. 6 CONN ya en 48 (+0), no contar de nuevo. Controladores megahangar y pilotos de lanzaderas, responsables, cualificación, cobertura durante maniobras, pausas, bajas, relevos, formación, agenda, concurrencia, uniforme granate y coordinación GDO/CONN/Comunicaciones/Seguridad/Ingeniería. Si falta controlador/piloto apto, no maniobra que lo requiera; serializar o esperar. No dimensionar plantilla ajena ni darla por disponible. Validación transversal antes cierre S05. Revisar resto Mando/ficha Capitán. |
| Ingeniería ING-01–08 | 291 intactos, capacidad técnica, mantenimiento, daños, compatibilidad/aceptación y custodia especializada ING-05. GDO suministro/traslado, no duplicar reparaciones ni 24 reservas ING. |
| Seguridad/S18 | Acceso, inspección, protección, visitantes y custodia restringida; solicitud logística no permiso. Pendiente desarrollo propio y auditoría. |
| Táctica | Escudos/armamento y restricciones, reservas/consumibles autorizados; no operar por logística. |
| Comunicaciones | Canales exteriores/interiores, contacto proveedor y tráfico; no sustituir por H01/OPS. |
| Ciencias/Medicina | Datos y aceptación científica, condiciones/recepción clínica, prioridad y custodia especializada; no certificar aptitud por GDO. |
| PED | Recinto, sala de control, tripulación naval y Marines propios, fuera de divisiones ordinarias y megahangar. Solo titular institucional autoriza despliegue. Interfaz servicio solicitado compatible sin adscripción, no pool ordinario de lanzaderas. |

### 7.1 Contratos existentes a reutilizar, no ampliar en S05

| Fuente | Aplicación y frontera |
|---|---|
| [Inventario operativo](../../gameplay/logistics/resource_inventory_state.json) / [objeto único](../../gameplay/inventory/persistent_unique_object_contract.json) | Stock/reservas, condición, identidad y ubicación autoritativas; pendiente reserva por trabajo/préstamo, custodia y atomicidad |
| [Solicitud apoyo](../../gameplay/logistics/support_request_model.json), [reposición](../../gameplay/logistics/resupply_job_model.json), [transferencia](../../gameplay/logistics/facility_transfer_job.json) | Proveedor real, permiso, cola, manifiesto, parcialidad y entrega; no duplicar inventario al cerrar |
| [Viabilidad misión](../../gameplay/logistics/mission_feasibility_model.json) | Estados existentes, autonomía ida/operación/retorno y soporte, riesgo; aceptar reserva reducida o mayor riesgo solo autoridad competente sin saltar bloqueos |
| [Transportador](../../gameplay/transporters/transporter_operation_contract.json) | Patrón, origen/destino, energía, campos, autorización y resultado Core |
| [Navegación](../../gameplay/navigation/navigation_state.json), [energía](../../gameplay/ship_operations/power_allocation_model.json) | CONN e Ingeniería/OPS, no posición/energía/ETA paralela |
| F04/F05/F11, [verificación de autoridad](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md), UD-03.06 I2/I3, S18 | Órdenes, iniciativa, cualificación, destino, agenda, relevo, actividad y acceso; conciliación técnica posterior |

CoreRPG única autoridad sobre identidades, estado, autorizaciones, decisiones, efectos y persistencia. S05 define reglas profesionales y configuración de diseño; HOST consume/proyecta y transmite acciones autorizadas; UE representa movimiento, interacción, consola, cuerpo/ropa/objetos; ni presentación, ni IA, ni diálogo modifican estado por sí solos. No nueva API, contratos, scheduler, inventario, motor de vuelo, mando o tareas. Los contratos citados son diseño existente, no implementación verificada.

Plantilla persistente ≠ servicio programado ≠ simulación lógica ≠ actores UE. Core conserva estado completo de personas y objetos aunque no estén materializados; HOST/UE activa por relevancia/visibilidad/continuidad y presupuesto CPU/GPU/VRAM, LOD y persistencia sin desaparición visible, duplicaciones ni pérdida de consecuencias. No cuantificar presupuesto sin QA MSI. No reducir plantilla por coste gráfico ni fijar número total de tripulantes por anticipado.

## 8. Registro de pendientes y validación futura

| Ref documental | Pendiente / responsable de contraste | Evidencia mínima de aceptación |
|---|---|---|
| G08-P01 | Calendario/pausas, vacaciones, bajas, relevo, fatiga y demanda (S05 / Maestro) | Casos por identidad, 42 días, coberturas reales, duración de huecos y recuperación; distinguir cola admisible y crítico sin cubrir |
| G08-P02 | Mapa de habilitación RO/RL, OPS pleno, operadores y suplentes (F11/S05/Core) | Comprobar rango, licencia, autoridad, origen, tránsito; RL triple o declarar brecha específica; no doble uso |
| G08-P03 | Vuelo Mando posterior y cobertura tráfico/pilotos | Expediente después de Ciencias, no maniobra sin controlador/piloto apto; comprobar coincidencia de misiones y relevo |
| G08-P04 | Geometría, rutas, capacidades, plazas, salas, medios y receptores (arquitectura/UE/servicios) | Validar independencia, tiempos reales y accesibilidad; simular bloqueos/alternativas sin inventar capacidad |
| G08-P05 | Reserva por trabajo/préstamo, custodia, tránsito, atomicidad, reintentos, save/load (Core) | No stock negativo, duplicación de identidad/entrega, pérdida de parcialidad, reserva o consecuencias; no UI autoritativa |
| G08-P06 | Viabilidad, proveedores, autonomía, órdenes y apoyo (Core/F04/F05/UD-03.06) | Estados existentes, autorización real, reevaluación por cambio y retorno sin rollback ficticio |
| G08-P07 | Tareas, agendas, desplazamientos, relevos, autonomía jugador/NPC (UD-03.06 I2/I3, F11, HOST/UE) | Una tarea exclusiva por actor/medio, ejecución lógica fuera de escena y representación coherente, no trabajador fantasma |
| G08-P08 | Vestuario y activos (UE/MSI) | Equipar/retirar, compatibilidad MetaHuman y PIP/comunicador, materiales, protección, colisiones/cloth, persistencia |
| G08-P09 | Rendimiento y continuidad de representación (HOST/UE/MSI) | Presupuesto CPU/GPU/VRAM medido, relevancia/LOD sin duplicaciones o desaparición visible; plantilla no recortada |
| G08-P10 | Déficit residual de operador o equipo y doble ausencia de perfil (S05/Maestro) | Repetir GDO-07 A–I y pausas, cuantificar cola/déficit por criticidad; valorar refuerzo específico si necesario sin techo autoral, no añadir +6 A ahora |
| G08-P11 | Revisión complementaria puente/Ingeniería y prueba global (S05/Maestro) | Aplicar norma transversal, conservar ocho puestos, 48/291/148 de partida, no duplicar reservas ni reabrir funciones; dictamen previo a Seguridad y después censo global único |

Criterios futuros de integración: reutilizar AL-A01–12 de GDO-05, ML-A01–14 de GDO-06, escenarios y oráculos GDO-02/03/04/07; probar llegada/salida, reserva exclusiva de plaza, transporte parcial, stock/objeto único, apoyo exterior fallido, relevo OPS y pérdida de medio, permisos revocados, jugador sin autoridad y NPC fuera escena. No declarar PASS funcional. CI documental solo formato UTF-8/JSON/no conflictos, no simulación del juego. GDO-07 fixture aritmético y escenarios explícitos son evidencia de diseño bajo supuestos, no medición. La capacidad demostrada nominal no equivale a suficiencia.

## 9. Norma transversal y próximos trabajos autorizables

[Orden oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630237822) incorporada en [norma de auditoría](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), CONTROL y hoja de ruta. No existe mínimo/techo autoral de población total; dimensionar por necesidades, sin miedo a aumentar si se justifica, sin inflar por simetría. Todas las ramas y PED deberán incluir auditoría antes de cerrar: 42 días o ciclo justificado, rol/franja, pausas fisiológicas, tránsito/relevo, formación, vacaciones, bajas, simultaneidad y contingencia prolongada; escenarios y exclusividad, déficit/recuperación, alternativas y censo único. Antes del cierre S05 comprobación transversal de toda la nave.

Secuencia vigente: **GDO-08 dictamen → revisión complementaria de cobertura del puente → revisión complementaria de Ingeniería → Seguridad → Táctica → Comunicaciones → PED → Ciencias → complemento Mando → comprobación transversal S05**. Cada avance con visto bueno de Maestro, sin paralelo. Revisiones puente/Ingeniería preservan diseño funcional y cifras aprobadas de partida; estudiar necesidades y proponer incrementos únicamente con evidencia y nuevo dictamen. No iniciar ninguna revisión complementaria en esta entrega, ni Seguridad hasta ambas resueltas.

## 10. Dictamen solicitado y cierre

Solicitar Control Maestro ratificar GDO-08 con **+0 plazas**, consolidación 148 GDO (60 R, 72 SG equipos, 12 SG reservas, 4 agendas; 142 fuera puente, unión parcial 475), organigrama, funciones, rangos, horarios, vestuario, cobertura, mapa de tareas, interfaces y pendientes. GDO-01–07 cerrados; **GDO-08 entregado, pendiente de dictamen**; departamento no declarado definitivamente cerrado hasta resolución. No certificar suficiencia absoluta, ejecución, integración o QA; conservar bloqueos residuales y planificación retroactiva. No iniciar Seguridad ni revisar puente/Ingeniería hasta dictamen GDO-08 y autorización correspondiente. Solo #288, un commit documental, #274 intacta, sin workflows, runtime, CoreRPG, Codex/MSI ni fusión.


## Dictamen final posterior (11/12/2026)
[Control Maestro ratifica GDO-08](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630693916): +0, cierre en diseño 8/8, 148 GDO y unión parcial 475 ratificados, no suficiencia efectiva. La [auditoría complementaria puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md) propone posteriormente +3 RO como parte de A3 (+21 total), sin modificar censo aprobado ni funciones GDO hasta nuevo dictamen. No reabre el diseño funcional ni cuenta de nuevo los seis RO y seis RL existentes.


### Conciliación posterior: dictamen de auditoría del puente (11/12/2026)
[Control Maestro ratifica A3 +21](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7631260153), de los cuales +3 RO T SG corresponden a GDO. **GDO 151 ratificados: 60 R, 72 SG equipos, 4 agendas, 15 reservas (9 RO y 6 RL), 145 fuera del puente, 1 TC/36 T/33 TJ/81 A.** Los 9 RO se planifican tres por franja, 2–3 programados; RL intactos. El fixture GDO-07/08 de 148 conserva su valor histórico; no sumar los seis RO originales dos veces. Unión parcial 496 incluye 18 Mando adicionales. No reapertura de GDO ni garantía de suficiencia; sin cambio funcional.

### Orden de Control Maestro — catálogos CSV para la web (12/12/2026)
[Norma y conciliación de catálogos](./CATALOGOS_PLAZAS_WEB_CONTROL.md). Se publican catálogos retroactivos de Puente (66: 48 titulares +18 reservas Mando), Ingeniería (348) y GDO (151), sin alterar Seguridad (484). 12 filas compartidas exactas de OPS/ING puente, unión 1037 plazas únicas. A partir de ahora **la entrega de CSV individualizado y validado compatible con SEG-08 es condición obligatoria del cierre documental de cada departamento/unidad S05**, incluyendo Táctica y siguientes. Aplicar norma de conciliación, campos, jerarquía, identidad, privacidad y referencias compartidas; sin reapertura de departamentos, nuevas plazas, implementación runtime, portal ni workflows. Táctica: preparar hoja de ruta e iniciar TAC-01 organización, autoridad y jefatura, profundidad ALTA, sin avanzar TAC-02 hasta autorización. Solo #288.
