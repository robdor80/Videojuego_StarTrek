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

## 2026-11-30 — Primera inspección visual de Siete de Nueve (FBX)
- Blender 5.2.2 LTS en MSI, sesión manual guiada por ChatGPT, sin Codex. Importación del FBX y recuperación de texturas en escena no guardada: inicialmente magenta por nombres/extensiones incompatibles; se reasignaron rutas ignorando prefijo bake_, diferencias jpg/jpeg y alpha/opacity. Se conectaron al Base Color los albedos de cabeza y cabello (también se reasignó el del cuerpo). Resultado visual: ropa, rostro y cabello visibles con color.
- Evidencia aportada mediante capturas: Armature, objeto de malla 7of9Body, modificador de armadura, grupos de vértices y acción A-pose. Apariencia de etapa Picard. No se verificaron deformaciones, animación facial, topología cuantitativa, separación completa de prendas ni cuerpo bajo la ropa. Selección vinculada y ocultación dejan partes de la malla visibles; no permiten determinar por sí solas su modularidad. Materiales secundarios (rugosidad, transparencia, boca) pendientes.
- Potenciales usos propuestos por el propietario: referencia/adaptación para Siete joven; versión adulta 15–20 años después; recuperación de componentes para otros NPC. No son resultados certificados ni se presupone compatibilidad MetaHuman.
- Decisión de control: reservar para cuando haya cuota y autorización específica una auditoría local de Codex sobre los modelos existentes, inicialmente Siete y Picard, en NPC-00/NPC-01 según planificación. Auditar originales en solo lectura y usar copias aisladas para pruebas; inventariar islas y materiales, topología, UV, rig, pesos, acciones, shape keys, texturas, posibles piezas reutilizables, compatibilidad UE/MetaHuman y procedencia/licencia. Entregar informe con recomendaciones de reutilizar/adaptar/recrear. No lanzar Codex ahora. Conservar originales y registrar cualquier copia reparada si se guarda posteriormente.
- Estado: inspección preliminar, sin fase certificada ni prueba de importación UE.

## 2026-11-30 — Siete de Nueve V01 guardada y reabierta
- Archivo local: `assets/personajes/descargados/seven_of_nine/siete_de_nueve/Seven_of_Nine_Picard_V01.blend`, según procedimiento acordado y confirmación del propietario.
- Blender informó 14 archivos empaquetados. Permanecen sin localizar Mough_normal.png y Mough_roughness.jpg; no se declara recuperación íntegra de materiales.
- Prueba manual de reapertura: PASS visual de conservación de apariencia y texturas principales, confirmado por el propietario. No se verificaron tamaño, SHA-256, respaldo externo, rig funcional ni compatibilidad UE5.
- Conservar esta versión de trabajo y los originales; no subir binarios a GitHub. Auditoría futura con Codex pendiente de autorización y cuota. No se certifica ninguna fase NPC completa.

## 2026-11-30 — Picard TNG V01 recuperado y reabierto
- Segundo modelo de Picard, importado desde Descargas/captain-jean-luc-picard/source/model/model.dae; distinto del GLB previamente inventariado. Blender 5.2.2 LTS. Se encuadró la geometría y se recuperaron materiales Eyes, Skin y lambert1 mediante Python en Blender, con mapas albedo, normales, rugosidad y metalicidad disponibles. Ojos todavía blancos; transparencia y AO pendientes. Sin Codex.
- Capturas: 14 objetos de malla meshId0 a meshId13. Identificación visual: meshId0 cabeza, meshId1 chaqueta TNG, meshId2 pantalones, meshId4 una bota, meshId11 cuatro galones. Prueba manual de ocultar meshId11: PASS confirmado por el propietario; los galones desaparecen sin afectar visualmente al uniforme. No se verificó el comunicador ni el resto de objetos. No se observa armadura en el árbol mostrado; no se certifica rig.
- Archivo de trabajo según procedimiento acordado: `assets/personajes/descargados/picard/jean_luc_picard/Jean_Luc_Picard_TNG_V01.blend`. Empaquetado y reapertura con conservación visual de la apariencia principal confirmados por el propietario. Número de imágenes empaquetadas, tamaño, hash y respaldo externo no comprobados.
- Candidato prioritario a donante de vestuario para NPC-06: chaqueta, pantalones, botas y galones independientes. Probar máscara departamental y ajuste/rig sobre MetaHuman antes de adoptar. Rostro no aprobado como Picard definitivo. Auditar junto con Siete de Nueve cuando haya autorización y cuota de Codex; comprobar procedencia y licencia del nuevo DAE. Preservar el paquete original y no subir binarios.
- Estado: recuperación visual preliminar PASS; compatibilidad UE5, deformaciones, extracción definitiva y aceptación artística pendientes. No se cierra ninguna fase NPC.

## Plantilla para una nueva entrada
Fecha y fase; responsable; estado; cambios y decisiones; archivos/rutas; versión de herramientas y commit/PR; pruebas y evidencias; limitaciones; recursos locales y respaldo; siguiente paso. No registrar resultados no comprobados como PASS.
