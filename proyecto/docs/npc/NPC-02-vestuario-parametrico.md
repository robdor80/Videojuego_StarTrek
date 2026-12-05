# NPC-02 · Vestuario paramétrico nativo de MetaHuman

**Laboratorio** `NPC_MetaHuman_LAB` · **Fecha** 3 de diciembre de 2026
**Base del repositorio** `5f6bff9c` · **Motor comprobado** UE 5.8.4 CL 58902052
**DCC** Blender 5.2.2 LTS `d13f752e3b9c` · **Ejecución** Windows, Python de Blender y Unreal Editor

## A · Auditoría de Techwear

El Asset Registry resolvió el siguiente grafo de dependencias de la instalación Fab en `/Game/Fab/MetaHuman`.

| Recurso | Dependencias y función verificadas |
|---|---|
| `WI_OA_techwearOutfit` | `OA_techwearOutfit` como Principal Asset, `MetaHumanOutfitPipeline` y `MetaHumanOutfitEditorPipeline`, nueve parámetros Vector y textura `techwear_Body_Mask`. La máscara oculta caras del cuerpo cubiertas durante el ensamblado. |
| `OA_techwearOutfit` | `DF_techwearOutfit`, cuatro LOD y dos entradas `SizedOutfitSource`, G y H. Cada entrada enlaza a su CA y a su propio `bodyShape*_CombinedSkelMesh`. La configuración usa el valor por defecto de 1500 puntos de interpolación RBF según la estructura del motor y la ausencia de override serializado. |
| `DF_techwearOutfit` | 33 nodos y 42 enlaces. `SizedOutfitSource → MakeSizedOutfit → GetOutfitClothCollections → PrepareClothCollections → OutfitAssetTerminal`. Los subgrafos incluyen consulta de colección y ramas de preparación de colecciones y cuerpos. |
| `CA_techwearOutfit_bodyShapeG/H` | Cada CA enlaza a un grafo propio, su Full Body y `metahuman_base_skel`. En ambos el Physics Asset serializado es nulo. Hay cuatro niveles de LOD por CA. |
| `DF_techwearOutfit_bodyShapeG/H` | G tiene 26 nodos, H tiene 25 y ambos tienen 28 enlaces. Cada nivel importa una malla de traje y una de calzado, fusiona colecciones, aplica `PaintWeightMap → SetSkinningSelection → TransferSkinWeights` y termina en `ClothAssetTerminal.CollectionLods[0–3]`. El grafo incluye un nodo de pintura por nivel. |
| Mallas y materiales | Ocho mallas estáticas por talla, dos por LOD. Chaqueta con instancia por talla, pantalón y calzado compartidos. Texturas de normales, máscaras y oclusión, además de microtejido y funciones comunes. |

Los nueve controles de Techwear son `JacketYokeColor`, `JacketBodyColor`, `JacketTrimColor`, `JacketCuffsColor`, `PantsPrimaryColor`, `PantsCuffsColor`, `ShoesPrimaryColor`, `ShoesSecondaryColor` y `ShoesSoles`. Los cuatro parámetros de chaqueta apuntan a los slots respectivos de G y H. Pantalón y calzado apuntan a los mismos nombres en ambas tallas. La pintura de pesos observada está enlazada a la **selección para skinning**. La auditoría no encontró nodos de solver, colisión ni Physics Asset configurado en los CA del Techwear instalado. Los valores internos de las máscaras pintadas y de cada nodo de transferencia de Techwear quedan sin volcado. El recuento de nodos, enlaces, referencias de talla y ajustes de Wardrobe proviene de los paquetes instalados, mediante Asset Registry, `GetGraphStructure`, propiedades y exportación de texto de Unreal.

Para redimensionar, el camino mínimo reúne una malla vestible con pesos, su cuerpo de origen, un Outfit redimensionable y un Wardrobe Item. El motor escoge el cuerpo de origen más cercano al destino cuando hay varias tallas y aplica el redimensionado desde esa talla. Un solo origen sirve para demostrar el mecanismo y expone cuánto puede cambiar la forma antes de requerir un segundo origen. Los LOD son necesarios para comprobar la transición a distancia. La simulación, colisión, máscaras y controles de tinte se deciden según la prenda. Una máscara del cuerpo requiere comprobar los bordes descubiertos de cuello, mangas, bajo y abertura antes de usarla. [Flujos de creación de Epic 5.8](https://dev.epicgames.com/documentation/metahuman/building-an-outfit-asset-in-unreal-engine?application_version=5.8) · [Outfit redimensionable 5.8](https://dev.epicgames.com/documentation/metahuman/create-a-metahuman-parametric-outfit-asset?application_version=5.8) · [Techwear en Fab](https://www.fab.com/listings/9e04c752-1979-4723-b78f-6d24afc532bc?lang=en)

## B · Diagnóstico geométrico

| Medición en reposo | Alternativo V03 | V03 alineado y soldado en memoria | Paramétrico V01 |
|---|---:|---:|---:|
| Ancho × fondo × alto | 49,17 × 32,22 × 80,00 cm | 49,17 × 32,22 × 80,00 cm | 59,00 × 37,07 × 80,00 cm |
| Vértices / caras | 1155 / 2004 | 1053 / 2004 | 1051 / 2002 |
| Pares coincidentes a 10 µm | 112 | 0 | 0 |
| Aristas de borde | 298 | 106 | 104 |
| Caras de vestido en solape BVH con Full Body | SKIP, bases verticales distintas | 382 | 18 |

Se comparó solo el objeto `Vestido`. El original llega de Z −9,02 a 70,98 cm. El V01 y la prueba de alineación llegan de Z 70,98 a 150,98 cm. La alineación aplicó −2,5 cm en Y y +80 cm en Z, con la orientación del original y sus dimensiones. La altura de la malla de referencia en Blender es 173,39 cm. El control de altura del MetaHuman en Creator indica 175 cm. Son mediciones distintas.

Tras soldar vértices coincidentes aparecen cuatro contornos anatómicos cerrados, cuello, manga izquierda, manga derecha y bajo con abertura incorporada al contorno. El exceso de aristas del original correspondía a costuras separadas por vértices coincidentes. Se preservaron esos cuatro contornos en la prueba de soldadura. Las dos mallas auditadas tienen cero aristas con más de dos caras, caras degeneradas y aristas de dos caras con orientación inconsistente. Ambas conservan `UVMap` sin valores no finitos ni caras de área UV nula. Queda pendiente comprobar solapamientos UV intencionados y la continuidad en movimiento.

El FBX reimportado a Blender conserva los 1051 vértices, 2002 caras, contornos y posición del V01. Unreal interpreta sus dimensiones en centímetros. El vestido usa tres slots con caras, tejido rojo, costura negra y tejido negro. `Cuello_Negro` existe como material en el origen sin caras asignadas. La geometría negra está en `Uniforme_PBR_Negro`. El original contiene nodos con mapas de color, AO, normal y rugosidad de Fabric059. En Unreal se conservaron las tres referencias de material del FBX importado. Las capturas permiten comprobar color y costura, con evaluación de PBR completa pendiente.

Se probó una corrección local del V03 soldado con distancia orientada a la superficie del cuerpo, margen de 3 mm y desplazamiento limitado por vértice. Con tope de 15 mm quedaron 211 caras en solape. Con tope de 35 mm quedaron 112 y el desplazamiento máximo efectivo fue 31,83 mm. Se movieron 353 de 1053 vértices. Este ensayo conserva el ancho del original y demuestra que una proyección básica tampoco resuelve el ajuste. El V01 es la mejor base técnica para probar el Pipeline. El V03 sigue siendo la referencia artística para un ajuste local de cuellos, sisas y torso. El V01 es un 20 % más ancho y un 15,1 % más profundo que el V03.

## C · Prototipo en Unreal

El primer prototipo se construyó en `/Game/NPC02_Uniforme_V01` y se probó antes de corregir la geometría.

- `CA_NPC02_Uniforme_V01` contiene su Dataflow integrado. `StaticMeshImport` v2 toma el V01, con render activo, simulación desactivada, LOD0 y todas las secciones. `TransferSkinWeights` toma `MH_Femenino_Pruebas_01_FullBody` como fuente directa de render y usa Inpaint Weights. Su salida entra en `ClothAssetTerminal.CollectionLods[0]`.
- `OA_NPC02_Uniforme_V01` usa la plantilla nativa **Resizable Outfit** con una talla `FemeninoStd`, el CA del vestido y el mismo Full Body.
- `WI_OA_NPC02_Uniforme_V01` referencia el OA y usa `MetaHumanOutfitPipeline`.
- `MH_NPC02_Validacion` es la copia que tiene el vestido seleccionado. Los recursos de la prenda usan el FBX ya importado y sus tres materiales en `/Game/Uniformes_Pruebas`. Los accesorios quedan fuera de la malla procesada. El collar conservó su geometría y material originales del V01.

El CA anterior en `/Game/Uniformes_Pruebas` combina una rama de render y otra de simulación, con nodos de solver, máximas distancias y colisión de una plantilla de tela. Se leyó un LOD persistido y Physics Asset nulo. El primer intento del nuevo CA reprodujo avisos de colección de simulación vacía al usar los valores por defecto de Transfer Skin Weights. Ajustar `TargetMeshType=Render` y `RenderMeshSourceType=SkeletalMesh` permitió evaluar el grafo mínimo sin esos avisos. El fallo exacto del visor de construcción anterior depende del nodo y del modo de vista seleccionados. Su estado intermitente queda sin reproducir en interfaz.

### Ajuste local y variante de entrega

Se corrigió el V01 en una copia de malla usando el Full Body en reposo. En cada iteración se localizaron las caras del vestido en solape BVH. Para cada cara se muestrearon su centro y los puntos medios de sus aristas. Se acumularon correcciones según las normales más próximas del cuerpo y se promedió su contribución por vértice, con margen de 2 mm y un tope de 16 mm desde la posición inicial. Se movieron 20 vértices sin alterar los límites generales. El solape bajó de 18 a 0 caras en la octava iteración. Este resultado corresponde a la pose base en Blender.

La V02 probó ese ajuste en Unreal. Se observó clipping en el pecho de los dos perfiles con mayor volumen. La V03 añadió holgura local al tejido frontal por debajo del cuello con una transición continua y un máximo de 12 mm. Se mantuvieron los 59,00 cm de ancho y 80,00 cm de alto. El fondo total aumentó 3,67 mm en Unreal. La malla V03 mantuvo 0 caras en solape con el cuerpo fuente en Blender. La copia de entrega queda en `/Game/NPC02_Uniforme_V03`, con Static Mesh, CA, OA, WI y `MH_NPC02_Validacion`. El FBX ajustado queda como fuente editable local fuera de Git.

## D · Validación de ajuste

Se reabrió el laboratorio con la copia guardada y se comprobó que la colección conservaba el WI. Se ensambló el personaje por la API de previsualización de MetaHuman Creator y se inspeccionó el Outfit generado en un actor de previsualización. Las diez capturas son de ese actor, en una escena sin guardar. Las dimensiones de la tabla proceden del asset de render transitorio que generó el Pipeline, con las tres referencias de material esperadas en cada configuración.

| Perfil | Altura / pecho / cintura / cadera del control (cm) | Ancho × fondo × alto del vestido (cm) | Observación visual |
|---|---|---|---|
| Estándar | 175 / 90 / 61,87 / 98,95 | 59,00 × 37,44 × 80,00 | Rojo, cuello, costura y silueta visibles. Revisar la abertura frontal del cuello con Dirección. |
| Delgado | 170 / 82 / 57 / 90 | 56,52 × 33,50 × 76,12 | Intersección clara en el contorno del cuello. Rechaza la aceptación visual de este perfil. |
| Atlético | 180 / 94 / 67 / 100 | 59,84 × 38,14 × 83,45 | Silueta estable en las dos vistas. Revisar los bordes de sisa durante el movimiento. |
| Mayor pecho y cadera | 175 / 103 / 69 / 109 | 60,66 × 44,47 × 80,09 | La V03 cubre las intersecciones visibles del pecho de V01 y V02. Quedan puntos en hombros. |
| Robusto | 177 / 110 / 93 / 116 | 63,21 × 47,98 × 82,39 | La V03 cubre las intersecciones visibles del pecho. Persiste una compresión marcada bajo el busto. |

- **PASS automático** · CA, OA y WI compilados y guardados. Wardrobe Item seleccionado y persistido después de reabrir el laboratorio. Redimensionado medido en cinco configuraciones, con cambios en las dimensiones del Outfit y en la posición del hueso de la cabeza. Tres referencias de material en los cinco casos.
- **FAIL visual** · El cuello delgado todavía presenta clipping y la forma bajo el busto robusto requiere ajuste. El solape cero del DCC corresponde al cuerpo fuente. Se conserva la comparativa para evaluación artística de color, costuras, abertura lateral, bajo y silueta.
- **SKIP de certificación** · Movimiento, LOD1–3 y entorno cocinado. Se ensayaron tres posiciones de BodyROM pero el hueso de la mano quedó en la misma ubicación. El ensayo no produjo movimiento verificable. La reproducción de vistas comparativas y la persistencia se completaron en un proceso nuevo del editor.
- **PASS de reutilización técnica** · El script de conversión completó las tres entradas de prueba. La validación anatómica de las dos salidas de Techwear de prueba queda pendiente. Los recursos de Fab de partida permanecen fuera del cambio.

[Resultados estructurados](NPC-02-resultados.json). Las capturas locales son `NPC02_comparativa_5_cuerpos.jpg` y `NPC02_detalle_torso.jpg`, en la carpeta `NPC02_Evidencias` del laboratorio.

El siguiente ajuste geométrico debe separar la intersección del cuello de la deformación del bajo busto. Una segunda talla, ajustada a un Full Body femenino delgado exportado desde Creator, permite corregir el cuello conservando la talla estándar. Conviene comprobar el sombreado de las normales en Unreal antes de introducir LOD adicionales. El importador notificó ausencia de grupos de suavizado explícitos en el FBX. La máscara de torso no se aplicó a la prenda. Se comprobó que el Full Body combinado mezcla zonas UV y que el ajuste de la máscara en el pipeline requiere verificar el UV del cuerpo separado y su asignación en el editor. La siguiente prueba oficial no requiere ampliar el framework. Si las tallas independientes no resuelven la deformación, conviene valorar GPT-6.2 Alto para instrumentar la correspondencia de vértices y el Dataflow de redimensionado en C++.

## E · Procedimiento para una prenda futura

1. Auditar costuras, escala, UV y ajuste contra el Full Body en pose base. Conservar los contornos intencionados y comprobar que el vestido se exporta como único objeto. Usar el FBX como Static Mesh en el laboratorio.
2. Ejecutar el script de conversión para una malla ajustada, una referencia esquelética y una carpeta de salida nueva. El conversor usa `DataflowAgentToolset` para crear las plantillas y escribir su variable de talla, `DataflowEditorBlueprintLibrary` para nodos y `DataflowBlueprintLibrary` para evaluar en un commandlet. El prototipo se guardó con esos mismos mecanismos. Se verificó el conversor con tres entradas. Generó CA, OA y WI para el FBX del vestido, para la malla de chaqueta y pantalón de Techwear G y para su calzado. Se usaron las referencias corporales correspondientes de cada entrada. Los dos últimos son controles de conversión de paquetes, con uso en armario pendiente para esas salidas.
3. En una copia del MetaHuman, abrir **Hair & Clothing → Cloth Outfits**, incorporar el `WI_`, seleccionarlo y pulsar **Wear**. Probar los parámetros corporales y documentar capturas. Puede automatizarse la selección con la colección y el pipeline de previsualización, como en la prueba de NPC-02. Si se usa la interfaz para preparar el armario, arrastrar el `WI_` existente para preservar su configuración.
4. Si el ajuste LOD0 supera la revisión, configurar LOD1–3 y validar transiciones. Si se degrada con determinadas anatomías, preparar una talla adicional sobre el Full Body problemático. Si la falda falla con movimiento, evaluar malla de simulación, transferencia render/sim, zonas fijadas y colisiones. Calzado ajustado y capas exigentes pueden necesitar selecciones para skinning, colisiones y un criterio de talla diferente. Accesorios rígidos pueden vincularse a sockets. Estas decisiones requieren comprobar cada tipo de prenda.

[Configuración y prueba del Outfit en MetaHuman Creator](https://dev.epicgames.com/documentation/metahuman/testing-and-configuring-your-parametric-outfit-asset)

### Conversión desde PowerShell

En el JSON al que apunta `NPC02_JOB`, usar rutas de paquete del laboratorio.

```json
{
  "mesh": "/Game/Uniformes_Pruebas/Uniforme_Femenino_Parametrico_V01",
  "body": "/Game/MetaHumans/MH_Femenino_Pruebas_01_FullBody",
  "destination": "/Game/NPC02_Revision"
}
```

```powershell
$env:NPC02_JOB = $jobJson
& $unrealCmd $proyectoLab -run=pythonscript "-script=$convertirVestuario" -EnablePlugins=PythonScriptPlugin,DataflowAgent -unattended -nullrhi -NoSound -nosplash -nop4
```

`$unrealCmd` apunta a `UnrealEditor-Cmd.exe`, `$proyectoLab` al `.uproject` existente y `$convertirVestuario` a [convertir_vestuario.py](../../../desarrollo/tools/metahuman/convertir_vestuario.py). La ejecución deja `NPC02_CONVERSION_OK` en el log al guardar el WI. Ante un fallo, las plantillas ya guardadas quedan en la carpeta de esa ejecución. Para reintentar, usar una nueva carpeta o revisar y retirar los resultados parciales de esa ejecución.

Para repetir la medición del V03, abrir el archivo V01 que contiene el Full Body e incorporar solo el objeto de prenda del V03 durante la medición.

```powershell
& $blender -b --factory-startup $blendV01 --disable-autoexec --python-exit-code 1 --python $auditarMalla -- --object Vestido --body MH_Femenino_Pruebas_01_FullBody --garment-blend $blendV03 --offset-m 0 -0.025 0.8 --weld-m 0.00001 --output $informeJson
```

Para V01, usar el mismo comando sin `--garment-blend`, `--offset-m` ni `--weld-m`. [auditar_malla.py](../../../desarrollo/tools/metahuman/auditar_malla.py) mide mallas base en memoria. El solape BVH cuenta caras únicas de vestido, con independencia del número de caras del cuerpo que intersectan. El ensayo local proyectó cada vértice sobre la normal más próxima del Full Body con desplazamiento `min(tope, max(0, 0.003 − distancia_orientada))`, en metros.

### Capturas reproducibles

Ejecutar [validar_uniforme_npc02.py](../../../desarrollo/tools/metahuman/validar_uniforme_npc02.py) con `UnrealEditor.exe`, `-ExecutePythonScript` y `-RenderOffscreen`. La variable `NPC02_CAPTURE_ROOT` identifica la carpeta de contenido del prototipo y `NPC02_CAPTURE_DIR` apunta a una carpeta de salida local. El script carga `MH_NPC02_Validacion` y el WI correspondiente, verifica el registro persistido y usa una escena sin guardar. Aplica las mediciones de los cinco perfiles, registra la posición del hueso de la cabeza y las dimensiones del Outfit reconstruido y genera las vistas frontal y de tres cuartos. Para comprobar los ajustes de cuerpo, comparar las medidas leídas después de aplicar los valores. El primer intento había alterado copias de las estructuras devueltas por Unreal y se descartó al detectar alturas repetidas.

## Evolución corporal en juego

UE 5.8 documenta Collections e Instances como experimentales. Permiten cocinar datos construidos y ensamblar selecciones en juego, incluida la ropa. Un pipeline puede redimensionar prendas en Build o Assembly. Los controles corporales que se ejercitaron aquí pertenecen al subsistema **de editor**. Quedan por demostrar por separado la generación de geometría corporal variable en un ejecutable cocinado, la recomposición del vestir sin defectos perceptibles y los costes de memoria y tiempo para NPC en juego. Se pueden evaluar variantes corporales preparadas frente al redimensionado en ensamblado. Magnitudes como peso o masa muscular necesitarían traducirse a medidas de cuerpo, con un control separado para cambios de distribución de volumen. [MetaHuman Collections 5.8](https://dev.epicgames.com/documentation/metahuman/metahuman-collections-in-unreal-engine?application_version=5.8) · [MetaHuman Instances y ensamblado en juego](https://dev.epicgames.com/documentation/metahuman/metahuman-instances-in-unreal-engine)

## Archivos

En el repositorio se entregan este informe, las métricas de prueba y los scripts en `desarrollo/tools/metahuman/`. Los cinco paquetes Unreal de V03 y las capturas para revisión artística quedan en el laboratorio local. Los recursos de juego, el personaje fuente y los paquetes de Fab se conservaron. Los paquetes de verificación y los datos de trabajo regenerables se retiraron tras guardar la evidencia.
