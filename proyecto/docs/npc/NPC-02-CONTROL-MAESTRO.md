# NPC-02 — Control maestro del conversor de ropa paramétrica

Actualización: 2026-12-05. Alcance específico del conversor NPC-02 acordado en diciembre; no equivale a la antigua numeración del plan preliminar general de personajes. Registro de dirección técnica separado de la rama de ejecución de Codex.

## Objetivo y límites
Convertir ropa externa FBX/GLB en vestuario paramétrico nativo de MetaHuman, sin piel atravesando visiblemente el tejido, con adaptación anatómica y movimiento correctos, salida .mhpkg y procedimiento reutilizable mediante scripts. Aprovechar Blender, Unreal y MetaHuman. Sin aplicación independiente, interfaz sofisticada, bases de datos, IA, gestor de biblioteca ni compatibilidad universal. No ampliar alcance sin autorización. Originales y candidatos útiles conservados.

## Hoja de ruta vigente
| Fase | Estado |
|---|---|
| NPC-02.01 Importación | Verde: mecanismo completado en el alcance probado |
| NPC-02.02 Conversión paramétrica nativa | Verde: mecanismo completado; calidad final pendiente |
| NPC-02.03 Ajuste anatómico y funcional | Amarillo: activa |
| NPC-02.04 Empaquetado e importación .mhpkg | Rojo: pendiente |
| NPC-02.05 Automatización | Amarillo: parcialmente desarrollada |
| NPC-02.06 Validación y cierre | Rojo: pendiente |

## Histórico: entrega auditada 2026-12-05 (R-I01-02; superada por actualización posterior)
- [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248), rama codex/npc02-vestuario-parametrico, abierta en borrador, no fusionada, 11 commits. Head comprobado: aa9c117a9b24445f490032829376536991f14eac.
- [Informe R-I01-02](https://github.com/robdor80/Videojuego_StarTrek/blob/aa9c117a9b24445f490032829376536991f14eac/proyecto/docs/npc/NPC-02.03-R-I01-02.md).
- [Informe civil anterior](https://github.com/robdor80/Videojuego_StarTrek/blob/af395a3b14c943f0af2be55d183c66fe57ed604f/proyecto/docs/npc/NPC-02-civil.md).

| Iteración | Estado |
|---|---|
| I01 | Ejecutada y auditada con avances parciales; referencia conservada |
| R-I01-01 | Fallida: corrección de pesos |
| R-I01-02 | Fallida: corrección postransferencia y simulación insuficientes |
| R-I01-03 | Activa según comunicación de fase: último ensayo de retopología localizada y ocultación corporal nativa |
| I02 | Pendiente: validación anatómica y funcional |
| I03 | Pendiente: actor ensamblado y LOD |
| I04 | Pendiente: reutilización |

### Resultados
- Persistencia de pesos modificados postransferencia demostrada en grafo diagnóstico; no integrada en el Wardrobe Item original. Control de identidad 14 poses; bind conservado. Contactos acumulados 302 -> 265 y autocruces 410 -> 371, con regresiones en marcha/carrera. Se cierra la vía de ajuste de pesos como intervención principal para Basic.
- Chaos Cloth activo, nueve colisionadores con respuesta efectiva, pero plegado y penetraciones inaceptables. No aprobar por mera activación del solver. Desplazamiento hasta 220,16 mm frente a distancia máxima nominal de 30 mm; causa aún por aislar.
- Body Hidden Face Map identificado; no aplicado ni validado aún. Solo ocultación bajo cobertura estable, con margen en aberturas, reversibilidad al cambiar prenda y verificación en actor ensamblado. No sustituye el ajuste de la malla ni justifica agujeros o deformaciones visibles.
- Basic categoría B. I01 se conserva. Cero prendas civiles totalmente aprobadas y cero paquetes propios .mhpkg validados.

### Decisión de dirección
Autorizar únicamente el ensayo acotado R-I01-03 ya propuesto: retopología localizada, máscara nativa y prueba reducida contra I01. Si no mejora suficientemente, cambiar de prenda, no abrir otra cadena indefinida de correcciones de Basic. No iniciar I02 hasta superar el control reducido. Validación posterior con marcha, carrera, asiento, escaleras, ROM, anatomías pertinentes y LOD aplicables; criterio visual de no penetración de piel innegociable. Mantener PR #248 en borrador.

### Recursos
Almacenamiento experimental identificado: 7,97 GB según actualización de fase; recuperado 0 bytes según informe. Inventario local en MSI: Inventario-NPC-02.03-R-I01-02.md. Priorizar limpieza manual segura de residuos propios identificados, sin eliminar originales, I01, evidencias ni dependencias. Retirar paquetes de Unreal desde Content Browser tras verificar referencias. Registrar espacio realmente recuperado; no darlo por liberado de antemano.

### Limitaciones de auditoría
Se verificaron metadatos de PR y el informe Markdown al SHA indicado; no se ejecutó Unreal ni se inspeccionaron las capturas binarias, el inventario local o el resultado de R-I01-03. No se certifica ninguna prenda ni se autoriza fusión. El registro no modifica la rama de Codex.

## Actualización vigente — 2026-12-05, I02 / R-I01-03

- [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248): abierta en borrador, no fusionada, 13 commits. Head comprobado: 9edd967a3b92488bf5936e26aeda8f23b7fb2bb9.
- [Informe I02](https://github.com/robdor80/Videojuego_StarTrek/blob/9edd967a3b92488bf5936e26aeda8f23b7fb2bb9/proyecto/docs/npc/NPC-02.03-I02.md).
- [Informe R-I01-03](https://github.com/robdor80/Videojuego_StarTrek/blob/9edd967a3b92488bf5936e26aeda8f23b7fb2bb9/proyecto/docs/npc/NPC-02.03-R-I01-03.md).
- Hoja de ruta de seis fases sin cambios. NPC-02.03 continúa abierta.

| Iteración | Estado vigente |
|---|---|
| I01 | Verde: avances parciales aceptados; referencia conservada |
| R-I01-01 | Rojo: corrección específica descartada |
| R-I01-02 | Rojo: postransferencia y simulación insuficientes |
| R-I01-03 | Verde: mejoras reutilizables aceptadas; no certifica ajuste dinámico ni retopología real |
| I02 | Amarillo: ejecutada, validación funcional no superada |
| R-I02-01 | Amarillo: autorizada, alineación anatómica y ajuste controlado |
| I03 | Rojo: validación completa de ensamblado y LOD pendiente |
| I04 | Rojo: demostración definitiva de reutilización pendiente |

### Avances comprobados
- R-I01-03: Alternativo V03 desde BLEND original a Wardrobe Item con 382 -> 0 cruces estáticos y cero autocruces, pero falla poses dinámicas. Basic preparada mantiene control estático; Basic original falla pasada automática. No se demostró mejora dinámica por retopología localizada en prenda real. No reabrir Basic como objetivo exclusivo.
- I02: soldadura de costuras y rechazo de autocruces residuales incluso sin regresión cuantitativa; ninguna de las tres nuevas fuentes supera filtro estático. Chaqueta Tommy Hilfiger: 560 -> 409 contactos corporales y 0 -> 199 autocruces; falda: 154 -> 0 y 2625 -> 2910; mono: 386 -> 105 y 29 -> 471. No se generaron Outfits de estas tres; pruebas dinámicas SKIP. Pérdidas de enlaces de texturas en GLB -> FBX y mapas separados sin asociar.
- Máscaras regionales automáticas solo en diagnóstico; asignación automática bloqueada. En seis vistas diagnósticas del vestido no hubo cambios superiores a 12 niveles por canal, sin certificar cobertura general ni deformación.
- Body Hidden Face Map nativo en ensamblado de control oficial: cuerpo LOD0 de 32336 a 25658 vértices (20,65 % menos); recuentos también obtenidos en LOD1–3. No implica esa reducción del coste total. Ensamblado con errores de Control Rig facial y horneado de materiales/pelo desactivado para prueba.
- PIE bajo NullRHI: sustitución de recurso corporal recortado por completo comprobada por referencia, no render. Ocultar solo ropa no restaura cuerpo. Cambio visual reversible, aberturas, build cocinada y estrategia modular eficiente pendientes. No multiplicar cuerpos por atuendo sin evaluar coste.
- Cero prendas civiles externas totalmente aprobadas; cero .mhpkg propios validados.

### Decisión vigente de dirección
Ratificar R-I02-01 acotada al motor existente: preselección de fuentes adecuadas, alineación anatómica por hitos (pose, mangas, piernas según categoría), ajuste superficial con control de autocruces y conservación de UV/materiales. Control positivo con entrada conocida que ya pasa (V03 o Basic preparada), control negativo y al menos una fuente externa nueva; parámetros reutilizables y prueba en dos anatomías pertinentes. Medir antes/después, distinguir defectos originales de introducidos y no aprobar mediante mera ocultación corporal. Si se supera el filtro estático, comprobar movimiento e inspección visual (marcha, carrera, ROM, asiento y levantamiento; escaleras cuando proceda). Si esta intervención no demuestra mejora clara y una candidata viable, detener ampliaciones y reevaluar con propietario el coste/beneficio antes de autorizar más cadenas de correcciones. No exigir universalidad ni desarrollar un motor general de retopología. No iniciar I03/I04 completas ni declarar fase aprobada hasta superar el control correspondiente. Mantener PR #248 en borrador.

### Recursos y límites
- I02: aproximadamente 843 MB de temporales nuevos pendientes; borrado bloqueado, 0 bytes recuperados en intento. 4,95 GB enviados a Papelera en iteración anterior excluidos de espacio recuperado. No interpretar 843 MB como total de residuos del proyecto ni como 7,13 GB recuperados respecto a inventario anterior. Limpieza manual segura con inventario, sin eliminar originales o candidatos útiles.
- Pico residente de Unreal 24,5 GB en prueba; no es rendimiento de juego. No abrir laboratorios nuevos por defecto.
- Auditoría documental de los dos informes y metadatos de PR; no ejecución independiente en MSI ni inspección de capturas binarias, ni certificación visual. Estado R-I02-01 comunicado por fase, no resultado verificado. No cambios en rama de Codex ni fusión.
