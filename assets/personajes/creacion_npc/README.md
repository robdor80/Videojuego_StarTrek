# Creación de NPC y protagonista — Star Trek Legends

Biblioteca documental permanente del proyecto CREACIÓN DE NPC'S. Inicio: 2026-11-30.

- [Control maestro](CONTROL_MAESTRO.md): estado, fases, dependencias y siguiente paso.
- [Registro de avances](REGISTRO_AVANCES.md): historial cronológico y evidencias.

## Organización
Cada fase NPC-00 a NPC-14 tendrá una conversación propia y una carpeta homónima aquí cuando se inicie (por ejemplo, NPC-00/). Guardar especificaciones, tutoriales reproducibles, decisiones, inventarios, informes de pruebas y actas de cierre en Markdown; JSON para catálogos estructurados cuando proceda. No duplicar documentación ni crear carpetas vacías por anticipado. La conversación de control es distinta de NPC-00.

Los originales descargados, retratos y uniformes existentes se conservan en sus ubicaciones hermanas. Los nuevos recursos creativos se organizarán dentro de assets/personajes/ según su tipo; NPC-00 determinará las rutas definitivas y los identificadores, reutilizando lo existente. Las pruebas aisladas irán en laboratorios/npc/<fase>/ y los recursos definitivos para ejecución en el proyecto UE autorizado, sin dependencias de laboratorios. No modificar el proyecto principal durante el prototipado.

## Almacenamiento
GitHub conserva documentación, metadatos y licencias ligeras. Modelos Blender/FBX, paquetes Unreal, texturas y capturas excluidos por .gitignore permanecen en el MSI, con inventario de ruta relativa, versión, procedencia, dependencias, tamaño, SHA-256 cuando corresponda y estado de respaldo. No forzar archivos ignorados ni cambiar la política de almacenamiento. Preservar originales, resultados creativos y evidencias no reproducibles; no guardar cachés o pruebas regenerables como resultados definitivos.
Consultar [política de almacenamiento](../../../desarrollo/POLITICA_ALMACENAMIENTO.md), [AGENTS.md](../../../AGENTS.md) y [.gitignore](../../../.gitignore).

El repositorio es público: no publicar datos personales, referencias privadas ni binarios de terceros sin verificar autorización. Registrar fuentes y condiciones de uso; los enlaces no implican licencia.

## Método
Usuario: operaciones artísticas, editor UE, pruebas en MSI y aceptación visual. ChatGPT Instant: guía clic a clic, documentación, coordinación y seguimiento a petición. Codex: no usar por defecto; solo si hay necesidad técnica concreta y autorización. Herramientas de pago: no adquirir sin aprobación. Actividad flexible, sin calendario obligatorio.

Al terminar cada sesión de fase: registrar lo realizado, versión de herramientas, rutas, decisiones, pruebas PASS/FAIL/SKIP/no ejecutadas, evidencias, bloqueos y próximo paso; comunicar al control maestro y actualizarlo mediante cambios documentales revisables. No dar por verificados resultados que no se hayan ejecutado. El control maestro consulta GitHub al actualizarse; no monitoriza autónomamente otras conversaciones.
