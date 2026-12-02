# MENU-06-P03-I02 — Rotación planetaria y fondo espacial

I02 parte del candidato I01 `e7eeb521df5c612b85a0ef6c6b3fc19d3cf57a37`. La revisión se apila sobre `codex/menu-06-p03-i01-tierra` mientras la PR #242 siga abierta. La selección definitiva del cielo y la aceptación de la velocidad quedan a cargo del propietario. [PR #242](https://github.com/robdor80/Videojuego_StarTrek/pull/242).

## Ejecución presencial en el MSI

Con Unreal Engine 5.8.4 y StarTrekRPGEditor compilado, ejecuta desde la raíz del repositorio. Usa Alt+F4 para salir. Los tres valores de `-MenuEarthSky` son `Stars`, `MilkyWay` y `NASA`. El valor provisional del mapa es `MilkyWay`.

```powershell
$ue = 'C:/Program Files/Epic Games/UE_5.8/Engine/Binaries/Win64/UnrealEditor.exe'
$project = (Resolve-Path 'juego/UE5/StarTrekRPG/StarTrekRPG.uproject').Path
& $ue $project /Game/Menu/Earth/L_MenuEarth -game -d3d12 -fullscreen -ResX=2560 -ResY=1600 -MenuEarthSky=MilkyWay
```

Añade `-MenuEarthDiagnostic` para activar `Camera_Diagnostic_16x10`. En el menú se usa `Camera_Menu_16x10`. Añade `-MenuEarthReducedMotion` para conservar la pose inicial y comparar fondos. También se puede abrir el mapa en Editor y ejecutar **Play** con la cámara del menú. El cielo se aplica al comenzar el mundo de juego. En una primera pasada sin caché, Unreal puede tardar en preparar la textura BC6H de NASA y mostrar fondo negro durante esa compilación.

## Arquitectura

- `UMenuEarthRotationComponent`, registrado en `BP_MenuEarth` como `PlanetaryMotion`, gira los componentes de malla existentes. Usa la orientación geográfica que ya tiene la malla importada. Norte en el eje local `−Y` y longitud creciente en U hacia `+Z` desde el meridiano central `+X`. Se conserva íntegra la pose inicial de I01.
- `SurfaceDegreesPerSecond = 0.3`, `CloudDegreesPerSecond = 0.333333`, `Direction = Eastward` y `bMotionEnabled = true` se editan en Detalles. `Westward` invierte ambas capas. `SetAmbientMotionEnabled(bool)` congela y reanuda en la misma fase para integrar reducción de movimiento. La opción de arranque es temporal.
- El componente integra el delta del mundo de presentación en fases de doble precisión módulo 360°. Reconstruye cada orientación absoluta desde su cuaternión de reposo y su fase. Las posiciones y escalas permanecen fijas.
- Los shaders terrestres calculan el terminador con la normal radial y el vector solar de I01 en espacio mundo. La fase gira el relieve, el albedo, las luces nocturnas y la densidad de nubes. La atmósfera, el Sol, las cámaras y el cielo permanecen fijos.
- El mapa usa `GameModeBase`. El código de presentación funciona con el tiempo de Unreal y carece de llamadas a HOST, CoreRPG, campañas o persistencia. El arranque general de StarTrekRPG inicializa su cliente HOST inactivo conforme a su comportamiento existente. Las pruebas abrieron el mapa explícitamente con un perfil temporal y sin abrir ninguna sesión ni campaña.

## Fondos y ajustes

Una esfera envolvente usa materiales opacos unlit con proyección del rayo de cámara. Cada instancia tiene orientación e intensidad ajustables. El eje U repite, V se acota y la derivada de U toma el camino corto al cruzar la costura, para mantener los mips coherentes. La limitación suave de radiancia controla las estrellas brillantes. La esfera se excluye de sombras, decals, iluminación indirecta, campos de distancia y trazado de rayos. Se conserva la exposición manual de I01 y el bloom desactivado.

El actor `Space Panorama` mantiene tres referencias blandas y carga un solo material con su textura al iniciar. Las dos variantes JPEG se comprimen en BC7 sRGB y el EXR en BC6H lineal. Las tres generan 14 mips. Cada cadena 8K completa ocupa unos 42,7 MiB de datos de bloques BC7 o BC6H. En las capturas solo apareció la textura de la variante seleccionada.

| Variante | Resultado en el encuadre del menú |
| --- | --- |
| Stars | Negro más uniforme y estrellas dispersas. Es la variante que deja más despejadas las zonas de composición. |
| Stars + Milky Way | La concentración azul más visible queda arriba a la derecha. Hay detalle difuso hacia el lado derecho y menos señal en el centro y en la zona del título. |
| NASA Deep Star Map | Núcleo cálido arriba a la derecha y una densidad mayor de estrellas débiles. Genera más textura detrás de la futura botonera. |

Los materiales refinados levantan un 14 % la contribución cromática del agua iluminada, bajan `Density` de 0,91 a 0,84 y amplían la caída del halo de 0,007 a 0,008 radios; la intensidad atmosférica baja de 4,3 a 4,0. Los paquetes originales `MI_EarthSurface`, `MI_EarthClouds` y `MI_EarthAtmosphere` son el preset I01. Se pueden volver a asignar al Blueprint y a las ranuras de la instancia del mapa. La recuperación íntegra de I01 restaura también el mapa y el Blueprint originales.

## Fuentes locales y atribución

Se decodificaron completamente los tres archivos locales 8192 × 4096 de `assets/menu_inicio/espacio/`. Los JPEG RGB llevan perfil ICC sRGB IEC61966-2.1, orientación EXIF 1 y proyección equirectangular. El OpenEXR usa tres canales RGB half, ZIP y filas crecientes. Su encabezado carece de cromaticidades explícitas; se importa como RGB lineal con las primarias de trabajo predeterminadas de Unreal. La proyección publicada es plate carrée en ICRF/J2000, centrada en ascensión recta 0 h, con ascensión recta creciente hacia la izquierda.

| Original | Bytes | SHA-256 |
| --- | ---: | --- |
| `8k_stars.jpg` | 1 753 492 | `80c2259d7d020f47e7d16d38a75a3ad932f32ab8b99b55be03f23e64bc970f62` |
| `8k_stars_milky_way.jpg` | 1 905 513 | `1fd005ddd6d53364cc5106e0121b83fd3bca236b1503f6b51f5501d9d51eafaf` |
| `starmap_2020_8k.exr` | 130 530 278 | `dc6c4f413e85707a29a25a9451148154554ecca2c996f84fa8f47b65ef9ff7c4` |

Los nombres de los JPEG coinciden con la edición Ultra del catálogo de Solar System Scope. El catálogo indica CC BY 4.0. Atribución de trabajo «Stars y Stars + Milky Way, Solar System Scope, CC BY 4.0, adaptadas en Unreal Engine». El EXR coincide en nombre, formato y dimensiones con Deep Star Maps 2020 de Ernie Wright. Créditos «NASA/Goddard Space Flight Center Scientific Visualization Studio, Gaia DR2: ESA/Gaia/DPAC». Las pautas de NASA exigen acreditar la fuente, preservar las condiciones de terceros y evitar cualquier indicio de aval. Las correspondencias se comprobaron por metadatos y catálogo; queda pendiente la identidad binaria con los distribuidores. No se descargaron recursos. [Solar Textures](https://www.solarsystemscope.com/textures/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Deep Star Maps 2020](https://svs.gsfc.nasa.gov/4851/) · [Pautas de NASA](https://www.nasa.gov/nasa-brand-center/images-and-media/).

## Reconstrucción y recuperación

1. Cierra Unreal. Compila StarTrekRPGEditor Win64 Development según el [README del proyecto](../../../../juego/UE5/StarTrekRPG/README.md). La escena requiere las clases C++ de I02.
2. Mantén disponibles los cinco originales de Tierra y los tres de espacio. Desde la raíz ejecuta `& juego/UE5/StarTrekRPG/Build/MenuEarth/Build-MenuEarth.ps1 -Iteration I02`. Si existen los paquetes I01, el lanzador genera y comprueba su copia SHA-256 antes de modificarlos. En una carpeta de destino vacía reconstruye I01 y aplica I02.
3. Los paquetes quedan en `juego/UE5/StarTrekRPG/Content/Menu/Earth/`. El generador se detiene ante una actualización anterior o un destino parcial. Para recuperar I01, cierra Unreal, verifica los hashes del manifiesto, mueve el directorio actual a un lugar aparte y copia el directorio `Earth` de la recuperación a `Content/Menu/Earth`. Conserva las dos copias hasta comprobar la reapertura.
4. Los originales, las texturas importadas, los paquetes UE y las evidencias permanecen en local conforme a la política de binarios. La copia verificada de los 14 archivos de I01 ocupa 33 519 385 bytes más el manifiesto. El MSI expone una unidad física local. La recuperación local cubre la reversión de I02 y el respaldo físico de `Content` sigue pendiente.

## Verificación en el MSI

Pruebas del 1 y 2 de diciembre de 2026 con UE 5.8.4 CL 58902052, Windows 11 25H2, Core i9-14900HX, 32 GB RAM y RTX 4070 Laptop de 8188 MiB con driver 621.24.

| Comprobación | Resultado |
| --- | --- |
| Generador | **PASS.** Actualización de I01 y reconstrucción desde una carpeta vacía. La actualización dejó 29 paquetes. Los 12 paquetes I01 de malla, texturas y materiales conservan su SHA-256. El mapa y el Blueprint originales están en la recuperación verificada. |
| Eje y continuidad | **PASS.** Las UV de la malla importada sitúan U/V 0,625/0,5 en (70,71, 0, 70,71) y 0,5/0,25 en (70,71, −70,71, 0). `StarTrek.Menu.Earth.RotationMath` pasó a 30, 60 y 144 FPS simulados durante 1200 s de escena. Comprueba el retorno de la superficie a la pose inicial, el adelanto de las nubes de 39,9996° y la continuidad de ambas velocidades en los dos sentidos al cruzar 360°. |
| Movimiento real y accesibilidad | **PASS.** Ejecución `-game`, D3D12 SM6 y 2560 × 1600. En las capturas del menú a 2, 17 y 32 s de tiempo real, la superficie estaba a 0,460°, 4,888° y 9,388°. Las nubes estaban a 0,511°, 5,431° y 10,431°. El error frente al tiempo de escena fue inferior a 0,01°. En la comparativa con movimiento reducido ambas capas quedaron a 0°. |
| Cámaras, atmósfera y terminador | **PASS.** Encuadre idéntico en las tres comparativas. La secuencia de diagnóstico conserva el halo y la posición del terminador mientras pasan la superficie y las nubes. La diferencia RGB media entre la primera y la última captura fue inferior a 0,14 niveles por canal en la región de cielo medida y de 59 a 68 niveles en la región terrestre, en escala de 0 a 255. |
| Residencia y comparación visual | **PASS.** Cada ejecución mostró solo la textura estelar seleccionada con 14 mips residentes. La revisión de capturas a 2560 × 1600 y del vídeo no mostró costuras ni parpadeos evidentes en el encuadre del menú. |
| Regresión de carga | **PASS.** `/Game/Diagnostics/HostDiagnostic` reabierto en Editor con NullRHI, sin Play. Configuración de arranque cotejada con Git. |
| Empaquetado Win64 y aceptación presencial | **PENDIENTE.** La validación de juego se ejecutó con `UnrealEditor.exe -game`. Quedan pendientes el binario empaquetado y la selección artística del propietario. |

Para repetir la prueba matemática, arranca el mismo mapa con `-game -nullrhi -unattended -ExecCmds="Automation RunTests StarTrek.Menu.Earth.RotationMath" -TestExit="Automation Test Queue Empty"`. La evidencia de juego se obtiene con `-RenderOffscreen -Windowed -ForceRes -ResX=2560 -ResY=1600 -MenuEarthEvidence="<directorio de salida>"`. Añade `-MenuEarthSequence` para capturar a los 2, 17 y 32 s. El capturador de Development espera una textura 8K preparada y comprueba el tamaño real del viewport.

## Rendimiento comparado

Pasadas secuenciales en `-game`, D3D12 SM6, render offscreen a 2560 × 1600, `r.ScreenPercentage 100` y VSync desactivado. Se tomaron 900 fotogramas con el perfilador CSV de Unreal (`-csvGpuStats -csvCaptureFrames=900`) y se analizaron los fotogramas 250–849. I01 usó los paquetes recuperados. I02 usó Milky Way con rotación activa. El pico RAM es el conjunto residente del proceso. El pico VRAM de `nvidia-smi` incluye el dispositivo completo.

| Versión | FPS medios | Fotograma medio | P95 | GPU media | Pico RAM | Pico VRAM de dispositivo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| I01 | 167,80 | 5,960 ms | 6,471 ms | 5,751 ms | 2262,37 MiB | 4427 MiB |
| I02 | 151,64 | 6,594 ms | 7,534 ms | 6,347 ms | 2299,02 MiB | 4903 MiB |

Los 600 fotogramas medidos de I02 quedaron por debajo de 16,67 ms e I02 siguió girando durante la observación de 32 s. El pico total de VRAM aporta contexto del dispositivo y la comparación de coste GPU procede del perfilador de Unreal.

## Evidencias y conservación local

Ruta en el MSI `C:\Users\andro\Documents\GitHub\Videojuego_StarTrek\laboratorios\menu\MENU-06-P03-I02\evidencia\`.

- `01_Stars.png`, `02_MilkyWay.png` y `03_NASA.png` son la comparativa con el mismo encuadre y pose.
- `04_Diagnostico.png` muestra el disco refinado. `Menu_rotacion_02s.png`, `Menu_rotacion_17s.png` y `Menu_rotacion_32s.png` documentan el giro en el menú. `Diagnostico_rotacion_02s.png`, `Diagnostico_rotacion_17s.png` y `Diagnostico_rotacion_32s.png` permiten seguir el terminador.
- `Rotacion_MilkyWay_2560x1600.mp4` contiene 744 fotogramas de juego en 31 s a 24 FPS. Unreal renderizó la secuencia mediante `-game -BENCHMARK -FPS=24 -SECONDS=34 -DUMPMOVIE`. Se omitieron los primeros 2 s de arranque y se verificó la decodificación completa del H.264. La cadencia del vídeo viene del paso fijo de exportación. La medición de rendimiento se hizo en las pasadas CSV.
- `profile-i01-frames.csv`, `profile-i02-frames.csv` y sus respectivos `-system.csv` conservan las muestras analizadas. `verificacion.json` registra las métricas, las observaciones de juego y los SHA-256 de los paquetes y evidencias.

En el mismo directorio de tarea se conservan `recuperacion-i01\Earth\` y su manifiesto, así como `binarios-previos\` con los binarios que estaban instalados antes de preparar el SDK y recompilar. La evidencia se conserva hasta la aceptación presencial. La copia de I01 y los binarios anteriores permiten revertir el entorno local y se conservan mientras siga pendiente el respaldo físico. Los paquetes activos y el generador funcionan con independencia de la carpeta de evidencias.

El 2 de diciembre se enviaron a la Papelera 3 864 350 329 bytes de salidas temporales propias del laboratorio y 31 135 bytes de caché Python del generador. El laboratorio pasó de 4 429 331 063 a 564 980 734 bytes. Quedan 50 281 933 bytes de evidencia, 33 521 518 bytes de recuperación I01 y 481 177 283 bytes de binarios anteriores. La caché compartida de Unreal permanece bajo gestión del motor.
