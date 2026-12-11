# S05 — procedimiento de trabajo documental y validación CI

**11/12/2026 — Prueba operativa de descongestión.** No modifica funciones, personal, rangos, dotación, estado de GDO-01 ni autorizaciones de GDO-02.

Esta rama documental tiene por base la rama de integración de la PR #274, no main. Su diff incremental debe limitarse a fichas y registros de S05 mientras se desarrolle el diseño. Los cambios funcionales transversales y contratos se validarán en la rama de integración en hitos acordados; no se omiten comprobaciones pertinentes al SHA que vaya a integrarse. El nuevo workflow S05 comprueba integridad documental básica, no sustituye dictamen de Control Maestro ni pruebas funcionales.

Mantener S05 detenido hasta autorización del propietario y comprobación de aislamiento. No fusionar esta PR hija hasta conciliar la política CI de la PR #287. No utilizar Codex/MSI.
