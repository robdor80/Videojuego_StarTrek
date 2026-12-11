# S05 — Hoja de ruta Gestión de Operaciones GDO-01–GDO-08

**Fecha:** 11/12/2026. **Estado:** propuesta para dictamen delegado, profundidad ALTA. Ingeniería 8/8 cerrada, 291 plazas; propietario autoriza Gestión de Operaciones. No implementación. Basada en [orden vigente](./ORDEN_DESARROLLO_DEPARTAMENTOS_OPERACIONES_2026-12-11.md) y [megahangar obligatorio](./PENDIENTE_GESTION_OPERACIONES_MEGAHANGAR.md). GDO es abreviatura documental local propuesta, no identificador runtime ni nuevo sistema.

| Bloque | Alcance / entregable | Estado |
|---|---|---|
| GDO-01 | Organización, jefe departamental, misión, autoridad, relación con OPS, dependencias y hoja de ruta; +1 jefe propuesto y adscripción de seis OPS existentes sin incremento | [Cerrado en diseño](./GDO-01_ORGANIZACION_JEFE_DEPARTAMENTAL.md), +1 ratificado |
| GDO-02 | **Megahangar I: dirección, centro de control, plazas y tráfico. ALTA.** Responsable propio; puestos por competencia, rangos, horario, cobertura; llegadas/salidas, compatibilidad, espera, autorización, maniobra, atraques exteriores, alarmas, control de vuelo/Mando, Seguridad y Comunicaciones; geometría e inventario recuperados, sin aprobar cotas | [Cerrado en diseño](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md), +19 ratificados |
| GDO-03 | **Megahangar II: operaciones de tierra, carga/descarga y pasajeros. ALTA.** Equipos, gestión de plazas, preparación, recepción/entrega, manifiestos, custodia, embarque, equipajes, traslados, visitantes, logística de lanzaderas, apoyo técnico Ingeniería, rutas y contingencias; no duplicar GDO-05 | [Cerrado en diseño](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md); +54 SG ratificadas, subtotal 80 |
| GDO-04 | Servicio de transportadores de personas y carga, operadores y responsabilidades, capacidad, seguridad, horarios/localización, conexión con lanzaderas/atraque, prioridades, fallos y transferencias parciales, coordinación con OPS/Medicina/Seguridad/Ingeniería; cualificación y permisos | [Entregado para dictamen](./GDO-04_SERVICIO_TRANSPORTADORES.md); +25 propuestas, 105 condicionado |
| GDO-05 | Aprovisionamiento, almacenes, inventario, distribución interna, reservas y reposición: recepción, custodia, acceso, materiales críticos y restringidos, alimentación/consumibles logísticos sin invadir servicios ajenos; interfaces con ING-05 y entrega de mercancías GDO-03; suministros externos, recursos y trazabilidad | [Entregado para dictamen](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md); +31 propuestas, 136 condicionado |
| GDO-06 | Apoyo logístico a misiones y coordinación operativa: demanda, previsión de recursos, pequeñas naves disponibles, solicitudes de servicio, proveedores, viabilidad y contingencias, relación OPS/CONN/MANDO; evitar centro paralelo | Pendiente |
| GDO-07 | Conciliar puestos, cobertura 3×3/SG, cualificaciones, relevos, bajas, vacaciones, refuerzos, organización y medios; decidir plazas netas y ayudantes solo si carga justifica, aprovechar personal existente; instalaciones/rutas/medios y casos de concurrencia | Pendiente |
| GDO-08 | Consolidar plantilla única por rango/franja, organigrama, funciones, mapa de tareas, contratos, interfaces y pendientes; entrega a Maestro para cierre en diseño | Pendiente |

Los bloques describen trabajo, no ocho unidades ni nuevas plazas automáticas. Para cada uno: recuperar fuentes, funciones ordinarias/emergencia, responsable/rango/cualificación/nombramiento, autoridad y suplencia, dotación por demanda, horarios/criticidad, agenda/desplazamientos, instalaciones/recursos y límites, casos de aceptación y recuento incremental único; distinguir nominal y efectivo, hipótesis y aprobación. No certificar geometría o carga sin evidencia, no fijar stock/plazas/tiempos inventados. Conservar régimen común 3×3, SG fijo/agenda según necesidad, sin multiplicar por seis salvo puestos rotatorios. No contar nuevamente 291 Ingeniería, seis OPS ni otros 48 puente, técnicos prestados, tres ayudantes divisionales ni personal de otras divisiones. No fijar plantilla de Mando, Seguridad, Táctica, Comunicaciones, Ciencias o Defiant antes de su turno; registrar interfaces.

GDO-02/03 obligatorios antes de cierre; megahangar pertenece a Gestión de Operaciones, vuelo y pilotos a Mando, Ingeniería mantiene, Seguridad protege, Comunicaciones canales. Centro de control por competencia, sin atribuir a jefe local permiso de vuelo. Recuperar orden megahangar, PR #265 y medidas de activos; diferenciar J/A/L, compatibilidad, atraques externos y recinto Defiant excluido. Conservar Defiant independiente y secuencia Operaciones → Proyecto Especial Defiant → Ciencias; Mando ordinario posterior.

Reutilizar contratos de logística, inventario, transferencia, atraque, transportadores, guardias, autoridad, F11, UD-03.06 I2/I3, CoreRPG y HOST/UE. S05 propone y remite cada bloque **en PR #288**, rama documental, para dictamen delegado; #274 reservada a integración por hitos; no autoaprobar ni avanzar sin ratificación. No abrir Seguridad antes de cierre GDO-08. Sin Codex, MSI, implementación, contratos runtime, QA ni fusión.


### Política de vestuario ratificada — 11/12/2026

[Política transversal aprobada](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md). Aplicar reglamentario mostaza a jefatura/control/administración/transportadores; mono mostaza y negro, variante del mono naranja, a logística física, almacenes, carga/descarga y transporte interno. Desarrollar por puesto sin alterar adscripciones. Validación de activos UE5 y ejecución pendientes; sin cambios de código ni plantilla.


### GDO-02 — reanudación y entrega (11/12/2026)

Autorización expresa del propietario para reanudar y cambiar a PR #288. [GDO-02](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md): +19 GDO propuestos, jefe teniente SG/agenda y 3 puestos rotatorios por guardia (T/TJ/A); necesidades de controlador Mando sin fijar su plantilla, compatibilidad/plazas, tráfico y autoridad, vestuario, medios y contingencias. GDO-01 pendiente de dictamen registrado; ambos bloques se remiten en secuencia. Subtotal GDO 26 condicionado (20 fuera puente), no plantilla final. No abrir GDO-03 sin dictamen; no modificar workflows ni fusionar.


### GDO-03 — entrega y resoluciones vigentes (11/12/2026)

[Maestro ratifica 01/02](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628094203): 26 GDO aprobados, 20 fuera puente. [GDO-03](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md) +54 SG propuestas (9 equipos de seis, 3 por franja fija, 2–3 programados antes de ausencias); 80 condicionado, 74 fuera. Automatización, flujos, vestuario, límites y contingencias. GDO-04 pendiente de dictamen. [Orden de Mando](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628297327): GDO-08 deja interfaz de tráfico; expediente Control de vuelo después de Ciencias antes del cierre global S05, seis CONN ya contados, controladores/pilotos por dimensionar. No reabrir puente ni anticipar Mando.


### GDO-04 — entrega y resolución vigente (11/12/2026)

[Maestro ratifica GDO-03](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7628771621): 80 GDO, 73 megahangar, unión 407. [GDO-04](./GDO-04_SERVICIO_TRANSPORTADORES.md) +25 propuestas (1 jefe T SG/agenda y 4 por guardia 3×3, T/TJ/A/A); subtotal 105 condicionado, 99 fuera puente. Capacidades de personas/carga, autorización, destinos, fallos y conexiones; no número de plataformas certificado. GDO-05 pendiente de dictamen. GDO-08 y cierre S05 consolidarán principio transversal plantilla persistente/servicio/simulación lógica/representación 3D, presupuesto QA MSI sin cifras inventadas; no recortar plantilla por coste gráfico. Sin implementación.


### GDO-05 — entrega documental (11/12/2026)

[Ficha GDO-05](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md). GDO-05 +31 propuestas (1 responsable T SG/agenda, AL01 TJ y AL02 A por guardia 3×3: 12 rotatorios; seis equipos SG de tres, dos por franja, 1 TJ/2 A por equipo: 18 SG). 5–8 programados/franja sin jefe antes de ausencias, 1–2 equipos con descansos escalonados. Inventario único Core, custodia técnica ING-05 y especializada intacta, reservas, recepción, aprovisionamiento externo, fabricación condicionada, distribución, transferencias parciales, vestuario y pruebas futuras. 136 GDO condicionado (60 rotatorios +76 SG/agenda, 130 fuera puente, unión 463); 80 ratificados, GDO-04 +25 sin dictamen formal visible, GDO-05 +31 sin ratificar. No suficiencia certificada. GDO-06 no iniciado. Propietario autoriza desarrollo; resolver GDO-04 en secuencia, sin autoaprobar. Solo #288, sin implementación.
