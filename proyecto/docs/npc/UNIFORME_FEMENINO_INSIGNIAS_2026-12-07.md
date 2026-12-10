# Comunicador y pips del uniforme femenino alternativo

Corrección visual final del 7 de diciembre de 2026 · Unreal Engine 5.8.4 · Windows 11 · proyecto `NPC_MetaHuman_LAB`.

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

## Corrección visual

Cuatro pips dorados de **9 mm** y recurso negro de **9 mm** reservado en su paquete independiente. La escala uniforme 9/11 se aplicó a los vértices de ambas mallas. Nanite conserva todos los triángulos en su malla de respaldo para respetar el perfil original. La fila se recentró alrededor del centro anterior y conserva su diagonal en el lado derecho anatómico del cuello. Las tres separaciones consecutivas en reposo son **13,000 / 13,000 / 13,000 mm**.

Se recalibraron las cinco muestras de superficie de cada pip en el top deformado de la Capitana. Los componentes siguen usando escala unitaria y sus identificadores originales. Los offsets de respaldo de los pips se ajustaron en el Blueprint. El anclaje y los recursos del comunicador aprobado son idénticos.

En `LV_Revision_Capitana` se redujo la intensidad de las cinco luces direccionales y del cielo para moderar la exposición. El nivel y el Blueprint conservan sus rutas. Se usa el Blueprint ensamblado para la inspección de las insignias. `MH_Capitana` conserva la edición paramétrica de la prenda.

## Transformaciones en reposo

Posiciones en centímetros, rotación como cuaternión XYZW y escala XYZ, en el sistema del actor colocado en el origen.

| Componente | Posición XYZ, cm | Rotación XYZW | Escala |
| --- | --- | --- | --- |
| `SOCKET_COMBADGE` | (7.655, 5.819, 139.174) | (0.423336, 0.030561, -0.065197, 0.903107) | (1, 1, 1) |
| `PIP_01` | (-4.130, 2.511, 150.138) | (-0.076056, 0.033982, 0.406520, 0.909836) | (1, 1, 1) |
| `PIP_02` | (-3.180, 3.359, 149.875) | (-0.137483, 0.043683, 0.299648, 0.943081) | (1, 1, 1) |
| `PIP_03` | (-2.059, 3.932, 149.553) | (-0.167070, 0.033740, 0.195059, 0.965868) | (1, 1, 1) |
| `PIP_04` | (-0.825, 4.185, 149.228) | (-0.146268, 0.012693, 0.085518, 0.985460) | (1, 1, 1) |

## Verificación

| Prueba | Resultado |
| --- | --- |
| Diámetro dorado y negro | PASS · 9 mm de diámetro, con reducción uniforme del grosor |
| Disposición en reposo | PASS · diagonal conservada y separación de 13 mm |
| Contacto con el top | PASS · reposo y seis poses, 97 rayos por pip y pose dentro de la huella de 9 mm. Holgura muestreada entre 0,020 y 0,812 mm |
| Movimiento en Play In Editor | PASS · las seis poses del Body ROM, con movimiento de torso, cuello y cabeza. Diferencia máxima de seguimiento automático frente a actualización explícita de 0,000 mm |
| Comunicador | PASS · geometría, material y sockets de respaldo con SHA-256 intacto. Transformaciones y datos del anclaje coincidentes antes y después en reposo y las seis poses |
| Reapertura | PASS · nivel guardado abierto en una nueva sesión de Unreal Engine 5.8.4 |
| Protección | PASS · se cotejaron 955 paquetes y GLB. Los cambios se limitan al Blueprint, el nivel y las dos mallas de pip. La copia MetaHuman y los uniformes de pantalón coinciden con la línea base |

La revisión presencial del propietario queda pendiente. La validación corresponde a la anatomía y al LOD ya revisados.

Guía técnica del ajuste de escala de malla. [Epic Games, FMeshBuildSettings en Unreal Engine 5.8](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/FMeshBuildSettings)
