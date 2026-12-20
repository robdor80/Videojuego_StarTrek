# Registro de limpieza del saneamiento HOST

**Estado administrativo: PENDIENTE DE EJECUCIÓN LOCAL.** Cero ramas remotas eliminadas en este encargo. El registro operativo de las 21 candidatas se incorporará a la misma PR después de la actuación administrativa en Windows. Las otras 59 ramas inventariadas, las dependencias de #236 y #95 y las refs ajenas al lote están fuera de la operación. [Manifiesto vinculante](SANEAMIENTO_HOST_MANIFIESTO.md) · [Orden de Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7867211725).

**Simulación en Cloud, 19/12/2026 UTC.** Las 21 puntas remotas coincidieron con el manifiesto al inicio y al cierre. El script marcó 19 como simuladas y conservó las candidatas de compatibilidad I2 e I3 por referencias en el corte auditado. Las 59 puntas de conservación y las dos dependencias abiertas coincidieron con el manifiesto en el recotejo remoto. [Evidencia I2](evidence/UD-03.02-I2/evidence.json) · [Evidencia I3](evidence/UD-03.02-I3/evidence.json).

En PowerShell 7.4.22 (Linux), la simulación con retenciones explícitas registró 21 conservaciones y el intento de aplicación se bloqueó antes de consultar el remoto. En un repositorio Git sintético, el lease rechazó un borrado con SHA obsoleto y permitió el borrado con el SHA exacto. La ejecución administrativa de Windows sigue pendiente de revisión de dependencias del propietario.

## Ejecución administrativa

Desde la raíz del checkout propietario en Windows, usar PowerShell 7.3 o superior, Git y GitHub CLI autenticada en GitHub.com. El script valida el repositorio y las URLs de lectura y escritura de `origin`. El manifiesto debe estar presente tal como se publicó. Cada ejecución reserva un JSON nuevo en `laboratorios/saneamiento-host/` salvo que se indique `-LogPath`. [Script](../../../../desarrollo/tools/Invoke-HostBranchCleanup.ps1).

```powershell
# Simular y consultar el JSON antes de aplicar.
pwsh -NoProfile -File .\desarrollo\tools\Invoke-HostBranchCleanup.ps1

# Después de la revisión del propietario, aplicar en Windows.
pwsh -NoProfile -File .\desarrollo\tools\Invoke-HostBranchCleanup.ps1 -Apply -LocalReviewComplete
```

Pasar mediante `-AdditionalCheckout` las raíces de las demás copias Git en uso. La confirmación `-LocalReviewComplete` registra que se revisaron las dependencias fuera del alcance automático, incluidas otras copias del propietario, archivos ignorados, referencias codificadas en URLs, índices privados y automatizaciones externas. Mantener estable ese ámbito durante la revisión y ejecución. Para retener una candidata por una dependencia detectada fuera del alcance automático, invocar el script desde PowerShell con `-KeepBranch` y una tabla que asocie la rama con el motivo. Si la incertidumbre afecta a todo el lote, dejar la aplicación pendiente. El script revisa ramas locales, upstreams, refspecs, los worktrees y las referencias literales visibles en `main`.

Cada candidata registra SHA publicado, SHA observado antes y después, decisión y motivo. La comprobación de GitHub incluye protección, reglas efectivas y todas las páginas de PR abiertas por origen y destino. En modo aplicación, cada push se restringe a una única ref bajo `refs/heads/` con `--force-with-lease=<ref>:<SHA auditado>`. El cierre vuelve a consultar las refs y señala cambios observados fuera del lote. Un cambio concurrente del SHA invalida el lease. Las reglas y las PR abiertas se vuelven a consultar antes de operar sobre cada rama. Son comprobaciones del momento, por lo que corresponde al propietario coordinar cambios administrativos concurrentes.

## Incorporación del resultado

Incorporar el resumen individual del JSON a esta misma PR, con fecha UTC, SHA de `main` observado y verificación final. Conservar evidencia de cualquier cambio de SHA, protección, PR abierta, dependencia o consulta fallida que motive conservar una rama. La solicitud única a Data queda condicionada al cierre verificado de esta operación y al HEAD definitivo de la PR. [PGAD vigente](../../PROTOCOLO_GENERAL_AUDITORIA_DOT.md).
