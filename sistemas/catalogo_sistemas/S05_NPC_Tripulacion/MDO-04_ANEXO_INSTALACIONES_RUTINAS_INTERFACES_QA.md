# MDO-04 — Anexo de instalaciones, rutinas, interfaces y QA
[Expediente](./MDO-04_INSTALACIONES_MEDIOS_FORMACION_VIDA_COTIDIANA.md), [formación](./MDO-04_ANEXO_AGENDA_FORMACION_COBERTURA.md). Programa funcional candidato, no planos ni implementación.
## A. Instalaciones y recursos reutilizados
| Función | Dependencia existente/reutilización | Condición y límite |
|---|---|---|
| Dirección/seguimiento tráfico | Centro compartido GDO-02, B control superior antecedente | Vistas por permiso, comunicación y relevo; CV01/02/03 y H01/02/03 roles no consolas fijas; no nueva autoridad |
| Planificación y preparación pilotos | Área de briefing/terminal próxima, compartible | Datos autorizados, reunión/consulta, ruta accesible; no salas ni metros fijados |
| Disponibilidad y pausa | Espacio autorizado próximo, descanso compartido | Tránsito real y relevo; no asiento/cabina permanente ni disponibilidad inmediata |
| JCV y Mando | Punto de trabajo/despacho/reuniones existentes, puente A | Agenda y privacidad, no segunda jefatura/terminal por reserva |
| Tierra y pasajeros | GDO-03, megahangar volumen multicubierta C antecedente | Separación de recorridos, acceso, custodia, ocupación real |
| Inspección/medios y soporte técnico | ING-08, talleres y logística GDO | Piloto verifica su ámbito, ING certifica/repara, reserva exclusiva |
| Formación | Holocubiertas y medios compartidos S14 | Escenario, configuración, mentor, evidencia, aforo, tiempo/energía y acceso reales |
| Vida y tránsito | Camarotes D/E y áreas comunes, corredores/turboascensores según plan | No fijar cama/recorrido por piloto, tiempo y ubicación persistentes |
Antecedentes [PR265](https://github.com/robdor80/Videojuego_StarTrek/blob/main/proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), [inventario histórico](https://github.com/robdor80/Videojuego_StarTrek/blob/main/PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md), GDO-02/03/08, ING-08, política vestuario, MDO-03 anexo inventario. Contorno140,81×210×25m envolvente no útil; centro de control anomalía de medida, no aforo. Danube23,1m y Workbee8,5m provisional portal, no catálogo operativo ni licencia Workbee validada. Se mantiene bloqueo de inventario/unidades, tripulación, prestaciones, autonomía, geometría y medios para cierre efectivo; no se ha accedido a activos locales/Blender/MSI. Diseño Galaxy Refit A2, LCARS, no modificar arte. Propuesta recorridos camarote↔puesto↔ocio y centro↔preparación↔embarque, no fijar cubierta/tiempo, validar acceso, seguridad, colisiones y ruta de emergencia con UE/arquitectura.
## B. Rutinas y disparadores (familias, no IDs runtime)
| Actor/estado | Disparador y actividad | Resultado y frontera |
|---|---|---|
| CV01 en servicio | Relevo, restricciones CONN/ING, solicitudes, secuencia, contingencia | Decisión profesional delegada, registro/transferencia; no misión reservada |
| CV02/03 tráfico activo | Control aproximación/salida/maniobra, comunicación y transferencia | Estado conocido y eventos reales; no piloto por cargo |
| CV sin tráfico | Mantener vigilancia, verificar plan/restricciones, revisar incidencias, actualizar conocimiento, practicar tareas diferibles autorizadas | Dos roles críticos protegidos; no inventar vuelo, no curso sin relevo |
| RV | Disponibilidad, preparación, revisión de procedimientos, relevo real, retorno | Una asignación compatible, no doble puesto ni reserva libre |
| PL01/02/PA con misión | Briefing, preparación, vuelo, retorno, entrega y descanso | Vehículo/piloto/recursos exclusivos, ubicación real; no retorno por calendario |
| Piloto sin misión | Revisar credenciales y asignaciones, rutas alternativas, listas, documentación, coordinación, formación, pausa | No reparación/certificación ING, no piloto sentado en nave por decoración |
| Piloto protegido urgente | Tarea interrumpible o preparación según estado, comprobar vehículo y acceso | No contar pausa/tránsito como disponibilidad inmediata; activación consume reserva |
| JCV | Planificar agendas y cualificaciones, evaluar información, coordinar, revisar incidentes/curso | Agenda única, sin mando puente/reserva docente automático |
| MANDO/CONN/RM/RC | Servicio propio y formación/relevo legítimo | No préstamo a hangar, origen protegido |
| Todos fuera de servicio | Sueño, comida, aseo, ocio, aficiones, socialización según necesidades/persona | Sin actividad laboral forzada ni libre usado como reserva |
Ejemplo día tranquilo piloto: relevo/briefing, consulta de agenda, preparación diferible, pausa con cobertura, coordinación con hangar, revisión de vuelo anterior, disponibilidad o estudio, entrega, comida/ocio/camarote. Si misión autorizada desplaza actividades compatibles; si no hay tarea válida, descanso/espera legítimos; no horarios universales, no vuelo generado para animar. CV en día tranquilo mantiene vigilancia y relevo, no todo el personal sentado; tareas pendientes reales se priorizan. Ejemplo evento urgente durante curso: consultar disponibilidad real, suspender inicio de nueva sesión o terminar fase segura, no teletransportar; si faltan candidatos proteger continuidad y avisar mando. Jugador puede conversar/observar dentro de permisos, sin paralizar trabajo ni generar informe omnisciente. Personalidad/relaciones, ocio y estado individual mediante mecanismos Core existentes, no agenda paralela.
## C. Vestuario por actividad
| Actividad | Vestuario |
|---|---|
| CO/XO/JCV, MANDO/CONN, CV/PL ordinarios | Reglamentario Mando granate #922438, insignias y comunicador según grado; CO excepción de bandera aprobada |
| Vuelo/preparación y holocubierta | Reglamentario o equipo específico autorizado según misión/riesgo, no diseño nuevo |
| Trabajo exterior/EVA | Protección y medios acreditados, no asumir que uniforme protege |
| GDO tierra/ING/SEG colaboradores | Su política ratificada (mostaza, mono según tarea, etc.), no cambio de adscripción |
| Vida privada/ocio | Vestuario permitido por actividad/lugar, sin imponer conjunto nuevo |
Cambio de ropa consume tiempo y requiere condiciones; no cambia rango/permiso. Validación UE/MetaHuman materiales, anclajes, colisiones/cloth, LOD, continuidad, equipamiento y persistencia pendiente.
## D. Formación y arquitectura
Módulos por competencia: CV01/RV dirección/relevo, todos CV secuencia, comunicación, restricciones, tráfico simultáneo, contingencia; PL lanzadera/PIC, retorno y emergencia, PL02/PA vehículo trabajo; CONN navegación Enterprise, MANDO decisiones delegadas y sucesión, JCV agenda y evaluación, CO/XO autoridad institucional. Simulación no da acceso/credencial automáticamente. Mentor real distinto alumno, evaluación individual con evidencia, resultado aprobado sólo por autoridad legítima F11/S14, práctica correctiva según necesidad, caducidad/recualificación según política futura. Separación real vs simulada: recursos/identidades virtuales no entran inventario ni crean NPC persistentes reales; agenda, uso de medio y aprendizaje autorizado sí pueden producir efecto legítimo. Reusar [computación/holografía](../../gameplay/technology/computation_holography_replication_contract.json), [inventario](../../gameplay/logistics/resource_inventory_state.json), contratos guardia/relevo, autoridad, S14/F11/S11/S18/S22 y UD-03.06; verificar soporte, no nuevo motor/contrato/API. Core autoridad de agenda, competencia, recursos, identidad/ubicación, conocimiento y consecuencias; HOST autentica/proyecta, UE representación, no entrenamiento aprobado por animación ni LOD altera estado.
## E. 40 oráculos futuros — NOT_RUN
|Caso|Oráculo|Estado|
|---|---|---|
|01|1282 diseño y81 Mando, +0, CSV1231 intactos|NOT_RUN|
|02|27 CV y21 PL sin nuevas identidades|NOT_RUN|
|03|73 GDO compartidos sin duplicar autoridades|NOT_RUN|
|04|Centro funcional compartido sin consolas/aforo inventados|NOT_RUN|
|05|JCV agenda única sin jefe/mentor automático|NOT_RUN|
|06|Puente CONN/MANDO origen protegido|NOT_RUN|
|07|Zona briefing y disponibilidad sin piloto por plaza|NOT_RUN|
|08|ING certificación/reparación no pilotaje|NOT_RUN|
|09|SEG acceso y COM canales según autoridad|NOT_RUN|
|10|Rutas y tránsito reales, no teletransporte|NOT_RUN|
|11|Danube/Workbee visual no flota operativa|NOT_RUN|
|12|Inventario y capacidad pendientes preservados|NOT_RUN|
|13|Dos roles CV protegidos en día tranquilo|NOT_RUN|
|14|RV no reserva libre ni doble puesto|NOT_RUN|
|15|Dos candidatos urgentes PL hipótesis no SLA|NOT_RUN|
|16|Vuelo/pausa/curso descontados de disponibilidad|NOT_RUN|
|17|Piloto sin vuelo realiza preparación real o espera|NOT_RUN|
|18|Piloto fuera de base no vuelve por agenda|NOT_RUN|
|19|Misión interrumpe tarea diferible con autorización|NOT_RUN|
|20|Jugador ausente no detiene causalidad|NOT_RUN|
|21|Conversación no genera permiso ni tráfico|NOT_RUN|
|22|Descanso/ocio según individuo y agenda|NOT_RUN|
|23|Uniforme granate y protección por actividad|NOT_RUN|
|24|Cambio vestuario no altera competencia|NOT_RUN|
|25|48 agendas CV/PL y1170 jornadas intactas|NOT_RUN|
|26|24 sesiones/45 alumnos únicos,3 CV pendientes|NOT_RUN|
|27|Alumno/mentor diferentes y en agenda|NOT_RUN|
|28|Mentor por familia, no competencia automática|NOT_RUN|
|29|Sin choque nominal CIE/MED/PED ni reserva global|NOT_RUN|
|30|Medio secuencial y uso real condicionado|NOT_RUN|
|31|Retirada CV deja4/2T y PL3/2 doble nominal|NOT_RUN|
|32|Coausencia o urgencia obliga reevaluar/posponer|NOT_RUN|
|33|Mentor y alumno no simultanean trabajo incompatible|NOT_RUN|
|34|Simulación no crea vuelo/daño/mercancía real|NOT_RUN|
|35|Evidencia formativa individual y autoridad válida|NOT_RUN|
|36|No curso con medio, permiso o aptitud ausentes|NOT_RUN|
|37|Core persiste estado y aprendizaje autorizado|NOT_RUN|
|38|HOST/UE no alteran autoridad por representación|NOT_RUN|
|39|Sin certificación N-1/N-2, medio, aforo o integración|NOT_RUN|
|40|Control Maestro ratifica; MDO-05 sólo autorización posterior|NOT_RUN|
Ejecución documental: lectura de fuentes, reconstrucción y emparejamiento de agendas, exclusión nominal de franjas, cálculo de recursos/retiradas. No pruebas runtime, geometría o curso ejecutado.
