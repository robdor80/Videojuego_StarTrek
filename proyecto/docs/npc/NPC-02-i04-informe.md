# NPC-02 · Iteración 04 · Entalle, continuidad y conversión civil

4 de diciembre de 2026 · PR #248 en borrador · Base `4ab209cf8d02832bd7857195733561fe254ed896`. Ensayos en NPC_MetaHuman_LAB con Unreal 5.8.4 CL 58902052, Blender 5.2.2 LTS y RTX 4070 Laptop. R02 y el vestido original se conservan.

## Uniforme femenino

Se generaron tres Outfit Assets de tres tallas cada uno, con grados de entalle 0,39, 0,69 y 1,00. Se tomó el Alternativo V03 como referencia de silueta. Se usaron los huesos del Full Body para delimitar manga, torso, cadera y falda. La manga y el torso se acercaron a la superficie del cuerpo. La falda se estrechó radialmente para evitar que la pierna más cercana arrastrara el bajo. El bajo busto se redistribuyó hacia los vértices vecinos, principalmente en el plano tangente. La corrección redujo localmente su intensidad donde habría añadido cruces. Se verificaron 1.051 vértices, 2.002 caras, índices de material y 6.006 coordenadas UV de esquina por talla tras exportar y reimportar. Los Outfit Assets reutilizan las instancias de material y texturas de sus tallas de origen.

| Variante | Manga | Torso | Falda | Bajo busto |
| --- | ---: | ---: | ---: | ---: |
| R02 | 30,27 mm | 21,09 mm | 36,80 mm | 31,56 mm |
| Ceñido | 23,59 mm | 15,06 mm | 35,42 mm | 22,99 mm |
| Entallado | 17,31 mm | 10,00 mm | 34,44 mm | 16,41 mm |
| Muy ceñido | 11,66 mm | 5,77 mm | 33,43 mm | 12,39 mm |

Mediana de la distancia de vértice a piel en cada región del FBX estándar, en su Full Body fuente. Los nueve pares variante y anatomía en Unreal, Delgada, Estándar y Robusta, dieron cero cruces con Body y Face y cero autocruces en estático, a LOD 0. La falda se estrechó menos que mangas y torso. La lámina robusta deja visible el relieve bajo el busto. La decisión artística sigue abierta.

- [Estándar · frente, lateral y posterior](NPC-02-i04-img/NPC02_I04_01_estandar.jpg)
- [Delgada · frente, lateral y posterior](NPC-02-i04-img/NPC02_I04_02_delgado.jpg)
- [Robusta · frente, lateral y posterior](NPC-02-i04-img/NPC02_I04_05_robusto.jpg)

Para aislar el pliegue se muestreó la profundidad geométrica frontal en una cuadrícula de 4 mm alrededor del bajo busto robusto. El percentil 90 de la segunda diferencia entre muestras fue 3,02 mm en R02 y 3,17, 3,36 y 3,75 mm en las tres variantes. Ceñido redujo el pico de 12,50 a 10,58 mm, pero aumentó el P90. Cada FBX, su malla redimensionada en reposo y su captura CPU en la anatomía fuente dan prácticamente la misma medida. El defecto se puede medir en la geometría fuente. En este control ni los pesos ni el redimensionado explican el relieve de origen. La influencia de las normales en el sombreado final queda sin aislar. Reducir holgura en esta región no resolvió el pliegue.

## Continuidad entre tallas

Se mantuvieron fijas cuatro medidas a la vez y se probaron cuatro valores de la quinta, en los intervalos observados en I03. Las 24 muestras, incluidas las cuatro combinadas en recorrido inverso, dieron cero cruces y autocruces. Los cinco puntos de partida repetidos y su retorno al final seleccionaron Delgada. Las cuatro repeticiones del barrido de I03 coincidieron en tres puntos. En el punto combinado de 170,25 cm, I03 seleccionó Estándar e I04 seleccionó Delgada. Se confirmó la repetición de la misma entrada dentro de I04. La discrepancia entre sesiones permanece abierta.

| Variable aislada | Intervalo | Talla observada |
| --- | --- | --- |
| Estatura | 170–170,75 cm | Delgada en los cuatro puntos |
| Pecho | 82–83,5 cm | Delgada hasta 83 cm y Estándar a 83,5 cm |
| Cintura | 57–57,75 cm | Delgada en los cuatro puntos |
| Caderas | 90–91,5 cm | Delgada en los cuatro puntos |
| Grasa | −2 a −1,895 | Delgada en los cuatro puntos |

El cambio de pecho produjo 7,146 mm P90 de distancia simétrica entre superficies del vestido y 0,444 mm en el cuerpo. Sobre una anatomía idéntica a 170,5 cm se forzó una fuente por Outfit y se verificó igualdad geométrica de Body y Face. Las fuentes Delgada y Estándar de R02 diferían 7,416 mm P90 y 23,281 mm de máximo. Se reconstruyó Delgada directamente desde la malla estándar de R02 mediante la correspondencia UV del Full Body y una corrección local máxima de 1,885 mm. En la misma prueba, el P90 bajó a 3,975 mm y el máximo a 8,785 mm. El cambio usa el Outfit nativo y una fuente geométricamente coherente. En la selección automática el salto de pecho bajó de 7,146 a 3,478 mm P90 y el salto combinado inverso pasó de 6,755 a 3,254 mm. Los ocho perfiles repetidos dieron cero cruces y autocruces. R02 sigue disponible como control.

## MetaHuman Creator

Se abrió el MetaHuman de R02 en el editor de recursos y se cambió **Altura** de 175 a 170 cm desde **Cabeza y cuerpo → Parámetros de cuerpo**. Creator mostró 167,75 cm efectivos para el objetivo de 170 cm. El cuerpo y el uniforme se volvieron a montar. Tras estabilizar el render frontal no se observaron las dos placas laterales del cuello que aparecían en el actor automatizado reutilizado de I03. El valor se probó en memoria y el paquete R02 quedó sin guardar. El control visual cubre este cambio de interfaz. [Captura de Creator](NPC-02-i04-img/NPC02_I04_creator.jpg)

## Animación y LOD

Se muestrearon cinco instantes de marcha, cinco de carrera y cinco de Body ROM. Las articulaciones observadas cambiaron hasta 49,29 cm en marcha, 108,25 cm en carrera y 87,29 cm en ROM. El vestido exportado por el lector CPU permaneció en su posición de reposo en las quince muestras. Forzar el vínculo de pose de Chaos Cloth al Body no cambió la medición. El render también muestra piel atravesando torso, hombros y falda. Se midieron de 180 a 233 cruces por muestra, con el Body animado y la prenda en reposo. El ensayo queda fallido para ajuste dinámico y no permite atribuir los cruces a una falda correctamente animada. [Lámina de movimiento](NPC-02-i04-img/NPC02_I04_movimiento.jpg)

El recorrido solicitado 0–1–2–3–0 se probó con LODSync y con nivel forzado en los componentes. El lector informó LOD 0 en los cinco pasos. Este resultado deja pendientes LOD 1–3 y su transición en un actor ensamblado para animación. Sentarse y subir o bajar escaleras siguen pendientes. El grafo actual importa y transfiere pesos a la malla de render con `bImportSimMesh=False`. Para evaluar simulación localizada de falda hace falta una malla de simulación, fijación en cintura y colisiones con el cuerpo, después de resolver el seguimiento esquelético. La elección artística y la validación en una build cocinada siguen abiertas.

## Ropa civil externa

Se identificó `red_leather_jacket.glb` y se auditó la envolvente de la chaqueta. Se repararon duplicados coincidentes a 10 µm. La reparación pasó de 4.243 a 3.818 vértices, mantuvo 7.504 caras y redujo las aristas de borde de 948 a 138. Conservó la secuencia UV por esquina y dejó cero caras degeneradas y aristas no manifold. La alineación ajustó escala y torso, y reorientó progresivamente las mangas hacia las muñecas del cuerpo de referencia. La corrección local con objetivo de 4 mm redujo los contactos con el cuerpo, pero aumentó los autocruces. En la delgada, el perfil anatómico Normal de I03 redujo los cruces de 94 a 56, con 4.270 autocruces. Ese perfil también requiere reparar la geometría antes de utilizarlo. Los FBX se conservan como diagnóstico.

| Referencia | Cruces tras ajuste en Blender | Autocruces tras ajuste |
| --- | ---: | ---: |
| Femenina estándar | 110 | 4.108 |
| Femenina delgada | 94 | 4.195 |
| Femenina robusta | 228 | 5.780 |
| Masculina | 137 | 5.401 |

La referencia masculina se exportó desde un MetaHuman paramétrico con `Masculine/Feminine=-2`. La correspondencia UV y topológica del cuerpo se pudo resolver. Es una confirmación del transporte entre referencias en Blender. El Outfit de las tres tallas femeninas también se vistió en previsualización para este cuerpo masculino, con 231 caras en cruce. Su ajuste sigue fallido.

Se importó el GLB original con Interchange y se conservaron el material y sus tres texturas en Unreal. El lote construyó los Cloth Assets mediante `InpaintWeights`, el Outfit Asset multitalla y el Wardrobe Item. El artículo quedó persistido y vestido en una copia de validación. Al reabrir el recurso en Creator, la chaqueta apareció equipada con los defectos de ajuste visibles. [Captura de la chaqueta en Creator](NPC-02-i04-img/NPC02_I04_creator_chaqueta.jpg) En el conjunto multitalla se midieron 120, 104 y 230 caras en cruce sobre las tres anatomías femeninas. Se usó la envolvente exterior y quedaron pendientes camiseta interior, hombreras, botones, cremallera y revisión visual completa de texturas. El vestido civil `sci-fi_dress_for_metahuman.glb` se probó como alternativa de una sola pieza. Tiene 2.962 vértices. Quedaron 178 cruces tras el primer ajuste y se descartó esa salida para equipamiento. [Lámina de la primera conversión de chaqueta, una talla](NPC-02-i04-img/NPC02_I04_chaqueta.jpg)

## Eficiencia

| Operación medida | Tiempo o tamaño |
| --- | ---: |
| Auditoría de la envolvente en Blender, incluido arranque | 2,90 s |
| Preparación automatizada de la envolvente estándar desde GLB | 1,58 s |
| Generación de las dos tallas femeninas adicionales, incluido arranque | 17,69 s y 7,75 s |
| Importación de los recursos fuente de chaqueta en Unreal | 6,17 s |
| Conversión de chaqueta en una talla | 44,16 s |
| Conversión de chaqueta en tres tallas con el lote | 104,48 s |
| Conversión y equipamiento de cada variante del vestido | 99,22–111,21 s |
| Outfit, Cloth, Wardrobe y mallas de la chaqueta multitalla | 66,64 MB |
| Material y recursos originales importados de la chaqueta | 15,62 MB |
| Outfit, Cloth, Wardrobe y mallas de cada variante del vestido | 59,13 MB |

Los tamaños excluyen la copia de personaje de previsualización, de unos 110,89 MB por variante. Los tiempos se tomaron durante la iteración, con carga de editor y compilación de recursos variable. No son un benchmark de runtime. La preparación manual consistió en identificar la pieza textil, estimar transformaciones de pose y escala, elegir el perfil y examinar costuras y materiales. La duración de esas intervenciones no se cronometró. Una vez fijadas las entradas, el lote procesa destinos independientes y escribe tiempo y estado de cada trabajo. Conserva los destinos logrados y registra los fallos para repetirlos en un destino nuevo.

## Reconstrucción

1. Exportar a FBX los Full Body Estándar, Delgada y Robusta de [I02](NPC-02-i02-multitalla.md). Conservar las tres fuentes R02 o reconstruirlas con [I03](NPC-02-i03-precision.md).
2. Ejecutar [entallar_uniforme.py](../../../desarrollo/tools/metahuman/entallar_uniforme.py) en Blender en segundo plano, tras `--` pasar el FBX R02 de la talla, el FBX del Full Body, el FBX nuevo de salida y `--strength` de 0,39, 0,69 o 1,00 usando punto decimal. [Lote de conversión de las variantes](NPC-02-i04-uniforme-lote.json).
3. Para reproducir la talla Delgada coherente, ejecutar [ajustar_talla.py](../../../desarrollo/tools/metahuman/ajustar_talla.py) con el FBX estándar de R02, los cuerpos fuente Estándar y destino Delgada, y `fit` con `clearance_mm=1.5`, `max_local_mm=25` y `correction_steps=30`. Convertir usando el material template delgado y el Full Body delgado originales. Para forzar la comparación de fuentes, generar un Outfit de una sola talla por fuente bajo destinos distintos y capturar la misma anatomía en ambos.
4. Para la chaqueta, ejecutar [preparar_chaqueta_roja.py](../../../desarrollo/tools/metahuman/preparar_chaqueta_roja.py) con GLB, Full Body estándar y salida FBX. Usar el FBX obtenido como origen para `ajustar_talla.py`, con `clearance_mm=4`, `max_local_mm=28` y `correction_steps=22`. Importar primero el GLB original mediante Interchange para obtener el material. La ruta documentada del material se resuelve mediante la StaticMesh de plantilla. El [lote de chaqueta](NPC-02-i04-chaqueta-lote.json) corresponde al diagnóstico efectuado. Para producción, pasar el informe `fit_report` para activar el rechazo de cruces y defectos.
5. Ejecutar [ejecutar_lote_npc02.py](../../../desarrollo/tools/metahuman/ejecutar_lote_npc02.py) en Unreal con `NPC02_BATCH`, PythonScriptPlugin y DataflowAgent. Colocar el JSON junto a los FBX o resolver las rutas relativas de cada talla. Usar destinos nuevos dentro de NPC_MetaHuman_LAB.
6. Ejecutar [validar_uniforme_npc02.py](../../../desarrollo/tools/metahuman/validar_uniforme_npc02.py) con el destino, un directorio de captura y el JSON de [barrido](NPC-02-i04-barrido.json), [uniforme](NPC-02-i04-perfiles.json) o [civil](NPC-02-i04-civil-perfiles.json). Para diagnóstico de R02 activar `NPC02_CAPTURE_SKINNING=1` y `NPC02_CAPTURE_MOTION=1`. Repetir en otra carpeta con `NPC02_CAPTURE_MOTION_BIND_LEADER=1` para el control explícito. Usar [medir_pose.py](../../../desarrollo/tools/metahuman/medir_pose.py) para cruces, desplazamiento y transiciones, y [medir_bajo_busto.py](../../../desarrollo/tools/metahuman/medir_bajo_busto.py) con FBX fuente y OBJ de reposo y animado para cuantificar el relieve.

Los ensayos del laboratorio generaron FBX, capturas, OBJ de componentes, exportaciones T3D, registros y una compilación del complemento de diagnóstico. Los resultados detallan el inventario de limpieza y el volumen retenido. Los FBX y paquetes candidatos de Unreal se mantienen para la revisión artística y para repetir las pruebas abiertas. [Resultados estructurados](NPC-02-i04-resultados.json)
