# Catálogo de fabricación — cuerpos masculinos

Proyecto: Star Trek Legends / CREACIÓN DE NPC'S  
Laboratorio: NPC_MetaHuman_LAB  
Fecha: 2026-12-07  
Versión: 1.0 (plan de diseño; modelos aún no validados)  
Referencia de controles: [REFERENCIA_PARAMETROS_METAHUMAN.md](REFERENCIA_PARAMETROS_METAHUMAN.md).

## 1. Objetivo

Fabricar 15 anatomías masculinas adultas ordinarias, reutilizables para la generación procedural durante la partida y para seleccionar el cuerpo fuente de prendas externas. Estatura 175–195 cm. Variaciones controladas para evitar complicar innecesariamente el ajuste de vestuario. Predominio de físicos delgados, normales, fibrados y atléticos; dos perfiles musculosos de alturas claramente diferentes, especialmente útiles para marines, sin restricción de profesión.

Distribución: 3 delgados, 4 normales, 3 fibrados, 3 atléticos y 2 musculosos. El M01 cuenta dentro de los 15 y es el primer prototipo de fabricación. M16 (sobrepeso) queda reservado como cuerpo especial adicional, fuera de este lote; se definirá después.

## 2. Catálogo y valores iniciales de fabricación

Todos los valores de forma son objetivos solicitados al editor, no valores efectivos medidos. Altura en cm. Masculino/Femenino = -2 en todos los modelos. Musculatura y Obesidad son controles de forma sin equivalencia confirmada en kg o porcentaje de grasa. Mantener Unlock Body Ranges desactivado.

| ID estable | Altura | Complexión | Musculatura | Obesidad | Objetivo visual |
|---|---:|---|---:|---:|---|
| BODY_M_01 | 185 | Atlético | 0.65 | -1.20 | Prototipo de referencia; torso en V moderado, proporciones equilibradas |
| BODY_M_02 | 175 | Delgado | -0.85 | -1.30 | Estatura baja del catálogo, extremidades esbeltas |
| BODY_M_03 | 183 | Delgado | -0.65 | -1.55 | Delgado de estatura media, abdomen plano |
| BODY_M_04 | 191 | Delgado | -0.55 | -1.35 | Alto y esbelto, volumen contenido |
| BODY_M_05 | 177 | Normal | -0.25 | -0.65 | Proporciones naturales, poca definición |
| BODY_M_06 | 182 | Normal | 0.00 | -0.80 | Complexión media equilibrada |
| BODY_M_07 | 187 | Normal | 0.10 | -0.55 | Normal ligeramente robusto |
| BODY_M_08 | 193 | Normal | 0.15 | -0.75 | Alto, proporciones normales |
| BODY_M_09 | 176 | Fibrado | 0.35 | -1.65 | Definición visible, volumen muscular contenido |
| BODY_M_10 | 184 | Fibrado | 0.50 | -1.80 | Fibrado medio, definición marcada sin volumen excesivo |
| BODY_M_11 | 190 | Fibrado | 0.55 | -1.60 | Alto, delgado entrenado |
| BODY_M_12 | 180 | Atlético | 0.85 | -1.10 | Atlético compacto, hombros y extremidades desarrollados |
| BODY_M_13 | 190 | Atlético | 0.95 | -1.00 | Atlético alto, torso y piernas desarrollados |
| BODY_M_14 | 180 | Musculoso | 1.65 | -1.15 | Marine compacto, pecho, espalda, brazos y muslos fuertes |
| BODY_M_15 | 195 | Musculoso | 1.85 | -1.10 | Marine alto y potente, sin extremos de culturismo |

Los perfiles fuertes difieren 15 cm de altura. La musculatura y la obesidad afectan simultáneamente a múltiples medidas, por lo que las etiquetas de complexión son objetivos visuales que se deberán comprobar. No imponer medidas regionales arbitrarias ni confundir una etiqueta con una medida efectiva. No utilizar extremos de controles para los 15 ordinarios. No hay peso medido en el editor; cualquier referencia en kg será independiente y estimada.

## 3. Guía de revisión anatómica

- Delgado: poco volumen muscular, extremidades esbeltas, abdomen plano.
- Normal: proporciones equilibradas, musculatura moderada, apariencia cotidiana.
- Fibrado: músculos definidos, poco volumen adicional, adiposidad visual contenida.
- Atlético: hombros desarrollados, torso en V, brazos y piernas entrenados.
- Musculoso: pecho, espalda, hombros y extremidades voluminosos, sin extremos de culturismo.
- Comparar frontal, perfil y posterior; revisar cuello, hombros, cintura, caderas, brazos, muslos y proporciones. Evitar variaciones regionales innecesarias. El cuello requiere futura validación con rostros independientes; no darla por garantizada.
- Ajustes regionales solo si necesarios para conseguir el objetivo. Registrar objetivo, cambio y resultado en JSON. Conservar límites normales del editor.

## 4. Procedimiento reproducible por modelo

1. Crear su carpeta y recurso MetaHuman paramétrico editable.
2. Introducir, en orden, Masculino/Femenino, Musculatura, Obesidad y Altura; comprobar que objetivos y valores efectivos se mantienen tras las dependencias del solucionador.
3. Revisar visualmente, comparar con el catálogo y corregir si procede; no generar rig ni recursos pesados antes de decidir el flujo de preparación del prototipo.
4. Capturar todos los valores finales: 28 controles corporales, 2 diagnósticos y 5 opciones de configuración, según el documento de referencia. Registrar objetivos y efectivos cuando el editor muestre ambos, unidades, chinchetas utilizadas y cambios respecto al plan.
5. Guardar recurso editable y JSON individual con ID, versión, rutas, complexión, parámetros completos, estado de validación y compatibilidades únicamente comprobadas.
6. No dar por aprobado el cuerpo hasta la revisión del propietario. El M01 establecerá el procedimiento antes de producir el resto.

## 5. Almacenamiento y separación de piel

- Unreal: /Game/NPC/Cuerpos/Masculinos/BODY_M_XX/MHC_BODY_M_XX.
- Biblioteca fuente: assets/personajes/metahumans/cuerpos/masculina/BODY_M_XX/ (modelo fuente exportado cuando se valide el procedimiento y BODY_M_XX.json).
- Perfiles de piel independientes de la anatomía; no asignar etnia o tono permanentemente al cuerpo ni duplicar geometría para tonos. La paleta y las compatibilidades de rostro/cuerpo se gestionarán aparte.
- El catálogo anatómico no determina la frecuencia de generación de los NPC: CoreRPG elegirá los perfiles según sus reglas y compatibilidades. Los cuerpos de sobrepeso se tratarán por separado.

## 6. Control de fabricación

Estado inicial: 0/15 fabricados y validados. M01 en preparación. Los números de la tabla son el plan de fabricación, no una certificación ni un volcado de MetaHuman. Los JSON individuales prevalecen para conocer medidas reales y seleccionar cuerpos fuente de prendas externas. Cualquier ajuste al plan se documentará para mantener la trazabilidad.
