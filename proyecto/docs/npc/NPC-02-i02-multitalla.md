# NPC-02 · Iteración 02

**Entorno** NPC_MetaHuman_LAB · Unreal 5.8.4 CL 58902052 · Blender 5.2.2 LTS
**Base** `c2bfc030`, prototipo V03 de la PR #248 · **Fecha** 3 de diciembre de 2026

## Adaptación multitalla

Se conservó `/Game/NPC02_Uniforme_V03` como control funcional. El ensayo inicial usó su Cloth Asset estándar y una segunda talla sobre el Full Body femenino de 170 cm. Se mantuvo un solo Outfit Asset y un solo Wardrobe Item. El marcador del tejido rojo, una instancia hija del material original, permite identificar qué talla suministró la malla de render, con los mismos valores de material. En dos tallas Unreal seleccionó **Delgada** para 170 cm y **Estandar** en los otros ocho perfiles muestreados, incluido el robusto. Este último retuvo la compresión bajo el busto. La prueba justifica incorporar un tercer cuerpo fuente, con pecho/cintura/cadera 110/93/116 cm.

Se generaron también tres intensidades de entalle sobre el cuerpo estándar, conservando el V03 como referencia funcional y el Alternativo V03 como referencia artística. Se seleccionó la intensidad intermedia por su mejora de silueta y su menor corrección local necesaria frente a la variante más intensa.

| Zona, ancho de la banda en cm | Alternativo V03 | V03 funcional | Estándar entallado |
|---|---:|---:|---:|
| Falda | 38,35 | 46,02 | 43,51 |
| Cadera | 33,04 | 39,64 | 37,67 |
| Cintura | 23,10 | 28,42 | 28,15 |
| Torso | 36,48 | 43,63 | 39,19 |
| Mangas | 47,12 | 56,55 | 54,06 |

Las medidas son anchos de bandas de vértices en reposo a Z 0,80, 0,98, 1,117, 1,24 y 1,31 m. El Alternativo se alineó en Z con +0,80 m. El entalle conserva el ancho residual necesario para el cuerpo de referencia. El ancho completo de la malla estándar bajó de 59,00 a 56,41 cm. El ancho completo de la variante más intensa llegó a 55,11 cm, con 146 vértices corregidos y hasta 13,30 mm de corrección. La variante intermedia corrigió 123 vértices, hasta 8,86 mm. El cambio gradual no cerró la diferencia con el original, especialmente en la falda y las mangas. Los contornos existentes, incluidos el cuello, las mangas y el bajo con abertura lateral, conservaron sus 104 aristas de borde. La diferencia vertical entre el punto inferior del bajo y el extremo de la abertura se mantuvo entre 13,93 y 13,99 cm. Se conservaron los tres slots de tela roja, costura y cuello, con referencias a los materiales y texturas PBR previos. Al reimportar en Blender, las normales de esquina del FBX divergieron menos de 0,03° de las calculadas en las mallas ajustadas.

## Conversión reproducible

1. Ejecutar [exportar_referencias.py](../../../desarrollo/tools/metahuman/exportar_referencias.py) en `UnrealEditor.exe` con `-ExecutePythonScript`, render activo y `NPC02_REFERENCE_JOB` apuntando a un JSON con `character`, `standard_body`, `destination`, `output_dir` y `profiles`. Los perfiles de exportación son los objetos de medidas `02_delgado` y `05_robusto` del [archivo de perfiles](NPC-02-i02-perfiles.json), con nombres de talla `Delgada` y `Robusta`. La exportación trabaja sobre una copia del MetaHuman. Se guarda cada Full Body en Unreal y también su FBX. El exportador del editor necesita un RHI, pues con `-nullrhi` se reprodujo una aserción `MeshObject` durante la exportación FBX de la malla esquelética.
2. Ejecutar [ajustar_talla.py](../../../desarrollo/tools/metahuman/ajustar_talla.py) con Blender en segundo plano y el JSON de trabajo detrás de `--`. Este contiene `garment`, `source_body`, `target_body`, `output`, `report` y `fit`. Usar el FBX del vestido V03 y el del cuerpo estándar de origen. Para la talla estándar entallada, usar el mismo cuerpo como destino. Cargar el perfil apropiado del [archivo de ajustes](NPC-02-i02-ajustes.json). La reducción regional actúa por altura, distancia lateral y transición gradual. La malla conserva UV, materiales y conectividad. Exporta normales y grupos de suavizado por cara.
3. Ejecutar [convertir_vestuario.py](../../../desarrollo/tools/metahuman/convertir_vestuario.py) en el commandlet Python con `NPC02_JOB`. La configuración anterior de una sola talla sigue disponible. El formato `sizes` acepta `name`, `body` y uno de `mesh`, `cloth` o `fbx`. Al importar FBX añadir `material_template` para recuperar las referencias PBR y, si está disponible, `fit_report` para rechazar una malla con incidencias. Usar un destino nuevo con prefijo `NPC02_`. Cada talla tiene su CA y el conversor coloca todos los pares en la variable `SizedOutfitSource` de un OA con un WI.
4. En una copia del MetaHuman equipar el WI. Para repetir las capturas, ejecutar [validar_uniforme_npc02.py](../../../desarrollo/tools/metahuman/validar_uniforme_npc02.py) con `NPC02_CAPTURE_ROOT`, `NPC02_CAPTURE_DIR` y `NPC02_CAPTURE_PROFILES`. Para aislar la geometría de un perfil, habilitar GeometryScripting y usar su nombre en `NPC02_CAPTURE_DIAGNOSTIC`. Las verificaciones en runtime necesitan su propio ejecutable y configuración.

Ejemplo de entrada del conversor con fuentes ya evaluadas o ajustadas.

```json
{
  "destination": "/Game/NPC02_I02/NPC02_Revision",
  "sizes": [
    {
      "name": "Estandar",
      "body": "/Game/MetaHumans/MH_Femenino_Pruebas_01_FullBody",
      "cloth": "/Game/NPC02_Uniforme_V03/CA_NPC02_Uniforme_V03"
    },
    {
      "name": "Delgada",
      "body": "/Game/NPC02_I02/Referencias/Delgada/MH_NPC02_Referencia_FullBody",
      "mesh": "/Game/NPC02_I02/Mallas/SM_NPC02_Delgada"
    }
  ]
}
```

El ajuste usa la superficie más próxima de una referencia y transporta el desplazamiento del triángulo correspondiente al cuerpo destino. Verifica correspondencia UV y topología con 51.619 vértices y 95.330 triángulos. Recuperó 701 índices reordenados del FBX delgado. Aplica entalle y corrección local con límites configurables. Si detecta caras cruzadas, auto-intersecciones nuevas, aristas con más de dos caras o degeneración, el exportador detiene la salida por defecto y deja las métricas. El modo de diagnóstico permite conservar una salida de revisión de forma explícita. El recuento BVH mide cruces de superficies en reposo. La silueta, las costuras, los espesores y el ajuste en el editor siguen siendo verificaciones separadas. Los perfiles ajustan la geometría con las superficies corporales visibles.

## Validación de laboratorio

El candidato está en `/Game/NPC02_I02/NPC02_Entallado`. Su `OA_NPC02_Entallado` tiene tres fuentes y `WI_OA_NPC02_Entallado` quedó equipado en `MH_NPC02_Validacion` al reabrir el laboratorio. Las tres mallas de entrega se conservan también como FBX locales. El conversor generó, en un commandlet independiente, CA, OA y WI partiendo directamente del FBX estándar y su informe de ajuste. La ejecución con tres tallas se verificó con mallas importadas y dos referencias exportadas de MetaHuman.

| Perfil | Altura de control (cm) | Fuente automática | Ancho × fondo × alto (cm) |
|---|---:|---|---|
| Estandar | 175 | Estandar | 56,41 × 37,16 × 80,00 |
| Delgado | 170 | Delgada | 54,90 × 34,69 × 75,97 |
| Atletico | 180 | Estandar | 57,12 × 37,80 × 83,45 |
| Mas pecho cadera | 175 | Robusta | 57,63 × 42,28 × 80,38 |
| Robusto | 177 | Robusta | 59,95 × 45,21 × 82,58 |
| Transicion delgada | 171 | Estandar | 55,17 × 34,62 × 76,97 |
| Transicion centro | 173 | Estandar | 55,35 × 35,61 × 78,36 |
| Transicion robusta | 176 | Robusta | 58,41 × 42,42 × 81,26 |
| Transicion punto medio | 176 | Robusta | 59,59 × 44,19 × 81,72 |

Las cuatro anatomías intermedias se capturaron en pose de reposo y las nueve configuraciones usaron el mismo WI. Los marcadores de material muestran que el motor cambia la fuente a lo largo de los perfiles. Las pruebas muestrean la transición y dejan pendiente la continuidad durante un barrido fino y el movimiento.

### Cuello delgado

El FBX y el Outfit de referencia mostraron cero cruces BVH con las mallas de referencia del cuerpo y la cabeza. Ocultar el componente `Face` en la previsualización hizo desaparecer las dos zonas claras del cuello. Ocultar solo `Body` conservó el cruce. Una corrección frontal local de hasta 24 mm y un levantamiento de hasta 11 mm redujeron la superficie visible. El cuello sigue fallando en las vistas frontal y de tres cuartos del perfil delgado y en las transiciones de 171 y 173 cm. En ambas transiciones Unreal eligió la fuente estándar. La extracción por GeometryScript produjo mallas que no reproducen el solape visible en pantalla. El bloqueo concreto es obtener vértices realmente deformados del componente de cabeza y cuello en esa pose del editor, incluyendo sus correctivos. Se justifica GPT-6.2 Alto para instrumentar la extracción de vértices skinneados y verificar la correspondencia con el render antes de seguir reformando el cuello.

### Bajo busto robusto

La tercera talla redujo el ancho renderizado del perfil robusto respecto al ensayo de dos tallas. Un desplazamiento frontal uniforme en la zona del busto reforzó el relieve bajo el busto y se descartó. La envolvente final desplaza únicamente la superficie frontal visible entre dos cotas. En el corte a 1,18 m de altura y a 5 cm del eje central, adelantó el tejido 2,90 cm respecto a la talla robusta inicial sin aumentar su profundidad máxima. La variante final quedó con cero caras en cruce con el cuerpo fuente ni auto-intersecciones detectadas. El pliegue sigue visible y requiere revisión artística. En el perfil de mayor pecho y cadera siguen visibles dos puntos claros pequeños. Una envolvente más intensa introdujo tres auto-intersecciones y quedó bloqueada por el diagnóstico.

### Criterios pendientes

- **PASS técnico** · Tres tallas generadas, selección automática observada, persistencia del WI y 18 capturas de los nueve perfiles.
- **FAIL visual** · El cruce del cuello delgado y el relieve bajo el busto robusto siguen impidiendo cerrar el ajuste estático.
- **SKIP** · Marcha, carrera, sentarse, escaleras, flexiones, torso, LOD 1–3 y segundo uniforme. Estas pruebas esperan al cierre del ajuste estático. La inspección del uniforme TNG del repositorio encontró una camiseta de manga larga en T-pose, susceptible de una preparación a pose A antes de reutilizar el conversor. Su conversión queda pendiente.
- **SKIP de certificación en runtime** · La prueba de una build cocinada queda pendiente. La investigación de runtime queda en la sección siguiente.

[Resultados estructurados](NPC-02-i02-resultados.json). Las láminas locales `NPC02_I02_cinco_cuerpos.jpg`, `NPC02_I02_transiciones.jpg`, `NPC02_I02_cuello_busto.jpg` y `NPC02_I02_diagnostico_cuello.jpg` se conservan en `NPC02_I02_Evidencias`. Los FBX de las tres tallas están en la misma carpeta para revisión y reconstrucción.

## Adaptación en juego

La documentación de Unreal 5.8 permite cocinar una Collection y ensamblar Instances y selecciones durante la ejecución. La prueba de NPC-02 cambia medidas con `MetaHumanCharacterEditorSubsystem`, que pertenece al editor. Para certificar el caso del juego hay que comprobar por separado cómo se versionan y suministran las geometrías de cuerpo al pipeline en runtime, cómo se actualiza el Outfit al cambiar la anatomía y qué costes hay en una build cocinada. [MetaHuman Instances y ensamblado en juego](https://dev.epicgames.com/documentation/metahuman/metahuman-instances-in-unreal-engine)
