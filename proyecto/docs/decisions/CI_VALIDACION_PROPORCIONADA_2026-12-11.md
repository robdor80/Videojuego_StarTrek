# Política de validación proporcionada CI — 11/12/2026

## Niveles
1. Documental: automático por rutas específicas, S05 valida codificación y sintaxis JSON; no equivale a aprobación de diseño.
2. Funcional: automático para código, contratos, fixtures y dependencias pertinentes. Conservar suites, artefactos, pruebas negativas y posibilidad manual. PR y push a main son contextos distintos (preintegración y estado integrado); evitar push de rama duplicado con PR donde se ha revisado.
3. Integral: Control Maestro autoriza manualmente o en hitos. Las campañas históricas F04 se ejecutan automáticamente en PR no borrador con cambios pertinentes, o por workflow_dispatch; los borradores no consumen campañas completas. Antes de cerrar o fusionar una entrega que afecte persistencia, exigir la evidencia correspondiente al SHA vigente. No usar skip ci ni desactivar pruebas.

## Concurrencia
Grupo separado por workflow, evento y ref de PR/rama; cancelar automáticamente pruebas PR superadas. Las ejecuciones manuales conservan grupo por run_id. Pages y copias de seguridad quedan intactas. No se cancelan trabajos de otro workflow ni de otra PR. El nuevo YAML no cambia ejecuciones creadas antes de su adopción.

## Procedimiento S05 (PR #274)
Los filtros pull_request comparan el diff acumulado, no el último commit. Para trabajo documental incremental, crear una rama hija desde la cabecera de #274 después de incorporar esta política en dicha rama. Abrir PR hija con base en la rama de #274, no en main. Cambiar solo S05 y su registro; los contratos transversales se integran en hitos y requieren pruebas pertinentes. Control Maestro revisa cada bloque en la PR hija; consolidar varios bloques en #274 con un único avance cuando corresponda, verificar diff y checks del nuevo SHA. No fusionar #274 global por esta política. No cambiar protecciones, ni equiparar una comprobación omitida con un PASS funcional.

## Límites
GitHub comparte capacidad de ejecución a nivel de cuenta; no se garantiza prioridad de runners. Las pruebas sobre main conservan su contexto posintegración. Auditar dependencias dinámicas antes de estrechar filtros adicionales. Si se establecen checks requeridos por reglas de rama, evitar filtros que los dejen pendientes o proporcionar un gate obligatorio siempre emitido. Revisar restantes workflows por familias en cambios posteriores, sin desactivar pruebas.
