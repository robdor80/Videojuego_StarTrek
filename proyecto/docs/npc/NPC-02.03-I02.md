# NPC-02.03-I02 · Generalización y validación funcional del conversor

5 de diciembre de 2026 · MSI · `NPC_MetaHuman_LAB` · Base auditada `158e82f45150bce07f47de27cb8bcedc529f9888` · Blender 5.2.2 LTS · Unreal Engine 5.8.4 CL 58902052. [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248) · [Resultados estructurados](NPC-02.03-I02-resultados.json)

El mismo motor se aplicó a tres fuentes externas inéditas en el ajuste del conversor. Las tres quedan en **C para este lote**. La soldadura cerró costuras reales en la chaqueta y en el mono. El ajuste eliminó los contactos con el cuerpo delgado en la falda y conservó cruces de la propia tela suficientes para rechazarla. Las tres prendas se detuvieron antes de generar Outfit. La ausencia de piel atravesando tejido sigue siendo requisito de aceptación.

## Selección, ajuste y filtro estático

| Prenda y malla elegida | Triángulos | Contactos con cuerpo, antes → después | Pares de autocruces, antes → después | Resultado y coste Blender |
| --- | ---: | ---: | ---: | --- |
| Superior · `tommy_hilfiger2_jacket.glb`, `jacket_low_Jacket_M_0` | 3.863 | 560 → 409 | 0 → 199 | **C.** Envolvente con piel visible en pecho, hombros y brazos. 0,936 s. |
| Inferior · `Bodysuit and Skirt`, `fit.fbx`, `skirt01` | 43.600 | 154 → 0 | 2.625 → 2.910 | **C.** Pliegues y capas con cruces; la cintura queda separada. 1,862 s. |
| Cuerpo completo · `agent_bodysuit_female.glb`, `Object_6` | 7.790 | 386 → 105 | 29 → 471 | **C.** Piel visible en espalda y defectos de ajuste cerca de mangas, entrepierna y bajos. 0,880 s. |

Cada ensayo principal pasó los controles iniciales de presupuesto, UV y topología de `preparar_geometria.py`. El inventario examinó también una chaqueta más densa, pantalones previamente inventariados, vestidos y otro mono. Los resultados recogen las variantes exploratorias y rechazos de topología. El modo de diagnóstico exportó las tres mallas de la tabla para inspección, con estado de aceptación falso.

- **Chaqueta.** Se eligió la envolvente y se dejaron fuera cuatro componentes de cremallera y solapa. Se usó el cuerpo masculino, escala XYZ `[0.165, 0.18, 0.19]`, traslación en metros `[0, -0.013, 0.11]`, giro cero, holgura de 4 mm, conservación de 0,93 y desplazamiento máximo de 55 mm.
- **Falda.** Se extrajo `source/fit.fbx` del ZIP y se usó solo `skirt01`. El mejor control mostró cero contactos con la referencia delgada. Usó escala `[1.25, 1.25, 1]`, traslación `[0, -0.045, 0]`, giro cero, holgura de 4 mm, conservación de 1 y límite de 15 mm. La muestra estándar equivalente dejó 46 caras en contacto y 2.863 autocruces.
- **Mono.** Se eligió la malla única, referencia estándar, escala `[1.18, 1.18, 1]`, traslación `[0, -0.019, -0.03]`, giro cero, holgura de 4 mm, conservación de 1 y límite de 60 mm. El eje de cada pierna se obtuvo de los huesos de muslo, rodilla y tobillo de la referencia.

Codex seleccionó objetos y referencias, fijó transformaciones globales y ejecutó barridos acotados. La intervención directa del usuario y la edición manual de vértices fueron de 0 s en las tres prendas. Los tiempos de la tabla incluyen importación, preparación, ajuste y exportación del FBX diagnóstico, excluido el arranque de Blender. El tiempo de selección y revisión de Codex no se cronometró por prenda.

![Comparativa de las tres prendas en reposo a partir de sus mallas de diagnóstico](NPC-02.03-I02-img/ajuste-reposo.jpg)

### Reparaciones, autocruces y materiales

- La soldadura a 10 µm unificó 184 vértices en la chaqueta y 281 en el mono. Las aristas de borde bajaron de 425 a 71 y de 780 a 242, respectivamente. La falda era una superficie cerrada y la soldadura dejó su geometría intacta. Las tres conservaron la cantidad de triángulos. El barrido no encontró giros de diagonal aplicables. Sigue pendiente demostrar una mejora de deformación por retopología en una prenda real.
- La falda reprodujo la regresión del filtro de tallas con la misma referencia como origen y destino, desplazamiento cero, cero cruces con cuerpo y **2.910 → 2.910** autocruces. `ajustar_talla.py` devolvió error y no escribió el FBX. El importador nativo también rechaza un informe con autocruces residuales, aunque el valor coincida con el de partida.
- El FBX diagnóstico conservó los nombres `Jacket_M`, `Skirt_M` y `material_0`. Se conservaron los triángulos UV de la chaqueta y del mono a cinco decimales. La falda de origen incluía 21.778 cuadriláteros. Su FBX triangular conservó la capa UV, con diagonales distintas en parte de las caras respecto a la triangulación de importación. La chaqueta y el mono perdieron al menos un enlace de imagen en el paso de GLB a FBX. Los mapas de normal y oclusión de la falda están separados en el ZIP y quedaron sin asociar. La lámina muestra geometría con colores diagnósticos. La validación de PBR en Unreal queda pendiente para candidatas aceptadas.

## Validación dinámica de nuevas prendas

**SKIP en las tres prendas.** El filtro estático excluyó los tres FBX. Para comprobar la medición dinámica y la cobertura se usaron recursos ya nativos e independientes del lote. El chándal de Epic se evaluó en Creator, a LOD 0, en la anatomía del personaje de prueba y en un perfil delgado de 168 cm. Se capturaron 42 muestras entre marcha, carrera, Body ROM y descenso a asiento sintético, incluyendo su instante inicial. Body ROM incluye flexión de miembros y elevación de brazos. El asiento sintético cubre descenso y permanencia, sin levantamiento. El resultado estructurado conserva las medidas por muestra y distingue los contactos BVH, los autocruces y los indicadores de deformación. Los contactos geométricos requieren inspección visual para atribuirles piel visible. El ensayo del control no otorga ninguna aprobación a las tres prendas externas.

## Máscara por regiones

El modo regional toma capturas completas de Creator a LOD 0. Vincula cada muestra al Outfit, Wardrobe Item, personaje y pose. Comprueba las huellas SHA-256 de las cuatro entradas corporales y de vestuario de cada muestra y rechaza mezclas de Outfit o Wardrobe Item. El informe vincula también la huella del PNG a esa cobertura.

La orientación de las caras del OBJ se corrige al cargarlo. En las capturas, el UV0 corporal pertenecía al tile `[1, 0]`. El generador lo normaliza según el muestreo nativo y rechaza capturas que cruzan tiles. La prueba regional deja en blanco los contactos con cuerpo, los autocruces, las caras que colapsan por debajo del 35 % del área o que estiran una arista por encima del 150 % del bind y su entorno. Para las demás caras exige impactos salientes sobre tejido a 1–35 mm, margen de abertura de 15 mm, paso de 4 mm y erosión final de un píxel. Las regiones dudosas y los UV compartidos con piel descubierta prevalecen en blanco. La intersección entre poses y anatomías reduce el resultado a la cobertura común. [Mecanismo nativo de Epic](https://dev.epicgames.com/documentation/metahuman/testing-and-configuring-your-parametric-outfit-asset?lang=en-US)

| Control | Muestras combinadas | Resultado |
| --- | ---: | --- |
| Chándal de Epic, estricto | 10, dos anatomías | Bloqueó todas las muestras con contactos y dejó cero píxeles negros. |
| Chándal de Epic, regional | Las mismas 10 | 13.118 píxeles negros a 512² y 1.173–1.178 triángulos completamente cubiertos según la anatomía. 95,94 s. |
| Vestido entallado I04, regional | Cuatro, dos instantes de ROM en dos anatomías | 123.427 píxeles negros a 1.024² y 2.911–2.919 triángulos completamente cubiertos. 35,66 s. |

Se reconstruyó el vestido en Blender a 15,53 s desde las mallas evaluadas en Creator. En las dos anatomías se comparó el vestido antes y después de retirar solo las caras cubiertas, desde tres vistas por anatomía. Ningún píxel cambió más de 12 niveles por canal en esas seis comparaciones. Se mantuvieron los márgenes de las aberturas y la deformación de manga siguió visible. La revisión cubre esas vistas y poses, con material diagnóstico opaco. La cobertura regional sigue siendo un diagnóstico. `convertir_vestuario.py` bloquea su asignación automática.

![Vestido antes y después de retirar las caras candidatas de la máscara regional](NPC-02.03-I02-img/mascara-regional.jpg)

## Personaje ensamblado

Se compararon dos copias del mismo MetaHuman, con `OA_DefaultGarment` de Epic y con el `Body Hidden Face Map` de control asignado o retirado del Wardrobe Item. Se usó **Optimized High** sin RHI. La variante con mapa registró errores al rehacer enlaces de Control Rig facial. Se obtuvieron ambos actores con recursos de cuerpo, cara y ropa independientes tras desactivar el horneado de materiales y de pelo en memoria para esta prueba.

| Estado del recurso corporal | Vértices LOD 0 | LOD 1 | LOD 2 | LOD 3 |
| --- | ---: | ---: | ---: | ---: |
| Ensamblado con mapa | 25.658 | 6.826 | 3.332 | 964 |
| Ensamblado sin mapa | 32.336 | 8.568 | 3.974 | 1.239 |

Los recuentos se tomaron de las mallas ensambladas en el editor. En **Play in Editor**, se verificó la referencia de `Body` en tres estados. Al ocultar la ropa, el actor conservó el recurso recortado. Al llamar a `SetSkeletalMeshAsset` con el cuerpo del segundo actor, el componente pasó a referenciar la malla completa. La sonda de render quedó indisponible bajo NullRHI, por lo que la inspección de ejecución comprobó referencias y visibilidad del componente.

Si un atuendo deja piel al descubierto en una zona eliminada por el ensamblado anterior, el recurso del cuerpo debe sustituirse por uno compatible o volver a ensamblarse. Para un cambio los recursos nativos permiten conservar cuerpos ensamblados por atuendo o mantener un cuerpo completo y evaluar una máscara de material en ejecución. La actualización de material que usa Creator es reversible en su vista previa. La prueba en ejecución se limitó a sustituir el recurso corporal en PIE. Quedan pendientes el render y una build cocinada. [Ensamblado y eliminación de caras en MetaHuman](https://dev.epicgames.com/documentation/metahuman/testing-and-configuring-your-parametric-outfit-asset?lang=en-US)

## Reproducción

1. Ejecutar `blender -b --factory-startup --python-exit-code 1 --python ajustar_superficie.py -- FUENTE CUERPO SALIDA.fbx AJUSTE.json`. Los ajustes íntegros por prenda se incluyen en el resultado estructurado. Usar `geometry.min_triangle_quality=0.3`, `geometry.max_edited_fraction=0.03` y `weld_m=0.00001`. Activar `diagnostic` únicamente para inspeccionar mallas rechazadas.
2. Para la regresión de talla, usar el FBX diagnóstico de `skirt01` y la misma referencia delgada en `source_body` y `target_body`, con `clearance_mm=0` y `max_local_mm=0`. Ejecutar `ajustar_talla.py` con `diagnostic_export` omitido.
3. En una copia de `NPC_MetaHuman_LAB`, compilar y habilitar `NPC02MeshProbe`. Ejecutar `validar_creator_npc02.py` con `NPC02_CREATOR_JOB`, `export_basis=true` y `export_body_uv=true`. Para medir las poses usar `medir_pose.py --creator`. Los parámetros de captura y la topología de malla quedan registrados en el JSON.
4. Generar la máscara con `blender -b --python-exit-code 1 --python generar_mascara_corporal.py -- MUESTRAS.json SALIDA.png`. En modo `regional` cada entrada identifica el `creator.json`, `item`, `clip` y número de `frame` desde cero. En modo `strict` conserva la entrada histórica por pares de geometría y UV. Confirmar el tile informado y revisar la cobertura en los fotogramas y las aperturas antes de una eventual asignación nativa.

## Recursos y siguiente actuación

La compilación de la sonda verificable, con PCH y Unity desactivados, tardó 18,75 s en su última pasada de código entregado. Se corrigió una inclusión de cabecera que impedía compilar sin PCH. El control de ensamblado y PIE tardó 147,78 s y el mayor uso residente de Unreal observado fue 24,5 GB. Unreal utilizó la caché compartida de Zen. Al cierre, Windows tenía 9,74 GB asignados al archivo de paginación. No se atribuye toda la variación de espacio libre a los artefactos del ensayo.

La revisión automática bloqueó el borrado acotado de los temporales del ensayo. Quedan aproximadamente **843 MB** dentro de la copia local del laboratorio, incluidos `I02_trabajo`, una caché de registro de assets generada durante la prueba y las configuraciones de sesión identificadas en el resultado estructurado. La DLL y el manifiesto originales de la sonda se restauraron y se verificaron por hash. Los temporales son regenerables y los resultados publicados son independientes de ellos. El intento de limpieza recuperó 0 bytes. Los 4,95 GB enviados a la Papelera en la iteración anterior siguen fuera del cómputo de espacio recuperado.

La siguiente actuación es preseleccionar fuentes con pose, material y capa exterior utilizables. Conviene automatizar la alineación de mangas y piernas por hitos antes del ajuste local y repetir la criba en al menos dos anatomías. Cualquier candidata estática debe pasar marcha, carrera, ROM, asiento y levantamiento sobre esas anatomías, con inspección de la piel y la deformación. La fase NPC-02.03 sigue abierta. El empaquetado definitivo MHPKG queda fuera de esta iteración.
