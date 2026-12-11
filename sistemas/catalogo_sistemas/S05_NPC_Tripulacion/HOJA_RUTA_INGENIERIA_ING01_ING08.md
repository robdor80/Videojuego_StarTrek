# S05 — Hoja de ruta para completar Ingeniería (ING-01–ING-08)

**Fecha:** 11/12/2026. **Estado:** secuencia autorizada por el propietario para desarrollo documental; aprobación de cada entrega por Control Maestro General y propietario según corresponda. PR #274, sin implementación.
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
| ING-03 | Mantenimiento preventivo y correctivo: programación, prioridades, carga, trabajos pendientes | [Ficha ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md) remitida a análisis: 35 plazas SG propuestas (32 técnicos + 3 planificación); subtotal condicionado 258; reutiliza ING-01/02 y contratos existentes |
| ING-04 | Especialistas técnicos por sistemas: cobertura profunda, conocimientos y cualificaciones; determinar cuáles ya están cubiertos | Pendiente |
| ING-05 | Talleres, instalaciones, herramientas y repuestos: instalaciones existentes/compartidas, jugables/lógicas, acceso y capacidad | Pendiente; geometría condicionada |
| ING-06 | Servicio General, refuerzos, descansos, relevos, bajas y contingencias: dimensionamiento por demanda y cualificación real | Pendiente |
| ING-07 | Ayudantes y organización de jefatura: justificar necesidad y evitar duplicación de mando | Pendiente |
| ING-08 | Conciliar plantilla única, organigrama, coberturas y tareas; cierre documental de Ingeniería | Pendiente |

## Método y control de alcance

Seguir [orden de Control Maestro](./ORDEN_DESARROLLO_DEPARTAMENTOS_OPERACIONES_2026-12-11.md): desarrollar y remitir cada bloque por separado en esta PR; no avanzar al siguiente sin revisión favorable y decisiones necesarias. Las fases describen capacidades y trabajo, no implican asignaciones de personas distintas. Mantener un recuento de plazas únicas y de funciones compartidas; solo sumar efectivos adicionales justificados. Si una persona cubre dos funciones, no computarla dos veces ni asignar tareas incompatibles. Registrar cambios con motivo.

Antes de cerrar ING-08, contrastar demanda normal y picos, capacidad de respuesta, tiempos de tránsito, cualificaciones, descanso, ausencias, recursos y geometría. Separar bloqueos MSI/UE de decisiones documentales. No trasladar automáticamente la plantilla histórica F04 de 405 plazas a la Enterprise-D actual. No iniciar Gestión de Operaciones hasta cierre documental ratificado de Ingeniería. Después Seguridad, Táctica y Comunicaciones según orden vigente.

CoreRPG autoritativo; S05 contenido específico; UD-03.06 I2/I3 para ejecución y organización genéricas, HOST/UE para representación. No crear motores paralelos, alterar contratos runtime, usar Codex/MSI, certificar QA ni fusionar PR. El estado independiente de CAPITÁN no cambia.
