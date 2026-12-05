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

## Entrega auditada 2026-12-05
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
