# S05 — Hoja de ruta para completar Ingeniería (ING-01–ING-08)

**Fecha:** 11/12/2026. **Estado:** secuencia autorizada por el propietario para desarrollo documental; aprobación de cada entrega por Control Maestro General conforme a delegación expresa del propietario. PR #274, sin implementación.
**Ámbito:** Enterprise-D modernizada (Valhalla). Subdivisión de trabajo del departamento Ingeniería, no ocho sistemas nuevos ni ocho plantillas independientes.

## Base que no se reabre

- [Dotación](./INGENIERIA_PRINCIPAL_COBERTURA_PRESENCIAL.md): 7 sala + 4 reactor por guardia, 66 rotatorios y jefe de agenda propia = 67 fuera del puente.
- [Once puestos](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md): aprobados en diseño, 09 Reacción y Contención mínimo teniente.
- [Jefe de Ingeniería](./CARGO_ESPECIAL_JEFE_INGENIERIA.md): comandante obligatorio, jefe técnico y máximo responsable de Operaciones, responde directamente ante capitán; Primer Oficial conserva dirección ejecutiva transversal.
- Seis ingenieros de puente ya incluidos en 48: subtotal único inicial de especialidad 73. Puente cerrado 8/48; 3×3 con seis turnos comunes y Servicio General complementario.

## Secuencia de entregas

| Bloque | Objetivo | Entrega / estado |
|---|---|---|
| ING-01 | Equipos móviles de reparación e intervención: composición, dotación, rangos, tareas, movilidad, cobertura y mando técnico | [Ficha ING-01](./ING-01_EQUIPOS_MOVILES_REPARACION.md) CERRADO EN DISEÑO; 36 plazas aprobadas por propietario y dictamen favorable de Control General registrado |
| ING-02 | Control de daños y emergencias técnicas: fuerza principal adicional propia, medios y refuerzos; colaboración de ING-01 sin doble recuento | [Ficha ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md) CERRADO EN DISEÑO: 114 plazas SG aprobadas (108 intervención + 6 coordinación), 25 programados como mínimo por franja antes de ausencias; coordinador y 01 pares bajo Jefe de Ingeniería; no duplicar ING-01 |
| ING-03 | Mantenimiento preventivo y correctivo: programación, prioridades, carga, trabajos pendientes | [Ficha ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md) CERRADO EN DISEÑO; 35 plazas SG ratificadas por Control General delegado (32 intervención + 3 dirección/planificación); subtotal identificado 258 |
| ING-04 | Especialistas técnicos por sistemas: cobertura profunda, conocimientos y cualificaciones; determinar cuáles ya están cubiertos | SIGUIENTE AUTORIZADO; aplicar orden específica de especialistas y ampliación I+D tecnológica al final de este documento |
| ING-05 | Talleres, instalaciones, herramientas y repuestos: instalaciones existentes/compartidas, jugables/lógicas, acceso y capacidad | Pendiente; geometría condicionada |
| ING-06 | Servicio General, refuerzos, descansos, relevos, bajas y contingencias: dimensionamiento por demanda y cualificación real | Pendiente |
| ING-07 | Ayudantes y organización de jefatura: justificar necesidad y evitar duplicación de mando | Pendiente |
| ING-08 | Conciliar plantilla única, organigrama, coberturas y tareas; cierre documental de Ingeniería | Pendiente |

## Método y control de alcance

Seguir [orden de Control Maestro](./ORDEN_DESARROLLO_DEPARTAMENTOS_OPERACIONES_2026-12-11.md): desarrollar y remitir cada bloque por separado en esta PR; no avanzar al siguiente sin revisión favorable y decisiones necesarias. Las fases describen capacidades y trabajo, no implican asignaciones de personas distintas. Mantener un recuento de plazas únicas y de funciones compartidas; solo sumar efectivos adicionales justificados. Si una persona cubre dos funciones, no computarla dos veces ni asignar tareas incompatibles. Registrar cambios con motivo.

Antes de cerrar ING-08, contrastar demanda normal y picos, capacidad de respuesta, tiempos de tránsito, cualificaciones, descanso, ausencias, recursos y geometría. Separar bloqueos MSI/UE de decisiones documentales. No trasladar automáticamente la plantilla histórica F04 de 405 plazas a la Enterprise-D actual. No iniciar Gestión de Operaciones hasta cierre documental ratificado de Ingeniería. Después Seguridad, Táctica y Comunicaciones según orden vigente.

CoreRPG autoritativo; S05 contenido específico; UD-03.06 I2/I3 para ejecución y organización genéricas, HOST/UE para representación. No crear motores paralelos, alterar contratos runtime, usar Codex/MSI, certificar QA ni fusionar PR. El estado independiente de CAPITÁN no cambia.


**Delegación expresa del propietario (11/12/2026):** desde ING-03, Control Maestro General queda facultado para ratificar y cerrar en diseño las entregas de S05 que, tras revisión, considere correctas, coherentes y justificadas; no se exige nueva confirmación del propietario para cada decisión ordinaria. Registrar dictamen, motivo, cambios y pendientes; si existen defectos, devolver para subsanar o corregir documentalmente dentro del alcance autorizado. Elevar al propietario las decisiones que contradigan sus instrucciones expresas, alteren compromisos fundamentales, requieran una elección creativa de su competencia o presenten dudas materiales no resolubles con evidencia. No confundir delegación de diseño con autorización de implementación, uso de Codex/MSI, certificación de pruebas o fusión de PR. Se conserva la revisión secuencial por Control Maestro; S05 no se autoaprueba.

## ING-04 — Orden de desarrollo: especialistas técnicos por sistemas

**Autorizado como siguiente bloque.** Base ratificada: 258 profesionales únicos de Ingeniería (252 fuera del puente, 6 ya incluidos en las 48 plazas de puente); no plantilla final. ING-04 no es una cuarta rama de mando ni una plantilla adicional por defecto. Primero inventariar capacidades, después identificar carencias y solo entonces proponer plazas nuevas si se justifican.

1. Recuperar las cualificaciones, ramas formativas, puestos y evidencias F11 existentes y las fichas del puente, sala/reactor, ING-01, ING-02 e ING-03. Construir una matriz de cobertura por sistema y competencia: puesto/equipo de origen, número de profesionales ya contabilizados, cualificación requerida, disponibilidad por guardia/franja, alcance autorizado, sustitución y limitaciones. No confundir función documental con cualificación ya implementada o certificada.
2. Distinguir conocimientos comunes de Ingeniería, especialización de sistema y capacidad avanzada de diagnóstico, intervención y verificación. Una persona puede tener varias competencias acreditadas, pero sigue siendo una sola plaza y no puede intervenir en tareas simultáneas incompatibles. Reutilizar catálogos y contratos; no inventar títulos, IDs, años, XP o habilidades runtime.
3. Revisar como mínimo Warp/reactor/contención y barquillas; impulso; energía/EPS; soporte vital y habitabilidad; estructura/integridad; computadora y redes; sensores; comunicaciones; sistemas de armas y defensas desde la vertiente técnica; transportadores; hangares y equipos auxiliares; turboascensores, replicadores y holocubiertas cuando existan. Agrupar familias relacionadas si resulta coherente; no imponer un experto exclusivo para cada dispositivo.
4. Comprobar qué cobertura necesita presencia continua 24/7, qué puede cubrirse por especialistas de guardia, horario general, localización o apoyo programado. Evaluar sustitución, concurrencia, descansos, acceso, competencias, recursos y dependencia de astillero. No declarar cobertura avanzada continua si solo hay un especialista de mañana; no contabilizar personal fuera de servicio como disponible. Diferenciar supervisión de un sistema, uso operativo y reparación especializada.
5. Presentar carencias concretas con ejemplos de trabajo y consecuencias de no cubrirlas. Antes de proponer nuevos efectivos, estudiar formación cruzada realista, reasignación compatible, apoyo compartido, ventanas de mantenimiento y recursos externos. No desguarnecer puestos críticos ni duplicar los equipos existentes. Si aún hacen falta plazas, justificar número, rangos, horario, superior, especialidad, tareas, carga y cobertura; calcular incremento neto y subtotal único. Si no hacen falta, cerrar ING-04 con +0 y matriz suficiente; no imponer un techo arbitrario ni añadir personal por relleno.
6. Mantener las tres ramas orgánicas de Ingeniería ya aprobadas bajo su jefe: 01 guardia, coordinador de daños y responsable de mantenimiento. Especialistas adscritos a su unidad real, cooperación funcional autorizada; cualquier nueva rama debe justificarse, no presumirse. Mantener competencias de OPS/CONN/TÁCTICA/COMUNICACIONES/SENSORES y demás operadores; el ingeniero mantiene técnicamente, no adquiere autoridad operativa ajena.
7. Entregar ficha ING-04 en la misma PR #274 con matriz, recuento conciliado, carencias, propuestas justificadas, ejemplos, referencias, límites y comprobaciones pendientes. Elevar a Control Maestro General para dictamen y ratificación delegada; no abrir ING-05 sin cierre favorable. Dejar medios/instalaciones para ING-05, reservas para ING-06 y ayudantes para ING-07, sin dar por disponibles esos recursos. UD-03.06 I2/I3 y HOST/UE para ejecución futura; no modificar contratos, implementar, certificar ni fusionar.

**Resultado exigido:** conocimiento de qué especialistas necesita la nave y de cuáles ya dispone en diseño, con cobertura verificable documentalmente y sin aumentar artificialmente los 258 efectivos.


### ING-04 — ampliación aprobada: I+D tecnológica a bordo (11/12/2026)

**Decisión expresa del propietario:** incorporar a ING-04 la [orden de investigación y desarrollo tecnológico](./ING-04_ORDEN_AMPLIACION_ID_TECNOLOGICA.md). Ciencias, Ingeniería y jugador pueden originar descubrimientos y propuestas; NPC pueden innovar autónomamente según capacidades, personalidad, experiencia y evidencia. Estudiar equipo pequeño de I+D, seis perfiles como hipótesis no ratificada, SG/agenda propia, integración sin duplicidades; 258 sigue siendo subtotal aprobado. Desarrollar viabilidad, experimentación, prototipos, resultados inciertos, riesgos, recursos, informes, reconocimiento, instalación, pruebas y persistencia/reversión. **Toda mejora tecnológica operativa de la nave requiere autorización del Capitán Y del Mando de la Flota.** Diferenciar mantenimiento, investigación y despliegue. Mantener matriz de especialistas original y tres ramas ya aprobadas hasta dictamen de nueva organización. Ciencias se completará en su expediente. Si S05 presenta un diseño convincente, evaluar transferencia genérica a CoreRPG y otros videojuegos; separar mecanismos de contenido Star Trek, reutilizar contratos, no abrir nueva fase/PR CoreRPG ni implementar sin encargo posterior. ING-04 sigue en desarrollo, no avanzar ING-05 sin dictamen. No modificar dotación aprobada, turnos, código ni fusionar PR.
