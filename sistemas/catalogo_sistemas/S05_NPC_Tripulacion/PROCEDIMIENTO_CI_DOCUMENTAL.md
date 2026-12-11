# S05 — procedimiento de trabajo documental y validación CI

**11/12/2026 — Prueba operativa de descongestión.** No modifica funciones, personal, rangos, dotación, estado de GDO-01 ni autorizaciones de GDO-02.

Esta rama documental tiene por base la rama de integración de la PR #274, no main. Su diff incremental debe limitarse a fichas y registros de S05 mientras se desarrolle el diseño. Los cambios funcionales transversales y contratos se validarán en la rama de integración en hitos acordados; no se omiten comprobaciones pertinentes al SHA que vaya a integrarse. El nuevo workflow S05 comprueba integridad documental básica, no sustituye dictamen de Control Maestro ni pruebas funcionales.

Mantener S05 detenido hasta autorización del propietario y comprobación de aislamiento. No fusionar esta PR hija hasta conciliar la política CI de la PR #287. No utilizar Codex/MSI.

## Verificación inicial

PR hija #288: GitHub ha registrado una única ejecución de validación documental S05 (run 48829398379) para el commit inicial `a1e5e7d917fb4e3362861f6b692462d0b4f255cc`. Esta actualización modifica exclusivamente el presente documento para comprobar el aislamiento en un commit posterior; la aprobación de diseño y la integración siguen pendientes.


## Reanudación autorizada y circuito documental vigente

11/12/2026: propietario autoriza reanudar GDO-02 y publicar todos los avances documentales S05 en PR #288, rama `sistemas/s05-documental-20261211`; #274 reservada a integración general por hitos. Según autorización, aislamiento comprobado con dos commits consecutivos PASS y una validación documental por commit. No modificar workflows, fusionar PR ni utilizar Codex/MSI. Mantener profundidad ALTA, agrupar entrega documental coherente en un commit cuando sea viable, verificar SHA y estado CI sin confundir validación documental con aprobación de diseño ni pruebas funcionales. Los controles transversales de integración se conciliarán por hitos; registro activo de S05 en CONTROL.md de esta rama. GDO-01 aún pendiente dictamen registrado; entrega GDO-02 autorizada sin autoaprobar antecedentes.
