# MENU-06-P03-I01 — Tierra y atmósfera

Incremento visual de MENU-06-P03 basado en la [dirección artística aprobada](MENU_05_DIRECCION_ARTISTICA_2026-11-27.md) y la [PR #234](https://github.com/robdor80/Videojuego_StarTrek/pull/234).

## Abrir la escena

En StarTrekRPG con Unreal Engine 5.8.4, abre `/Game/Menu/Earth/L_MenuEarth` desde el navegador de contenido. En el Outliner, haz clic derecho en `Camera_Menu_16x10` y elige **Pilotar**. Pulsa **G** para ocultar los elementos auxiliares del editor. Usa `Camera_Diagnostic_16x10` para examinar el disco terrestre completo. La revisión se hace en el visor del editor, sin pulsar **Play**.

También puedes abrir el mapa desde PowerShell, en la raíz del repositorio:

```powershell
$ue = 'C:/Program Files/Epic Games/UE_5.8/Engine/Binaries/Win64'
$project = (Resolve-Path 'juego/UE5/StarTrekRPG/StarTrekRPG.uproject').Path
& "$ue/UnrealEditor.exe" $project '/Game/Menu/Earth/L_MenuEarth' -d3d12
```

Si faltan los paquetes, cierra Unreal y ejecuta el generador con los cinco originales disponibles en `assets/menu_inicio/tierra/` y el editor del proyecto ya preparado según el [README de StarTrekRPG](../../../../juego/UE5/StarTrekRPG/README.md).

```powershell
& juego/UE5/StarTrekRPG/Build/MenuEarth/Build-MenuEarth.ps1
```

El generador se detiene si existe `Content/Menu/Earth`, incluso tras un intento parcial. Para regenerar, conserva la carpeta anterior aparte con el editor cerrado. Los paquetes viven en el proyecto principal y se reconstruyen a partir del generador, los shaders y las cinco fuentes locales. La política del repositorio excluye los paquetes Unreal y los originales del control de versiones.

## Escena y parámetros

- `BP_MenuEarth` usa un pivote centrado y tres componentes de malla con transformaciones independientes. Radio de la superficie de 1 km en unidades del motor. Nubes a 2,7 m y límite exterior de la atmósfera a 32 m sobre la superficie.
- `SM_EarthSphere` usa una retícula de 448 × 224 con 199 808 triángulos, UV equirectangulares, tangentes y normales suaves. La costura UV está duplicada y cada polo se divide por cuña.
- `MI_EarthSurface` combina albedo sRGB, normal lineal BC5, máscara oceánica lineal y mapa nocturno detrás del terminador. Ajustes `Day Gain`, `Relief`, `Water Glint` y `Night Lights`.
- `MI_EarthClouds` aplica una máscara de densidad lineal y profundidad óptica dependiente del ángulo. Ajustes `Density` y `Cloud Brightness`.
- `MI_EarthAtmosphere` integra la dispersión de una densidad exponencial en el tramo visible de cada rayo. El perfil permite controlar el grosor y la caída del halo a escala cinematográfica con una sola capa translúcida y sin niebla volumétrica. Ajustes `Scale Height / Ground Radius`, `Scattering Tint`, `Intensity` y `Ground Radius / Atmosphere Radius`. Si cambia el grosor geométrico relativo, actualiza este último parámetro.
- La dirección `Sun Direction` gobierna las tres instancias y se inicializa alineada con el actor direccional `Sun`. Para reorientar el sol en el editor, actualiza el vector de las tres instancias para que apunte hacia el sol. El volumen fija la exposición y desactiva el bloom. El fondo es negro.
- Las cámaras son fijas, a 36° horizontales y 16:10. El encuadre del menú se obtiene resolviendo las tangencias de la esfera para los bordes izquierdo e inferior.

## Recursos y atribución

Cinco archivos facilitados por el propietario, decodificados íntegramente en local y comprobados mediante SHA-256. Todos son equirectangulares RGB de 8192 × 4096. Unreal importa los JPEG y TIFF directamente. Los albedos se leen en sRGB, el normal como mapa de normales y las máscaras como datos lineales G8. Mipmaps por promedio, filtrado del grupo World, repetición en U, acotado en V y mip 8K residente para esta escena.

Los cinco nombres exactos figuran en los enlaces de resolución Ultra del catálogo de Solar System Scope. Los metadatos locales no identifican al autor ni incluyen licencia, y la correspondencia binaria con el catálogo queda pendiente. Atribución de trabajo si se confirma la procedencia: «Earth textures by Solar System Scope, CC BY 4.0, adapted in Unreal Engine». Conservar autor, fuente, enlace de licencia e indicación de cambios para cualquier distribución. [Catálogo Solar Textures](https://link.solarsystemscope.com/textures/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Original | Formato | SHA-256 |
| --- | --- | --- |
| `8k_earth_daymap.jpg` | JPEG RGB | `88ab060b6e7d241cfc590c69f528fab2b3247b738d40124cb590999a6fe44abc` |
| `8k_earth_nightmap.jpg` | JPEG RGB | `9894e83a585a22c1c425e7ca4f987a9ba625bf08ecee45d3c9dcacae3c2ad5f7` |
| `8k_earth_clouds.jpg` | JPEG RGB | `c792eca228989d36ebb45d3ea6ff1198be5e21a25d70d2fbcb2124ffd14ba7f5` |
| `8k_earth_normal_map.tif` | TIFF RGB Deflate | `79d6dbbde340c653f435f5a012c026a9bed94bdcfd9714e77885f4cba046635a` |
| `8k_earth_specular_map.tif` | TIFF RGB Deflate | `194e67ef7f14dd50b402a1a6f8c7ed55810e16515b95f7736091951efe8dc3fb` |

## Archivos

- `juego/UE5/StarTrekRPG/Build/MenuEarth/` contiene el lanzador PowerShell, el generador Python, los tres shaders HLSL y el capturador Python de Unreal Editor.
- `juego/UE5/StarTrekRPG/Content/Menu/Earth/` contiene el mapa, el Blueprint, la malla, los tres materiales base, sus instancias y cinco texturas. Generado en local.
- Este informe registra la ejecución en el MSI. El mapa de inicio y los contratos anteriores conservan sus rutas y configuración.


## Verificación de importación y escena

MSI, 1 de diciembre de 2026. Base Git `bae4d6dc294fb13fac6391a132faafe887e4981e`. Unreal Engine 5.8.4 CL 58902052, Windows 11 25H2, D3D12 SM6, Intel Core i9‑14900HX, 32 GB RAM y NVIDIA RTX 4070 Laptop de 8188 MiB con driver 621.24.

| Comprobación | Resultado |
| --- | --- |
| Generador con los cinco JPEG/TIFF del propietario | **PASS.** Commandlet con salida 0 y 14 paquetes locales. Los SHA‑256 de los originales coinciden antes y después. |
| Reapertura y referencias de los paquetes | **PASS.** El Asset Registry solo encuentra referencias internas del incremento y de Unreal. La malla procedural carece de ruta de reimportación. |
| Composición y materiales SM6 | **PASS.** Dos PNG del Editor a 2560 × 1600. Inspección visual del horizonte sin facetas ni costura evidente en ambas cámaras. Superficie, nubes y halo visibles con exposición manual. El halo visible empieza cerca del 60 % del borde izquierdo y llega al 51,5 % del borde inferior. La curva de la superficie se ajustó al 62 % y al 50 % respectivamente. |
| Mapa previo y flujo de arranque | **PASS de apertura.** `HostDiagnostic` reabierto en Editor D3D12 y la configuración de arranque cotejada con Git. El arranque del Editor emite los mismos 14 mensajes de automatización previos a cargar el mapa en ambas pruebas. La escena no produjo errores fatales o de compilación de materiales. |
| Campañas, reloj, persistencia, modo juego y empaquetado | **SKIP.** Validación en un mundo de Editor, sin ejecutar Play ni iniciar una sesión. |
| Aceptación artística | **PENDIENTE.** Lista para evaluación visual presencial por el propietario. |

## Capturas y rendimiento

Con Unreal cerrado, el capturador abre el mapa explícitamente en Editor, renderiza ambas cámaras con SceneCapture2D LDR y escribe los PNG con Unreal. La cámara del menú se mide después de 90 fotogramas de calentamiento. Para repetir desde la raíz del repositorio:

```powershell
$ue = 'C:/Program Files/Epic Games/UE_5.8/Engine/Binaries/Win64'
$project = (Resolve-Path 'juego/UE5/StarTrekRPG/StarTrekRPG.uproject').Path
$script = (Resolve-Path 'juego/UE5/StarTrekRPG/Build/MenuEarth/CaptureMenuEarth.py').Path
$work = Join-Path (Get-Location) 'laboratorios/menu/MENU-06-P03-I01/repeticion'
New-Item -ItemType Directory -Force $work, "$work/tmp" | Out-Null
$env:MENU_EARTH_WORK = $work
$env:TEMP = "$work/tmp"
$env:TMP = $env:TEMP
& "$ue/UnrealEditor-Cmd.exe" $project '/Game/Menu/Earth/L_MenuEarth' `
    "-ExecutePythonScript=$script" '-EnablePlugins=PythonScriptPlugin,EditorScriptingUtilities' `
    -d3d12 -unattended -nop4 -NoSound -nosplash -novsync -csvGpuStats `
    '-ini:EditorSettings:[/Script/UnrealEd.EditorPerformanceSettings]:bThrottleCPUWhenNotForeground=False' `
    "-UserDir=$work/user" "-AbsLog=$work/editor.log"
```

| Pasada | FPS medios | Fotograma medio | Fotograma P95 | GPU media | Pico VRAM de la GPU |
| --- | ---: | ---: | ---: | ---: | ---: |
| Entrega, 600 fotogramas | 60,00 | 16,67 ms | 17,92 ms | 5,74 ms | 3490 MiB |
| Repetición, 600 fotogramas | 58,35 | 17,14 ms | 21,07 ms | 5,85 ms | 3493 MiB |

El proceso del Editor alcanzó 2,75 GiB de RAM residente en la pasada de entrega. La VRAM mide el dispositivo completo. Las cifras incluyen el Editor y la captura por fotograma a 2560 × 1600. El objetivo orientativo de 60 FPS se alcanzó en la primera media y quedó ligeramente por encima de la segunda. El nivel empaquetado y los futuros elementos del menú quedan fuera de esta medición.

La evidencia local está en `C:\Users\andro\Documents\GitHub\Videojuego_StarTrek\laboratorios\menu\MENU-06-P03-I01\evidencia\`:

- `L_MenuEarth_Menu.png` y `L_MenuEarth_Diagnostic.png` contienen los encuadres solicitados. Los PNG se conservan hasta la aceptación presencial.
- `rendimiento.csv` conserva los tiempos de fotograma y GPU del perfilador de Unreal. `muestras-sistema.csv` conserva el muestreo de RAM del proceso y VRAM total de la GPU mediante `nvidia-smi`. `verificacion.json` registra las métricas y los SHA‑256 de las capturas y paquetes probados.

Los paquetes locales son regenerables. En esta ejecución Windows solo expuso una unidad física local y quedó pendiente un snapshot de `Content` en la unidad de respaldo del propietario. El Editor usó su caché compartida Zen por defecto para compilar shaders y el laboratorio para salidas de prueba. La caché compartida queda bajo gestión del motor.

## Conservación local

El laboratorio de esta tarea conserva solo las dos capturas y sus datos de verificación, 5 395 479 bytes. Se retiraron las compilaciones de shader aisladas, los paquetes de iteraciones, los scripts temporales y los registros brutos, aproximadamente 639 MiB. La carpeta `evidencia` puede retirarse tras la aceptación visual. La escena y el generador funcionan con independencia de esas evidencias.
