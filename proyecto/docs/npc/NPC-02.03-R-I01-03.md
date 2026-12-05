# NPC-02.03-R-I01-03 · Motor de conversión de prendas

5 de diciembre de 2026 · MSI · `NPC_MetaHuman_LAB` · Base `aa9c117a9b24445f490032829376536991f14eac` · Blender 5.2.2 LTS · Unreal Engine 5.8.4 CL 58902052. [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248)

El Alternativo V03 pasó del archivo original de Blender a un Wardrobe Item nativo con el mismo conversor que procesó las dos tallas de la Basic. El ajuste automático del V03 resolvió 382 cruces de partida. La Basic original, Runner y la envolvente de la chaqueta roja activaron los criterios de rechazo de la pasada automática. El control de Creator detectó contactos y deformación en los candidatos, por lo que la ocultación corporal sigue limitada a pruebas de integración.

## Auditoría y capacidades del conversor

| Operación | Automatización y parámetros de entrada | Intervención que sigue pendiente |
| --- | --- | --- |
| Recepción y auditoría | Blender importa FBX, GLB y objetos de BLEND. El auditor existente localiza bordes, duplicados, defectos de UV, materiales y cruces en reposo. El flujo de ajuste acepta una malla FBX por nombre cuando el archivo incluye varias. | Elegir la pieza vestible, comprobar unidades, orientación, pose de referencia, escala y orden de las capas. |
| Preparación geométrica | La opción `geometry` localiza triángulos estrechos y aristas largas en milímetros, islas conectadas, bordes con valencia irregular, vértices interiores no manifold, caras duplicadas y degeneradas, y errores de orientación. El informe conserva las 16 zonas de mayor riesgo. Permite retirar geometría suelta dentro de un presupuesto y girar diagonales locales si mejora la forma del par de triángulos. | Resolver costuras o paneles incompatibles y geometría multicapa. Decidir qué límites de densidad y reparación corresponden al lote. |
| Ajuste a cuerpo y tallas | Se reutiliza el ajuste radial y la corrección por contacto de `ajustar_superficie.py`. `ajustar_talla.py` conserva el trasvase por correspondencia UV entre referencias. `reparar_autocruces.py` sigue disponible para incidencias finales acotadas. | Elegir Full Body por talla, categoría, alineación, holgura y máximo desplazamiento. Evaluar aspecto, patrón y cambios de talla. Los ajustes especializados anteriores aportan referencias y parámetros reproducibles. |
| Importación y Outfit | Se reutilizan Dataflow, transferencia de pesos `InpaintWeights`, Cloth Asset de render por talla, plantilla nativa de Outfit redimensionable y Wardrobe Item. El lote devuelve estado por destino. El informe geométrico rechaza un FBX fallido y comprueba su huella SHA-256 cuando el informe la incluye. `material_map` puede completar o reemplazar la correspondencia por slots de una plantilla. | Seleccionar las instancias PBR y sus slots. Comprobar las texturas referenciadas y la selección de talla. Usar un destino nuevo para cada reintento tras una importación parcial. |
| Animación y cobertura | El capturador de Creator aporta la malla evaluada, el bind y UV0 de render del cuerpo. La medición conserva los cruces y autocruces existentes y añade colapso de área por debajo del 35 % del bind y alargamiento de arista por encima del 150 %, por región. El generador de máscara combina cobertura por pose y anatomía. | Fijar poses representativas, verificar aberturas y revisar acabados. Quedan pendientes aceptación visual, asiento, más anatomías y LOD. |

La preparación acota el presupuesto inicial a 100.000 triángulos por defecto y el cambio local a un 2 % de elementos equivalentes al número de caras. La prueba usó 3 %. Una arista candidata debe pertenecer a dos caras coplanares, tener una nueva diagonal interior y respetar los materiales, las aristas marcadas y la interpolación de todas las capas UV. Se conservan las coordenadas y los contornos existentes. Si la malla trae atributos de esquina ajenos al UV, entre ellos normales personalizadas, se evita girar sus diagonales. La soldadura por proximidad sigue siendo un parámetro explícito anterior al control de topología. El presupuesto, los criterios de borde y los contactos del ajuste deciden el rechazo de la pasada. Las medidas de calidad y longitud señalan dónde revisar la distribución de malla.

Se reutilizaron los scripts de [auditoría](../../../desarrollo/tools/metahuman/auditar_malla.py), [ajuste](../../../desarrollo/tools/metahuman/ajustar_superficie.py), [tallas](../../../desarrollo/tools/metahuman/ajustar_talla.py), [conversión](../../../desarrollo/tools/metahuman/convertir_vestuario.py), [lote](../../../desarrollo/tools/metahuman/ejecutar_lote_npc02.py), [captura de Creator](../../../desarrollo/tools/metahuman/validar_creator_npc02.py) y [medición](../../../desarrollo/tools/metahuman/medir_pose.py). El flujo de render esquelético se ensayó sin simulación.

## Validación de geometría en Blender

El lote reúne camisetas de distinta densidad, un vestido con bajo y abertura lateral y una chaqueta con mangas y abertura delantera. Para separar el límite de ajuste del límite de conversión se repitieron muestras ya alineadas y preparadas de iteraciones anteriores. Los intentos desde fuente original se indican por separado.

| Entrada | Triángulos | Cruces con cuerpo al entrar → al salir / autocruces al salir | Resultado |
| --- | ---: | --- | --- |
| Alternativo V03 `Vestido`, BLEND original | 2.004 | 382 → 0 / 0 | PASS de ajuste. 106 aristas de borde tras soldadura, 33 triángulos de calidad baja y 35 mm de desplazamiento máximo. El FBX pasó a Unreal con informe vinculado por SHA-256. |
| Vestido entallado I04, FBX de control | 2.002 | 0 → 0 / 0 | PASS. 104 aristas de borde y 0,974 mm de desplazamiento máximo. Se convirtió y midió en Creator. |
| Basic, FBX original de Fab | 2.800 | 463 → 109 / 121 | FAIL de la pasada automática con la alineación masculina ya conocida y máximo de 80 mm. |
| Basic, dos FBX ya preparados | 2.800 por talla | 0 → 0 / 0 en ambas | PASS estático. Conservó 128 aristas de borde por talla. El diagnóstico señaló 24 triángulos de calidad baja en la femenina y 19 en la masculina. |
| Runner, FBX de ensayo | 9.742 | SKIP antes de ajustar | FAIL. Se encontró un vértice de borde de valencia irregular y se señalaron 1.403 triángulos de calidad baja. |
| Chaqueta roja, envolvente del ensayo I04 | 7.504 | SKIP antes de ajustar | FAIL. Dos vértices interiores no manifold y 1.142 triángulos de calidad baja. Una ejecución anterior al control de vértices registró 110 → 187 cruces y 3.914 autocruces dentro de 30 mm. |

Los FBX reales ensayados no obtuvieron giros de diagonal con el criterio conservador. En un control geométrico se giraron dos diagonales y los triángulos de calidad baja bajaron de 25 a 23. Se conservaron los vértices, el perímetro, el área y las dos capas UV. Las variantes con costura marcada, cambio de material o UV no afín protegieron la diagonal. El control de deformación detectó los 800 triángulos del patrón que se colapsaron en área y se estiraron en una dirección. Estos controles comprueban la operación local. Queda por demostrar una mejora de animación atribuible a la retopología en una prenda real.

## Conversión nativa y poses de Creator

El Outfit de dos tallas de la Basic se generó en 60,19 s. El vestido entallado se generó en 39,87 s en el commandlet con su máscara estática de ensayo. El primer intento del vestido falló porque la plantilla resolvía a nulo el material de un slot. El mapa explícito restauró las instancias de los slots y mantuvo la correspondencia por nombre. El Alternativo V03 desde BLEND generó su propio Outfit y Wardrobe Item en 30,98 s. Un control que suministró un informe de Runner rechazado se detuvo antes de crear recursos.

En la anatomía femenina riggeada, Creator evaluó cinco instantes con el mismo controlador de animación y LOD 0. Cada celda muestra cruces con el cuerpo y pares de autocruces sobre la malla esquelética evaluada.

| Muestra | Basic preparada | Vestido entallado |
| --- | ---: | ---: |
| Marcha a 1,000 s | 7 / 25 | 7 / 6 |
| Carrera a 0,625 s | 12 / 1 | 18 / 0 |
| Body ROM a 0,000 s | 23 / 37 | 22 / 29 |
| Body ROM a 15,528 s | 1 / 12 | 4 / 0 |
| Body ROM a 23,998 s | 0 / 2 | 0 / 58 |

A 15,528 s el criterio de estiramiento señaló 335 caras de la Basic y 226 del vestido. El criterio de colapso señaló 18 y 12, respectivamente. Son indicadores sobre la malla, pendientes de interpretación visual por zona y animación. Las dos prendas fallaron el control estricto que habilita una máscara dinámica. El Alternativo V03 convertido desde fuente se comprobó también en Creator. Dio 26 cruces con el cuerpo en las dos muestras de Body ROM y 76 y 4 pares de autocruces, respectivamente.

## Body Hidden Face Maps

El script de [generación](../../../desarrollo/tools/metahuman/generar_mascara_corporal.py) lanza rayos salientes desde una cuadrícula de muestras de cada triángulo corporal. Exige una superficie de ropa cercana y orientada de forma compatible. Las aristas abiertas y las discontinuidades actúan como zonas de exclusión. El píxel queda blanco si alguna cara descubierta comparte su UV, si alguna muestra lo deja expuesto o si cae en el margen de seguridad del raster. La imagen se entrega en gris binario de 8 bits con blanco para conservar y negro para ocultar. La asignación a `MetaHumanOutfitEditorPipeline` usa el complemento existente, con desplazamiento de geometría en cero y el umbral nativo. Unreal 5.8 solo descarta un triángulo cubierto completamente según el muestreo nativo. [Documentación de Epic sobre Body Hidden Face Map](https://dev.epicgames.com/documentation/metahuman/testing-and-configuring-your-parametric-outfit-asset?lang=en-US) · [API de salida del Outfit de Unreal 5.8](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MetaHumanDefaultPipeline/FMetaHumanOutfitPipelineAssembly-_1)

| Comprobación | Resultado |
| --- | --- |
| Cobertura estática Basic, dos referencias | PASS como candidato geométrico. FBX femenina y masculina sin contactos. El mapa común de 1.024² tiene 230.825 píxeles negros y 7.194 triángulos completamente negros por referencia. |
| Cobertura estática vestido entallado, una referencia | PASS como candidato geométrico. 232.828 píxeles negros y 6.973 triángulos completamente negros. |
| Aberturas y UV compartidas | PASS del control. Al abrir un hueco interior en el patrón, los píxeles negros bajaron de 41.616 a 30.982 y se conservó el margen blanco. Un solape UV con geometría descubierta dejó cero píxeles negros. Otro control con 30 caras en cruce bloqueó el mapa. |
| Cobertura dinámica a partir de UV0 corporal de Creator | FAIL en Basic y vestido entallado. Las cinco muestras de cada prenda activaron contactos o autocruces. Ambos informes dieron cero píxeles candidatos. |
| Importar, asignar y retirar el campo nativo | PASS en laboratorio. Se importó y guardó la textura de cada prenda en su Wardrobe Item. Se retiró y reasignó la textura de la Basic con el setter nativo. A LOD 0, las diez capturas OBJ de cuerpo y prenda de Basic con mapa y sin mapa coincidieron byte por byte. |
| Reequipado en Creator | PASS en tres aperturas sucesivas de copias del mismo personaje. El material corporal leyó `HideMaskTexture` blanca, luego la textura del Wardrobe Item con mapa y, al volver a equipar la variante sin mapa, la textura blanca. El ensayo recreó la vista previa en cada apertura. |
| Ensamblado y ejecución | SKIP. El pipeline de Epic consume estos mapas al ensamblar y puede eliminar triángulos del recurso derivado. Para comprobar un cambio en el juego se necesitan variantes ensambladas con y sin recorte sobre el cuerpo separado. Cambiar solo el componente de ropa en ejecución deja el recorte de una malla ya ensamblada. Quedan por medir la reconstrucción o sustitución del cuerpo, los LOD, las aberturas visibles y un cambio de atuendo en una build. |

Para el FBX combinado del laboratorio se identificó el tile corporal `[1, 0]` por la extensión geométrica de sus caras. El mapa del FBX es una propuesta para comprobar en el UV0 del cuerpo separado. Los rayos usaron holgura máxima de 35 mm, margen de abertura de 15 mm y paso de 4 mm. Las muestras capturadas de Creator usan directamente el UV0 de la malla evaluada. El criterio conserva aberturas medidas en las muestras. La comprobación visual en fotogramas intermedios, otras formas corporales y otros LOD sigue pendiente.

## Reproducción

1. Ejecutar `blender -b --factory-startup --python-exit-code 1 --python ajustar_superficie.py -- PRENDA CUERPO SALIDA.fbx AJUSTE.json`. Para las entradas preparadas usar `clearance_mm=0`, `preserve=1`, `weld_m=0.00001`, `max_mm=30`, `geometry={"min_triangle_quality":0.3,"max_edited_fraction":0.03}`. Seleccionar `category="vestido"` y `object="Vestido"` para el FBX I04 con cuerpo incluido. Para el Alternativo V03 BLEND usar el objeto `Vestido`, `offset_m=[0,-0.025,0.8]`, `clearance_mm=3`, `preserve=0.82` y `max_mm=35`. Para Basic original usar el FBX `t_shirt_market.fbx`, cuerpo masculino, `offset_m=[0,0.015,0.875]`, `clearance_mm=5`, `preserve=0.82` y `max_mm=80`.
2. En la copia del laboratorio ejecutar `ejecutar_lote_npc02.py` con `NPC02_BATCH`, un destino nuevo por prenda y `sizes` con nombre, `body`, `fbx`, `fit_report` y `material_template` o `material_map`. Basic usó `t_shirt_market` como plantilla. El vestido usó las instancias de `/Game/Uniformes_Pruebas/` con nombres `Fabric059_2K-PNG_NORMAL`, `Uniforme_Costura_Negra`, `Cuello_Negro` y `Uniforme_PBR_Negro`.
3. Compilar `NPC02MeshProbe` y habilitarlo en el laboratorio junto con DataflowAgent y PythonScriptPlugin. Ejecutar `validar_creator_npc02.py` con `NPC02_CREATOR_JOB`, un MetaHuman riggeado, los Wardrobe Items y `export_basis=true`, `export_body_uv=true`. Para reproducir las cinco muestras usar `fractions={"marcha":[0.25],"carrera":[0.25],"rom":[0,0.55,0.85]}`. Medir con `blender -b --python medir_pose.py -- CAPTURAS INFORME.json --creator`.
4. Ejecutar `blender -b --python generar_mascara_corporal.py -- MUESTRAS.json SALIDA.png`. Cada objeto de `samples` lleva `body` y `garment` en el mismo sistema de coordenadas. En OBJ añadir `body_uv` con el sidecar UV0 de la misma captura. En un FBX combinado solo se debe configurar `body_uv_tile` después de identificar el atlas corporal. El informe y el PNG candidato deben compartir nombre base. En el lote de ensayo se puede configurar `body_hidden_face_map` con ese PNG y su informe. Confirmar que corresponde exactamente al Outfit ensayado antes de asignarlo.

## Recursos y siguiente actuación

La preparación de Blender tardó entre 0,72 y 1,37 s por entrada en el lote medido, excluido el arranque. La generación de las máscaras estáticas tardó 42,76 s para las dos referencias de Basic y 18,04 s para el vestido. El complemento nativo compiló en 56,51 s. Se midieron 48,4 MiB de capturas de la primera pasada de Creator. Unreal generó un precompilado C++ de aproximadamente 2,56 GB y una caché local de aproximadamente 1,14 GB. La entrega conserva código e informe ligero.

Se retiró el directorio de ensayo `npc02-ri0103` y se verificó que el laboratorio original y la copia de la iteración anterior seguían presentes. La eliminación permanente fue bloqueada por la política del ejecutor local. La alternativa reversible movió 2.391.793.856 bytes del ensayo y 2.555.903.928 bytes de su precompilado a la Papelera de Windows, 4.947.697.784 bytes en total. El espacio físico sigue ocupado hasta retirar esas dos entradas de la Papelera. Los paquetes experimentales preexistentes quedan pendientes.

La siguiente actuación es elegir dos prendas que pasen el filtro estático y mejorar su respuesta en las poses que concentran deformación, con una segunda anatomía por prenda. Después corresponde repetir esas poses sobre el cuerpo separado, comparar un ensamblado con y sin máscara y ensayar el cambio de vestuario en una build de laboratorio con los LOD previstos. NPC-02.03 permanece abierta y el empaquetado definitivo MHPKG sigue pendiente.
