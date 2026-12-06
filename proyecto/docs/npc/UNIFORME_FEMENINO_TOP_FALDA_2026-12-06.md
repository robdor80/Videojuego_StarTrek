# Ajuste del top del uniforme femenino

El top de cuello alto queda por dentro de la falda en los cuerpos probados. Se ajustó la franja de cintura y cadera, conservando el bajo original, el cuello y las sisas. El MetaHuman de pruebas lleva el top corregido, la falda de cintura alta y las botas negras altas.

## Recursos en Unreal

| Recurso | Ruta |
| --- | --- |
| MetaHuman de pruebas | `/Game/vestuario/uniformes/femenino/MH_Femenino_Pruebas_Uniforme` |
| Wardrobe Item | `/Game/vestuario/uniformes/femenino/Top/WI_OA_Sleeveless_Turtleneck_Top` |
| Outfit Asset | `/Game/vestuario/uniformes/femenino/Top/OA_Sleeveless_Turtleneck_Top` |
| Cloth Asset | `/Game/vestuario/uniformes/femenino/Top/Sleeveless_Turtleneck_Top/OutfitAssets/CA_Sleeveless_Turtleneck_Top` |
| Malla fuente | `/Game/vestuario/uniformes/femenino/Top/Sleeveless_Turtleneck_Top/Meshes/sleeveless_turtleneck_top` |
| Falda | `/Game/vestuario/faldas/WI_Skirt` |
| Botas negras | `/Game/vestuario/botas/WI_vivi_pix003` |

Para reutilizar la prenda, abre un MetaHuman en MetaHuman Creator. En **Pelo y ropa** añade el Wardrobe Item del top a **Ropa de conjunto** y pulsa **Vestir**. Se muestra como **Uniforme femenino · Top de cuello alto**. Equipa también `WI_Skirt` y `WI_vivi_pix003`. El personaje de pruebas ya tiene seleccionadas las tres prendas.

## Ajuste

En el conjunto original, la franja inferior del top superaba la superficie interior de la falda en varios puntos. Se midieron secciones horizontales del cuerpo y de la falda, y se ajustó radialmente la malla fuente copiada. El desplazamiento afecta a 1.309 vértices y se desvanece por encima de la cinturilla. La malla de LOD 0 conserva sus 6.482 triángulos y la edición de la fuente conserva sus UV.

Se reevaluaron y guardaron el Cloth Asset y el Outfit Asset en ese orden. Esto vuelve a ejecutar la transferencia de pesos y la generación de los LOD, y actualiza la geometría y los pesos de adaptación paramétrica que consume el Outfit. El armario de la copia usa la cadena duplicada y se retiró la entrada inexistente `WI_OA_Turtleneck_Top_Interior`. [Documentación de Epic sobre Outfit Assets](https://dev.epicgames.com/documentation/metahuman/create-a-metahuman-parametric-outfit-asset?application_version=5.8)

## Validación

Pruebas realizadas los días 6 y 7 de diciembre de 2026. Windows 11 y Unreal Engine 5.8.4, compilación 58902052. Base local probada `5f6bff9c`. Las verificaciones cargaron los paquetes guardados en otra sesión de Unreal. La cadena y la selección persistieron tras reabrir el proyecto.

- **Estática.** Frontal, espalda, ambos perfiles, tres cuartos y detalle de cintura con las tres prendas equipadas.
- **Paramétrica.** Referencia de 175 cm y perfiles delgado de 170 cm, atlético de 180 cm y de mayor pecho y cadera de 175 cm. Las vistas de cintura se mantuvieron limpias en los cuatro casos.
- **Armario.** Se comprobó que la copia del top se podía retirar y volver a equipar junto a la falda y las botas.
- **Dinámica.** Se capturaron marcha, carrera y Body ROM con el controlador `ABP_AnimationPreview_C` de MetaHuman Creator y un rig de prueba. En las poses revisadas se comprobó flexión de rodillas y giro de torso. También se comprobó el descenso a una pose sentada con una secuencia temporal de prueba en el mismo controlador. La pelvis descendió 39,5 cm y las rodillas alcanzaron 84° y 101° de flexión. La cintura se mantuvo limpia en las poses revisadas.
- **LOD.** Se ensambló el MetaHuman con UE Optimized en calidad High y se activaron individualmente los LOD 0, 1, 2 y 3 del top. El componente esquelético confirmó los cuatro índices y los recuentos de la tabla. Falda y botas siguieron renderizando su único LOD. El ensamblaje registró incidencias de enlace en Control Rig facial. Se pudo instanciar el Blueprint y comprobar el vestuario.

| LOD | Caras de render originales del top | Caras de render finales del top |
| --- | ---: | ---: |
| 0 | 6.482 | 6.482 |
| 1 | 3.730 | 3.710 |
| 2 | 2.238 | 2.226 |
| 3 | 988 | 2.136 |

Se aumentó la densidad del LOD 3 porque la rejilla anterior invadía la superficie corporal al simplificar la franja oculta. La comprobación geométrica muestrea vértices, aristas y caras por debajo de la cinturilla.

## Integridad

Los 852 archivos de vestuario y Fab del inventario de protección mantienen sus huellas SHA-256. El MetaHuman de referencia tiene una huella distinta de la fase anterior. El registro del editor confirma un guardado de ese personaje a las 23:34:25, anterior al primer proceso de este ajuste. Esta intervención utilizó el MetaHuman de trabajo y sus copias de validación.

Las capturas y las métricas detalladas se conservan en el laboratorio local. Los recursos de Fab y los paquetes del laboratorio se mantienen fuera del control de versiones.
