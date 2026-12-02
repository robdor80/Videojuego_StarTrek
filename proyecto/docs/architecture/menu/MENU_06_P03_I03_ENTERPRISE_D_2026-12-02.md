# MENU-06-P03-I03 — Enterprise-D en la escena orbital

Fecha de validación 2 de diciembre de 2026. Base `db23cd089feddf88e4381d1e990882805f4c4064`, con I01 e I02 fusionados. Se consultaron las especificaciones MENU-00 a MENU-05 y los informes I01 e I02. El propietario rechazó la primera pose. Las tres propuestas posteriores se cotejaron con el PNG facilitado `MENU-05_referencia_maestra.png`, SHA-256 `434fcb73abc769b52fd4240e31d94b6048d1c9117a970f50585d2b534181fb96`. El propietario aprobó la variante A el 2 de diciembre de 2026. A es la composición activa. [MENU-05](MENU_05_DIRECCION_ARTISTICA_2026-11-27.md) · [I01](MENU_06_P03_I01_TIERRA_ATMOSFERA_2026-12-01.md) · [I02](MENU_06_P03_I02_ROTACION_ESPACIO_2026-12-01.md) · [PR #242](https://github.com/robdor80/Videojuego_StarTrek/pull/242) · [PR #243](https://github.com/robdor80/Videojuego_StarTrek/pull/243).

## Inventario y procedencia

La carpeta autorizada `assets/naves/starfleet/Gran Dama NCC1701-D/` contiene el GLB 2.0 de Sketchfab y el ZIP con `source/Galaxy class.fbx` y once imágenes. Los SHA-256 de ambos coinciden con el inventario histórico M09.

| Archivo | Bytes | SHA-256 |
| --- | ---: | --- |
| `star_trek_online__uss_enterprise_d.glb` | 13 928 924 | `3cd4a8c1d3bdafc1d50d038610a07ed5c48a6a0b518641b36066c713bdcc6e59` |
| `star-trek-online-uss-enterprise-d.zip` | 17 447 400 | `71c336a47e0a59aab5393b9b12a0fe56295617e75d86389f195d0ce322ef6c2d` |
| `Galaxy_Separacion_Platillo_M09_Prueba.glb` | Derivado local M09 | `6537a5d8b726e21af079156c38e86a096750986cc506423686a80aaa1167b39f` |

El GLB original contiene 17 mallas, seis materiales, 11 imágenes embebidas y 49 588 triángulos. La raíz Sketchfab contiene las conversiones de escala y ejes del FBX. Incluye una proporción vertical de 1,4352539 respecto a los otros ejes. Los orígenes de las piezas y las UV principales se conservan en M09. La variante FBX contiene referencias de texturas que la auditoría histórica dejó sin resolver. El GLB y los paquetes M11 ya contienen los mapas necesarios. Crédito declarado en los metadatos embebidos del original «Star Trek Online | USS Enterprise D», LoganRolphh, CC BY 4.0. La adaptación incluye la separación M09 y el acabado de Unreal de I03. [Ficha y autor en Sketchfab](https://sketchfab.com/3d-models/star-trek-online-uss-enterprise-d-595123c3348646a4a7e6871ebf0e9fae) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

El expediente de rescate en `TABULA RASA COPIA SEGURIDAD/08_VALHALLA_SEPARACION_PLATILLO_CUERPO/` contiene el inventario y los generadores de Blender, los resultados de M09, los ensayos físicos M10/M10B, la guía no destructiva M10C y los dos proyectos M11. Se revisaron las capturas, matrices de acoplamiento, auditoría de topología, verificación de la reimportación y procedimiento de M09. M09 conserva la apariencia en dos grupos y M10C recupera esa misma geometría para ensayar el desacople. La trayectoria y las colisiones pertenecen a los expedientes existentes. Su equivalencia con separación física en juego queda pendiente.

I03 reutiliza directamente las 19 mallas y 11 texturas de `Galaxy_M11_Test`, copiadas al mismo nombre de paquete relativo de Unreal. El perfil coteja los SHA-256 de entrada y registra los pivotes y transformaciones medidos en el mapa de M11. Los seis materiales históricos se usan durante la migración de ranuras y se apartan después. Sus originales siguen en M11. I03 asigna materiales de superficie compatibles con la configuración del proyecto principal. Las mallas activas tienen **49 585 triángulos y 46 896 vértices en el MeshDescription**, un LOD clásico de respaldo con **22 419 triángulos** en total y Nanite habilitado. El perfil divide seis piezas en el platillo y trece en el cuerpo. Los hashes geométricos de las 19 mallas coinciden con M11 para posiciones, orden de triángulos, winding y UV0. Los 11 PNG/JPEG importados se conservan byte a byte como paquetes de textura. Cinco mapas de casco son 2048², los dos mapas de ventanas 1024², los decals 512² y tres sobreimpresiones 256².

## Presentación reutilizable

| Responsabilidad | Implementación |
| --- | --- |
| Geometría | Paquetes de mallas y texturas M11 bajo `/Game/Galaxy_Separacion_Platillo_M09_Prueba`, con ranuras de acabado reasignadas en las copias del proyecto. |
| Presentación naval | `/Game/Ships/Galaxy/EnterpriseD/BP_EnterpriseD_Exterior` monta los grupos `Saucer` y `Stardrive` con las dos referencias de acoplamiento. Tiene tres materiales maestros de superficie y nueve instancias de acabado. Las mallas visuales carecen de colisión y la presentación carece de Tick propio. |
| Datos de clase e identidad | `Build/ShipVisuals/EnterpriseD.json` guarda la referencia Galaxy de 641 m provisional, pivotes en cm, asignaciones de materiales, anclajes y procedencia de la NCC-1701-D. Se aplica +X proa, +Y estribor y +Z dorsal en la raíz reutilizable. Las marcas corresponden al buque individual. |
| Composición del menú | `BuildMenuEarthI03.py` coloca el actor a escala unitaria en A y B y a escala uniforme 1,04 en C. Dos luces en el canal 1 aportan relleno azul desde el centro terrestre y luz principal neutra. El Sol de I02 sigue en el canal 0. Las tres cámaras adicionales se usan en las capturas. La cámara principal, la cámara de diagnóstico terrestre, la posición y geometría de Tierra, la atmósfera, la exposición, el giro y el cielo I02 conservan sus ajustes. |

Los dos puntos de acoplamiento originales coinciden en `(-11112,49, 0, -694,53)` cm respecto a la raíz del Blueprint. El ajuste de escena se aplica sobre todo el actor para conservar proporciones. Para referencias de vehículos y tamaños en niveles jugables se usa el Blueprint con escala unitaria y se conserva la referencia M09 hasta que se apruebe una dimensión definitiva para esta variante.

La política permanente sitúa materiales, parámetros y anclajes propios de la nave en contenido naval reutilizable. El menú es su primer consumidor. Un futuro adaptador podrá proyectar estados visuales autorizados de HOST sobre instancias dinámicas, con el perfil como valores iniciales y con la autoridad de simulación en HOST. I03 utiliza instancias estáticas. [Política en la biblia visual de naves](../../../../audiovisual/art_direction/visual_bibles/ships/STAR_TREK_SHIP_EXTERIOR_VISUAL_BIBLE_v0.1.md).

## Materiales y anclajes

| Elemento | Correspondencia y preparación |
| --- | --- |
| Casco | `mat_10` de origen. Se conserva albedo `Image_0`, rugosidad de `Image_1`, normales de `Image_3` y emisión `Image_2`. El maestro expone desaturación, metalicidad, especular y ganancias/tintes de emisión. La textura histórica especular `Image_4` queda disponible para cotejo de acabado. |
| Bussard / barquillas | Mallas 58/60 del cuerpo, con instancias independientes para babor y estribor. La dominancia roja y azul de `Image_2` alimenta ganancias separadas en cada instancia. `BussardPort`, `BussardStarboard`, `WarpPort` y `WarpStarboard` se sitúan a partir de las regiones emisivas UV de esas mallas. |
| Deflector | Malla 64 del casco secundario, instancia `DeflectorHull` y referencia `Deflector` obtenida de la región azul del atlas. El aro azul utiliza la geometría y emisión originales. El inserto ámbar usa los límites UV0 medidos sobre la superficie central, configurados en el perfil con tinte y ganancia independientes. El motivo central y la silueta siguen siendo los del modelo real. |
| Ventanas | Dos mallas `winpods_mat_24`, asignadas a su sección. Alfa y color en `Image_9`, emisión en `Image_10`. Tinte y ganancia compartidos como valores base. La conmutación por grupos requerirá máscaras o datos de instancia en una etapa posterior. |
| Matrícula | Sobreimpresiones `mat_25`, `mat_26`, `mat_33` y `mat_34` con sus alfas históricos. `RegistryVentral` marca la zona inferior del platillo. La iluminación dirigida se puede orientar a partir de esa referencia. |
| Navegación / hangares | `NavigationPortReference`, `NavigationStarboardReference`, `NavigationAftReference` y `SaucerAftBayReference` son ubicaciones de trabajo para inspección, orientadas hacia fuera. Los puntos RGB requerirán máscaras o luces añadidas. El exterior tiene representación del acceso trasero. Los anclajes de tránsito y las dimensiones libres se validarán cuando se autorice el hangar. |

Los anclajes residen bajo la sección que los transporta. Los nombres `Reference` indican ubicaciones iniciales que deben verificarse antes de asociar volúmenes o efectos. Los solapes y bordes de la unión descritos en M09 siguen siendo limitaciones de ese modelo al separar las piezas. Los cuatro encuadres de I03 inspeccionan la nave en configuración unida.

## Visualización presencial

Con Unreal 5.8.4 y StarTrekRPGEditor Win64 Development preparados, ejecutar desde la raíz. Alt+F4 cierra la vista. En el editor se puede abrir el mapa y usar Play para la vista principal, o seleccionar las cámaras `Camera_EnterpriseD_Diagnostic`, `Camera_EnterpriseD_Nacelles` y `Camera_EnterpriseD_Ventral` y pilotarlas para inspección.

```powershell
$ue = 'C:/Program Files/Epic Games/UE_5.8/Engine/Binaries/Win64/UnrealEditor.exe'
$project = (Resolve-Path 'juego/UE5/StarTrekRPG/StarTrekRPG.uproject').Path
& $ue $project /Game/Menu/Earth/L_MenuEarth -game -d3d12 -fullscreen -ResX=2560 -ResY=1600 -MenuEarthSky=MilkyWay
```

Para capturar en Development, usar `-RenderOffscreen -Windowed -ForceRes -ResX=2560 -ResY=1600 -MenuEarthEvidence="<directorio de salida>"`. `-MenuEarthEvidenceView=Diagnostic`, `Nacelles` o `Ventral` elige su cámara. La vista principal admite `-MenuEarthSequence` para registrar el giro terrestre.

## Comparativa de las tres variantes

Las tres se capturaron en modo juego con la cámara principal y la misma pose inicial de la Tierra. La proa apunta a la derecha y el platillo se ve desde abajo como una elipse. Se ven ambos Bussard y el deflector. El modelo real y el ángulo frontal dejan parcialmente oculto el tramo largo de la barquilla lejana. La cámara de detalle muestra ambas barquillas completas. Las variantes mantienen libre el espacio de título y botonera y separan la nave del horizonte en la captura principal.

| Variante | Diferencia visible |
| --- | --- |
| A | Equilibra la lectura del platillo y el cuerpo. Tiene la luz neutra más intensa de las tres y un rebote terrestre más suave. Aprobada por el propietario. |
| B | Coloca la nave más abajo y presenta un ángulo algo más lateral. La barquilla cercana se extiende más hacia la izquierda. |
| C | Usa un ángulo más frontal y un rebote terrestre más intenso. El deflector gana presencia y el platillo se ve algo más inclinado. |

## Reconstrucción y recuperación

1. Cerrar Unreal y compilar StarTrekRPGEditor Win64 Development con la herramienta y las dependencias del proyecto. Conservar los originales de Tierra y espacio, el GLB autorizado y los paquetes históricos M11. [Preparación Unreal](../../../../juego/UE5/StarTrekRPG/README.md).
2. Ejecutar `& juego/UE5/StarTrekRPG/Build/MenuEarth/Build-MenuEarth.ps1 -Iteration I03 -Composition A` desde la raíz. `-Composition B` y `-Composition C` reconstruyen las otras propuestas después de restituir el mapa I02. Si la copia de M11 está en otra ubicación, pasar `-M11Content "<ruta al Content de Galaxy_M11_Test>"`. El generador comprueba procedencia, guarda una recuperación SHA-256 de I02 antes de actualizar la escena y reconstruye I01/I02 cuando parte de un destino vacío. Si encuentra un conjunto de paquetes navales a medio generar, indica que hay que apartarlo con Unreal cerrado antes del reintento.
3. Para recuperar I02 desde la copia de trabajo, conservar primero el mapa I03 en un lugar aparte y comprobar el SHA-256 del mapa recuperado según el manifiesto. Restaurar `L_MenuEarth.umap` en `Content/Menu/Earth/`. La verificación de I03 confirma que los otros 28 paquetes de Tierra son idénticos. Conservar los paquetes navales si se desea reutilizarlos al ejecutar de nuevo I03.
4. La PR publica el perfil, los generadores y la documentación. Los recursos binarios de Unreal, los originales y las capturas se conservan localmente conforme a la política del repositorio. La recuperación de I02 consta de 29 paquetes verificados y su manifiesto. El MSI expone una unidad NVMe. El respaldo en una segunda unidad física sigue pendiente.

## Verificación en el MSI

Unreal Engine 5.8.4 CL 58902052, Windows 11 25H2, Core i9-14900HX, 32 GB de RAM y RTX 4070 Laptop de 8188 MiB con driver 621.24. Las pasadas de juego utilizan D3D12 SM6 y un perfil aislado.

| Comprobación | Resultado |
| --- | --- |
| Construcción y recuperación | **PASS.** Win64 Development compilado. Las tres variantes se reconstruyeron desde el mapa I02 con los mismos paquetes navales. Se verificaron los 29 paquetes de la recuperación I02, que suman 160 490 304 bytes. En la escena activa el único archivo de Tierra que cambia es `L_MenuEarth.umap`. |
| Integridad naval | **PASS.** Los SHA-256 del GLB y del ZIP coinciden con M09. Los 36 paquetes fuente M11 cotejados y las 11 texturas copiadas coinciden con el perfil. En Unreal, el análisis de MeshDescription confirma que las 19 mallas conservan triángulos, posiciones, winding y UV0 de M11. Las seis piezas del platillo y las trece del cuerpo permanecen bajo sus respectivos pivotes y los docks coinciden. |
| Materiales y composición | **PASS técnico.** El mapa reabre con 0 errores y 0 advertencias de Map Check. Las cuatro vistas de A y las tres comparativas se obtuvieron en Unreal a 2560 × 1600. Los materiales cargaron sin errores de compilación ni texturas perdidas. Se observan el inserto ámbar y aro azul del deflector, la matrícula, las ventanas y los dos Bussard. Variante A aprobada por el propietario. |
| Tierra y cielo | **PASS.** El juego conserva la cámara principal de I02 y solo carga `T_MenuSky_MilkyWay` con 14 mips residentes. La superficie pasa de 0,400° a 9,295° y las nubes de 0,445° a 10,328° entre la primera y la última captura de la secuencia. `StarTrek.Menu.Earth.RotationMath` pasó en NullRHI. En las comparativas con movimiento reducido la pose inicial se conserva. |
| Regresión de carga | **PASS.** El editor abre `/Game/Diagnostics/HostDiagnostic` en NullRHI y Map Check devuelve 0 errores y 0 advertencias. El arranque del editor emite trazas `Condition failed` antes de abrir el mapa. La comprobación se limita a la carga del mapa. |
| Empaquetado Win64 | **SKIP.** La validación MSI se ejecutó con `UnrealEditor.exe -game`. |

### Rendimiento reproducible

Pasadas consecutivas con `-game -d3d12 -RenderOffscreen -Windowed -ForceRes -ResX=2560 -ResY=1600 -MenuEarthSky=MilkyWay -csvGpuStats -csvCaptureFrames=900` y `-ExecCmds="r.VSync 0,r.ScreenPercentage 100"`. Se analizan los fotogramas 250–849. La nueva pasada I02 utiliza su mapa recuperado y la pasada I03 utiliza A. El pico RAM es el conjunto residente del proceso. El pico VRAM se mide con `nvidia-smi` y cubre el dispositivo completo. Las llamadas de dibujo vienen de `RHI/DrawCalls` e incluyen toda la escena.

| Pasada | FPS medios | Fotograma medio | P95 | GPU media | Dibujos/fotograma | Pico RAM | Pico VRAM de dispositivo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| I02 publicado | 151,64 | 6,594 ms | 7,534 ms | 6,347 ms | — | 2299,02 MiB | 4903 MiB |
| I02 repetido | 145,88 | 6,855 ms | 7,412 ms | 6,582 ms | 29 | 2197,91 MiB | 3349 MiB |
| I03 A | **118,65** | **8,428 ms** | **10,033 ms** | **8,189 ms** | **82** | **2345,02 MiB** | **4566 MiB** |

Los 600 fotogramas de I03 A quedaron por debajo de 16,67 ms. El máximo fue 13,370 ms. Respecto a I02 repetido, la GPU añade 1,607 ms de media y aparecen 53 llamadas de dibujo más por fotograma. `RHI/PrimitivesDrawn` contó 801 309 en I02 y 802 180 en I03. Este contador incluye la escena completa y no representa el número de triángulos de la geometría fuente del barco procesados internamente por Nanite. La carga de VRAM previa al arranque varió respecto a la validación histórica. La comparación de coste de I03 usa el par medido en la misma sesión.

### Evidencias retenidas

La entrega local contiene tres PNG de variantes, la composición A con rotación activa, tres imágenes de detalle y un fotograma inicial del giro. También conserva los hashes de esas capturas, los resultados estructurados y la recuperación verificada de I02. Las tomas de detalle se pueden reproducir con los parámetros Development de este informe. Las variantes y los detalles se conservan como evidencia de la revisión y para la comprobación presencial. La recuperación de I02 se conserva mientras siga pendiente el respaldo físico.

## Propuesta acotada para I04

Tras la aprobación de la pose y el acabado, validar una máscara de Bussard por barquilla y una máscara exclusiva del deflector. Preparar control de intensidad por instancia y un primer movimiento de emisión en las mismas mallas. Añadir una prueba de neutralidad del estado estático con movimiento reducido y conservar dos presupuestos GPU, escena estática y emisión animada. La luz de matrícula, los grupos de ventanas y la navegación pueden partir de las referencias existentes cuando se apruebe su alcance. Las maniobras de hangar y los vehículos quedan para su incremento autorizado.
