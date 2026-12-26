# S04 — Protagonista y carrera · CONTROL

**Control operativo iniciado:** 10-12-2026. **Responsable del seguimiento:** conversación SISTEMAS (Control Maestro).  
**Conversación de desarrollo:** Sistema S04, expediente acumulativo PR #347.  
**Rama/PR del desarrollo:** `design/s04-consolidacion-personaje`, [PR #347](https://github.com/robdor80/Videojuego_StarTrek/pull/347), borrador; rama de control histórica `sistemas/control-maestro-s01-s21-20261210`.

## Situación verificable

| Dimensión | Estado | Evidencia / condición de actualización |
|---|---|---|
| Sistema catalogado y concepto | Aprobado conceptualmente | Ficha original enlazada más abajo. |
| Creación independiente | **Diseño .00–.10 candidato a auditoría global** | PR #347; ver actas y expediente S04.10. |
| Creación terminada | **Pendiente ratificación documental global y aceptación funcional** | S04.00–.07 ratificados documentalmente; .08–.10 candidatos; pruebas funcionales NOT_RUN. |
| Integración CoreRPG | **Por acreditar** | Contratos, código consumidor, validación y PR/commit verificables. |
| Integración Star Trek | **Por acreditar** | Evidencia de uso funcional real en el juego, no solo diseño. |

## Referencias oficiales y trabajos previos

- [Ficha conceptual aprobada](../../../proyecto/docs/sistemas/FICHAS_S01_S10_FORMALIZADAS_2026-11-19.md).
- [Catálogo y precedencia S01–S21](../../../proyecto/docs/sistemas/README.md).
- [Control Maestro de todos los sistemas](../CONTROL_MAESTRO.md).
- Dominio técnico existente potencialmente relacionado: [`sistemas/gameplay/careers/`](../../../sistemas/gameplay/careers/). Este enlace **no certifica** implementación ni integración; comprobar contenido antes de reutilizar.

## Alcance de creación

El trabajo de esta carpeta consistirá en desarrollar el sistema respetando su ficha aprobada, las decisiones del propietario y los límites CoreRPG / Star Trek / HOST / UE5. Código, configuraciones, contratos, datos y pruebas permanentes se añadirán aquí **solo cuando corresponda**. No duplicar sin necesidad implementaciones existentes.

## Registro cronológico de TODO el trabajo

**Obligatorio por cada intervención efectiva:** añadir una entrada en orden temporal con fecha, persona/conversación o agente, qué se hizo realmente, rutas/PR/commit, decisión o pruebas y asuntos pendientes. Las modificaciones de otros archivos del sistema deben actualizar este control en la misma PR.

| Fecha | Responsable | Trabajo realizado / decisión | Evidencia (archivo, PR, commit o prueba) | Resultado / pendientes |
|---|---|---|---|---|
| 10-12-2026 | Control Maestro SISTEMAS | Alta de la ficha operativa de seguimiento. No se modifica la funcionalidad del sistema. | Rama `sistemas/control-maestro-s01-s21-20261210` | Registro abierto; desarrollo e integraciones por verificar. |

## Decisiones, bloqueos y próximos pasos

- **Aprobado:** existencia y propósito conceptual S04, según su ficha oficial.
- **Por comprobar:** componentes previos, pruebas, dependencias e integraciones reales; no asumir vacío ni finalización.
- **Próximo paso:** asignar conversación y registrar inventario acotado de trabajo reutilizable, objetivos concretos y primera entrega.

## Avisos al Control Maestro absoluto del videojuego

Registrar aquí las decisiones o bloqueos que afecten a CoreRPG, HOST, Unreal, Lore, otras fases Fxx u otros sistemas. Cada actualización relevante se resumirá en el `CONTROL_MAESTRO.md` de la carpeta madre. No atribuir automáticamente a CoreRPG acceso en ejecución a estos documentos: son referencias de desarrollo consultables desde GitHub.


## Actualización vinculante 26/12/2026 — PR #347
PR acumulativa abierta en borrador: https://github.com/robdor80/Videojuego_StarTrek/pull/347; rama design/s04-consolidacion-personaje, base main. Este estado prevalece sobre estados históricos incompatibles; no cierre global ni aceptación funcional.
| Hito | Estado documental | Acta PR #347 |
|---|---|---|
| S04.00 | Recuperación ratificada | 7954310777 |
| S04.01 | DEC-01–25 ratificado | 7971178956 |
| S04.02 | GEN-01–12 ratificado REV-02 | 7994536278 |
| S04.03 | PER-01–08 ratificado | 8031065034 |
| S04.04 | PSI-01–08 ratificado con reservas | 8088725947 |
| S04.05 | FOR-01–09 ratificado con reservas, CI 4/4 | 8089929089 |
| S04.06 | Ratificado documentalmente ACA-01–09, REV-02, CI 4/4 | 8091930202 |
| S04.07 | Ratificado documentalmente REV-01 PASS_CON_RESERVAS, EVO-01–08 | 8092657874 |
| S04.08 | Libertad, limitaciones y consecuencias — candidato TOTAL | Orden 8092657874 |
| S04.09 | Integración técnica — matriz de dependencias y evidencias futuras, candidato TOTAL | Orden 8092657874 |
| S04.10 | Consolidación global — candidato TOTAL, no ratificado | Orden 8092657874 |
Deudas: GEN-06 y FOR-09/F02 obligatorios para aceptación funcional diferencial (consolas, ciencia y combate, misma intervención humana); F10/HOST conciliación versionada pin/ABI, alta PERSON y perfil, persistencia, permisos y revocación; S05/F11 habilitaciones y carrera; matriz diferencial F02/F03/F07/F09 y dependencias de dominios según acta. Pruebas funcionales NOT_RUN. CoreRPG y HOST general universales, adaptación STL específica. No ampliar UD-03.06. Acta 7996094421 permite avanzar otros sistemas solo tras diseño global auditado y ratificado, sin cerrar funcionalmente S04. Reservas S04.05 se auditan con siguiente fase, sin REV-02 aislada. Sin Codex, MSI ni fusión.

## Entrega candidata S04.06 — 26/12/2026
ACA-01–07 consolidados en `proyecto/docs/S04_06_ACADEMIA.md` (commit ee2f54a81257799a937184096d977193f8a98573). Incluye XO y Cuaderno Personal de Rise; REV-01 PASS_CON_RESERVAS parcial aceptado por Maestro, alcance documental únicamente. Mantener deudas anteriores y pruebas NOT_RUN. No iniciar siguiente fase ni fusionar.

## Incremento REV-02 — 26/12/2026
ACA-08/09 aprobados por propietario y consolidados junto con R2–R5 en commit bc7d3fb8bbf74059e60534abccdf0b50f759f4d9. Hoja de ruta ACA-01–09 completa documentalmente; pendiente REV-02 focal y ratificación expresa. R2 XO, R3 Cuaderno, R4 cronología/divulgación/CL-06, R5 acta corregida. GEN-06 y demás deudas funcionales permanecen NOT_RUN. No iniciar S04.07 ni fusionar.

## Ratificación S04.06 y autorización S04.07
Acta https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8091930202; HEAD auditado 81d0bee4e17542d125005966fe1f10f5799e8023. Prevalece sobre estados candidatos anteriores. P3 administrativo corregido; sin aceptación funcional ni fusión.

## Entrega candidata S04.07 — 26/12/2026
EVO-01–08 aprobados por propietario y consolidados en `proyecto/docs/S04_07_EVOLUCION_PERSONAL_PROFESIONAL.md`, commit 49235535d78796714735d6d0247dfcc3f07f70d9. Pendiente auditoría REV-01, contraste de exhaustividad de hoja de ruta original y ratificación. Oráculos NOT_RUN; deudas funcionales intactas. Sin fusión ni siguiente fase.


## Ratificación S04.07 y consolidación final S04.08–10 — 26/12/2026
Acta [8092657874](https://github.com/robdor80/Videojuego_StarTrek/pull/347#issuecomment-8092657874) verificada, HEAD auditado e7b26b98f6652bcaf3543d9b5c9d117bd7dd21b4, BASE main c8b7485cedea5e42606ec10e800f9066bed1afac, PASS_CON_RESERVAS 8/8, CI histórica 4/4. R1 oportunidades F11, R2 GEN-11/privacidad, R3 presentación sin barras ni puntos, R4 UD-03.07/.08 continuidad y R5 recuperación de hoja original incorporadas en S04.07 y trazadas a futuras pruebas. Prevalece sobre estado candidato anterior. S04.08–10 autorizadas por Maestro sin puertas intermedias. Documentos [S04.08](../../../proyecto/docs/S04_08_LIBERTAD_LIMITACIONES_CONSECUENCIAS.md), [S04.09](../../../proyecto/docs/S04_09_INTEGRACION_TECNICA.md) y [S04.10](../../../proyecto/docs/S04_10_CONSOLIDACION_CIERRE_DOCUMENTAL.md). Diseño candidato completo de las once fases, cobertura de 55 unidades de recuperación y deudas INT-01–14, sin decisiones autorales nuevas. Próxima puerta: auditoría TOTAL REV-01 ALTA por Data vía Gmail, dictamen y ratificación Control Maestro. No fusión, no otro sistema, no implementación, GEN-06/FOR-09/F02 y F10/HOST pin/ABI, S05/F11/CL-06, S06 y .07/.08 pendientes, funcional NOT_RUN, sin ampliar UD-03.06.
