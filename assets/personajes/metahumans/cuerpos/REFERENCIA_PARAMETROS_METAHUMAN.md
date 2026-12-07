# Referencia de parámetros corporales de MetaHuman

Proyecto Star Trek Legends / CREACIÓN DE NPC'S. Laboratorio NPC_MetaHuman_LAB. Versión de trabajo indicada UE 5.8.4. Fuente: dos capturas de 2026-12-07 del panel Cabeza y cuerpo > Parámetros de cuerpo > Paramétrico, recurso MHC_BODY_M_01 sin rig, antes de ajustar.

Inventario: 28 parámetros editables, 2 diagnósticos y 5 opciones de configuración. Etiquetas literales de la interfaz. Las claves JSON son propuestas internas, no identificadores oficiales de la API. Los valores son iniciales, no una anatomía aprobada. Medidas en cm como convención de trabajo (unidad no explícita en capturas); los tres controles globales de forma no tienen unidad física confirmada. No se observa un campo de peso.

## General

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Masculino/Femenino | sex_blend | 0.00 |
| Musculatura | muscularity | 0.00 |
| Obesidad | obesity | 0.00 |
| Altura | height | 171.75 |

## Torso superior

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| A lo largo del hombro | across_shoulder | 34.64 |
| Hombro a vértice | shoulder_to_apex | 28.50 |
| Longitud de intersección frontal | front_intersection_length | 37.10 |
| Pecho | chest | 104.84 |
| Envergadura del busto | bust_span | 22.48 |
| Bajo el busto | underbust | 92.19 |
| Cuello a cintura | neck_to_waist | 35.82 |

## Torso inferior

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Cintura | waist | 87.48 |
| Cadera alta | high_hip | 94.96 |
| Cadera | hip | 103.09 |

## Cuello

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Cuello | neck | 37.07 |
| Base del cuello | neck_base | 40.76 |
| Longitud del cuello | neck_length | 7.49 |

## Brazos

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Longitud de parte superior del brazo | upper_arm_length | 34.06 |
| Longitud de parte inferior del brazo | lower_arm_length | 25.43 |
| Antebrazo | forearm | 26.35 |
| Bíceps | biceps | 32.67 |
| Codo | elbow | 26.44 |
| Muñeca | wrist | 16.56 |
| Circunferencia de la mano | hand_circumference | 20.26 |

## Piernas

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Entrepierna | inseam | 70.87 |
| Muslo | thigh | 57.35 |
| Transición | transition | 35.70 |
| Gemelo | calf | 37.40 |

## Diagnósticos (campos atenuados)

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Altura de hombro | shoulder_height | 147.06 |
| Tiro | rise | 80.25 |

## Parámetros del cuerpo (configuración)

| Etiqueta de interfaz | Clave JSON | Valor inicial |
|---|---|---:|
| Show Measurements | show_measurements | true |
| Scale Ranges by Height | scale_ranges_by_height | true |
| Unlock Body Ranges | unlock_body_ranges | false |
| Parameters Range Multiplier | parameters_range_multiplier | 2.5 (atenuado) |
| Body Delta | body_delta | 1.0 |

## Procedimiento de catalogación

- Ajustar primero Masculino/Femenino, Musculatura, Obesidad y Altura; comprobar sentido y límites de los controles globales.
- Ajustar medidas regionales necesarias sin forzar rangos; verificar dependencias. Registrar estado de chinchetas si se utilizan. El botón Restablecer cuerpo es una acción, no un parámetro.
- Capturar valores finales completos, incluidos diagnósticos y configuración; distinguir objetivos de resultados. Diagnósticos atenuados: registrar como resultados.
- JSON individual: ID, versión, ruta Unreal, parámetros agrupados, unidades, diagnósticos, configuración, estado de validación. Peso de referencia, si se utiliza, separado de las medidas reales.
- Conservar modelo original editable. Validar visualmente y registrar compatibilidad con prendas, cabezas y pieles solo cuando haya pruebas.
- Anatomía y perfil cutáneo independientes cuando lo permita el ensamblado validado. Los controles de piel no están incluidos en estas capturas.

## Organización

- Unreal: /Game/NPC/Cuerpos/Masculinos/BODY_M_01/MHC_BODY_M_01; equivalentes para otros cuerpos y /Game/NPC/Cuerpos/Femeninos.
- Pieles: /Game/NPC/Pieles.
- Biblioteca fuente: assets/personajes/metahumans/cuerpos/; JSON individuales junto a sus modelos fuente, fuera del Content Browser.
- Objetivo: 15 masculinos y 15 femeninos ordinarios, más dos especiales con sobrepeso fuera del lote ordinario; diferencias moderadas para facilitar adaptación de prendas.

## Pendientes

Comprobar si los límites observados se mantienen en otras configuraciones, significado geométrico exacto de Transición y Longitud de intersección frontal, comportamiento de chinchetas, unidades y nombres oficiales de API, exportación y compatibilidad real en tiempo de ejecución. No se han ejecutado pruebas ni modificado recursos Unreal al redactar esta referencia.

## Calibración de controles generales — 2026-12-07

Pruebas manuales en el laboratorio con los límites de rango normales (Unlock Body Ranges desactivado). Los rangos son los observados en las condiciones ensayadas, no garantía para todas las configuraciones.

| Control | Mínimo solicitado | Máximo solicitado | Efectivo mínimo observado | Efectivo máximo observado |
|---|---:|---:|---:|---:|
| Masculino/Femenino | -2.000 | 2.000 | -1.94 | 1.94 |
| Musculatura | -2.323 | 2.323 | -2.26 | 2.27 |
| Obesidad | -2.753 | 2.753 | -2.70 | 2.61 |

Masculino/Femenino: negativo masculino, positivo femenino. Musculatura y Obesidad: negativo reduce, positivo aumenta el rasgo. Pruebas de musculatura con Masculino/Femenino solicitado -2; pruebas de obesidad con Masculino/Femenino -2 y Musculatura 0. En cada prueba se observan variaciones automáticas en medidas y otros controles; por ejemplo, la altura pasa de 187.01 a 192.76 en los extremos de obesidad. No interpretar los controles como kg, porcentajes de grasa o medidas fisiológicas. 

Registrar en el JSON tanto el objetivo solicitado como el resultado efectivo mostrado cuando ambos estén disponibles; capturar todas las medidas finales tras los ajustes. Para el catálogo ordinario utilizar rangos moderados, mantener Unlock Body Ranges desactivado y comprobar la altura después de configurar los tres controles de forma. La calibración no equivale a validación de compatibilidad de ropa o ensamblado.
