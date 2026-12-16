# S05 — SEG-03: Control de accesos y protección de instalaciones

**11/12/2026 | Profundidad MUY ALTA | Entrega documental para evaluación y ratificación.** El propietario, en conversación S05, recomienda aprobar SEG-02 y autorizar SEG-03 y ordena «Dale, desarrolla». Se registra esa autorización como aprobación de diseño de SEG-02, no como comentario GitHub inexistente ni dictamen independiente. [Hoja de ruta SEG-01–08](./HOJA_RUTA_SEGURIDAD_SEG01_SEG08.md). Base f122527bb7c16de43593e5b6bd67beb9062ac3f3. Exclusivamente PR #288. SEG-01 y SEG-02 ratificados: Brixon +1 SG/agenda, 162 rotatorios ordinarios, 27 por guardia, Seguridad 163, unión parcial 716. No reabrir diseño funcional ni alterar otros departamentos. SEG-04–08 pendientes de autorización.

## 1. Objetivo y propuesta

Proteger el derecho legítimo de circulación y acceso de la tripulación y visitantes, la privacidad, la seguridad de las instalaciones y la continuidad de los servicios, sin convertir la Enterprise en un recinto con un guardia en cada puerta. Los mecanismos tecnológicos resuelven verificaciones ordinarias con las reglas existentes; el personal de Seguridad atiende excepciones, verificaciones y casos que requieren presencia real, acompaña cuando proceda y coordina protección con los responsables profesionales. **Identidad, derecho de acceso, apertura física, autorización de operación, custodia y vigilancia son funciones diferentes.**

Propuesta: **+8 oficiales rotatorios por guardia, 48 plazas nuevas** en seis turnos 3×3. Dos funciones de coordinación/atención de accesos y tres binomios de protección y atención presencial (recepción megahangar, servicio de transportadores, instalaciones sensibles). No nuevos jefes departamentales, guardias permanentes por puerta, motor de accesos, centro de vigilancia masiva, rutas físicas ni plantilla de SEG-04/05. El diseño no implica que tres parejas estén siempre libres ni garantiza suficiencia. Alternativas y fixture de carga en §7 y anexo.

## 2. Recuperación del diseño existente y precedencia

| Evidencia consultada | Uso / restricción |
|---|---|
| [S18 diseño](../../gameplay/access_control/S18_IDENTIDAD_CONTROL_ACCESOS_DISENO_v1.md), [control S18](../S18_Identidad_Accesos/CONTROL.md) | DEC-0024: alcance aprobado, identidad de PERSON y permisos vigentes; no cuentas reales ni duplicación |
| [Identidad](../../gameplay/access_control/s18_identity_assertion_contract_v0.1.json) | Sujeto verificado desde actor/sesión autoritativos, evidencias, ámbito, tiempo, caducidad; identidad no equivale a autorización |
| [Política de puertas](../../gameplay/access_control/s18_door_and_room_policy_v0.1.json) | PUBLIC_AUTO, PRIVATE_BUTTON, RESTRICTED; fuentes, operaciones, concesiones y reglas de emergencia; salida segura separada |
| [Decisión](../../gameplay/access_control/s18_access_decision_contract_v0.1.json) | Solicitud autenticada, política y contexto, resultado con motivo redactado y evidencia, idempotencia; resultado físico independiente |
| [Casos S18](../../gameplay/access_control/s18_acceptance_cases_v0.1.json), [status](../../gameplay/access_control/s18_status_v0.1.json) | 24 casos definidos, runtime_pass_count=0; contratos y diseño, no implementación autenticada acreditada |
| [Reglas computadora](../../gameplay/ship_operations/ship_computer/access_control_rules.json), [peticiones](../../gameplay/ship_operations/ship_computer/computer_request_contract.json) | Preservar reglas previas y precedencia de identidad autoritativa S18; señal de voz es indicio/intención, no prueba suficiente |
| [Modelo de interiores](../../gameplay/ship_operations/interior_location_model.json), [distribución Valhalla](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | Clase/configuración define lugares posibles; estado de nave define acceso/condición real. Ocho cubiertas, ubicaciones exactas pendientes |
| [GDO-02](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md), [GDO-03](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md), [GDO-04](./GDO-04_SERVICIO_TRANSPORTADORES.md), [GDO-05](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md) | Recepción/manifiestos, transporte, flujo y custodia general a GDO; Seguridad acceso/protección sin duplicar plazas |
| [Contrato transportadores](../../gameplay/transporters/transporter_operation_contract.json), [transferencia instalaciones](../../gameplay/logistics/facility_transfer_job.json) | Capacidad y transporte no eluden permisos, restricciones ni condiciones médicas; traslado solo por resultado autoritativo exitoso |
| [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md), [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md), [objetos únicos](../../gameplay/inventory/persistent_unique_object_contract.json) | Custodia técnica, estado físico y reparación por dueño; S15/Core identidad, propiedad, ubicación, condición y eventos persistentes |
| [SEG-01](./SEG-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [SEG-02](./SEG-02_SEGURIDAD_INTERIOR_PATRULLAS_VIGILANCIA.md), [autoridad](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md), [PED](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md) | Autoridad de guardia, patrullas, sucesión, delegaciones y unidad especial separada |

No modificar contratos ni declarar integración. S18 tiene diseño/propuesta técnica, no runtime según status consultado. Si el mecanismo digital no existe todavía o falla en juego, no simular autorización por animación, diálogo o presencia de guardia; integración y pruebas son dependencias posteriores.

## 3. Modelo de acceso: reutilizar, no ampliar privilegios

| Categoría S18 existente | Comportamiento | Atención de Seguridad |
|---|---|---|
| PUBLIC_AUTO | Proximidad en espacio de política pública y condiciones físicas seguras; no exigir identidad cuando política pública no la requiere | Solo avisos, protección o asistencia si necesidad; no registro individual sistemático |
| PRIVATE_BUTTON | Pulsador/timbre; residente, corresidente, invitación o tarea legítima vigente; desconocido REQUEST_VISIT o rechazo sin revelar presencia | Atención por solicitud/aviso con base legítima; no rondas dentro de camarotes ni acceso por rango |
| RESTRICTED | Verificar identidad, habilitación, tarea/ámbito, autorización vigente y refuerzo cuando política lo exige | Resolver incidencias, comprobar autorización existente, solicitar al emisor competente, escoltar si requerido; no derecho universal |

Estas son las únicas categorías recuperadas; no inventar enum de «máxima seguridad». Una instalación puede contener zonas públicas, privadas y restringidas con políticas distintas; la ubicación por sí sola no determina autorización. El acceso concedido no permite operar consola, manipular equipo, abrir contenedor, acceder a datos clasificados o transmitir orden fuera del ámbito. Una denegación no equivale a infracción ni autoriza detención automática. Protección no implica conocimiento omnisciente: observaciones y avisos son parciales, no copiar estado interno de Core a NPC sin permisos.

### 3.1 Identidad, autorización y apertura

1. Solicitud del jugador/NPC/sistema autorizado desde vínculo de actor real, sesión y contexto; la identidad alegada por texto, uniforme, rango, proximidad o comunicador no es prueba suficiente.
2. S18 verifica sujeto, fuerza y vigencia de evidencia. Si es necesario STEP_UP_AUTH mediante mecanismos diegéticos ya previstos; no recoger biometría real del usuario.
3. Evaluar recurso, operación, política/revisión, reloj Core y fuentes de autorización (residencia, corresidencia, invitación, tarea/escorta, servicio/habilitación, rol institucional legítimo o incidente específico). Emisor requiere facultad válida.
4. S18 devuelve ALLOW, DENY, REQUEST_VISIT, STEP_UP_AUTH o NOT_AVAILABLE con motivo redactado, referencias y evento auditable. No definir códigos nuevos; no revelar datos privados ni caché obsoleta. Validar de nuevo ante caducidad/revocación/cambio de estado.
5. S12 y dominio técnico comprueban apertura/transitabilidad física. OPENED, PHYSICALLY_BLOCKED, POWER_UNAVAILABLE, SEALED_FOR_SAFETY, FAILED_MECHANICAL, CANCELLED son resultados existentes; ALLOW no abre por sí mismo. No anular interlocks ni materializar tránsito.
6. Si hay necesidad de asistencia humana, generar tarea conforme agenda/autoridad actual, no por cada petición. Registrar llegada/atención y resultado real, distinguir intento, autorización, apertura, entrada/traslado y cierre. No declarar entrega solo porque alguien inició animación.

Reutilizar exactamente los campos y operaciones del contrato existente (ENTER, EXIT, REQUEST_VISIT, GRANT_VISIT, REVOKE_VISIT, EMERGENCY_ENTRY, OPERATE_SECURE_FACILITY). Seguridad no actúa como segundo evaluador autoritativo; las tareas y avisos se correlacionan con referencias a eventos, no duplican decisiones. Voz/IA sugiere intención; permisos deterministas sin dependencia del servicio IA.

### 3.2 Visitas, escolta y privacidad

GDO recibe visitantes y coteja manifiestos en su ámbito, gestiona equipaje, orientación, recepción y entrega; invitante/autoridad competente concede permiso con ámbito, operaciones, inicio, caducidad y revocación según S18. No dar acceso por aparecer en manifiesto, viajar junto a otro o conocer nombre/rango. No exigir acompañamiento de todos: quien tiene permiso vigente y ruta compatible puede transitar según política. Cuando una tarea exige escolta, una pareja asignada acepta caso, comprueba ámbito, destino, receptor y disponibilidad, acompaña a la entidad real, confirma entrega y libera tarea; sin permisos no autorizar por presencia del escolta. Si falta receptor, ruta o medio, espera o alternativa legítima; no dejar visitante en lugar no autorizado ni teletransportarlo. Cambio de destino exige nueva comprobación, no extensión tácita. Tras caducidad/revocación, reevaluar acciones futuras y facilitar salida segura conforme autoridad; no atrapar por pérdida de credencial. No divulgar residencia, presencia, datos médicos o expedientes a quien carece de derecho. Informes limitados a hechos pertinentes, acceso de auditoría restringido; no crear monitorización íntima ni lista de sospechosos por asociación.

### 3.3 Emergencia y continuidad

Entrada excepcional requiere incidente real y autoridad específica conforme S18/F04 y dominio profesional. Medicina determina necesidad clínica/aptitud, Ingeniería estado y seguridad física, autoridad legítima decide alcance según procedimiento; Seguridad facilita y registra. No universalizar «emergencia», no saltar autorización por rango o texto; tampoco impedir asistencia vital cuando exista vía legítima. Si fallan servicios, acceso restringido por defecto no autorizado, aplicar contingencias previamente válidas y salida segura compatible con protección física; registrar carencias y reconciliar después. No crear una llave maestra ficticia, no desactivar protecciones ni detallar mecanismos de elusión. Revisión y cese de autorizaciones cuando termina causa; persistencia y reloj Core también tras guardado/carga.

## 4. Instalaciones: matriz funcional de protección

Ubicaciones y cantidades de salas son antecedentes o pendientes; **no planos, puntos de control concretos, itinerarios, horarios de vigilancia ni clasificación de debilidades**. Se especifica el servicio necesario y dueño, no una lista de posiciones físicas. Seguridad mantiene atención a demanda, vigilancia ordinaria SEG-02 y presencia específica solo por actividad justificada. Custodia especializada no se traslada por analogía.

| Familia de instalación | Responsable profesional | Protección SEG-03 y frontera |
|---|---|---|
| Puente, despacho y salas de Mando | MANDO / titular de despacho | Permiso por destino/tarea/visita y privacidad; apoyo a demanda; no guardia estática adicional ni sustitución de MANDO |
| Megahangar y recepción de visitantes/carga | GDO H01–03 y equipos de tierra; Control de vuelo Mando | Binomio especializado de recepción cuando hay actividad; incidencias de acceso y entrega de visitantes, no asigna plazas ni opera vuelo |
| Transportadores y recepción | GDO operador/guardia; Ingeniería mantiene | Binomio especializado de atención a solicitudes autorizadas, destinos y receptores; no opera consola, no asume presencia en cada sala |
| Ingeniería/reactor y talleres | Jefe ING, 01 y competentes técnicos | Acceso por habilitación/tarea, acompañamiento y protección bajo solicitud; no autorizar operación ni sustituir guardia técnica |
| Almacenes generales y técnicos | GDO / ING-05 según custodia | Comprobación de acceso y apoyo a entregas restringidas, sin duplicar inventario, custodio o transporte |
| Computadora, laboratorios, cartografía | Ingeniería/Ciencias según dominio | Acceso y protección según política y clasificación autorizada; no acceso a datos/operación por cargo Seguridad |
| Enfermería y espacios clínicos | Medicina | Protección y asistencia compatible con atención, privacidad y aislamiento autorizado; no diagnóstico ni custodia clínica |
| Armería/material restringido | Autoridad de custodia Seguridad/Táctica a determinar en SEG-06/Táctica | Acceso verificado, cadena de custodia y apoyo; no fijar stock, armamento, ubicación, dotación o permiso de uso |
| Camarotes y zonas comunes | Residentes/servicio y autoridad competente | S18 privacidad, timbre y circulación pública segura; SEG-02 atiende avisos, no guardias adicionales |
| Holocubiertas y recreación | S14/S16 y responsable de actividad | Protección según contexto y permisos; diferenciar realidad y simulación, no vigilancia interior permanente |
| Puente de batalla | MANDO y S12 | Acceso mediante transición legítima y tarea; no inventar pasillo, puesto o presencia física |
| Proyecto Especial Defiant | Titular institucional y comandantes propios | Coordinación autorizada en interfaces con Enterprise, no adscribir recinto/Marines a Seguridad ni megahangar; no acceso o despliegue por cargo |

SEG-03 no decide celdas, custodia de personas detenidas, investigación formal ni unidades de intervención: SEG-04/05. SEG-06 define medios, espacios de trabajo y formación; no duplicar instalaciones de SEG-02. Si una protección concreta necesita presencia permanente por demanda demostrada, proponer en SEG-07 con evidencia, no declarar ahora.

## 5. Organigrama y dotación incremental

Brixon (C, SG/agenda) → SGd-01 (TC de guardia SEG-02) → dirección operativa de accesos (T) → oficial de atención/seguimiento (TJ) y tres binomios. SGd-02 mantiene coordinación global de campo; SGd-03 avisos generales. El T de accesos dirige su rama funcional y comunica prioridades/estado a SGd-01, no es otro mando de Seguridad ni sustituye SGd-02 sin relevo. Oficial TJ atiende casos humanos, verifica evidencias dentro de permisos, enlaza receptores y mantiene pendientes; SGd-03 registra avisos generales y deriva a rama, no duplica cada expediente. Un caso conserva una referencia y un responsable efectivo, sin segunda cola autoritativa. 

| Función por guardia | Personas | Seis turnos | Mínimo propuesto | Justificación |
|---|---:|---:|---|---|
| Responsable de accesos y protección | 1 | 6 | T | Decisiones de su ámbito, prioridad, asignación, coordinación de GDO/ING/Medicina y escalado |
| Oficial de atención y seguimiento de accesos | 1 | 6 | TJ | Gestiona solicitudes humanas y discrepancias, comunicaciones y continuidad de casos |
| Binomio recepción/megahangar | 2 | 12 | 1 TJ +1 A | Actividad de recepción, protección y acompañamiento autorizado, no recepción logística |
| Binomio servicio transportadores | 2 | 12 | 1 TJ +1 A | Atención transversal a operaciones/personas que requieren Seguridad, no pareja por plataforma |
| Binomio instalaciones sensibles y acompañamientos | 2 | 12 | 1 TJ +1 A | Apoyo a peticiones de dependencias, entregas sensibles y protección temporal |
| **Total incremental** | **8** | **48** | **6 T +24 TJ +18 A** | Dos coordinación + seis oficiales de campo |

Los binomios tienen adscripción funcional primaria, no emplazamiento fijo ni disponibilidad omnipresente. Si no hay demanda, tareas compatibles de preparación, inspección autorizada, formación escalonada y apoyo asignado por SGd-01; conservar estado real y capacidad de retorno, no cobrar disponibilidad doble. Un binomio de SEG-03 no es uno de los 12 de SEG-02; no sumar como reserva ni usar su capacidad a la vez en ambas ramas. La protección temporal de un servicio no crea puesto nuevo. No adscribir plazas a Táctica ni a GDO; no contar tripulación de Defiant/Marines. Formación F11 pertinente: identidad/accesos, privacidad, atención, autoridad, coordinación y evidencia profesional; no nuevos IDs, curso no concede licencia universal. Uniforme reglamentario mostaza #BF952F, negro #242424, pips según rango, protección por actividad; activos y QA posteriores.

### 5.1 Dirección y suplencias

Responsable T recibe autoridad delegada por SGd-01 para su ámbito; no puede dar acceso si no es emisor legítimo ni asumir cargo de Brixon. Oficial TJ puede cubrir atención, no jefatura T plena por defecto; suplencia técnica breve solo si habilitación, alcance y origen cubiertos. Si responsable T falta, SGd-01 conserva autoridad general y asigna suplencia válida de su rama; no sumar capacidad de SGd-01 como operador de accesos ni dos jefaturas. Si ambas funciones de coordinación requieren cobertura simultánea y no hay relevo, registrar déficit y priorizar avisos legítimos; SEG-07 dimensionará reservas, no convocar libres de rutina. Cuando Brixon asume mando de nave, SGd-01 mantiene guardia, rama conserva continuidad sin cambio automático de permisos. No conferir al T de accesos Segundo Oficial institucional.

## 6. Actividad autónoma de los NPC y ciclo de trabajo

| Tarea | Resultado verificable |
|---|---|
| Inicio de guardia | Recibir solicitudes activas, referencias de permisos, visitantes en atención, incidencias, disponibilidad y restricciones; no copiar datos privados innecesarios |
| Atención ordinaria | Responder consulta, cotejar evidencia permitida, orientar o derivar al emisor/servicio competente; no intervenir si S18 resuelve automáticamente |
| Recepción coordinada | GDO informa necesidad real, Seguridad comprueba acceso/condición de protección, acompaña si requerido, GDO conserva manifiesto/transferencia |
| Transportadores | Coordinar caso autorizado con operador y receptor, comprobar resultado real, no operar o declarar materialización |
| Protección temporal | Acudir a instalación por solicitud legítima, confirmar tarea y alcance, prestar atención y devolver responsabilidad al receptor |
| Incidencia | Registrar hechos conocidos, distinguir error, falta de permiso, avería y posible suceso de seguridad; derivar SEG-04 si corresponde, sin sanción automática |
| Entrega y relevo | Transferir casos, autoridad, estado, medios y pendientes, verificar resultado; no reinicio ni doble reserva |
| Pausa/formación | Escalonar y cubrir según criticidad, agenda y tránsito; no exigir presencia continua sin relevo |

Ciclo conceptual: necesidad/evento real → validar conocimiento, identidad y competencia → asignación autorizada → aceptación/disponibilidad/ruta → atención/acompañamiento o solicitud de servicio → verificar resultado y receptor → informar y persistir → replanificar/descansar. Los avisos, permisos, traslados y objetos son entidades/eventos existentes; no inventar API, enums o duplicar registro. Si el jugador visita un laboratorio, puede recibir orientación, esperar permiso o seguir una tarea aprobada; no forzar encuentro con guardias. Los NPC actúan igual, incluso fuera de escena; HOST/UE materializan por relevancia sin inventar personas, saltos ni hechos.

## 7. Comparación de alternativas, carga y turnos

| Alternativa | Por guardia / incremento | Evaluación |
|---|---:|---|
| A0 reutilizar SEG-02 sin plazas | 0 / 0 | Rechazada como base: atención humana y acompañamientos concurrentes consumirían patrullas; tampoco hay coordinación dedicada |
| A1 1 responsable +2 parejas | 5 /30 | Mezcla recepción y transportadores/instalaciones, responsable absorbe casos; demanda simultánea deja cola |
| A2 2 coordinación +2 parejas | 6 /36 | Mejora seguimiento, pero no tres atenciones presenciales independientes |
| A3 2 coordinación +3 parejas | **8 /48** | Recomendada: tres familias de atención diferenciadas y continuidad de casos; no cobertura de toda puerta |
| A4 A3 +1 pareja | 10 /60 | Revisar si demanda sostenida y pausas/ausencias exceden capacidad; no aprobar por simetría |

Hipótesis de cálculo: 480 min/guardia, 20 coordinación/entrega y 35 pausas por persona, capacidad individual ilustrativa 425 min; por pareja 480−20−70=390 min conjuntos, no horas efectivas medidas. Para tres parejas 1170 min-pareja por guardia; dos coordinación 850 min-persona antes de ausencias, no capacidad fungible. Cargas de referencia (minutos con tránsito/registro incluidos):

| Función | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Recepción/megahangar (pareja) | 290 | 260 | 150 |
| Transportadores (pareja) | 250 | 230 | 160 |
| Instalaciones/acompañamientos (pareja) | 260 | 240 | 150 |
| Total parejas | 800 | 730 | 460 |
| Saldo agregado teórico | 370 | 440 | 710 |
| Responsable T (min-persona) | 300 | 280 | 230 |
| Atención TJ (min-persona) | 340 | 320 | 220 |

No tasas observadas, no frecuencia de controles, no ubicación ni SLA. Ejemplo recepción Alpha 290=120 atención prevista+100 acompañamientos+70 coordinación/tránsito/registro; ejemplo atención TJ Alpha 340=180 consultas/excepciones+100 seguimiento+60 entregas. Los demás son entradas ilustrativas agregadas a reemplazar por medición. La capacidad no aumenta porque la tarea sea digital; una petición resuelta automáticamente por S18 no ocupa un oficial. +30% de carga produce 442 min en atención TJ Alpha (déficit 17) y 377 en recepción Alpha (saldo 13); colas y concurrencia pueden saturar antes aunque el total sea inferior. Tres casos de 90 min coincidentes exigen tres parejas distintas si la tarea necesita dos personas; dos no equivalen a tres aunque tengan saldo diario. Cuarta demanda, bajas o pausas pueden agotar servicio. No usar menores cargas Gamma para eliminar cobertura ante necesidad nocturna; revisar datos reales y redistribuir tareas compatibles sin inventar presencia. [Anexo](./SEG-03_ANEXO_COBERTURA_Y_CASOS.md).

Mismo régimen transversal 3×3, seis turnos; Alpha 08–16, Beta 16–00, Gamma 00–08 civil siguiente. 8×126=1008 jornadas-persona y 8064 h nominales/42 días; 48×21×8=8064. Con SEG-02 35 rotatorios/guardia (210 plazas), 4410 jornadas-persona, 35280 h nominales/42 días, Brixon excluido. Solape supuesto 10 min si necesario, +168 h SEG-03 si universal (no incluidas); no aceptar hueco de cobertura como objetivo. Pausas escalonadas, relevo real antes de ausencia voluntaria, incapacidad súbita se registra y aplica contingencia legítima; capacidad de 390 min no garantiza pareja completa en todo momento. No dividir pareja si tarea exige dos; si se presta miembro, origen deja de ser pareja completa. SEG-07 audita toda Seguridad con reservas y contingencias, no declarar suficiencia ahora.

## 8. Matriz de autoridad e integración

| Decisión | Dueño | Seguridad SEG-03 |
|---|---|---|
| Identidad y derecho vigente | Core/S18, emisor legítimo de permiso | Atiende, solicita/consulta y verifica evidencia de su ámbito; no acceso universal |
| Apertura, cierre, transitabilidad | S12 y estado técnico Core/ING | Comunica bloqueo y coordina alternativa válida |
| Vuelo, plaza, manifiesto, carga | Mando/control de vuelo y GDO | Protección y atención de acceso, no operar esos servicios |
| Transporte de entidad | GDO operador y resolución Core | Comprueba necesidad de protección y receptor; no mueve entidad por diálogo |
| Aptitud y urgencia médica | Medicina | Facilita asistencia y privacidad |
| Custodia material y transferencia | Titular especializado + S15/Core | Apoyo y registro autorizado; no inventar stock ni traspasar propiedad |
| Incidente y autoridad global | SGd-01 en ámbito, MANDO/OPS en nave | Responsable T organiza rama; SEG-04/05 posteriores |
| Agenda, identidad, permisos, ubicación, evidencia y efectos | CoreRPG | S05 configura política/tareas; HOST transmite, UE presenta; no segundo motor |
| Acceso a datos | Reglas computadora/S18 | Consultar mínimo necesario y motivo redactado, no revelar datos por denegación |

Reutilizar F04/F11, contrato guardias, S02, S06, S07, S12, S15, S16, S18. No modificar código ni contratos. Acreditaciones profesionales, inventario/medios, interfaces de seguridad, geometría, capacidades físicas y runtime quedan pendientes. No certificar pruebas funcionales a partir de CI documental.

## 9. Censo y criterios de cierre

| Concepto | Ratificado SEG-02 | Condicionado SEG-03 |
|---|---:|---:|
| Brixon SG | 1 | 1 |
| Seguridad ordinaria SEG-02 | 162 | 162 |
| Accesos SEG-03 | 0 | 48 |
| Seguridad total | **163** | **211** |
| C/TC/T/TJ/A mínimos | 1/6/6/78/72 | 1/6/12/102/90 |
| Unión parcial | **716** | **764** |

764=48 puente+342 ING fuera+145 GDO fuera+18 reserva Mando+1 Brixon+162 SEG-02+48 SEG-03. No sumar seis TÁCTICA ni reservas ya contabilizadas, Riker/Data, PED, personal de otras ramas, sustitutos ni actores visuales. Seguridad 35 rotatorios/guardia nominales más Brixon cuando agenda lo permita, no 211 simultáneos. Propuesta +48 no ratificada. No fijar plantilla global; SEG-04,05,06,07 aún pendientes.

Pendientes: reglas concretas de emisor por instalación y operación, clasificación y ubicaciones reales, perfiles F11, coordinación de traslado/recepción, demanda humana real, tiempos, disponibilidad y pausas, privacidad y retención/auditoría, integración S18/S12/Core/HOST/UE, medios y equipamiento, cobertura concurrente, relevos de coordinación e interinidad, reserva y auditoría SEG-07. No inventar guardias estáticas, clasificación de debilidades ni itinerarios. Presentar SEG-03 a Control Maestro; **SEG-04 no iniciado** hasta ratificación y autorización expresa. Sin Codex, MSI, implementación, cambios de contratos/workflows, #274, CoreRPG ni fusión.


### Autorización del propietario para continuar — 12/12/2026
El propietario da luz verde expresa a SEG-04 y ordena registrar en PR. Conforme secuencia, se interpreta como aceptación de SEG-03 para continuación: +48 rotatorios (8/guardia), Seguridad 211, parcial 764. No consta dictamen independiente posterior en comentarios #288 a la base 01021cc13ed2ad5baea7759111e0f71b14323086; dejar la conciliación a Control Maestro y conservar histórico 716. No certifica suficiencia ni runtime. [SEG-04](./SEG-04_INCIDENTES_INVESTIGACION_DETENCION_CUSTODIA.md) entregado para evaluación; SEG-05 no iniciado.

### Ratificación formal conjunta SEG-03 y SEG-04 — 12/12/2026
[Dictamen final de Control Maestro y ratificación expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7649659695). **SEG-03 y SEG-04 CERRADAS EN DISEÑO.** SEG-03 A3 +48 R, 8/guardia, Seguridad 211, parcial 764. SEG-04 A3 +60: 48 R (8/guardia) y 12 SG de investigación (6 binomios T+TJ, tres por franja Alpha/Beta, 5×8, 2–3 programados, sin Gamma especializada). **Seguridad 271 (258 R, 12 SG, Brixon 1 agenda; mínimos 1 C/6 TC/24 T/132 TJ/108 A), unión parcial ratificada 824.** 43 R por guardia; Alpha/Beta 47–49 nominales, Gamma 43, Brixon aparte; 46224 h-persona nominales/42 días sin Brixon. Se resuelve la conciliación formal de SEG-03 y se conservan históricos 716/764. Prevalece esta resolución sobre los estados de propuesta/espera anteriores. Sin duplicidades, sin alternativas adicionales ratificadas, sin certificar suficiencia efectiva ni runtime. Custodia continua, relevos, instalaciones, investigación nocturna, demanda y cobertura pendientes SEG-06/07; autoridad y normativa sustantiva a desarrollar fuera de S05 (recuperar LORE-04D04 y modelo disciplinario; decisión y planificación específica pendientes). S05 no crea leyes ni segundo motor. SEG-05 siguiente, pendiente de autorización expresa. Solo #288; sin modificación #274, workflows, contratos, runtime, CoreRPG, fusión, MSI/Codex.
