# S05 — Ingeniería Principal: dotación inicial aprobada en diseño y cobertura presencial flexible

**Fecha:** 11/12/2026. **Estado:** **DOTACIÓN INICIAL APROBADA EN DISEÑO POR EL PROPIETARIO: 11 PROFESIONALES POR GUARDIA (7 SALA + 4 REACTOR) Y JEFE DE INGENIERÍA INDEPENDIENTE**. La distribución geométrica, funciones detalladas y dotación departamental total permanecen pendientes de Control General/MSI/UE; **no implementado**.
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Proyecto Valhalla, Galaxy Refit A2).
**Objetivo:** dimensionar primero los puestos y profesionales que deben atender las dependencias jugables de Ingeniería Principal y del reactor Warp, aprovechando los modelos 3D existentes. No dimensionar todavía el departamento completo.

## Resolución expresa del propietario — 11/12/2026

**Se acepta como decisión de diseño para Ingeniería Principal de Valhalla la dotación base de 11 profesionales en servicio por guardia: 7 adscritos a la sala de Ingeniería y 4 al área del reactor Warp, más el Jefe de Ingeniería con despacho y agenda independientes.** Los seis turnos generales de la nave aportan **66 profesionales rotatorios, más el jefe = 67 profesionales de esta dotación fuera del puente**. Los seis oficiales de Ingeniería del puente siguen contabilizados dentro de los 48 del puente, **sin duplicación**. No se presupone que los 67 estén de servicio simultáneamente.

**Expresa preferencia de realismo del propietario:** **NO es obligatorio ocupar todas las pantallas, mesas, sillas ni consolas en todo momento**. La dotación determina **personas asignadas al servicio**, no una cantidad fija de figuras inmóviles en frente de cada pantalla. Los siete profesionales de sala pueden controlar desde puestos compartidos, desplazarse, consultar sistemas, atender inspecciones, reunirse, colaborar, efectuar mantenimientos, relevarse temporalmente o permanecer en su despacho/área de trabajo cuando su función lo permita. Los cuatro destinados al reactor pueden supervisar y desplazarse entre los cuatro niveles según tareas y cobertura real; no se exige una figura inerte permanentemente junto a cada monitor. El reparto por filas de esta tabla es **referencia funcional inicial flexible, no ocupación simultánea obligatoria de cada terminal**.

**Distinción importante:** se **aprueba la dotación inicial 7+4**, pero no se certifica todavía que el modelo del reactor realmente permita cuatro niveles accesibles, ni se cierra la disposición exacta, el número real de consolas, los rangos de cada destino, los suplentes, la plantilla completa del departamento o su implementación runtime. A falta de MSI, estos aspectos se verificarán posteriormente **sin reabrir por defecto el número de efectivos ya aprobado**; cualquier cambio de dotación deberá justificarse y decidirse expresamente. No reconstruir un recuento fijo exclusivamente desde el número de pantallas visibles.

## 1. Referencias y activos existentes

- Referencia de TNG: Rick Sternbach y Michael Okuda, *Star Trek: The Next Generation Technical Manual* (1991), distribución de Ingeniería Principal de la Galaxy. La investigación preliminar identificó seis instalaciones principales: mesa central de control, monitor general, control Warp, control de impulso, despacho del jefe y consola del ingeniero de guardia. Como referencia de trabajo se identificaron ocho puestos individuales (2 mesa, 2 monitor general, 3 despacho —jefe y dos asistentes—, 1 ingeniero de guardia); número de operadores de los monitores Warp/impulso no especificado. Esta lectura es orientativa, no certifica ocupación simultánea ni plantilla canónica; pendiente contraste directo de los puestos exactos con plano y modelos antes de fijar plantilla definitiva. No se encontró una cifra canónica fiable de dotación completa o por guardia.
- [Inventario de medidas de salas, 05/11/2026](../../../PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md): referencias locales a los modelos originales `Modelos 3D/Salas originales/sala ingenieria Galaxy D/sala ingenieria galaxy d.blend` y `Modelos 3D/Salas originales/sala del reactor D/Reactor WARP D.blend`.
- [Distribución interior de la Enterprise-D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md): Ingeniería/reactor son jugables prioritarios; se prevén huecos multicubierta, continuidad con megahangar y preservación de recursos originales. Ubicación y geometría definitiva pendientes de aprobación.
- [Puesto INGENIERÍA del puente](./PUESTO_08_INGENIERIA.md): supervisión técnica y enlace; no sustituye al personal de Ingeniería Principal.
- [Organización 3×3 y Servicio General](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md): seis turnos estables comunes a departamentos, tres guardias de ocho horas; Ingeniería Principal es servicio crítico.
- [Dominio Ingeniería](../../gameplay/engineering/README.md) y [bucle técnico existente](../../gameplay/engineering/engineering_loop.json): monitorizar, diagnosticar, priorizar, asignar equipo/recursos, reparar/reconfigurar, probar y volver al servicio.

| Modelo documentado | Envolvente (m) | Superficie/volumen de envolvente del inventario |
|---|---|---|
| Sala Ingeniería Galaxy D | 29,36 × 25,42 × 8,77 | 746,2 m² / 6546,2 m³ |
| Reactor Warp D | 17,96 × 23,82 × 7,91 | 427,8 m² / 3383,7 m³ |

Estas medidas proceden del inventario histórico, no de una nueva inspección de archivos Blender o UE. No equivalen a superficie útil ni número de consolas. El propietario identifica la sala con mesa central y despacho del jefe, y el reactor completo de cuatro cubiertas. La adaptación y relación entre modelos debe validarse: la envolvente registrada del reactor tiene altura 7,91 m, que por sí sola no acredita cuatro cubiertas de 4 m. No afirmar que la geometría final o los modelos estén ya montados o validados en Unreal.

## 2. Dotación de sala aprobada: siete profesionales por guardia, movilidad real

La sala de control debe presentar actividad profesional coherente cuando el jugador la visite, incluso sin su intervención. Distribución funcional inicial para el diseño del servicio, **no inventario de sillas que deban estar ocupadas simultáneamente ni asignaciones rígidas a cada pantalla**:

| Función | Profesionales por guardia | Seis turnos |
|---|---:|---:|
| Oficial al mando de Ingeniería de guardia | 1 | 6 |
| Mesa central de Ingeniería | 2 | 12 |
| Monitorización general de sistemas | 2 | 12 |
| Control de propulsión Warp | 1 | 6 |
| Control de propulsión de impulso | 1 | 6 |
| **TOTAL SALA PRINCIPAL** | **7** | **42** |

El oficial al mando de Ingeniería de guardia coordina la dotación asignada según autoridad propia; no es el MANDO del puente ni automáticamente el jefe del departamento. Los rótulos «mesa», «monitorización», «Warp» e «impulso» representan **áreas de responsabilidad de referencia que pueden coordinarse desde distintas consolas o en movimiento**, no trabajadores fijados a una pantalla. Rangos, habilitaciones, criticidad por función, atribuciones y relevos se desarrollarán más adelante, sin exigir que el personal esté todo el tiempo visible dentro de cámara. No atribuir nuevas competencias a OPS o MANDO.

El **Jefe de Ingeniería queda fuera de los seis turnos rotatorios ordinarios**, con despacho y agenda individual, de modo equivalente a otras jefaturas institucionales. Puede acudir a la sala, reunirse, inspeccionar o ejercer sus responsabilidades sin ocupar permanentemente la silla del oficial de guardia. Su posible equipo de asistentes queda pendiente. No exigir dos asistentes solo por la configuración de despacho histórico de TNG.

## 3. Reactor Warp: cuatro profesionales por guardia, cuatro niveles previstos

| Zona funcional provisional | Profesionales por guardia | Seis turnos |
|---|---:|---:|
| Nivel 1 del reactor | 1 | 6 |
| Nivel 2 del reactor | 1 | 6 |
| Nivel 3 del reactor | 1 | 6 |
| Nivel 4 del reactor | 1 | 6 |
| **TOTAL REACTOR** | **4** | **24** |

La distribución de **un profesional como responsable de referencia por nivel** permite planificar la vigilancia de las cuatro áreas previstas, **sin obligación de presencia estática frente a una pantalla ni prohibición de desplazarse entre niveles por tareas o relevo**. Las cuatro personas adscritas al reactor pueden cooperar, vigilar, inspeccionar, realizar control técnico local y mantenimiento. Deben conservarse las funciones y coberturas críticas conforme a procedimientos, no exigir cuatro figuras en posiciones fijas. No se inventan números definitivos de cubierta, accesos, puestos fijos ni especialidades del reactor. Confirmar con los modelos la existencia, conectividad, seguridad y accesibilidad de cuatro zonas y su posible solapamiento con la sala de Ingeniería Principal; evitar contar dos veces una misma posición física o profesional.

## 4. Plantilla inicial aprobada para estas dos dependencias

| Adscripción | Presentes en guardia ordinaria | Plantilla estable |
|---|---:|---:|
| Sala de Ingeniería Principal | 7 | 42 |
| Cuatro niveles reactor Warp | 4 | 24 |
| **TOTAL ROTATORIO** | **11** | **66** |
| Jefe de Ingeniería, agenda individual | Según actividad/agenda | 1 |
| **TOTAL INICIAL APROBADO EN DISEÑO FUERA DEL PUENTE** | **11 + jefe si presente** | **67** |

Cálculo: 11 puestos de cobertura por guardia × 6 turnos estables = 66 profesionales rotatorios. En condiciones ordinarias hay 11 de un turno en servicio presencial en estas zonas, no 66 simultáneamente. Se mantienen Alpha 08–16, Beta 16–00, Gamma 00–08, ciclo M→T→N→saliente→libre→libre, sin crear seis equipos independientes del resto de nave. El jefe no es una guardia adicional ni un sustituto permanente ficticio.

Los seis oficiales de Ingeniería del puente (uno por cada turno, uno por guardia) **ya están incluidos en los 48 del puente** y no se vuelven a sumar al cálculo de 67. Si posteriormente se calcula la suma de personal de especialidad Ingeniería ya identificada, será 67 + 6 = 73 personas distintas, exclusivamente como subtotal condicionado de estas adscripciones; nunca añadir los seis del puente otra vez al total general de nave. No incluye refuerzos, ayudantes, especialistas adicionales ni toda la plantilla del departamento.

La antigua [plantilla de la clase Valhalla de F04](../../../proyecto/docs/roadmap/master/fases/F04/F04-VALHALLA-01_PLANTILLA_1800_Y_CIVILES_400.md) contiene 405 plazas de Ingeniería y mantenimiento para un perfil histórico distinto; **no** se traslada automáticamente a la Enterprise-D refit (DEC-0020), ni este subtotal confirma o sustituye aquella cifra.

## 5. Presencia y actividad real, no decoración

- Los puestos necesarios son destinos de profesionales persistentes: identidad, agenda, tareas, cualificación, desplazamientos y relevo. No generar NPC de relleno al entrar el jugador en una sala.
- La dotación de **11 profesionales por guardia está aprobada en diseño**, pero **NO obliga a que los once NPC se vean simultáneamente inmóviles o delante de una pantalla**; su ubicación responde a tareas y estados reales. Las ausencias temporales, desplazamientos, relevos, bajas y emergencias se resolverán de forma real, conservando el servicio. Debe mantenerse continuidad de funciones críticas con automatismos autorizados o sustitución efectiva cuando proceda.
- El jugador debe poder encontrar el personal trabajando, supervisando, conversando profesionalmente o realizando inspecciones según actividad y estado real de la nave. Al no estar presente el jugador, se conserva la misma asignación y progreso con representación lógica según LOD; sin teletransporte ni recreación de identidad.
- El control técnico del reactor y de propulsión corresponde a Ingeniería, mientras OPS conserva asignación/prioridades de recursos y CONN navegación/pilotaje. Ingeniería de puente mantiene supervisión/enlace. No duplicar motores de energía, propulsión, daños o reparaciones.
- CoreRPG conserva estado, identidad, agenda, permisos, decisiones, efectos y persistencia. Star Trek define funciones, puestos, dotación y reglas; HOST/UE representan estados autorizados. No diseñar todavía comportamiento runtime ni nuevos contratos genéricos.

## 6. Pendientes y solicitud a Control Maestro General

**Dotación base aprobada por el propietario: siete profesionales de sala más cuatro del reactor por guardia, 66 rotatorios más un jefe (67).** Control General debe revisar **cómo distribuir física y funcionalmente** esta dotación usando los modelos reales, sin interpretar cada pantalla como puesto que deba ocupar un NPC inmóvil. Quedan por comprobar geometría, accesibilidad real de los cuatro niveles, posibles solapamientos de sala/reactor, consolas efectivamente utilizables y cobertura durante pausas, desplazamientos, incidencias y emergencias. Los roles concretos de la tabla son orientativos hasta validación, no condición pendiente para reconocer el número aprobado.

Posteriormente estudiar: requisitos y funciones de cada puesto; jefatura y ayudantes; equipos móviles de reparación, especialistas y personal de Servicio General; relación con Control de daños y mantenimiento (servicio crítico ya diferenciado), evitando doble adscripción; contingencias y dimensionamiento completo del departamento.

**No se ha realizado inspección geométrica ni prueba visual en MSI/Unreal.** No se modifica la política cerrada del puente, los 48 rotatorios, la organización 3×3 ni los contratos de CoreRPG. El cierre de diseño del puente sigue vigente; el estado independiente de ratificación integral de CAPITÁN permanece como figura en su ficha. **La dotación inicial de estos espacios sí está aprobada en diseño**, pero **no se ha aprobado ni cerrado íntegramente Ingeniería Principal o S05**. Funciones, plantilla departamental completa, integración y pruebas siguen pendientes. Sin Codex, implementación funcional, pruebas runtime ni fusión de PR.


## Desarrollo posterior de los once puestos — 11/12/2026

[Once puestos de guardia](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md): propuesta funcional remitida a análisis de Control Maestro General. Conserva los 7+4, 66 rotatorios y jefe ya aprobados. Define funciones, rangos propuestos, formación, autonomía, coordinación, actividad y relevos sin fijar geometría ni obligación de ocupar todas las pantallas. Dictamen favorable de Control General y ajuste del puesto 09 a teniente ratificado por propietario. [Jefe de Ingeniería](./CARGO_ESPECIAL_JEFE_INGENIERIA.md) desarrollado para análisis: comandante obligatorio, jefe técnico y responsable de toda Operaciones. Sin implementación.
