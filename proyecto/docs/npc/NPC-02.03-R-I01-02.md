# NPC-02.03-R-I01-02 · Postransferencia y colisiones nativas

5 de diciembre de 2026 · [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248) abierta en borrador · Base `8753fa9b8ab863a7b685334104554f1e4432b290` · Implementación verificada `85a12affe61065649e534cf940c3237831708594`.

**La Basic permanece en categoría B.** I01 sigue como candidato de trabajo, con sus dos tallas paramétricas y el material PBR. Las dos intervenciones de esta iteración fallaron la comprobación reducida de aceptación.

## Pesos después de la transferencia

Se insertó un nodo de diagnóstico en una copia de `ResizeOutfitTemplate`, entre la salida de `Branch_TransferSkinWeights` y sus dos consumidores originales. El control de identidad pasó las 14 poses. Los OBJ de cuerpo y camiseta y los archivos con matrices e influencias coincidieron byte por byte con I01. El nodo no cambió la geometría evaluada cuando recibió un parche vacío.

Se reaplicó una sola corrección localizada, calculada a partir de las influencias de R-I01-01 y emparejada por topología con el bind del destino. Creator aplicó el parche sobre 430 vértices de render y 261 presentaron cambios efectivos tras la cuantización. Las 14 capturas conservaron las matrices, las posiciones de bind, los triángulos, las costuras, la suma de pesos y el material PBR. La prueba vistió el mismo Outfit de dos tallas de I01 mediante un grafo de personaje de diagnóstico. El parche vive en esa copia del grafo. El Wardrobe Item original sigue utilizando el grafo estándar.

| Pose · femenina estándar, LOD 0 | I01 · caras en cruce / pares de autocruce | Postransferencia | Profundidad máxima muestreada |
| --- | ---: | ---: | ---: |
| Reposo, 0 s | 0 / 11 | 0 / 2 | 0 → 0 mm |
| Marcha, 2,88 s | 12 / 16 | 14 / 14 | 0,88 → 1,99 mm |
| Carrera, 0,625 s | 9 / 1 | 12 / 1 | 5,73 → 5,73 mm |
| Body ROM, 5,65 s | 151 / 187 | 143 / 185 | 23,60 → 23,60 mm |
| Body ROM, 6,78 s · reservada | 49 / 86 | 26 / 81 | 16,77 → 4,71 mm |
| Body ROM, 9,60 s | 53 / 79 | 38 / 63 | 21,16 → 8,71 mm |

En las 14 poses, los recuentos acumulados pasaron de 302 a 265 caras en cruce y de 410 a 371 pares de autocruce. La intervención mantiene las mejoras de reposo y reduce la profundidad en varias poses de ROM, pero el peor pliegue de axila persiste y hay regresiones en marcha y carrera. **Se cierra el ajuste de pesos como vía principal para esta prenda.**

## Chaos Cloth y colisiones

A partir de la geometría femenina de I01 se creó un Cloth Asset con 1.462 partículas. El mapa gradual de distancia fijó 854 partículas y dejó 608 dinámicas en hombro, axila y manga. Se configuró una distancia máxima nominal de 3 cm. La segunda talla del Outfit de ensayo reutilizó el Cloth Asset masculino de I01. Se comprobó el ajuste, la selección y la activación del solver solo sobre la femenina estándar.

El PhysicsAsset nativo se creó a partir del cuerpo de referencia sin asignárselo al cuerpo base. El ajuste automático generó cinco cápsulas en torso y clavículas. Se agregaron cuatro cápsulas para húmeros y antebrazos, con radios de aproximadamente 4,01 y 2,84 cm a partir de los vértices de la superficie de referencia. Se conservó el mismo PhysicsAsset y se volvió a vestir el Outfit. El modelo equipado conservó los 1.462 puntos, el mapa localizado, los nueve colisionadores y el material PBR. Fue necesario activar la simulación en editor. Con el ajuste por defecto el proxy existía, pero no producía posiciones ni pasos.

Se midieron las 14 poses con cinco colisionadores y después cuatro poses críticas con nueve. Para cada pose se reinició la simulación y se alternó el interruptor nativo de colisionadores simples. Los cuerpos fueron idénticos a los de I01. En el reposo a 0 s, con nueve colisionadores, la diferencia entre activo e inactivo alcanzó 12,74 mm entre partículas y el P90 fue 1,75 mm. El máximo de la variación entre muestras de una misma condición fue 8,22 mm. El control confirma respuesta del tejido a los colisionadores. Los nueve colisionadores no suprimieron los pliegues ni las penetraciones.

| Pose · nueve colisionadores | Caras / pares de la malla de simulación, colisión activa | Profundidad máxima muestreada |
| --- | ---: | ---: |
| Reposo, 0 s | 27 / 861 | 26,79 mm |
| Carrera, 0,625 s | 49 / 851 | 32,74 mm |
| Body ROM, 5,65 s | 15 / 1.426 | 23,29 mm |
| Body ROM, 9,60 s | 16 / 1.148 | 23,62 mm |

A 5,65 s, menor recuento de caras en contacto coincide con un tejido mucho más plegado. La auditoría separó la malla de simulación en bind, la misma malla llevada a la pose por sus pesos y las partículas después del solver. En reposo, la malla esquelética de simulación dio tres pares de autocruce y una arista máxima de 91,08 mm. Una repetición con el solver activo dio 782 pares y una arista máxima de 214,52 mm. El desplazamiento respecto a la posición esquelética alcanzó 201,12 mm en reposo y 220,16 mm a 5,65 s, muy por encima del límite nominal de 30 mm. Esta prueba localiza el plegado fuerte después de la deformación esquelética. Queda por aislar la contribución del panelado 2D, de las restricciones de la malla y del ajuste corporal antes de atribuirlo a la densidad de la malla original.

El coste registrado por el proxy nativo en la vista previa fue **0,442 ms de mediana y 0,744 ms de máximo** por muestra con colisiones, sobre 42 muestras y cinco colisionadores. Con nueve colisionadores fue de **0,467 ms de mediana y 0,544 ms de máximo** sobre 12 muestras. Es tiempo del solver en MSI con un Outfit en previsualización, ajeno al coste total de un personaje en una build. La comparación visual reconstruye la malla de simulación y la compara con las mallas esqueléticas de I01 y postransferencia. Queda pendiente el control del render final en juego. [Métricas nativas de la interfaz de simulación](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/ClothingSystemRuntimeInterface/IClothingSimulationInterface?lang=en-US)

## Ocultación del cuerpo

MetaHuman admite **Body Hidden Face Map** por Wardrobe Item. Usa las UV corporales y se consume en el ensamblado. En 5.8, los triángulos completamente cubiertos por valores inferiores a `MaxCullValue` se descartan. Las zonas claras se conservan y el desplazamiento de valores intermedios se puede dejar en cero. La configuración es compatible con el flujo de Outfit paramétrico documentado por Epic. Para una camiseta se necesita una máscara de cobertura común a las anatomías y movimientos aprobados, con margen claro en cuello, puños y bajo. La reversibilidad debe comprobarse cambiando de Outfit y reconstruyendo la vista previa y el personaje ensamblado. No se aplicó una máscara a la Basic en este ensayo. [Configuración oficial de la prenda paramétrica](https://dev.epicgames.com/documentation/metahuman/testing-and-configuring-your-parametric-outfit-asset?lang=en-US) · [Salida de ensamblado del Outfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MetaHumanDefaultPipeline/FMetaHumanOutfitPipelineAssembly-_1)

## Resultado y siguiente actuación

La comprobación reducida falla. Las 43 muestras, los recorridos completos y las referencias masculinas se reservan para un candidato que supere el control femenino. La siguiente actuación propuesta es una **retopología localizada de la unión entre manga, axila y hombro**, con continuidad de aristas y panel de simulación métrico, conservando silueta y UV de render. El ensayo debe comparar malla esquelética y partículas al mismo bind y en reposo antes de ajustar colisiones. Si la intervención localizada no es viable, conviene continuar con otra prenda externa con panelado y unión de manga más adecuados.

[Comparativa visual](NPC-02.03-R-I01-02-img/pesos-y-chaos.jpg) · [Resultados estructurados y configuración](NPC-02.03-R-I01-02-resultados.json)

## Reproducción y limpieza

1. Compilar [NPC02MeshProbe](../../../desarrollo/tools/metahuman/NPC02MeshProbe/NPC02MeshProbe.uplugin) para Unreal 5.8.4 CL 58902052. Habilitar `NPC02MeshProbe` y `DataflowAgent` en la copia del laboratorio. Ejecutar [probar_pesos_postransferencia_npc02.py](../../../desarrollo/tools/metahuman/probar_pesos_postransferencia_npc02.py) con `NPC02_CREATOR_JOB` y las configuraciones de identidad y pesos entregadas. Generar `parche-destino.json` con [analizar_pesos_basic_npc02.py](../../../desarrollo/tools/metahuman/analizar_pesos_basic_npc02.py) a partir de las capturas R-I01-01. El FBX y el Outfit I01 permanecen como entradas.
2. Ejecutar [probar_chaos_basic_npc02.py](../../../desarrollo/tools/metahuman/probar_chaos_basic_npc02.py) con el trabajo `chaos`. Se reutilizan las mallas de I01 y el convertidor existente. En el trabajo de cuatro poses, usar `NPC02_CLOTH_CAPTURE_ONLY=1` y `NPC02_CLOTH_ADD_ARMS=1` para añadir las cápsulas al PhysicsAsset del ensayo y volver a vestir. Para las dos poses de auditoría usar `NPC02_CLOTH_CAPTURE_ONLY=1` y `NPC02_CLOTH_PROBE_BIND=1`. El Outfit nativo de dos tallas tardó 77,49 s en construirse y guardarse dentro de Unreal.
3. El inventario manual con rutas absolutas se entrega como archivo local `Inventario-NPC-02.03-R-I01-02.md`, por encima de la carpeta de la copia de laboratorio. El JSON publicado conserva su resumen portable, los tamaños y los referenciadores. Los temporales de I01, R-I01-01 y R-I01-02 se distinguen de los paquetes que deben retirarse desde Content Browser. Asset Registry comprobó siete paquetes de R-I01-01 y ocho de R-I01-02 sin referenciadores externos guardados. Los experimentos sí dependen de I01. Se conserva `BasicGuiadaF.fbx` y se verificó SHA-256 `aa456fb30d67b2ba8a73b9a6c733b90a4c4b4cf595e49fef3b46d92051cbe3eb`. El complemento original de la copia se restauró. Se recuperaron **0 bytes** porque la limpieza es manual.
