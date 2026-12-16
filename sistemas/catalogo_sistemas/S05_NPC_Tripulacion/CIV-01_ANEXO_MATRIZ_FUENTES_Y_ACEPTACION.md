# CIV-01 — Anexo de fuentes, matriz de decisión y criterios de aceptación
16/12/2026 · PR #330 · diseño documental. Fuentes leídas en rama de apertura `b11fa386c2907439b3bf940b78f75e514edcd842` salvo CoreRPG main. No ejecutar casos de juego ni declarar PASS funcional.

## A. Inventario mínimo verificado
| Fuente | Reutilizar | Límite |
|---|---|---|
| [Identidad de personaje](../../gameplay/characters/character_definition_contract.json) | character_id estable, linaje, cambios sin regenerar | No asignación real de residentes |
| [Estado del personaje](../../gameplay/characters/character_runtime_model.json) | Separación afiliación, rango, asignación, ubicación, relaciones, permisos | No campos explícitos completos de residencia; no modificar |
| [Identidad persistente](../../universe/generation/persistent_entity_identity_contract.json) | Identidad no regenerada al cambiar contexto | No equiparar ID local a clave global sin mapeo |
| [Manifiesto](../../gameplay/ship_operations/crew_manifest_model.json) | Listas starfleet_personnel, civilians, passengers, vacancies; presencia esperada no igual a ubicación | No esquema de fila civil completo ni deduplicación ejecutada |
| [Vida a bordo](../../gameplay/ship_operations/shipboard_life_state_contract.json) | residencia/alojamiento, familia, agenda, presencia de invitados, continuidad | Vida y hogar no equivalen a acceso, no demostrar población real |
| [Perfil habitabilidad](../../gameplay/ship_operations/shipboard_habitability_profile_contract_v0.1.json) | Política family_civilian_policy, capacidad de vivienda/servicios según configuración y misión | Perfil de clase no prueba aforo, presencia ni capacidad real de Valhalla |
| [Residencia/tenencia/visitas de instalaciones](../../gameplay/facilities/facility_residency_tenancy_visitor_model_v0.1.json) | Diferenciar residentes, trabajadores, dependientes, negocios, visitantes y tripulaciones atracadas | Diseño de estación, no importar automáticamente categorías, autoridad ni contabilidad a nave |
| [Agenda](../../gameplay/characters/activity_schedule_model.json) | Una persona, ventanas, ubicaciones, trabajo, familia y ocio | Integración y arbitraje civil no acreditados |
| [Operador comercial](../../gameplay/economy/civilian_trade_operator_contract.json) | Separación operador/organización, demanda, permisos y medios | CORE_CANDIDATE; no diseñar economía CIV-03 aquí ni asumir moneda |
| [F04 plantilla histórica](../../../proyecto/docs/roadmap/master/fases/F04/F04-VALHALLA-01_PLANTILLA_1800_Y_CIVILES_400.md) | 400 personas únicas, categorías primarias referenciales | F04 referencia probada, no censo de refit |
| [F12 familia](../../../proyecto/docs/roadmap/master/fases/F12/ANEXO_IDEA-0017_VIDA_PERSONAL_Y_FAMILIAR.md) | reserva de planificación personal y familiar | no certificación de ciclo vital |
| [SEG-03](./SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md), [SEG-04](./SEG-04_INCIDENTES_INVESTIGACION_DETENCION_CUSTODIA.md) | protección/acceso, investigación y custodia con fundamento | conservar plazas y límites; sin potestad judicial de SEG |
| [S18](../../gameplay/access_control/README.md), [privacidad](../../gameplay/records_and_logs/access_and_privacy_rules.json) | permisos por contexto, revocación, protección de datos | diseño sin runtime; no ampliar acceso por parentesco |
| [S22 aplicación LEG](../S22_Legislacion_Disciplina_Justicia/APLICACION_LEG_Y_JUSTICIA.md), [autoridades](../S22_Legislacion_Disciplina_Justicia/ALTO_MANDO_Y_SOLICITUDES.md), [cierre](https://github.com/robdor80/Videojuego_StarTrek/pull/326#issuecomment-7770679243) | Estatuto/jurisdicción, competencias limitadas, decisión imparcial, revisión, ejecución legítima; civiles fuera disciplina de Flota | No se acredita norma naval de admisión civil específica, titular jurídico civil ni poder de expulsión general. Pendiente considerar con Maestro/S22, no legislar aquí |
| [CoreRPG hoja de ruta](https://github.com/robdor80/CoreRPG/blob/main/docs/control/ud-roadmap-id-transfer.md) | UD-03.04 agenda única; .05 personalidad/relaciones; .06 decisiones y consentimiento; .07 ciclo vital | Lectura de hoja de ruta, no auditoría de código ni certificación de API/consumidor S05. |

## B. Matriz de procedimiento
Estados descritos en lenguaje natural, no enums. Todos los efectos son condicionales a autorización y validación Core; si se carece de competencia, evidencia o medio, pendiente/remisión/denegación motivada según el caso. No sumar población por solicitud.
| Evento | Comprobar antes | Resultado propuesto | No implica |
|---|---|---|---|
| Solicitud de residencia | Identidad, motivo, política, capacidad, mandato, voluntad/representación | Solicitud pendiente o acto motivado por competente y residencia efectiva según vigencia | Alta laboral, llegada física, autoridad Flota |
| Solicitud de trabajo | Identidad, cualificación, oferta real, agenda, permiso de trabajo/acceso si aplicable | Ocupación referida a misma persona si aceptada | Residencia, parentesco, creación de plaza militar |
| Convivencia o vínculo familiar | Relación real y consentimiento/representación, capacidad si se pide hogar | Vínculo o solicitud de hogar por dominio competente | Residencia automática, acceso irrestricto |
| Visita | Motivo/itinerario, identidad, permiso, ámbito, capacidad | Estancia temporal y presencia tras llegada real | Residencia, trabajo, acceso a secretos |
| Cambio de motivo de residencia | Nuevo fundamento, mandato y necesidad de revisión, notificación | Mantener/cambiar/terminar por acto válido | Baja automática por divorcio, desempleo o traslado |
| Ausencia/retorno | Reloj, salida/llegada real, residencia vigente | Cambia presencia, no residencia por defecto | Nueva persona o vivienda libre automática |
| Terminación o traslado | Acto, garantía, dependientes, destino/medio, vigencia | Baja de residencia cuando efectiva; liberar recurso según ocupación real | Pérdida de identidad, historia o sanción general |
| Fallecimiento | Hecho validado y procedencia, efectos autorizados | Deja censo vivo y presencia, preserva historia | Borrar o reciclar identidad |
| Alerta / evacuación | Riesgo, autoridad, medios, estado y asistencia | Protección/proyección de ubicación, permisos temporales revisables | Poder penal, cambio de afiliación o fin de residencia |
| Conflicto jurídico civil | Estatuto, jurisdicción, hechos, órgano competente | Protección legítima/remisión y procedimiento con garantías | Consejo de guerra por mera presencia a bordo |

## C. Casos de escritorio: ejemplo de recuento
Identidades abstractas A–H, no nombres u ocupantes aprobados, sin alta. Supónganse A profesora civil residente, pareja de B oficial asignado, ambos presentes; C menor civil residente familiar presente; D especialista civil residente ausente; E trabajador visitante no residente presente; F pasajero civil presente; G oficial asignado PED desplegado; H civil residente presente sin empleo ni parentesco.
R={A,C,D,H}:4; R∩P={A,C,H}:3; R−P={D}:1. M={B,G}:2. P={A,B,C,E,F,H}:6; Flota asignada presente 1, civiles residentes presentes 3, externos presentes 2 =6. Vistas de familiares civiles residentes A,C=2; docentes civiles residentes A=1; especialista residente D=1; no trabajador H=1. Sumar vistas da 5, no 4, por doble clasificación de A. Si E obtiene residencia válida, R aumenta a5 sin cambiar P; si D retorna, P aumenta a7 sin cambiar R. Si se termina la visita de F y desembarca, P disminuye sin alterar R. Ejemplo aritmético razonado, no censo ni prueba ejecutada.
 
## D. Oráculos futuros (NOT_RUN)
| ID | Entrada | Resultado esperado |
|---|---|---|
| CIV01-A01 | Profesora residente esposa de oficial | Una identidad; una residente; dos vistas superpuestas; no tres personas |
| A02 | Dos empleos compatibles | Una residente; dos ocupaciones, agenda única |
| A03 | Trabajador visitante y alojamiento tránsito | Presente externo, no residente hasta acto válido |
| A04 | Menor familiar residente | No cargo laboral de cobertura ni guardia |
| A05 | Oficial pareja de civil | Oficial cuenta solo en Flota; vínculo no duplica civil |
| A06 | Residente de permiso exterior | R constante, P disminuye |
| A07 | Visitante se hace residente | Acto válido, capacidad y misma identidad, R +1 sin aumentar P si ya presente |
| A08 | Solicitud duplicada/reintento | Sin segunda identidad ni residencia ni efecto duplicado |
| A09 | Empleo perdido, fundamento familiar vigente | No baja automática; revisión si procede |
| A10 | Fin de pareja / traslado progenitor | No expulsión ni pérdida automática de protección |
| A11 | Solicitud sin capacidad o evidencia | Pendiente/alternativa/denegación motivada, no alojamiento ni residente ficticios |
| A12 | CO sin mandato civil explícito | No acto; remitir competente |
| A13 | Autoridad revocada entre solicitud y efecto | Revalidar, bloquear efecto inválido; conservar trazabilidad |
| A14 | Visitante con credencial expirada | No acceso fuera ámbito; no detención automática ni residente |
| A15 | Cónyuge de oficial pide zona restringida | Sin autorización vigente, denegar; parentesco no habilita |
| A16 | Científico civil autorizado laboratorio | Acceso limitado, no mando ni operaciones fuera permiso |
| A17 | Residente paciente o detenido | Misma identidad y residencia salvo acto independiente; custodia/medicina separadas |
| A18 | Investigador SEG pretende sanción militar a civil | Remitir jurisdicción legítima; no disciplina de Flota por analogía |
| A19 | Consulta privada del cónyuge por rango | Sin permiso específico, denegar incluso metadatos sensibles |
| A20 | Emergencia / evacuación | Prioridad protección, P real por zona; R no cambia automáticamente |
| A21 | Despliegue Defiant con dotación | No presencia simultánea; 1.282 plazas intactas |
| A22 | Fallecimiento confirmado | Cese censo vivo, historia preservada |
| A23 | Save/load/LOD fuera de escena | Misma identidad, permisos, calendario y vínculos; ningún reroll |
| A24 | Petición de alta sin acto/fundamento jurídico civil | No inventar norma, órgano ni potestad |
| A25 | Visitante reingresa tras salir | Misma identidad; nueva estancia legítima, no clon |
| A26 | Civil se incorpora válidamente a Flota | Sale de R al cambiar estatuto; asignación real y plaza existente según F11; no nueva identidad ni doble recuento |
| A27 | Vacante civil o militar sin ocupante | No contar como persona presente o residente |
| A28 | Dos solicitudes incompatibles concurren por alojamiento | Revalidación/capacidad exclusiva, no doble asignación |
Todos NOT_RUN. Comprobaciones de escritorio: suma ejemplo, distinción de dimensiones y cobertura de requisitos. CI documental solo formato/JSON según workflow pertinente; no se prueba semántica, runtime o rendimiento. Sin modificaciones de contratos, autoridades, plazas o CSV. La identidad explícita se aplica a todas las fases posteriores; los casos no autorizan iniciar ninguna. 
