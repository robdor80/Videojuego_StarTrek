# MDO-03 — Inventario recuperado, competencias, dependencias y QA
[Expediente](./MDO-03_PILOTOS_OPERACION_NAVES_AUXILIARES.md). Recuperación de referencias existentes, no alta de flota operativa.
## A. Evidencia y límites
| Fuente leída | Dato recuperado | Interpretación |
|---|---|---|
| [Portal scene.mjs](https://github.com/robdor80/Videojuego_StarTrek/blob/main/Portal_Enterprise/web/assets/js/scene.mjs) blob 19446372e30e69cef4b77fb99a503bffd235f540, líneas7–8,20,232–234,283,309–358 | `Lanzadera.glb` 23,1 m; `Workbee_Comprimido.glb` 8,5 m provisional; Defiant100 m; lanzadera5s salida+40s vuelo; bee95s | Escala y animación de portada, no flota, misión, autonomía, tripulación, tiempo de vuelo ni trayectoria jugable. |
| [Portal app.mjs](https://github.com/robdor80/Videojuego_StarTrek/blob/main/Portal_Enterprise/web/assets/js/app.mjs) blob 2667818ff8818b268dab364a814934f88b3925db, línea21 y103–104 | Danube atribuido a Wholock CC BY4.0; Workbee origen/licencia pendientes; funciones controlador y piloto lanzadera | Reutilizar referencia y revisar licencia antes de distribución jugable; no certificar compatibilidad Unreal. |
| [Distribución PR265](https://github.com/robdor80/Videojuego_StarTrek/blob/main/proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) blob d3895709b2eb46bf25b5b2adfeb20a48bb409e8e | Megahangar multicubierta, control superior B y acceso C antecedentes, continuidad ingeniería/hangar | Prioridad jugable, no aforo, número de plataformas ni trazado definitivo. |
| [Inventario medidas](https://github.com/robdor80/Videojuego_StarTrek/blob/main/PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md) blob 4cb9aace8e0965c2026ea6ee186418df2837bca4 | Contorno histórico140,81×210×25m; sala control con medidas anómalas | Envolvente, no superficie útil ni plazas. |
| [GDO-06](./GDO-06_APOYO_LOGISTICO_MISIONES_COORDINACION_OPERATIVA.md), GDO-02/03/08 e ING-08 | Disponibilidad exige identidad, estado, ubicación, capacidad, autonomía ida/operación/retorno, recursos, piloto, agenda y reserva; ingeniería mantiene | No inventar inventario ni duplicar plazas. |
| [F04 PR74](https://github.com/robdor80/Videojuego_StarTrek/pull/74), [S05 PR274](https://github.com/robdor80/Videojuego_StarTrek/pull/274) | Perfil histórico F04 1800 Flota+400 civiles, 40 navales/60 INF; S05 vigente redefinición dotación | No importar números históricos como censo actual; integración por hito, no alterar runtime. |
Búsquedas GitHub de código «lanzadera», «workbee», «naves auxiliares», «megahangar» sin resultados; búsqueda PR recuperó portada y antecedentes, no inventario operativo ratificado. No equivale a demostrar que no exista en otras ramas/archivos locales. No se accedió a Blender/MSI. Bloqueo: inventario de unidades reales, certificados de modelo y capacidades no localizados. Mantener número de flota, autonomía/consumo, velocidades, pasajeros/carga, mínima tripulación, especializaciones, medios y tiempos como pendientes; no usar canon exterior ni animación como contrato. MDO-05/04 y responsable de activos deberán contrastar catálogo cuando esté disponible. Ninguna nueva fila de vehículo ni piloto.
## B. Matriz de competencias propuestas
| Perfil | Lanzadera/PIC | Workbee/vehículo trabajo | Reparación exterior | Control tráfico/CONN |
|---|---|---|---|---|
| PL01 T (6) | requerida | opcional no contada | no por pilotaje | no por pilotaje |
| PL02 TJ (6) | requerida | requerida adicional | no por pilotaje | no |
| PA TJ (9) | requerida | requerida adicional | no por pilotaje | no |
| ING especialista | no inferir | sólo si acredita pilotaje y origen protegido | según competencia ING | no |
| CV/RV y CONN/RC | no inferir | no inferir | no | función aprobada, no préstamo habitual |
PIC significa piloto responsable asignado, cualificado por modelo y misión, no rango ni nueva autoridad institucional. Perfil objetivo 21 lanzadera,15 doble, no certificados actuales. Cualificación adicional según tipo de vehículo, medio de trabajo, navegación, maniobra, comunicaciones, entorno, procedimientos, recuperación, aptitud y recualificación; no licencia universal. La formación no crea horas ni habilitación instantánea: mentor/evaluador/medio y agenda exclusivos, S14/F11, MDO-04 define sesiones. No evaluar a sí mismo ni retirar candidatos protegidos sin relevo válido. Uniforme granate y protección por actividad; licencia asset y visualización UE pendientes.
## C. Datos conceptuales a recuperar, no esquema nuevo
Identidad y tipo/configuración de vehículo, estado técnico, propietario/destino, ubicación y marco, compatibilidad/espacios/ruta, tripulación mínima por misión, asientos y carga real, autonomía/consumo ida-operación-retorno y reserva, soporte vital, modo automático/autónomo autorizado, restricciones de entorno, mantenimiento, equipamiento, emergencia, plan de recuperación. Identidad/piloto con credenciales, experiencia, aptitud, agenda y disponibilidad; misión con autoridad, participantes, recursos exclusivos, ventanas, progreso, resultado y recuperación. Mantener estado conocido distinto de real y procedencia/vigencia. Reusar mecanismos existentes Core y elevar laguna técnica; no imponer API, campo, fórmula de navegación ni nuevo motor.
## D. 40 oráculos futuros — NOT_RUN
| Caso | Oráculo | Estado |
|---|---|---|
|01|Base1261 ratificada/CSV1231 intactos|NOT_RUN|
|02|P3 +21 y subtotal1282 sólo propuestos|NOT_RUN|
|03|Mando81, Control Vuelo64, sin duplicar CONN/CV/JCV|NOT_RUN|
|04|12 R+9 SG,6 T/15 TJ|NOT_RUN|
|05|21 agendas/522 jornadas/4176h/126 celdas|NOT_RUN|
|06|108 guardias4/18 guardias5, Gamma civil|NOT_RUN|
|07|Descansos R24–72 y SG16–64 nominales|NOT_RUN|
|08|522 pérdidas individuales conservan3 pilotos y2 doble perfil nominales|NOT_RUN|
|09|P2 déficit de una tarea ordinaria en72 guardias tras una pérdida|NOT_RUN|
|10|Par protegido no equivale dos vehículos o dos misiones|NOT_RUN|
|11|Salida urgente consume reserva y exige recomposición|NOT_RUN|
|12|Danube23,1m y Workbee8,5 provisional sólo visual|NOT_RUN|
|13|Animaciones portal no son tiempos ni vuelos reales|NOT_RUN|
|14|No unidades, capacidad, autonomía o tripulación inventadas|NOT_RUN|
|15|PIC sólo con credencial/aptitud y asignación|NOT_RUN|
|16|TJ puede ser PIC autorizado, rango no acredita|NOT_RUN|
|17|Modelo distinto requiere habilitación|NOT_RUN|
|18|Workbee no habilita reparación|NOT_RUN|
|19|ING especialista no es piloto por adscripción|NOT_RUN|
|20|Pasajero no es copiloto|NOT_RUN|
|21|Visitante no plaza nueva ni recurso propio|NOT_RUN|
|22|Dos misiones no reservan mismo piloto o vehículo|NOT_RUN|
|23|Cuatro permisos misión/acceso/plaza/maniobra distintos|NOT_RUN|
|24|MANDO sólo delegación, CO decisiones reservadas/PED|NOT_RUN|
|25|CV y CONN conservan competencias|NOT_RUN|
|26|GDO prepara y confirma plaza sin duplicar vuelo|NOT_RUN|
|27|Una urgencia médica no crea capacidad|NOT_RUN|
|28|Recuperación planificada con Enterprise móvil|NOT_RUN|
|29|Misión multiguardia consume futuras agendas|NOT_RUN|
|30|Retorno tardío y descanso bloquean asignaciones|NOT_RUN|
|31|Sin contacto conocimiento limitado y contingencia autorizada|NOT_RUN|
|32|Daño y consumo persisten tras regreso|NOT_RUN|
|33|Reserva vencida no teletransporta ni libera ocupación real|NOT_RUN|
|34|Curso/mentor/medio descuentan agenda|NOT_RUN|
|35|Sin llamada libre/saliente automática|NOT_RUN|
|36|Jugador no pilota por UI o presencia|NOT_RUN|
|37|NPC offscene misma causalidad|NOT_RUN|
|38|Guardar/cargar vuelo en curso no duplica vehículo/actor|NOT_RUN|
|39|Defiant excluida, Core autoridad única, HOST/UE proyección|NOT_RUN|
|40|MDO-04 sólo ratificación y autorización, no integración/N-1/N-2 certificados|NOT_RUN|
Ejecución documental: lectura de fuentes y enumeración de cuadrante/pérdidas, no pruebas de runtime ni certificados de vehículo.
