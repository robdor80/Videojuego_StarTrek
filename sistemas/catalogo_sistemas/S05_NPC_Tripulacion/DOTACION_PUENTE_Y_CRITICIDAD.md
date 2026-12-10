# S05 — Departamento crítico 1/6: puente de mando de la Enterprise-D modernizada (Valhalla)

**Fecha:** 10-12-2026. **Estado:** configuración de ocho puestos declarada DEFINITIVA por el propietario para la Enterprise-D modernizada (Valhalla); remitida a Control Maestro General para su evaluación y autorización superior. Solo diseño; sin implementación.  
**Precedencia:** la decisión expresa del propietario establece **ocho puestos como configuración definitiva del puente de la Enterprise-D modernizada** y asigna las comunicaciones ordinarias a CONN, no a OPS. La plantilla técnica histórica Galaxy de nueve estaciones **no se adopta** para esta nave ni se modifica en este documento. No altera el modelo general de seis turnos. La aceptación superior y la adaptación futura de contratos siguen bajo Control Maestro General.

## 1. Dotación y jerarquía

Cada uno de los seis turnos transversales dispone de ocho personas distintas destinadas al puente. En guardia ordinaria se ocupan los ocho puestos; cuatro admiten ausencias breves autorizadas bajo las condiciones de este documento.

| Puesto | División profesional propuesta | Función | Por turno | Seis turnos | Criticidad mínima |
|---|---|---|---:|---:|---|
| Oficial al mando | Mando | Dirección operativa, órdenes, decisiones y supervisión | 1 | 6 | Permanente |
| CONN | Mando | Coordinación del control de vuelo, comunicaciones ordinarias internas y externas; segundo al mando habitual de la guardia | 1 | 6 | Permanente |
| Timón-Navegación | Mando | Pilotaje efectivo, rumbos, velocidades, maniobras, impulso y warp | 1 | 6 | Permanente |
| Táctica | Operaciones | Escudos, armamento y vigilancia táctica, coordinación con Seguridad | 1 | 6 | Permanente |
| Sensores | Ciencias | Vigilancia espacial, contactos, amenazas y adquisición de datos | 1 | 6 | Temporalmente liberable |
| Ciencias | Ciencias | Interpretación científica, anomalías e investigación; coordinación con el departamento de Ciencias | 1 | 6 | Temporalmente liberable |
| Ingeniería de puente | Operaciones | Supervisión técnica y enlace con Ingeniería principal | 1 | 6 | Temporalmente liberable |
| Operaciones (OPS) | Operaciones | Coordinación operativa, recursos, sistemas internos y apoyo a misiones | 1 | 6 | Temporalmente liberable |
| **Total** | | | **8** | **48** | |

CONN y Timón-Navegación son dos puestos distintos en esta configuración específica del refit, no una redefinición universal de CONN. Las comunicaciones ordinarias son responsabilidad de CONN, incluidas cuando se transfiera temporalmente ese puesto; los especialistas de comunicaciones adicionales serán localizables según necesidad. OPS no duplica esa responsabilidad. Sensores adquiere y vigila datos; Ciencias los interpreta e investiga. Los puestos del puente no se cuentan de nuevo en sus departamentos de origen.

El oficial al mando dirige a los otros siete integrantes. Habitualmente CONN será el segundo oficial de mayor rango del turno, con cualificación y habilitación para el mando temporal. El rango por sí solo no confiere autoridad ni competencia. Capitán y primer oficial quedan fuera del cuadrante rotatorio, con agenda propia: podrán asumir o devolver el mando mediante los mecanismos autorizados de F04/F05. La presencia física de un superior no constituye por sí sola una transferencia efectiva. **El capitán, el primer oficial y el consejero o consejera (si existe) NO cuentan entre los ocho puestos ni entre los 48 profesionales rotatorios.** Son cargos/personas con agenda propia, externos a la dotación ordinaria de estaciones de guardia; su presencia o ejercicio temporal del mando no genera un noveno puesto ni duplica el cómputo. La dotación también excluye especialistas adicionales y refuerzos del Servicio General.

## 2. Criticidad mínima y secuencia de sustitución

**Nunca quedan desatendidos en operación ordinaria:** Oficial al mando, CONN, Timón-Navegación y Táctica. Deben contar con relevo efectivo antes de que su titular abandone el puesto. No se permite rebajar su criticidad mínima por conveniencia.

**Pueden quedar desatendidos brevemente y bajo autorización:** Ciencias, Operaciones, Ingeniería de puente y Sensores. Sus automatismos y avisos deberán permanecer activos en el grado permitido por la configuración y el estado de la nave. La desocupación temporal no equivale a desactivar un sistema ni a atribuirle capacidades automáticas inexistentes.

Orden de búsqueda para cubrir temporalmente un puesto:

1. Ciencias.
2. Operaciones.
3. Ingeniería de puente.
4. Sensores.

Se elige la primera persona de la secuencia que esté presente, disponible, cualificada y autorizada para el puesto a cubrir, y cuya estación pueda quedar desatendida en ese momento. Se omiten las opciones no válidas. Táctica no se empleará como donante para otros puestos; tampoco se abandonará CONN o Timón para sustituir otro puesto sin cobertura efectiva. La sucesión de mando habitual por CONN es una excepción coordinada, no un permiso para dejar CONN vacío.

## 3. Criticidad dinámica: decisión del oficial al mando

La criticidad de los cuatro puestos temporalmente liberables puede elevarse de manera contextual. **El oficial que ejerza el mando debe evaluar y puede declarar que cualquiera de ellos requiere atención presencial continua durante una situación determinada.** No es una simple etiqueta decorativa ni una decisión que dependa del jugador.

| Situación ilustrativa | Estación que podría elevarse a crítica |
|---|---|
| Anomalía peligrosa o contactos de riesgo | Sensores |
| Investigación que requiere seguimiento activo | Ciencias |
| Avería grave, inestabilidad de energía o propulsión | Ingeniería de puente |
| Operación compleja o coordinación de misión intensa | Operaciones |

El comandante evalúa la situación operativa conocida, las órdenes, alertas, tareas activas y riesgos. Puede elevar una o varias estaciones antes de autorizar una ausencia o durante la evolución de un incidente. La criticidad efectiva será la mínima obligatoria más las elevaciones contextuales válidas. La decisión registra autoridad, puesto, motivo y vigencia o condición de revisión; debe revisarse cuando cambie la situación. No se rebaja la criticidad mínima ni se mantiene una elevación sin necesidad. Si una estación liberada pasa a ser crítica, se ordena recuperar cobertura con prioridad, respetando desplazamientos y disponibilidad reales; si no se consigue se declara carencia operativa y se adapta la actividad.

La decisión debe ser autónoma cuando el mando lo ejerza un NPC y utilizable por el jugador cuando tenga esa autoridad. Los datos/criterios de Flota pertenecen a S05; CoreRPG resolverá la decisión autorizada y el estado persistente con mecanismos genéricos, reutilizando F04/F05 y las capacidades de agenda e iniciativa. No se prescribe un nuevo motor ni una API definitiva. El mecanismo de criticidad contextual debe ser tenido en cuenta por CoreRPG al validar ausencias, cambios de puesto, relevos, órdenes y sustituciones. HOST y Unreal consumen y representan el estado autorizado.

## 4. Ausencias breves y relevos encadenados

El tripulante solicita permiso para ausentarse (por ejemplo, para ir al servicio). El oficial al mando comprueba criticidad efectiva, situación operativa y candidatos. Si el puesto es liberable en ese momento, podrá autorizar la ausencia sin relevo, con automatización supervisada donde proceda. Si el puesto requiere cobertura, designará un sustituto válido antes de autorizar la salida.

**Ejemplo A — Timón-Navegación:** Ciencias, primera opción disponible y cualificada, deja temporalmente su consola en modo automático autorizado y ocupa Timón. Si Ciencias es crítica o no está cualificada, se sigue la secuencia.

**Ejemplo B — Oficial al mando:** designa normalmente a CONN para asumir temporalmente el mando. Antes de que CONN abandone su puesto, Ciencias (o el primer candidato válido de la secuencia) lo sustituye, incluidas sus comunicaciones. Se coordinan ambas transferencias sin dejar ninguno de los puestos críticos sin cobertura. Cuando el titular regresa, se devuelve el mando y todos recuperan sus puestos de forma ordenada.

**Ejemplo C — Táctica:** debe obtener relevo cualificado de un puesto liberable o de refuerzo disponible; su titular nunca es utilizado como sustituto de otro puesto.

**Ejemplo D — Ciencias en investigación crítica:** si se ha elevado su criticidad, no entra en rotación; se prueba con Operaciones, Ingeniería o Sensores, siempre que sean válidos. Si todos resultan indisponibles, se recurre a refuerzo cualificado del Servicio General u otro personal disponible. Si no hay solución, se aplaza la ausencia voluntaria cuando sea razonable. Una urgencia personal o incapacidad sobrevenida obliga a gestionar la carencia real, no a fingir que el puesto sigue ocupado.

La cobertura se confirma antes de liberar al titular; no se asigna a una misma persona dos puestos presenciales incompatibles. Al finalizar la sustitución se restablece la asignación habitual mediante relevo efectivo. No cambia la adscripción permanente al turno. El cuadrante y la dotación deberán prever cualificaciones cruzadas suficientes; no se supone que todos los científicos sepan pilotar o ejercer mando por el mero hecho de estar en el puente.

## 5. Dimensionamiento y pendientes

| Departamento crítico | Personas por guardia | Base de seis turnos | Estado |
|---|---:|---:|---|
| Puente | 8 | 48 | Remitido para aprobación general |
| Ingeniería principal | Pendiente | Pendiente | No estudiado en esta entrega |
| Seguridad | Pendiente | Pendiente | No estudiado |
| Enfermería | Pendiente | Pendiente | No estudiado |
| Ciencias | Pendiente | Pendiente | No estudiado |
| Control de daños y mantenimiento | Pendiente | Pendiente | No estudiado |

Los 48 son dotación base rotatoria, no cobertura acreditada de vacaciones, bajas o emergencias simultáneas. Pendientes: matriz de cualificaciones cruzadas, capacidades automáticas reales, duración razonable de ausencias, refuerzos y cuadrante exacto. Los seis departamentos críticos y los tres servicios localizables se reconocen según la orden de Control Maestro General de 10/12/2026; no se dimensionan aquí los restantes.

Reutilizar [F04 guardias y agendas](../../../proyecto/docs/roadmap/master/fases/F04/GUARDIAS_AGENDAS_P02.md), [modelo de estaciones](../../gameplay/ship_operations/bridge_station_model.json), [plantillas de puente](../../gameplay/ship_operations/bridge_templates.json), [contrato de relevo](../../gameplay/duty_system/watch_handoff_model.json), F05 y F11. La separación CONN/Timón y Ciencias/Sensores y la responsabilidad de comunicaciones de CONN requieren conciliación posterior con las plantillas/contratos existentes; no se modifican ahora ni se afirma soporte runtime de criticidad dinámica.

**Solicitud a Control Maestro General:** evaluar y autorizar para integración la configuración definitiva de **ocho puestos elegida por el propietario**, 48 profesionales base y exclusión expresa de capitán, primer oficial y consejero/a del cómputo, más comunicaciones en CONN, cuatro puestos de cobertura obligatoria, sustituciones, sucesión de mando y criticidad contextual decidida por el oficial. La plantilla Galaxy histórica de nueve estaciones no sustituye esta configuración. Las decisiones de ejecución genéricas y su persistencia corresponden a CoreRPG. No iniciar Ingeniería principal hasta el visto bueno correspondiente. Sin Codex, implementación ni pruebas funcionales nuevas.
