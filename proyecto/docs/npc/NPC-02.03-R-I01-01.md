# NPC-02.03-R-I01-01 · Pesos y deformación de la Basic

5 de diciembre de 2026 · [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248) abierta en borrador · Base `669a3755533d556945081cac6750451dd875f1a2` · Implementación verificada `7dd097271f7aa90a7d1e9d752d7437f465577bfb`.

**Resultado. La Basic sigue en categoría B.** El grafo estándar de Creator sustituye la corrección guardada en el Cloth Asset. La prueba que conserva los pesos omite además la adaptación de la referencia ósea y empeora de forma visible el ajuste. La referencia de trabajo sigue siendo la corrección geométrica de I01 con sus dos tallas y el material PBR.

## Diagnóstico de pesos

Se capturaron 14 poses sobre la femenina estándar a LOD 0. Se comparó la Basic original, la corrección geométrica de I01 y el candidato con ajuste de pesos. El lector utilizó la sección de render de cada vértice, el índice local de influencia y su traducción al esqueleto por nombre. Los pesos efectivos y las matrices reconstruyeron las posiciones evaluadas con un error máximo de **0,0004 mm** en I01. Se comprobó la correspondencia topológica entre 1.574 vértices de render y 1.462 posiciones únicas de fuente y la conectividad de los 2.800 triángulos. Las 14 capturas comparadas del cuerpo coinciden byte a byte.

En los 153 vértices únicos de las caras críticas de ROM, la distancia mediana entre distribuciones de pesos, medida como media norma L1, fue **0,42 puntos porcentuales** respecto a la piel subyacente y **6,80 puntos** respecto a los vecinos. En promedio, los grupos de húmero, torso y clavícula aportaron **62,51 %, 29,60 % y 6,68 %**. Un vértice de axila recibe 96,47 % de dos correctivos de torsión del húmero, frente a 96,06 % en la piel subyacente y 61,70 % en el promedio de sus vecinos. Aparece una transición acusada entre brazo y torso que Creator hereda del cuerpo. El muestreo no acredita huesos ajenos a la región como causa general. Las aristas del entorno crítico miden 22,74 mm de mediana y 43,04 mm en P90. Su resolución queda como posible factor en la amplitud de la transición, pendiente de un ensayo que la aísle.

## Corrección y persistencia

1. **Edición localizada.** Se redistribuyó como máximo el 21,87 % de la masa de pesos de un vértice, entre clavícula, torso, húmero y sus correctivos. Se ajustaron 382 posiciones únicas, equivalentes a 430 vértices de la colección. Se mantuvieron normalización, costuras coherentes y geometría de I01. Se usaron cinco poses para ajustar y se protegieron las dos muestras de reposo, una de ellas incluida en el ajuste. Otras ocho poses se reservaron para evaluación independiente. Con las matrices de I01, la predicción de ROM a 9,60 s mejora de 53 a 28 caras y de 21,16 a 7,88 mm. A 5,65 s sigue en 141 caras y 23,60 mm. Esta predicción acota lo que cabe esperar de la corrección sin cambiar la referencia ósea.
2. **Outfit estándar.** Se verificó el cambio en los 430 vértices del Cloth Asset guardado, con las mismas posiciones y caras. Tras regenerar el Outfit de dos tallas y vestirlo, coincidieron los 14 archivos de pesos y 14 OBJ de ropa con I01. Creator vuelve a transferir al cuerpo de destino. El PBR y la segunda talla se conservaron.
3. **Prueba de conservación.** Una copia del grafo de redimensionado tomó la colección ya redimensionada antes de la rama que retransfiere pesos. Se usó como base el campo efectivo de I01 para mantener los pesos fuera de la zona corregida. Los pesos guardados sobrevivieron a la recarga y llegaron a Creator. Las posiciones de bind coincidieron, los duplicados de costura conservaron igual distribución y persistió el material PBR. Las matrices sí cambiaron. A 5,65 s, por ejemplo, el término de traslación de la clavícula izquierda cambió **43,44 mm en el eje vertical** y el del correctivo principal del húmero izquierdo, **36,23 mm**. Al omitir la transferencia se pierde también la adaptación de la referencia ósea al destino. La regresión es visible en pecho, torso, mangas y bajo. La regeneración sobre el recurso de ensayo ya cargado falló en `HalfEdgeBuffer`. Se repitió construyendo un Outfit nuevo a partir del mismo Cloth Asset guardado y se completó el ensayo.

## Resultados y decisión

Cada celda muestra caras en cruce con el cuerpo, pares de autocruce y profundidad máxima muestreada en mm. La profundidad se estima sobre las caras en cruce con la normal de piel más cercana. Las penetraciones visibles se comprobaron en reconstrucciones con oclusión, por separado del recuento.

| Pose | Basic original | Geometría I01 | Pesos con grafo estándar | Pesos conservados en la prueba |
| --- | ---: | ---: | ---: | ---: |
| Reposo, 0 s | 10 / 33 / 3,85 | 0 / 11 / 0 | 0 / 11 / 0 | 379 / 21 / 37,89 |
| Carrera, 0,625 s | 12 / 1 / 5,63 | 9 / 1 / 5,73 | 9 / 1 / 5,73 | 359 / 4 / 36,18 |
| Body ROM, 5,65 s | 155 / 187 / 32,34 | 151 / 187 / 23,60 | 151 / 187 / 23,60 | 540 / 213 / 38,05 |
| Body ROM, 6,78 s · reservada | 87 / 122 / 25,20 | 49 / 86 / 16,77 | 49 / 86 / 16,77 | 451 / 197 / 37,41 |
| Body ROM, 9,60 s | 90 / 142 / 32,75 | 53 / 79 / 21,16 | 53 / 79 / 21,16 | 469 / 208 / 37,84 |

La comprobación reducida falla. Las 43 muestras y los recorridos completos de esta corrección quedan fuera de la siguiente etapa de validación, igual que las anatomías masculina estándar y atlética. Se descarta la ruta de omitir la transferencia. La siguiente prueba de pesos debe aplicar la corrección **después** de la transferencia nativa y verificar que las matrices de bind sigan siendo las del destino.

El Cloth Asset de I01 y el de pesos tienen cero vértices de simulación. En una prueba de viabilidad separada, los nodos nativos importaron **1.462 vértices de simulación** a partir de la geometría femenina de I01. El cuerpo fuente carece de PhysicsAsset y el grafo se dejó con distancia máxima de 0 cm. Se comprobó la construcción de la malla, queda pendiente una prueba dinámica con colisiones. Para ensayar Chaos Cloth de forma localizada se necesita un PhysicsAsset de torso y brazos y un mapa de distancia que fije cuello, bajo y torso fuera de la axila. La ocultación del cuerpo queda pendiente de una prenda con deformación aceptable. [Nodos nativos de simulación y colisión](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes?application_version=5.8)

[Comparativa visual](NPC-02.03-R-I01-01-img/flexion-axilas.jpg) · [Resultados estructurados y configuración](NPC-02.03-R-I01-01-resultados.json)

## Reproducción y recursos

1. Compilar [NPC02MeshProbe](../../../desarrollo/tools/metahuman/NPC02MeshProbe/NPC02MeshProbe.uplugin) para Unreal 5.8.4 CL 58902052. Exportar el Cloth Asset femenino de I01 con `export_cloth_source_weights` y capturar la referencia original y la guiada con [validar_creator_npc02.py](../../../desarrollo/tools/metahuman/validar_creator_npc02.py), usando `job` del JSON y `export_weights: true`.
2. Ejecutar [analizar_pesos_basic_npc02.py](../../../desarrollo/tools/metahuman/analizar_pesos_basic_npc02.py) en Blender 5.2.2 LTS con `--` y un JSON con `capture`, `cloth_source`, `output` nuevo, `guided_case`, `original_case`, `fit_frames`, `critical_frames` y `protected_frames`. Los dos parches se reprodujeron byte a byte.
3. Aplicar `parche.json` mediante `apply_cloth_source_weights` en una copia dentro de `/Game/NPC02_RI01/`, guardar y construir un Outfit nuevo con el conversor existente usando el Cloth Asset femenino corregido y el masculino de I01. Para reproducir la prueba descartada, aplicar `parche_preservado.json` en la copia y usar `set_diagnostic_resize_graph` sobre el editor pipeline del MetaHuman duplicado. En la copia de `ResizeOutfitTemplate`, conectar `Branch_5.Result` a `DeleteElement.Collection` y `Branch_StripSimMesh.FalseValue`. Construir un Outfit nuevo y vestirlo en la copia del MetaHuman antes de capturar los mismos tiempos.

El lector se compiló en 40 s y la compilación con la ayuda de diagnóstico tardó 38 s. El análisis en Blender tardó 5,26 s. Las dos construcciones de Outfit tardaron 76,86 s y 75,26 s dentro de Unreal. La prueba estructural de Chaos tardó 0,37 s, sin contar el arranque. Son tiempos del ensayo en MSI.

El ejecutor rechazó por política la eliminación acotada de una carpeta de fotogramas de I01 ya verificada. Se recuperaron **0 bytes**. Se preservó `BasicGuiadaF.fbx` y su hash, y quedan **1,59 GB** en la carpeta de I01. La corrección R generó **2,96 GB** de trabajo temporal y **197,76 MB** de paquetes de diagnóstico en el laboratorio existente. El complemento original del laboratorio se restauró y se verificó su hash. Las capturas, compilaciones y paquetes de prueba quedan identificados en el JSON. Las referencias de I01 y la evidencia publicada permiten retirarlos cuando el entorno autorice la limpieza.
