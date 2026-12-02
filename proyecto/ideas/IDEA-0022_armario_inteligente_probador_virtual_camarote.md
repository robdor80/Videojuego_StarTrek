# IDEA-0022 — Armario inteligente y probador virtual en el camarote del jugador

**Fecha de aprobación y solicitud de registro:** 2 de diciembre de 2026.  
**Estado:** **APROBADA COMO IDEA DE DISEÑO**; planificación, implementación y pruebas pendientes.  
**Decisión del autor:** construir un armario futurista e interactivo en el camarote del jugador. Al acercarse y pulsar un botón, se abre una interfaz con su colección de prendas; aparece un avatar 3D del propio jugador con la ropa que lleve puesta. El usuario puede **probar visualmente combinaciones** de pantalones (por ejemplo, vaqueros), jerséis, cazadoras, uniformes y otros elementos, y **confirmar** para que su personaje los vista realmente. Cambiarse de ropa debe exigir estar en un lugar adecuado, **no suceder instantáneamente en cualquier pasillo**.

## 1. Experiencia de juego

1. El personaje se dirige a **su camarote** o a una instalación de vestuario realmente habilitada. El armario debe existir en la configuración 3D jugable de la nave, no ser un menú global sin contexto.
2. Al aproximarse, el usuario ve la interacción «Abrir armario» y la activa mediante un botón/tecla. Se comprueban localización, permisos, disponibilidad y restricciones del entorno.
3. La interfaz **LCARS de vestuario** muestra miniaturas de prendas disponibles en su colección: ropa civil, uniformes autorizados, calzado y accesorios compatibles. Las miniaturas proceden de modelos y materiales verdaderamente preparados, no de iconos genéricos sin correspondencia con los activos.
4. Un **avatar 3D del propio jugador**, con identidad, morfología, rostro, pelo, orejas vulcanas y apariencia vigentes, muestra el atuendo actual. Seleccionar prendas las aplica **solo a la vista previa**, conservando mientras tanto el atuendo real.
5. Permitir probar combinaciones, rotar y acercar/alejar la cámara, volver al atuendo previo, quitar una prenda del conjunto de previsualización, filtrar categorías y, si conviene, guardar combinaciones favoritas o conjuntos preparados.
6. Pulsar «Vestirse / Confirmar» solicita una acción del juego con contexto válido; tras autorización y ejecución se actualizan **el atuendo real del personaje**, el estado persistente y la representación UE5. «Cancelar» descarta todos los cambios de prueba.
7. El cambio puede llevar un tiempo coherente dentro del juego y una transición/animación discreta. No hace falta producir una escena de desnudo: la vestimenta y la privacidad se resuelven sin romper la inmersión.

**Ejemplo de uso:** desde el armario del camarote pruebas unos vaqueros, un jersey y una cazadora sobre tu MetaHuman; si te gusta el resultado, confirmas y sales a pasear por la nave vestido así. Si cancelas, sigues con el uniforme anterior.

## 1A. Ampliación aprobada — conjuntos favoritos de vestimenta (02-12-2026)

**Decisión expresa del autor:** aprobar la propuesta de **guardar conjuntos favoritos** dentro de este mismo armario. No constituye una idea independiente ni autoriza cambiarse fuera de un vestuario válido.

- El jugador puede elegir las prendas del probador y pulsar **«Guardar conjunto»** sin tener que vestirlo inmediatamente.
- Cada conjunto tendrá un **nombre personalizable** y una miniatura/previsualización con el MetaHuman: por ejemplo, «Uniforme de servicio», «Informal», «Deportivo» y «Gala».
- Desde **«Mis conjuntos»**, puede **previsualizar, seleccionar, renombrar, sobrescribir y eliminar** conjuntos. Al elegir uno, todas sus prendas compatibles se cargan juntas **en la vista previa**.
- **«Vestirse / Confirmar»** es la única acción que solicita equipar el conjunto realmente, con las mismas comprobaciones de ubicación, tiempo, permisos e inventario que el resto del armario. Abrir o seleccionar un favorito **no cambia por sí solo** la ropa que lleva el personaje.
- Los favoritos se guardan y recuperan con la partida mediante **referencias estables a prendas/variantes**, no copias duplicadas de modelos 3D ni concesiones de inventario. Si una prenda desaparece, deja de pertenecer al jugador, ya no se adapta a su cuerpo o el uniforme deja de estar autorizado, mostrar la incidencia y pedir sustituirla; **no fabricar la prenda ni equipar un conjunto inválido**.
- Los conjuntos favoritos serán **personales de ese personaje**, no idénticos para todos los NPC, y se conservarán al cerrar/cargar una partida. Podrá almacenarse su etiqueta visual/orden de preferencia sin crear nuevos objetos físicos.
- En la futura app Android de consulta (IDEA-0019), los favoritos podrán figurar como información del último guardado **sin permitir equiparlos desde el teléfono**.

**Pruebas específicas WARD-07:** guardar y recuperar tras save/load; vista previa sin mutación; renombrar/sobrescribir/borrar; cambiar de favorito; prenda retirada/no disponible; prohibición de uniforme; cambio de cuerpo; intento de vestirlo fuera de camarote o vestuario habilitado.

## 2. Integración con modelos MetaHuman, prendas y recursos existentes

- La representación ha de usar el **mismo personaje visual** que está en la partida, evitando una segunda cara/cuerpo que no se corresponda con el jugador.
- Un catálogo de prendas identifica asset UE5 real, categoría/ranura, cuerpo(s) compatibles, variantes de material, icono/miniatura, dependencias, tallas/adaptación y estado de validación.
- Los activos obtenidos y descargados son **recursos de producción**. No implica que toda prenda descargada pertenezca automáticamente al personaje en el World State; distinguir *biblioteca de assets*, *catálogo permitido* y *ropa poseída o asignada*.
- Admitir **ropa por capas** y reglas explícitas de compatibilidad (pantalón, camiseta/jersey, chaqueta, botas, uniforme, prendas integrales, accesorios), sin solapamientos, duplicados ni combinación absurda.
- Para MetaHuman/UE5 estudiar componentes de ropa modular/esquelética y rig compatibles, skinning, física/colisiones, ropa ajustada al cuerpo, morphs, deformaciones durante movimientos, LOD, materiales y optimización de GPU. **No asumir** que un FBX, una prenda de Fab o ropa de Blender encaja automáticamente en el MetaHuman: cada activo debe prepararse y verificarse.
- Conservación de la **identidad visual**, coherencia con evolución corporal autorizada por CoreRPG y adaptación cuando cambien talla/complexión en el tiempo.
- Evitar cargar de golpe cientos de prendas de alta resolución; previsualización mediante recursos bajo demanda, miniaturas ligeras y caché acotada para el MSI.

## 3. Separación de responsabilidades

- **CoreRPG (genérico):** identidad persistente, actor/objeto e inventario, tiempo, localización, reglas generales y transición de estado, guardado/restauración. No codificar uniformes de Starfleet dentro de su núcleo.
- **Star Trek Legends (dominio):** catálogo de uniformes y ropa civil, permisos de vestuario por departamento/puesto, restricciones por servicio, vestuarios habilitados, conjuntos y compatibilidad del equipo. No permitir que el menú de prueba conceda propiedad, rango o habilitación.
- **HOST:** comunicación de datos autoritativos, solicitud validada de cambio de vestimenta y reflejo del resultado.
- **Unreal Engine/MetaHuman:** armario físico, interacción de proximidad, interfaz LCARS, cámara y avatar de probador, montaje visual de prendas y animación/transición. La vista previa nunca escribe World State.
- **Blender/Fab:** fuente de recursos 3D, conversiones, materiales y correcciones de prendas; su biblioteca no es el inventario del jugador.

**Invariantes:**
- `preview_outfit != equipped_outfit`. Solo una confirmación autorizada cambia el atuendo persistente.
- No teletransporte al camarote ni cambios remotos a voluntad mientras el personaje está en un corredor.
- Un uniforme de servicio debe respetar rango, puesto, normativa y contexto; la ropa civil se permitirá donde corresponda a las reglas de la partida.
- El jugador conserva su identidad al equipar, cancelar, guardar y cargar; ninguna prenda cambia cara/especie ni regeneración de NPC.
- El armario no convierte material artístico de disco en posesiones de campaña sin una regla legítima.

## 4. Fases propietarias y vínculos

- **NPC/MetaHumans/Blender — preparación visual:** catálogo de prendas, revisión de rig/cuerpo, texturas, materiales, miniaturas y compatibilidades.
- **F07 — interiores/UE5:** existencia del armario, punto de interacción en camarote, cámaras, montaje y streaming.
- **F11 — carrera/puesto:** autorizaciones de uniformes y vestimenta de servicio por rol/destino/rango.
- **F12 — vida a bordo:** cambio de ropa como acción localizada de vida cotidiana, tiempo, privacidad y disponibilidad del camarote.
- **F14 — presentación e interfaz:** LCARS de armario, navegación por categorías y probador interactivo.
- **F15 — QA:** validación de combinaciones, clips, animación, guardado/restauración, rendimiento, transiciones y ausencia de cambios fuera de lugar.
- **Contratos ya existentes:** `sistemas/gameplay/characters/character_runtime_model.json` mantiene identidad visual e inventario; `sistemas/gameplay/ship_operations/shipboard_life_state_contract.json` gobierna ubicación/vida privada; `sistemas/gameplay/inventory/persistent_unique_object_contract.json` distingue tipos y objetos realmente poseídos.
- **Complemento opcional:** el futuro PADD Android podría **consultar** el atuendo de la última partida (IDEA-0019), pero **no permitir cambiarlo** remotamente.

La implementación detallada se sitúa de forma transversal entre F07/F12/F14, **sin adelantar trabajo de fases activas ni alterar su cierre**. Se podrán reutilizar piezas en otras residencias/vestuarios y para NPC si posteriormente se autoriza; la primera experiencia requerida es la del jugador en su camarote.

## 5. Hitos candidatos — WARD-01 a WARD-08

1. **WARD-01:** contrato de prendas, ranuras, capas, variantes, etiquetas, propiedad/habilitación e identidad persistente.
2. **WARD-02:** inventario y auditoría de activos de ropa ya descargados; estado preparado/no preparado, rig MetaHuman, materiales, licencia y limitaciones.
3. **WARD-03:** prototipo de montaje de conjuntos con MetaHuman de prueba; evitar clipping, conflictos y errores de escalado.
4. **WARD-04:** armario 3D de estética Galaxy Refit A2 con interacción de proximidad dentro del camarote real.
5. **WARD-05:** interfaz LCARS, miniaturas, vista previa 3D, mezcla de prendas, cancelar y confirmar.
6. **WARD-06:** ejecución autoritativa del cambio en tiempo/lugar habilitado y persistencia de atuendo/inventario.
7. **WARD-07:** **conjuntos favoritos aprobados**: guardar/nombrar/renombrar/sobrescribir/eliminar, aplicar a vista previa, comprobar disponibilidad y permisos, persistencia save/load, filtros por puesto/servicio y ampliación progresiva del catálogo.
8. **WARD-08:** certificación en UE5/MSI de guardado, restauración, animaciones, conflictos por capas, rendimiento y cambios de aspecto a lo largo de campaña.

## 6. Casos de prueba de aceptación

- Desde el pasillo, la acción «Cambiar de ropa» no está disponible si no existe un vestuario válido; sí al llegar al armario de tu camarote.
- Cambias la combinación en el probador y pulsas **Cancelar**: el personaje real sigue vestido como estaba.
- Confirmas vaqueros + jersey + cazadora compatibles: tras una acción autorizada, el personaje usa el conjunto fuera del camarote, y se conserva tras save/load.
- Pruebas unas botas incompatibles, una prenda sin asset preparado o un uniforme no autorizado: el sistema explica el bloqueo, no fuerza la combinación ni crea propiedad ficticia.
- Una ropa adaptada a otro cuerpo no provoca deformaciones inaceptables al animar caminar, sentarse y subir escaleras.
- El prototipo se ejecuta con el avatar correcto del jugador y mantiene calidad/consumo de recursos dentro de objetivos MSI.

**No implementado:** esta aprobación registra la idea, no declara creado el armario, la interfaz, el probador 3D ni los activos convertidos para MetaHuman.
