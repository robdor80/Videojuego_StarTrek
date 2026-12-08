# Reglas de trabajo para Codex — Videojuego Star Trek

Estas reglas se aplican a todas las tareas de Codex en este repositorio, además de las instrucciones particulares de cada tarea.

## 1. Pruebas, auditorías y experimentos: ubicación obligatoria

- Raíz única de trabajo del proyecto: `C:\Users\andro\Documents\GitHub\Videojuego_StarTrek`.
- **Todo resultado temporal de pruebas, auditorías, mediciones, benchmarks, renders de diagnóstico, simulaciones, compilaciones experimentales, registros y scripts desechables** debe guardarse dentro de `laboratorios/<area>/<tarea>/`. Organizar por fase, sistema o clase de nave; usar un subdirectorio identificable por tarea si hace falta.
- Utilizar la carpeta `laboratorios/` existente. **No crear laboratorios permanentes ni nuevos proyectos o árboles paralelos** fuera del repositorio, incluidos `Documentos/ChatGPT/`, Escritorio, otras carpetas de Documentos u otros repositorios.
- Si una herramienta obliga a usar cachés o rutas temporales del sistema, no tratarlas como lugar de entrega ni dejar allí artefactos del proyecto. Avisar si no es posible redirigir o limpiar su salida de forma segura.
- `.gitignore` excluye `/laboratorios/**`, salvo `/laboratorios/README.md`. **No forzar su inclusión en Git, ni hacer commits o push de su contenido.**

## 2. Laboratorios aislados y eliminables

- Cada laboratorio debe funcionar como unidad **autocontenida y prescindible**. El código, los datos y los proyectos definitivos no podrán depender de scripts, rutas, binarios o archivos almacenados allí.
- No insertar referencias permanentes a `laboratorios/` ni a sus rutas absolutas en archivos definitivos, configuraciones, proyectos de Unreal, CMake, pruebas CI o documentación contractual.
- Si una prueba produce algo que deba conservarse, **trasladar solo el resultado aprobado** a la ubicación definitiva apropiada (por ejemplo, `juego/`, `sistemas/` o `desarrollo/`), con autorización cuando suponga ampliar el alcance. Verificar que funciona sin el laboratorio. No considerar permanente una salida por el mero hecho de haber sido generada.
- Al finalizar, indicar la ruta del laboratorio, qué se obtuvo y si existen dependencias pendientes. Una vez integrado o descartado, debe poder eliminarse **la carpeta completa** sin afectar al juego, al repositorio ni a otros experimentos.
- **Limpieza obligatoria al finalizar cada tarea (autorización permanente del propietario):** Codex debe eliminar los artefactos temporales y laboratorios prescindibles que él mismo haya creado para esa tarea, una vez concluidas las pruebas, registradas las evidencias necesarias y verificada la ausencia de dependencias. No requiere una autorización adicional para esa limpieza acotada.
- **No eliminar laboratorios ni archivos preexistentes, de otras tareas, del usuario o de procedencia incierta sin autorización expresa.** La limpieza obligatoria no autoriza un borrado retroactivo general ni de recursos originales.

## 3. Protección de originales y excepciones

- Nunca sobrescribir modelos originales, archivos Blender base, texturas PBR, proyectos UE ni copias de seguridad para hacer una prueba. Utilizar copias aisladas.
- Las copias de seguridad deliberadas en HDD están permitidas; **no son lugares de desarrollo ni de ejecución de auditorías**.
- Si una instrucción pide generar evidencia documental definitiva dentro de un directorio del juego, aclarar su carácter permanente antes de publicarla. Los datos brutos temporales siguen en `laboratorios/`.
- Ante una duda sobre ubicación, dependencias o borrado, **detener esa operación y consultar** en lugar de inventar otra carpeta.

## 4. Limpieza obligatoria y criterio de finalización

- Antes de generar artefactos, identificar el directorio propio de la tarea y distinguirlo de cualquier contenido preexistente. Evitar duplicados y reutilizar únicamente salidas regenerables cuando sea seguro.
- Al concluir cada tarea, subfase o validación, registrar los comandos, resultados, versiones y evidencias mínimas necesarias en el informe o ubicación autorizada. Conservar solo los resultados definitivos aprobados; no guardar compilaciones, cachés, binarios, copias, renders de diagnóstico, logs masivos ni otros artefactos regenerables por rutina.
- **Conservación obligatoria de resultados en formatos ligeros:** antes de eliminar recursos temporales, guardar un resumen verificable en `.md` (informe legible) y/o `.json` (resultados estructurados, métricas y pruebas automatizadas). Incluir como mínimo tarea, fecha, revisión/commit probado, entorno y versiones relevantes, comandos o procedimiento reproducible, resultados PASS/FAIL/SKIP, métricas pertinentes, incidencias, limitaciones y conclusión. No inventar resultados ni copiar datos sensibles.
- Guardar esos informes en la ubicación documental definitiva autorizada de la fase, fuera de `laboratorios/`, para que sobrevivan a su eliminación; incorporar al control de versiones cuando corresponda al alcance autorizado. Verificar que se pueden leer y que contienen las evidencias necesarias antes de borrar los recursos originales de prueba.
- **Guardar el resultado, no el laboratorio:** eliminar por defecto los recursos pesados regenerables (compilaciones, ejecutables, cachés, proyectos de prueba duplicados, copias de modelos, imágenes o vídeos de diagnóstico y logs brutos voluminosos). No sustituir con un resumen los recursos originales del proyecto, evidencias visuales imprescindibles ni artefactos no reproducibles que deban conservarse para una aceptación pendiente; aplicar la excepción documentada y acotada de esta sección.
- Comprobar que los resultados aprobados funcionan sin el laboratorio y que ninguna revisión, prueba pendiente o proceso activo depende de los elementos a eliminar. Limpiar los artefactos propios prescindibles y, cuando quede vacío o sea completamente desechable, eliminar el subdirectorio completo de la tarea.
- Antes de borrar, comprobar rutas absolutas y su pertenencia al directorio autorizado de la tarea; no seguir enlaces simbólicos ni junctions hacia otros directorios. Prohibido usar borrados globales como `git clean -fdx` o eliminar indiscriminadamente `laboratorios/`. Preservar `laboratorios/README.md`, originales, recursos creativos, copias de seguridad y archivos de terceros.
- Si queda pendiente una aceptación visual, auditoría o reproducción no sustituible, conservar únicamente lo imprescindible, identificando ruta, tamaño, motivo y condición de eliminación; limpiar al resolverse si se trata de artefactos propios autorizados. Ante dudas, conservar y consultar.
- Medir, cuando el entorno lo permita, el tamaño antes y después de limpiar. El informe final debe indicar rutas limpiadas, espacio liberado, elementos retenidos y motivo, o la limitación que impidió medir o limpiar.
- **No dar por finalizada una tarea sin ejecutar esta limpieza o documentar explícitamente el impedimento justificado.** Si Codex no tiene acceso al equipo donde se generaron los archivos, indicar qué queda pendiente y proporcionar una instrucción de limpieza acotada y segura; no afirmar que se ha liberado espacio sin verificarlo.

Consulta también `laboratorios/README.md`.


## 4. Retención de resultados, espacio y cierre verificable

- En todas las pruebas de rendimiento, **extraer y conservar antes del cierre** métricas en CSV/JSON y resumen MD en una ruta definitiva versionable fuera de `laboratorios/`, indicando unidad, versiones, condiciones, variante, limitaciones y procedencia. Una exportación agregada de `.utrace` NO conserva la cronología ni todos sus canales; no borrar la captura hasta una decisión específica sobre esa pérdida.
- Antes de declarar cerrada una fase, consignar en el informe: ruta de laboratorio, tamaño y contenido, resultados trasladados, inventario de dependencias, si la carpeta es eliminable de extremo a extremo, y qué hace falta para autorizar su borrado. No acumular decenas de GB sin informar.
- Los intermedios de compilación (cabeceras `.pch`, objetos `.obj` SOLO cuando son de compilación, cachés, `Intermediate/`, `CMakeFiles/`) son regenerables, pero su eliminación exige no interferir con tareas ni procesos activos. No confundir objetos `.obj` de geometría 3D con los de compilación.
- Nunca eliminar por extensión, ni en bloque sin inspección, `.utrace`, `.blend`, `.blend1`, `.fbx`, `.glb`, `.uasset`, `.umap`, scripts no integrados, texturas originales o datos no versionados.

## 5. Exclusiones de limpieza durante HOST H06 (13/11/2026)

- **PROTECCIÓN ABSOLUTA: `laboratorios/host/h06/`** y su contenido, durante la ejecución de H06 (PR #142). Prohibido mover, modificar o borrar, también de forma indirecta mediante glob, enlaces o limpieza por patrón.
- **EXCLUIR `laboratorios/host/` completo**, otras tareas HOST activas, `laboratorios/f05/`, `laboratorios/F04/` y `C:\F04`, hasta revisar las dependencias y la actividad de Codex, CMake/CTest/UBT/Visual Studio.
- **No limpiar `laboratorios/valhalla/` ni `laboratorios/Enterprise_G/` mientras G0 de H06 esté pendiente**, porque H06 los inventarió como posibles proyectos Unreal reutilizables. Las métricas `.utrace` y los modelos 3D también quedan protegidos por separado.
- Una limpieza independiente debe comprobar primero que no atraviesa junctions/symlinks y que no afecta a recursos compartidos o procesos activos. Si aparece incertidumbre, aplazar **solo ese objetivo**, no el resto de la auditoría.
- Al cerrar H06, confirmar que los entregables, pruebas y resultados definitivos quedaron en GitHub, comprobar que ningún archivo del juego depende del laboratorio H06 y registrar la posibilidad real de eliminarlo. **No se borra H06 automáticamente al cerrar**.
