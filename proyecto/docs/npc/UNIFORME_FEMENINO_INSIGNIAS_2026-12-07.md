# Comunicador y pips del uniforme femenino alternativo

7 de diciembre de 2026 · Unreal Engine 5.8.4 · Windows 11 · proyecto `NPC_MetaHuman_LAB`.

## Dónde verlo

Abrir `/Game/vestuario/uniformes/femenino/Insignias/Revision/LV_Revision_Capitana` en el Content Browser. El nivel contiene el personaje vestido e iluminado para inspección. Seleccionar la Capitana y pulsar **F** para encuadrarla. El personaje se puede arrastrar a otra escena del mismo proyecto desde `/Game/vestuario/uniformes/femenino/Insignias/Capitana/BP_Capitana`.

La edición paramétrica de la ropa está disponible en la copia `/Game/vestuario/uniformes/femenino/Insignias/MH_Capitana`, creada a partir de `/Game/MH_Femenino_Pruebas_01`. Para revisar las insignias, usar el Blueprint ensamblado. Una nueva anatomía o un nuevo ensamblaje requieren recalibrar los puntos de contacto.

## Recursos

| Pieza | Ruta de paquete |
| --- | --- |
| Comunicador | `/Game/vestuario/uniformes/femenino/Insignias/Modelos/Comunicador/SM_Comunicador/StaticMeshes/SM_Comunicador` |
| Pip dorado | `/Game/vestuario/uniformes/femenino/Insignias/Modelos/PipDorado/SM_Pip_Dorado/StaticMeshes/SM_Pip_Dorado` |
| Pip negro, disponible como recurso independiente | `/Game/vestuario/uniformes/femenino/Insignias/Modelos/PipNegro/SM_Pip_Negro/StaticMeshes/SM_Pip_Negro` |
| Top ensamblado que sigue el componente | `/Game/vestuario/uniformes/femenino/Insignias/Capitana/Clothing/MH_Capitana_Outfits` |

Los dos GLB suministrados proceden de nekiv y sus metadatos los identifican como CC BY 4.0. En las copias importadas se normalizaron ejes y escala y se separaron los dos pips. El dorado usa un material de Unreal propio, con metalicidad 0,57 y rugosidad 0,32. [Picard Combadge](https://sketchfab.com/3d-models/picard-combadge-5748077d679d456ebf1ddf5e86afb316), [Star Trek Rank Pips](https://sketchfab.com/3d-models/star-trek-rank-pips-d1468037869846eb83067660e3802d3f), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Colocación y seguimiento

El comunicador mide 22,25 × 43,06 mm y queda sobre la franja granate del pecho izquierdo anatómico. Los cuatro pips usan la misma malla dorada de 11 mm, en diagonal descendente hacia el centro desde el lado derecho anatómico del cuello. La separación en reposo es 14,77 mm, 14,83 mm y 14,84 mm entre centros consecutivos.

`SeguidorDeInsignias`, del plugin del proyecto `UniformSurfaceMount`, calcula posición y orientación a partir de cinco muestras del top deformado por pieza. Las cinco mallas son componentes rígidos independientes de escala unitaria. Cada una tiene un socket de respaldo en la copia de la malla de cuerpo para la previsualización y para cuando la geometría del top aún no esté disponible. La prueba se realizó con el LOD 0 del top. El plugin conserva el código fuente y el módulo de editor Win64 del proyecto. El seguimiento está comprobado en el editor y PIE de UE 5.8.4. Queda por comprobar un juego empaquetado y otros niveles de detalle.

Transformaciones de reposo relativas al actor colocado en el origen, tras la actualización del seguidor. Posición Unreal en centímetros, rotación como cuaternión XYZW y escala XYZ.

| Componente | Posición XYZ, cm | Rotación XYZW | Escala |
| --- | --- | --- | --- |
| `SOCKET_COMBADGE` | (7.655, 5.819, 139.174) | (0.42334, 0.03056, -0.06520, 0.90311) | (1, 1, 1) |
| `PIP_01` | (-4.324, 2.309, 150.198) | (-0.06730, 0.03335, 0.44273, 0.89350) | (1, 1, 1) |
| `PIP_02` | (-3.280, 3.313, 149.909) | (-0.13988, 0.04594, 0.30861, 0.93973) | (1, 1, 1) |
| `PIP_03` | (-2.004, 3.978, 149.546) | (-0.16876, 0.03362, 0.19249, 0.96609) | (1, 1, 1) |
| `PIP_04` | (-0.586, 4.219, 149.182) | (-0.14422, 0.01065, 0.07289, 0.98680) | (1, 1, 1) |

Transformaciones de respaldo locales al hueso en la malla de cuerpo duplicada. La escala de los cinco sockets es (1, 1, 1).

| Socket | Hueso | Posición XYZ, cm | Rotación XYZW |
| --- | --- | --- | --- |
| `SOCKET_COMBADGE` | `spine_05` | (6.787, 6.475, -7.652) | (0.16477, 0.62345, -0.30087, 0.70259) |
| `PIP_01` | `neck_02` | (-0.642, 2.785, 4.316) | (0.34668, 0.58614, 0.27803, 0.67746) |
| `PIP_02` | `neck_02` | (-0.724, 3.813, 3.265) | (0.20988, 0.62002, 0.23486, 0.71858) |
| `PIP_03` | `neck_02` | (-0.941, 4.494, 1.979) | (0.09978, 0.65334, 0.18212, 0.72802) |
| `PIP_04` | `neck_02` | (-1.257, 4.833, 0.581) | (0.02186, 0.69126, 0.08359, 0.71743) |

## Verificación

| Prueba | Resultado |
| --- | --- |
| Frente, ambos perfiles, tres cuartos, primeros planos y cuerpo entero | PASS · capturas realizadas en el estudio de inspección con la copia equipada |
| Persistencia en una sesión nueva de UE, nivel y Blueprint | PASS · apertura del nivel guardado y ejecución en Play In Editor |
| Seguimiento en torso, cuello y cabeza | PASS · seis posiciones de `mhc_body_rom_body` en PIE, con desplazamiento máximo de cabeza de 40,9 cm entre muestras y 0,000 mm de diferencia entre seguimiento automático y actualización explícita |
| Contacto con el top | PASS · reposo y seis poses del Body ROM. Holgura frontal mínima muestreada de 0,61 mm en el comunicador y 1,48 mm en los pips. En los pips, holgura mínima muestreada también positiva en el reverso (0,017 mm) |
| Independencia | PASS · cinco componentes independientes en el personaje y tres mallas de recurso. Los cuatro pips enlazan al dorado |
| Segunda anatomía | SKIP · una anatomía validada |
| Empaquetado | SKIP · nivel comprobado en el editor de Unreal y PIE |

### Integridad

Se compararon 270 archivos mediante SHA-256. Los recursos de Fab de la línea base y los dos GLB coinciden. El registro de otra sesión interactiva del editor muestra guardados y renombrados en paralelo fuera de esta intervención. El inventario registró 14 rutas guardadas con huella distinta y 3 rutas previas ausentes en el vestuario de trabajo. Se conservaron esos cambios y el listado de huellas se adjunta a la entrega local. Los paquetes creados o guardados por la intervención de insignias pertenecen a `/Insignias/`.
