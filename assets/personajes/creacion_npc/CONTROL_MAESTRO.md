# Control maestro — Creación de NPC

Actualización: 2026-11-30. Estado: planificación preliminar acordada; NPC-00 pendiente de iniciar en su conversación propia. No se han creado ni probado modelos en esta iniciativa.

## Objetivo
Crear personajes principales artesanales, incluido un protagonista personalizable, y una biblioteca reutilizable para ensamblar NPC procedurales. CoreRPG conserva identidad, biología, estado y evolución; HOST comunica los datos según contratos a definir; Unreal representa visualmente al personaje. La generación visual no altera unilateralmente la identidad ni requiere cargar modelos de NPC fuera de escena.

## Plan de fases
| Fase | Objetivo | Estado | Criterio de salida inicial |
|---|---|---|---|
| NPC-00 | Arquitectura y planificación | Pendiente | Especificación, rutas, compatibilidad, pruebas y entregables acordados |
| NPC-01 | Preparación de MetaHuman y UE5 | Pendiente | Entorno y laboratorio aislado operativos, versiones verificadas |
| NPC-02 | Protagonista base | Pendiente | Cuerpo y rostro base humano-vulcano aceptados visualmente |
| NPC-03 | Rostros humano-vulcanos | Pendiente | Variantes piloto compatibles, orejas vulcanas fijas |
| NPC-04 | Variantes corporales | Pendiente | Cuerpos piloto y medidas compatibles con animación |
| NPC-05 | Cabello, ojos y piel | Pendiente | Catálogo piloto intercambiable |
| NPC-06 | Primer uniforme | Pendiente | Prenda compatible y probada en movimiento |
| NPC-07 | Ensamblado modular | Pendiente | Prototipo de cambio de componentes en ejecución, sin defectos bloqueantes |
| NPC-08 | Menú de creación del jugador | Pendiente | Selección y vista previa, restricciones fijas respetadas |
| NPC-09 | Guardado y recuperación de apariencia | Pendiente | Reconstrucción de la apariencia elegida tras recarga |
| NPC-10 | Generación automática de NPC | Pendiente | Configuraciones válidas, persistentes y reproducibles |
| NPC-11 | Ampliación de especies y vestuario | Pendiente | Biblioteca ampliada y compatibilidad verificada |
| NPC-12 | Personajes principales | Pendiente | Modelos artesanales y aceptación visual por personaje |
| NPC-13 | Optimización gráfica | Pendiente | Medición en MSI de memoria, LOD, tiempos y población visible |
| NPC-14 | Integración definitiva con HOST y CoreRPG | Pendiente | Contratos, integración, persistencia y pruebas de regresión aprobados |

NPC-00 es la fase de planificación; NPC-01 a NPC-14 son las catorce fases posteriores. El orden es revisable por dependencias. Antes de producir la biblioteca masiva, validar un ensamblado mínimo con cuerpos, rostros y ropa piloto. Si es necesario adelantar una prueba de NPC-07, registrarlo en NPC-00, sin declarar fases cerradas.

## Decisiones de diseño
- Protagonista: varón, híbrido humano-vulcano, orejas vulcanas no modificables; respetar biografía aprobada. Personalizables: rostro compatible, estatura, complexión, peinado, color del pelo, ojos y piel. Límites, variantes y opciones adicionales pendientes de aprobación.
- Personajes importantes: diseño artesanal, reutilizando componentes compatibles. Procedurales: selección automática por rasgos autorizados, restricciones anatómicas y semilla/configuración persistente. Cambios físicos posteriores explícitos, no aleatorios al recargar.
- Cuerpo base completo preferido a miembros arbitrariamente intercambiables; ropa, cabello y accesorios modulares. MetaHuman y Blender como herramientas iniciales; Fab para recursos genéricos; Meshy opcional. No asumir que MetaHuman Collections, ajuste paramétrico de ropa ni variación corporal continua funcionan en la versión instalada: verificar versión, carácter experimental, compatibilidad, animación y coste antes de adoptar. Alternativa: variantes preensambladas y materiales configurables.
- Uniformes Star Trek: adaptar recursos existentes si son utilizables o crear propios; comunicadores y galones 3D ya disponibles según el propietario (rutas, formatos y compatibilidad pendientes de inventario). Independizar ropa y galones del cuerpo. Probar clipping, deformaciones y anclajes.
- Persistir IDs de componentes, versión de catálogo, parámetros y semilla cuando corresponda; definir autoridad y migración con HOST/CoreRPG antes de integrar. No modificar dichos motores en las primeras fases.
- Prioridad: jugabilidad y relaciones, no calidad gráfica AAA. Calidad diferenciada por relevancia/distancia; NPC fuera de escena no cargados en UE.
- ChatGPT Instant y trabajo manual guiado; sin Codex ni compras salvo autorización. No prometer que Instant carece de límites.

## Próxima acción
Abrir conversación NPC-00 en CREACIÓN DE NPC'S. Revisar esta documentación, concretar arquitectura, inventario inicial, flujo de almacenamiento y pruebas mínimas. Tras cierre documentado, pasar a NPC-01. No iniciar la instalación ni alterar el proyecto UE principal todavía.

## Control de progreso
Estados: Pendiente / En curso / Bloqueada / Pendiente de aceptación / Completada y verificada. Cada actualización anotará fecha, fase, entregables, ruta/PR/commit, prueba, responsable y siguiente acción. No calcular avance global como porcentaje de fases equivalentes. En caso de divergencia, comprobar main y PR abiertas; no considerar fusionado un cambio solo por haber abierto su PR.
