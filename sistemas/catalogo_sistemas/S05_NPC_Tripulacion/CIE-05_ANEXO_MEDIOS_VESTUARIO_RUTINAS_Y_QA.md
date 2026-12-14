# CIE-05 — Anexo B: medios, vestuario, rutinas y QA

[Expediente](./CIE-05_INSTALACIONES_MEDIOS_FORMACION_VIDA_COTIDIANA.md) | [Formación](./CIE-05_ANEXO_FORMACION_AGENDA_Y_COBERTURA.md). 14/12/2026, capacidades de diseño, sin verificación de activos.

## A. Catálogo funcional reutilizable

| Capacidad | Uso y responsable | Requisito y límite |
|---|---|---|
| Consolas puente | Titulares/RS/RCI asignados según CIE-02 | Dos estaciones existentes, autoridad/entrega, no nuevas consolas ni plaza |
| Terminales y puestos de análisis | 4 hipotéticos, todos equipos según competencia; apoyo operativo liberable | Conocimiento por actor, potencia, reserva, no aforo |
| Instrumentación física | 2 posiciones y ensayo aislable candidato | Competencia, calibración, seguridad, medio real; ING mantenimiento |
| Instrumentación biológica | 2 posiciones y aislamiento candidato no clínico | Muestras autorizadas, contención, Medicina riesgos clínicos, no diagnóstico |
| Química/materiales | 2 posiciones y ensayo controlado candidato | Caracterización y custodia, no prototipo operativo |
| Sondas, observación y cartografía | AST/PLA/operativos según autorización | Inventario probes, F06, CONN y MANDO competentes; no revelar verdad oculta |
| Tricorder u otro equipo portátil | Exploración, trabajo de campo, si configuración/capacidad real | Patrón/recurso disponible, custodia, no inventar activo o medidas |
| Muestras y contenedores | Receptor competente, GDO recursos, segregación y acceso | Condición, ubicación, procedencia, identidad aceptada, no inventario nuevo |
| Protección personal/misión/EVA | Según evaluación y cualificación, uso autorizado | No asumir uniforme protector, equipo existe y está apto, no detallar procedimientos peligrosos |
| Banco y laboratorio ING | ING-04B/05, colaboración por proyecto | No duplicar, reservar recurso real y componentes, ensayo no reforma |
| Computación/holocubierta | Compartida, agenda S14, simulación/estudio | No instancia ilimitada, no altera WorldState; acceso/datos legítimos |

Fuentes: [dominio científico](../../../mundo/lore/science/scientific_domain_contract.json), [inventario](../../gameplay/logistics/resource_inventory_state.json), [computación](../../gameplay/technology/computation_holography_replication_contract.json), [CIE-03 instalaciones](./CIE-03_ANEXO_INSTALACIONES_MISIONES_INTERFACES_QA.md), [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md), [política vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md), [distribución](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md). No nuevos IDs/contratos/recursos, capacidades técnicas y geometría pendientes.

## B. Concurrencia y recorrido funcional

Camarote D/E → tránsito autorizado → puente A o complejo F propuesto → servicio y pausas → espacios comunes → regreso, sueño/ocio. Ruta científica F→transportador/hangar según misión, ubicación definitiva pendiente; F→ING por corredor/turboascensor legítimo. No establecer distancias o tiempos de recorrido por plano no inspeccionado. Para visualización J/A/L conservar misma entidad y agenda; NPC en tránsito o fuera de escena no está ya en sala. Propuesta de señalética LCARS y colores Galaxy Refit A2 según biblia existente, sin rediseñar estética. Sala principal debe permitir conversación con especialistas, informe y consulta de investigación autorizada; no agregar puesto UI omnisciente. 

| Inyección | Resultado de contraste |
|---|---|
| 5 solicitudes de terminal simultáneas | 5>4, una cola/medio alternativo legítimo |
| Terminal dañado | 5>3, dos pendientes; ING reparación, no capacidad ficticia |
| 3 ensayos de física y 2 posiciones | Al menos1 pendiente, si único aislable pueden ser2 |
| Dos muestras incompatibles y una contención | No coexistencia; bloquear/derivar según riesgo y autoridad |
| CIE-04/ING-03 solicitan mismo banco | Una reserva efectiva, priorizar trabajo crítico, aplazar estudio diferible |
| A diez especialistas y 6–8 operativos programados | No todos requieren terminal simultáneo; actores/medio según tarea, no contar 10/8 como aforo |
| Relevo cercano supuesto5min, trayecto real superior | Revalidar transferencia y pausa; si pérdida súbita, carencia hasta llegada |
| Sala científica en alarma o inaccesible | Proteger personas/medios, usar alternativa compatible o suspender; no mover investigación sin estado |
| Regreso de expedición con muestra | Custodia y recepción reales, conocimiento no global, informe autorizado |
| Noche sin especialista | CIENCIA/RCI dentro de competencia, no libre automático, tarea pendiente/escalar |
| Día sin investigación válida | Rutina, estudio autorizado, formación, descanso/ocio; no NPC decorativo obligado a producir |

## C. Vestuario por actividad

| Actividad | Vestuario |
|---|---|
| Jefe, puente, SG apoyo, coordinación | Reglamentario azul #297C9A, negro #242424 referencia, PIP real y comunicador |
| Observación/cartografía y laboratorio ordinario | Mismo reglamentario, elementos específicos de protección sólo cuando proceda y existan |
| Manipulación/muestras o ensayo con riesgo | Protección adecuada autorizada según condiciones, no identificar bata como requisito universal o nuevo asset |
| Expedición/EVA | Vestuario/equipo de misión y protección según tarea, capacidad existente, inspección y autorización |
| Colaboración con ING | Ciencia azul, Ingeniería mostaza; mono naranja sólo trabajo físico de mantenimiento aprobado |
| Descanso y ocio | Vestuario permitido según lugar/actividad, sin inventar conjunto nuevo ni cambio por rango |

Cambio por tarea, ubicación y tiempo real, equipado/retirado conforme reglas; no altera identidad, adscripción, competencia, autoridad o aptitud. Validar en UE/MSI más adelante compatibilidad cuerpos MetaHuman, prendas, materiales, LOD, colisiones/cloth, anclajes PIP/comunicador, cambio y persistencia; no se inspeccionaron assets, no código ni diseño de vestuario nuevo. No extender variantes sanitarias a Ciencia.

## D. 36 oráculos futuros — NOT_RUN

| Caso | Resultado esperado |
|---|---|
|01|51 Ciencia,1185 parcial, CSV1146 intactos, +0 nuevas plazas.|
|02|Doce titulares y seis ING exactos, no duplicación.|
|03|Complejo F propuesta, A puente, no geometría/puerta aprobada.|
|04|Sala científica J y especializadas A, L persiste identidad.|
|05|4/2/2/2 capacidades hipotéticas, no aforo ni plazas.|
|06|Cinco solicitudes para cuatro terminales, cola legítima.|
|07|Medio averiado reduce capacidad, ING mantiene.|
|08|Contención incompatible, no compartir sin seguridad.|
|09|Banco ING reservado una vez, no duplicar medios.|
|10|Inventario, procedencia, condición y ubicación reales.|
|11|No recurso/replicación gratuita ni medida por IA.|
|12|Solicitud distinta de autorización y entrega.|
|13|Muestra sin permiso/medio, bloquear/derivar.|
|14|Ciencia no diagnóstico, ING reparación y GDO logística propios.|
|15|Reforma tecnológica conserva doble autorización y astillero.|
|16|R/SG/jefe agendas, libres no reserva.|
|17|Tránsito efectivo, relevo y retorno sin teletransporte.|
|18|Rutina, necesidades, pausa y descanso compatibles con servicio.|
|19|NPC investiga por hechos conocidos, no tarea artificial.|
|20|Jugador visita sin activar trabajo, identidad/LOD coherentes.|
|21|51 alumnos únicos, 42 días y sesiones dentro de turno.|
|22|Sin solapes nominales sala, PED/I+D excluidos, global pendiente.|
|23|BR curso sólo con dos SG restantes y entrega válida.|
|24|SG curso no elimina reserva necesaria, pico obliga a revalidar.|
|25|Especialista curso con compañero nominal, competencia específica no garantizada.|
|26|Jefe curso déficit explícito, interinidad válida o replanificar.|
|27|Mentor competente distinto alumno/reserva, consume agenda.|
|28|Holocubierta no disponible, reprogramar sin instancia ficticia.|
|29|REAL/HOLÓGRAFO aislados, F11 evidencia, no licencia automática.|
|30|Interrupción de curso/experimento, estado y coste reales.|
|31|Uniforme azul y PIP real, sin nuevo asset aprobado.|
|32|Protección por riesgo, no confundir uniforme y equipo protector.|
|33|Cambio de vestuario consume tiempo y respeta ubicación.|
|34|Core persistencia, HOST/UE proyección, no motor duplicado.|
|35|No certificación N-1/N-2, medios o rendimiento.|
|36|Dictamen independiente, CIE-06 pendiente y sin CSV/runtime.|

Ejecución documental: ocho CSV, 42 filas de CIE-02/03, 51 agendas y 16 sesiones, exclusividad nominal de sala y ventanas, cobertura aritmética condicionada; 36 oráculos NOT_RUN. CIE-06 debe integrar demanda y revisar capacidad, T Beta/fines de semana, formación/mentor, tránsito, expediciones, bajas, picos, medios y concurrencia. Cierre global S05/S14 pendiente de calendario de holocubiertas/ocio, no afirmar reserva real.
