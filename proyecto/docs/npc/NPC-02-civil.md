# NPC-02 · Ropa civil externa para MetaHuman

4 de diciembre de 2026 · PR #248 en borrador · NPC_MetaHuman_LAB · Unreal 5.8.4 CL 58902052 y Blender 5.2.2 LTS. Se cerró el desarrollo del uniforme femenino experimental y se conservaron sus originales y resultados. Esta revisión parte de `63fb058f`.

## Selección y clasificación

A corresponde a una prenda adaptable automáticamente con calidad visual, ajuste y movimiento aprobados. B requiere preparación acotada y sigue siendo candidata mientras quede alguna comprobación abierta. C se descarta para este lote por el coste de preparación o los defectos observados.

| Prenda externa | Resultado | Evidencia |
| --- | --- | --- |
| Camiseta Basic · masculina | **B** | Convertida y equipada mediante dos referencias. La lámina muestra pliegues en los hombros y bajo irregular, pendientes de valoración visual. |
| Camiseta Runner · masculina | **C** | Corrección radial ensayada en el laboratorio previo. Quedaron 205 caras en cruce y 1.093 autocruces. El FBX importado no tenía mapas enlazados. |
| Top · femenina | **C** | La soldadura a 10 µm dejó siete aristas no manifold. La mejor reducción de cruces con el cuerpo, de 1.363 a 74, elevó los autocruces de 55 a 5.586. |
| Leggings de látex · femenina | **C en este lote** | La soldadura cerró 580 aristas de borde sin crear no-manifold. El escalado uniforme dejó 707 cruces y la corrección por eje, 660. Hace falta alinear la pose de ambas piernas antes de invertir en ajuste. |
| Polo deportivo · masculina | **C en este lote** | El FBX tiene 860.944 caras y el importador no enlazó varios mapas PBR. Requiere reducir geometría y preparar materiales. |

La chaqueta roja queda como diagnóstico de la [iteración anterior](NPC-02-i04-informe.md). Ninguna prenda reúne todavía las condiciones de la categoría A.

## Ajuste, materiales y armario

En la Basic, la traslación inicial se eligió a partir de la posición del torso. El ajuste radial redujo los cruces de 544 a 93 manteniendo el ancho en 61,41 cm frente a 61,15 cm de la entrada alineada. Una corrección local sobre el cuerpo masculino eliminó los 93 cruces. La reparación de dos autocruces residuales desplazó como máximo 2 mm. La generación femenina por correspondencia de superficie y UV dejó 13 cruces antes de la corrección final y cero después, con un máximo de 3,51 mm para resolver esos puntos.

Los dos FBX exportados conservaron 1.462 vértices, 2.800 triángulos, 128 aristas de borde, el material y las UV de los 2.800 triángulos. La conversión previa del laboratorio mantuvo `LowPolyTShirt` como material del Outfit e importó los mapas difuso, normal y rugosidad de origen. Unreal confirmó que los tres mapas están referenciados. El importador FBX asignó la rugosidad al parámetro `ShininessMap` del material importado. Queda por ajustar esa interpretación PBR y validar el acabado.

| MetaHuman · altura objetivo | Cruces con piel · LOD 0 | Autocruces · LOD 0 |
| --- | ---: | ---: |
| Femenina estándar · 170 cm | 0 | 0 |
| Masculina · 180 cm | 0 | 0 |
| Masculina atlética · 178 cm | 0 | 1 |

La Basic quedó registrada y equipada después de abrir el MetaHuman guardado. Se reutilizaron el Cloth Asset por talla, el Outfit Asset y el Wardrobe Item del laboratorio. [Comparativa en tres anatomías](NPC-02-civil-img/basic-en-armario.jpg)

Los cinco perfiles existentes se ensayaron en Blender sobre la referencia femenina. De muy ceñido a amplio, sus secciones de cintura midieron 26,52, 26,74, 27,17, 28,53 y 30,03 cm. Todos dieron cero cruces y autocruces en esa sección de trabajo. El perfil normal conserva la base. Los otros perfiles cambian gradualmente el volumen de cintura y ajustan la holgura objetivo. Falta validar en Unreal los cinco perfiles y ampliar el control femenino a otras estaturas y complexiones.

## Movimiento

Se comparó `WI_DefaultGarment` de Epic con la Basic usando el mismo recurso MetaHuman y cinco instantes de marcha, carrera y Body ROM por prenda. Ambas usan un componente Chaos Cloth unido a `Body` como líder de pose y 342 huesos. El cuerpo registró hasta 103,21 cm de desplazamiento articular. En ambas prendas cambió la profundidad del cuerpo y se mantuvo idéntica la de la ropa. Se repitió la prueba con la simulación desactivada y con su configuración por defecto. El fallo también apareció en el chándal de Epic, por lo que la previsualización automatizada carece de un control funcional y esta medición no permite atribuir el fallo a los pesos de la Basic. [Comparación del control y la Basic](NPC-02-civil-img/control-previsualizacion.jpg)

Con el mismo personaje de referencia ya riggeado y el controlador nativo de Creator, **ambas prendas siguieron las animaciones**. El componente de la Basic desplazó sus vértices hasta 17,6 cm en marcha, 38,7 cm en carrera y 63,6 cm en Body ROM entre muestras. La lectura directa de las matrices confirma que la ruta de Creator actualiza los pesos de la camiseta. La congelación se reprodujo al animar directamente el componente `Body` en la prueba anterior, mientras que Creator conduce la pose con su actor de animación y su retargeting. [Documentación de la previsualización de Epic](https://dev.epicgames.com/documentation/metahuman/navigating-metahuman-creator-in-unreal-engine#animation-bar)

| Clip · seis muestras por prenda | Caras de la Basic en cruce con Body | Pares de autocruce de la Basic |
| --- | ---: | ---: |
| Marcha | 5–23 | 22–47 |
| Carrera | 0–11 | 2–12 |
| Body ROM | 1–157 | 4–190 |

Son contactos detectados sobre geometría evaluada a LOD 0. Incluyen contactos que pueden quedar ocultos en el render. El chándal de Epic se usó para confirmar seguimiento, con otra topología y piezas adicionales. La Basic presentó arrugas y contactos alrededor de hombros en las poses exigentes. Se observaron flexión de codo, flexión de rodilla y torsión del tronco. La prueba de sentarse sigue pendiente. [Poses de Creator reconstruidas desde las mallas evaluadas](NPC-02-civil-img/creator-movimiento.jpg)

Se regeneró la Basic con `ClosestPointOnSurface` a partir de las mismas Static Meshes y se comparó con `InpaintWeights` en los mismos 18 instantes de Creator. Coincidieron los 36 OBJ de cuerpo y ropa byte por byte y todos los recuentos de contactos. Se conserva `InpaintWeights` como método predeterminado. [Métodos de transferencia de Epic](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAsset-_4)

El primer montaje se detuvo por un error del servicio de rig de Epic. Con una copia que ya tenía rig, Unreal pasó la comprobación previa de montaje y falló al duplicar enlaces de dos Control Rigs faciales del pipeline optimizado. El ensayo corresponde al laboratorio. El personaje con la Basic sí abrió en Creator con un rig de solo articulaciones.

## Tiempo e intervención

La repetición en Blender duró 10,72 s dentro del proceso. Fueron 1,06 s de ajuste inicial, 4,37 s de corrección masculina, 0,81 s de reparación local y 4,48 s de generación femenina. La importación del material y la conversión anterior en Unreal registraron 1,01 s y 67,93 s, respectivamente. Son mediciones distintas y excluyen el arranque de las aplicaciones. La repetición de Blender usó parámetros ya fijados y requirió cero ediciones manuales de vértices. Quedan fuera del cronómetro la elección de las referencias, la alineación inicial y la inspección visual.

## Reproducción

1. Auditar el FBX o GLB con [auditar_malla.py](../../../desarrollo/tools/metahuman/auditar_malla.py). Comparar el original y la copia soldada a 10 µm. Los datos registran el origen, las medidas y las transformaciones empleadas.
2. En Blender, ejecutar [ajustar_superficie.py](../../../desarrollo/tools/metahuman/ajustar_superficie.py) con fuente, Full Body masculino, FBX de salida y JSON del ajuste inicial. Usar [ajustar_talla.py](../../../desarrollo/tools/metahuman/ajustar_talla.py) sobre el mismo Full Body con holgura local de 5 mm y límite de 70 mm. Ejecutar [reparar_autocruces.py](../../../desarrollo/tools/metahuman/reparar_autocruces.py) sobre los dos contactos restantes. Generar después la talla femenina con el Full Body femenino, holgura de 4 mm y límite de 45 mm.
3. En Unreal, importar el FBX original como malla estática con materiales y texturas. Usarlo como plantilla de material y ejecutar [ejecutar_lote_npc02.py](../../../desarrollo/tools/metahuman/ejecutar_lote_npc02.py) con el [lote](NPC-02-civil-lote.json), en un destino nuevo, validando los [tres perfiles](NPC-02-civil-perfiles.json).
4. Usar [validar_uniforme_npc02.py](../../../desarrollo/tools/metahuman/validar_uniforme_npc02.py) con los complementos PythonScriptPlugin, DataflowAgent y NPC02MeshProbe. Para comparar, activar `NPC02_CAPTURE_MOTION`, `NPC02_CAPTURE_MATRIX`, `NPC02_CAPTURE_EVALUATE_ANIMATION` y `NPC02_CAPTURE_MOTION_DEPTH` con valor `1`. Repetir con `NPC02_CAPTURE_WARDROBE=/MetaHumanCharacter/Optional/Clothing/WI_DefaultGarment`. Ejecutar [medir_seguimiento_vestuario.py](../../../desarrollo/tools/metahuman/medir_seguimiento_vestuario.py) sobre la captura oficial y la civil. El veredicto exige que el control mueva cuerpo y ropa y que ambos usen los mismos instantes.
5. Para medir el seguimiento nativo, ejecutar [validar_creator_npc02.py](../../../desarrollo/tools/metahuman/validar_creator_npc02.py) con `NPC02_CREATOR_JOB` y un JSON con `character` (MetaHuman de prueba con rig), `output` (carpeta nueva en el laboratorio) e `items` (objeto que asocia cada nombre de prueba a su Wardrobe Item). El script abre copias temporales en Creator y captura el cuerpo y el componente de ropa en seis instantes fijos por clip. Ejecutar [medir_pose.py](../../../desarrollo/tools/metahuman/medir_pose.py) en Blender con la carpeta de capturas, el JSON de salida y `--creator`. Para reproducir la comparación de pesos indicar `"transfer_method": "ClosestPointOnSurface"` en un trabajo de conversión con destino nuevo.

[Resultados y parámetros](NPC-02-civil-resultados.json)

Conviene continuar de forma acotada con la Basic. El seguimiento nativo y la conversión a dos tallas justifican afinar hombros y axilas. El siguiente umbral de aceptación es reducir los contactos en Body ROM y comprobar asiento, animación sobre anatomías masculinas, LOD superiores y ejecución en un actor ensamblado. El lote confirma que el esfuerzo geométrico puede ser bajo para una prenda simple, mientras que el acabado dinámico domina el coste de aceptación.

La iteración [NPC-02.03-I01](NPC-02.03-I01.md) documenta la corrección guiada por poses, el material PBR y las pruebas que mantienen la Basic en categoría B.
