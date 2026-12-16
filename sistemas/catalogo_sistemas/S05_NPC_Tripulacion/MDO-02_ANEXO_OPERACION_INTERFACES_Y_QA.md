# MDO-02 — Operación, interfaces y criterios futuros
[Expediente](./MDO-02_CONTROL_PROFESIONAL_VUELO_TRAFICO_MEGAHANGAR.md). Tabla conceptual, no API ni estados runtime nuevos.
| Situación | Autoridad/operador | Resultado exigido |
|---|---|---|
| Llegada rutinaria | MANDO/OPS prioridad; H01–03 preparación/plaza; ING disponibilidad; SEG acceso; CV secuencia; CONN ventana; piloto ejecuta | Confirmación real de transferencia; ocupación no anticipada. |
| Salida solicitada | Misión y acceso válidos, H02 ventana, H03 preparación, ING técnica, CV y CONN | No liberar plaza hasta salida confirmada y ruta apta. |
| Atraque exterior | MANDO y capacidad/compatibilidad, CONN, GDO, ING y CV según ámbito | Sólo si instalación, trayectoria y procedimiento acreditados; no capacidad inventada. |
| Dos entradas/una salida | CV ordena; H02 exclusividad; CONN restricciones | Serializar incompatibles; simultaneidad sólo con evidencia y actores/medios libres. |
| Nave visitante | Autoridad acceso/misión/compatibilidad, contacto y aceptación piloto | Identidad real, datos vigentes, espera/derivación legítima. |
| Urgencia médica | MED prioridad clínica, MANDO/OPS prioridad operativa, CV y CONN seguridad | Priorizar sin saltar comprobaciones, equipo receptor real. |
| Nave averiada o ruta bloqueada | ING declara restricciones, GDO bloquea plaza, CV contingencia, piloto ejecuta | Conservar estado parcial, no reparación por autorización. |
| Pérdida de comunicación | COM verifica canal, CV/piloto aplican contingencia autorizada | No nuevas maniobras con datos obsoletos, no instrucción por voz no autenticada. |
| Alerta y maniobra Enterprise | MANDO decide, CONN comunica restricciones, CV coordina tráfico | Reprogramar y aplicar contingencia; no desguarnecer CONN. |
| Acceso revocado durante maniobra | SEG comunica, autoridad competente resuelve, CV/piloto trayectoria segura | No rollback de trayectoria/transferencia, conservar registro. |
| Ausencia de controlador/director | JCV/guardia reevalúa elegibilidad, MANDO informado | No nuevas maniobras sin mínimo; gestionar tráfico activo con procedimiento real. |
| Fallo de visualización UE | Core mantiene estado, HOST reproyecta | No borrar, duplicar ni detener tráfico por ausencia de actor visual. |
| Solicitud Defiant | CO/PED circuito propio | No asignación ordinaria de plaza, piloto o CV. |
## Interfaces y conocimiento
Reusar GDO-02, GDO-03, GDO-06, GDO-08, PUENTE auditoría, F04/F11, S11/S14/S18/S22 y mecanismos existentes CoreRPG; no ampliar contratos en este expediente. Entrada conceptual: solicitud con entidad/autoridad, origen/destino, estado conocido con procedencia/vigencia, habilitación y agenda, ventanas, limitaciones, medios y reserva. Salida: decisión autorizada o rechazo/espera con causa, asignación exclusiva, instrucciones aceptadas, evento de ejecución/transferencia, consecuencia/persistencia. No formato ni campos exigibles nuevos. Reserva de trayectoria/espacio debe contrastarse con mecanismo de reserva exclusiva existente; no confirmar soportado. Coordinación con GDO preserva una sola ocupación; no liberación por tiempo sin hecho real. Eventos pueden repetirse o llegar tarde: aplicar idempotencia/orden causal de Core, no reejecutar vuelo por mensaje; revocación conserva efectos ya producidos. HOST no autoriza por sí, UE no cambia posición autoritativa por animación, información de jugador por acceso y conocimiento. Escalas visuales LOD, ausencia de observador y rendimiento no modifican dotación ni consecuencias. No inventar capacidades de sensores/IA, navegación, campo o trayectoria. Verificación técnica posterior con Core/HOST/UE.
## Cualificación y vida NPC
CV02/03 requieren habilitación profesional de maniobras, seguimiento, comunicación, restricciones y relevo compatible; CV01/RV además dirección, transferencia, prioridad, decisión y contingencia. Cada tipo de vehículo/instalación puede requerir competencia adicional; rango y vestuario no equivalen. MDO-04 documentará curso y mentor/medio en holocubierta, evaluación, caducidad, recualificación, aptitud, rutas, tiempos y coste; utilizar agenda/competencias existentes, no formación instantánea. Tareas tranquilas reales: preparar planes, revisar incidencias, briefing, relevo, formación, pausas, vida social; no generar vuelos para animar el escenario. Centro compartido con GDO, estaciones funcionales, uniforme granate, sin nuevas cotas ni número de consolas. Los pilotos se dimensionan en MDO-03, no en esta fase.
## Oráculos de aceptación futuros (NOT_RUN)
| Caso | Oráculo | Estado |
|---|---|---|
|01|Base ratificada1234 diseño/1231 CSV; 27 nuevas sólo propuestas|NOT_RUN|
|02|Rama60 y total1261 condicionado; Operaciones/Ciencias/PED intactos|NOT_RUN|
|03|Seis equipos y nueve RV etiquetas únicas, 15 T/12 TJ mínimos|NOT_RUN|
|04|126 celdas, 108 de5 y18 de6, 648 jornadas,5184h|NOT_RUN|
|05|Gamma usa día civil siguiente, costura 42d válida|NOT_RUN|
|06|No duplicar 73 GDO ni 15 CONN/RC, JCV no reserva|NOT_RUN|
|07|Dirección y control profesional roles distintos; relevo atómico autorizado|NOT_RUN|
|08|Rango sin habilitación no autoriza|NOT_RUN|
|09|Pausa CV01 sólo con T elegible o contingencia|NOT_RUN|
|10|Vacaciones RV-A1 cinco guardias y decremento real|NOT_RUN|
|11|Baja T1 CV01 conserva dos T nominales; doble baja T en guardia de5 deja déficit de relevo|NOT_RUN|
|12|Curso/mentor/medio consumen agenda, no actor doble|NOT_RUN|
|13|Frontera sin solape acreditado no se presume cubierta|NOT_RUN|
|14|Carga pico4 déficit80, contingencia4 déficit140 bajo fixture|NOT_RUN|
|15|Ventana indivisible no cabe por mero saldo agregado|NOT_RUN|
|16|Autorización de misión no equivale a maniobra|NOT_RUN|
|17|Acceso y plaza no equivalen a permiso de vuelo|NOT_RUN|
|18|Piloto ejecuta y no se autoriza a sí mismo|NOT_RUN|
|19|CONN conserva pilotaje Enterprise|NOT_RUN|
|20|H01–03 conservan tierra/plaza/servicio y no control profesional|NOT_RUN|
|21|ING limitación técnica no sustituye permiso|NOT_RUN|
|22|MED prioridad clínica no crea capacidad|NOT_RUN|
|23|SEG revocación con tráfico en curso conserva hechos|NOT_RUN|
|24|COM pérdida de canal suspende nuevas maniobras inseguras|NOT_RUN|
|25|Visita incompatible deriva sin plaza ficticia|NOT_RUN|
|26|Atraque externo sólo con capacidad acreditada|NOT_RUN|
|27|Ruta compartida incompatible se serializa|NOT_RUN|
|28|Reserva exclusiva y ocupación real ante caducidad|NOT_RUN|
|29|Salida abortada conserva ubicación y plaza|NOT_RUN|
|30|Dos eventos repetidos no duplican vuelo/transferencia|NOT_RUN|
|31|Alerta Enterprise no abre instalaciones ni autoriza maniobra|NOT_RUN|
|32|Defiant excluida del circuito ordinario|NOT_RUN|
|33|Jugador sin autorización no controla por UI|NOT_RUN|
|34|Sin jugador causalidad/agenda equivalentes|NOT_RUN|
|35|Guardar/cargar con vuelo en curso no duplica ni pierde estado|NOT_RUN|
|36|HOST/UE no son autoridad ni motor paralelo|NOT_RUN|
|37|Sin medios, geometría o demanda no certificar capacidad/N-1/N-2|NOT_RUN|
|38|Ratificación y autorización expresa antes de MDO-03|NOT_RUN|


