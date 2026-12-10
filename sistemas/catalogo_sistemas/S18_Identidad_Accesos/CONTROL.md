# S18 — Identidad, autenticación y control de accesos · CONTROL

**Control operativo iniciado:** 10-12-2026. **Responsable del seguimiento:** conversación SISTEMAS (Control Maestro).  
**Conversación de desarrollo:** pendiente de asignar/registrar.  
**Rama/PR del desarrollo:** pendiente; la rama `sistemas/control-maestro-s01-s21-20261210` solo inicializa el control.

## Situación verificable

| Dimensión | Estado | Evidencia / condición de actualización |
|---|---|---|
| Sistema catalogado y concepto | Aprobado conceptualmente | Ficha original enlazada más abajo. |
| Creación independiente | **Por verificar** | Reconocer trabajo histórico antes de fijar «en curso» o «terminado». |
| Creación terminada | **No acreditada por este control** | Entregables, pruebas pertinentes y aceptación documentada. |
| Integración CoreRPG | **Por acreditar** | Contratos, código consumidor, validación y PR/commit verificables. |
| Integración Star Trek | **Por acreditar** | Evidencia de uso funcional real en el juego, no solo diseño. |

## Referencias oficiales y trabajos previos

- [Ficha conceptual aprobada](../../../proyecto/docs/sistemas/FICHAS_S11_S19_FORMALIZADAS_2026-11-19.md).
- [Catálogo y precedencia S01–S21](../../../proyecto/docs/sistemas/README.md).
- [Control Maestro de todos los sistemas](../CONTROL_MAESTRO.md).
- Dominio técnico existente potencialmente relacionado: [`sistemas/gameplay/access_control/`](../../../sistemas/gameplay/access_control/). Este enlace **no certifica** implementación ni integración; comprobar contenido antes de reutilizar.

## Alcance de creación

El trabajo de esta carpeta consistirá en desarrollar el sistema respetando su ficha aprobada, las decisiones del propietario y los límites CoreRPG / Star Trek / HOST / UE5. Código, configuraciones, contratos, datos y pruebas permanentes se añadirán aquí **solo cuando corresponda**. No duplicar sin necesidad implementaciones existentes.

## Registro cronológico de TODO el trabajo

**Obligatorio por cada intervención efectiva:** añadir una entrada en orden temporal con fecha, persona/conversación o agente, qué se hizo realmente, rutas/PR/commit, decisión o pruebas y asuntos pendientes. Las modificaciones de otros archivos del sistema deben actualizar este control en la misma PR.

| Fecha | Responsable | Trabajo realizado / decisión | Evidencia (archivo, PR, commit o prueba) | Resultado / pendientes |
|---|---|---|---|---|
| 10-12-2026 | Control Maestro SISTEMAS | Alta de la ficha operativa de seguimiento. No se modifica la funcionalidad del sistema. | Rama `sistemas/control-maestro-s01-s21-20261210` | Registro abierto; desarrollo e integraciones por verificar. |

## Decisiones, bloqueos y próximos pasos

- **Aprobado:** existencia y propósito conceptual S18, según su ficha oficial.
- **Por comprobar:** componentes previos, pruebas, dependencias e integraciones reales; no asumir vacío ni finalización.
- **Próximo paso:** asignar conversación y registrar inventario acotado de trabajo reutilizable, objetivos concretos y primera entrega.

## Avisos al Control Maestro absoluto del videojuego

Registrar aquí las decisiones o bloqueos que afecten a CoreRPG, HOST, Unreal, Lore, otras fases Fxx u otros sistemas. Cada actualización relevante se resumirá en el `CONTROL_MAESTRO.md` de la carpeta madre. No atribuir automáticamente a CoreRPG acceso en ejecución a estos documentos: son referencias de desarrollo consultables desde GitHub.
