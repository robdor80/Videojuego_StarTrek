# Registro de avances

## 2026-11-30 — Inicio del control maestro
- Acordado comenzar por el protagonista personalizable, reutilizar la tecnología para NPC procedurales y reservar la creación artesanal para personajes principales.
- Acordado trabajo flexible con ChatGPT Instant, sin Codex por defecto, guiado manual en MSI y sin compras no autorizadas.
- Localizada la biblioteca existente assets/personajes/ con descargados/, retratos/ y uniformes/. Se conserva sin modificar sus recursos originales.
- Creada la estructura documental de control; no se han generado modelos ni ejecutado pruebas visuales o de rendimiento. La publicación y estado de fusión se comprobarán en GitHub.
- Pendientes: NPC-00, inventario de modelos disponibles (incluidos comunicadores y galones), revisión de rutas locales, verificación de UE/MetaHuman y respaldos.
- Siguiente paso: conversación NPC-00.

## 2026-11-30 — Inventario preliminar de recursos existentes
- Picard: `assets/personajes/descargados/picard/jean_luc_picard/patrick_stewart_star_trek.glb` (7.758.024 bytes según inventario).
- Siete de Nueve: `assets/personajes/descargados/seven_of_nine/siete_de_nueve/`, variantes GLB, FBX (7of9_sketchfab.fbx), glTF y texturas diferenciadas de cuerpo, cabeza, cabello y ojos según inventario.
- Data: `assets/personajes/descargados/Data/data/ava__data_mashup.glb`; Worf: `assets/personajes/descargados/Worf/worf/star_trek_first_contact__worf.glb`; visor de Geordi: `assets/personajes/descargados/geordi_visor/geordi_la_forge_visor/geordi_la_forge_visor.glb`.
- Fuente: metadata.json de cada paquete en main; binarios locales no inspeccionados. No confirmados uniformes, separación real de piezas, rig, calidad, licencia ni compatibilidad MetaHuman.
- Incorporar a NPC-00 el inventario y plan de auditoría local en Blender antes de fabricar ropa o cuerpos en masa. Prioridad Picard y Siete de Nueve, luego Worf y Data. Auditar originales sin modificarlos; probar copias, separar prendas solo si viable, comprobar topología, UV, materiales, rig, pesos, animaciones, ajuste y licencias. Registrar piezas reutilizables, necesidad de adaptación o descarte. No crear una fase adicional.

## Plantilla para una nueva entrada
Fecha y fase; responsable; estado; cambios y decisiones; archivos/rutas; versión de herramientas y commit/PR; pruebas y evidencias; limitaciones; recursos locales y respaldo; siguiente paso. No registrar resultados no comprobados como PASS.
