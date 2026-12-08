# Catálogo de fabricación — cuerpos femeninos

Proyecto: Star Trek Legends / CREACIÓN DE NPC'S  
Laboratorio: NPC_MetaHuman_LAB  
Fecha: 2026-12-08  
Versión: 1.0 (plan de diseño; objetivos iniciales, pendientes de validación)  
Referencia: [REFERENCIA_PARAMETROS_METAHUMAN.md](REFERENCIA_PARAMETROS_METAHUMAN.md). Procedimiento de referencia: [CATALOGO_CUERPOS_MASCULINOS.md](CATALOGO_CUERPOS_MASCULINOS.md).

## 1. Objetivo

Fabricar 15 anatomías femeninas adultas ordinarias, reutilizables para la generación procedural de NPC y el ajuste de prendas externas. Estaturas entre 170 y 180 cm. Predominio de cuerpos esbeltos, normales esbeltos, fibrados y atléticos, con variación natural de proporciones y busto prominente. Mantener diferencias controladas para facilitar el ajuste de vestuario.

Distribución: 4 esbeltos, 4 normales esbeltos, 4 fibrados y 3 atléticos. F16 (sobrepeso) queda reservado como cuerpo especial adicional, fuera del lote ordinario; sus valores se definirán después.

## 2. Catálogo y valores iniciales de fabricación

Masculino/Femenino = +2 en todos los modelos. Altura en cm. Musculatura y Obesidad son controles de forma sin unidad física confirmada. Mantener Unlock Body Ranges desactivado. Los valores siguientes son propuestas de entrada, no resultados del solucionador. La calibración realizada con cuerpos masculinos no garantiza idéntico comportamiento en los femeninos.

| ID estable | Altura | Complexión | Musculatura | Obesidad | Talla española de sujetador objetivo orientativa | Objetivo visual |
|---|---:|---|---:|---:|---:|---|
| BODY_F_01 | 175 | Normal esbelta | -0.15 | -1.00 | 95 | Prototipo equilibrado; cintura y caderas naturales |
| BODY_F_02 | 170 | Esbelta | -0.65 | -1.35 | 90 | Estatura baja del catálogo, extremidades finas |
| BODY_F_03 | 173 | Esbelta | -0.55 | -1.45 | 95 | Silueta ligera y alargada |
| BODY_F_04 | 177 | Esbelta | -0.65 | -1.35 | 100 | Silueta alta y cintura definida |
| BODY_F_05 | 180 | Esbelta | -0.45 | -1.40 | 95 | Alta, extremidades largas y volumen contenido |
| BODY_F_06 | 171 | Normal esbelta | -0.30 | -0.85 | 95 | Proporciones compactas y naturales |
| BODY_F_07 | 176 | Normal esbelta | -0.20 | -0.75 | 105 | Silueta curvilínea, cintura natural |
| BODY_F_08 | 179 | Normal esbelta | 0.00 | -0.85 | 100 | Alta, caderas y torso equilibrados |
| BODY_F_09 | 170 | Fibrada | 0.35 | -1.50 | 90 | Definición moderada, volumen contenido |
| BODY_F_10 | 174 | Fibrada | 0.45 | -1.60 | 95 | Abdomen y extremidades entrenados |
| BODY_F_11 | 177 | Fibrada | 0.40 | -1.45 | 100 | Definición visible sin volumen excesivo |
| BODY_F_12 | 180 | Fibrada | 0.55 | -1.55 | 95 | Alta, ligera y entrenada |
| BODY_F_13 | 172 | Atlética | 0.75 | -1.15 | 95 | Atlética compacta, piernas fuertes |
| BODY_F_14 | 176 | Atlética | 0.90 | -1.10 | 100 | Hombros y extremidades desarrollados |
| BODY_F_15 | 180 | Atlética | 1.00 | -1.05 | 100 | Atlética alta, musculatura funcional |

## 3. Calibración del busto y revisión anatómica

- Las tallas españolas 90–105 son referencias de sujetador, no circunferencias de pecho en cm. La copa no está fijada; la talla por sí sola no determina el volumen del busto.
- En F01 comprobar primero los cuatro controles globales y sus resultados. Después comprobar Pecho (chest), Bajo el busto (underbust), Envergadura del busto (bust_span) y cintura. Ajustar regionalmente solo si hace falta para alcanzar una silueta esbelta y un busto prominente proporcionado. No introducir la talla de sujetador directamente como valor de Pecho. No forzar rangos ni fijar una equivalencia arbitraria.
- Registrar objetivos regionales solicitados y efectivos cuando proceda, chinchetas utilizadas y cambios inducidos sobre otros parámetros. La talla orientativa no se certificará sin medidas y criterio de copa; prevalecen las medidas reales.
- Revisar frontal, perfil y posterior en Skin: cuello, hombros, busto, cintura, caderas y extremidades. Evitar deformaciones y extremos innecesarios. F01 fija el procedimiento para los siguientes; si exige cambios de objetivos, documentarlos antes de continuar.

## 4. Procedimiento reproducible

1. Crear la carpeta y recurso MetaHuman paramétrico editable.
2. Introducir, en orden, Masculino/Femenino, Musculatura, Obesidad y Altura. Ajustar regiones únicamente cuando sea necesario y verificar de nuevo los valores efectivos.
3. Revisar visualmente y capturar los 28 parámetros corporales, 2 diagnósticos y 5 opciones de configuración. Registrar los valores finales en JSON individual según el esquema 1.0 de los masculinos, conservando las claves establecidas y distinguiendo medidas de objetivos. No inventar peso ni compatibilidades.
4. Guardar recurso editable. Exportar únicamente DNA Body a la biblioteca fuente y Body Skeletal Mesh a la carpeta Unreal del cuerpo (Head, Full Body y Overwrite Existing Assets desactivados). No generar rig completo ni descargar texturas por cuerpo en esta fase.
5. Guardar todo. Validación conjunta de ensamblado, LOD, pieles, rostros y ropa posterior; no declarar estas compatibilidades sin prueba.

## 5. Almacenamiento y separación de piel

- Unreal: /Game/NPC/Cuerpos/Femeninos/BODY_F_XX/MHC_BODY_F_XX.
- Biblioteca fuente propuesta (simétrica a masculina): assets/personajes/metahumans/cuerpos/femenina/BODY_F_XX/ (BODY_F_XX.json y DNA corporal). Confirmar estructura local al iniciar.
- Pieles, rostros, ojos y peinados independientes de anatomía; no duplicar geometría por tono de piel.
- CoreRPG asignará perfiles según reglas y compatibilidades; el número de variantes no determina su frecuencia de aparición. Los cuerpos especiales con sobrepeso se tratarán por separado.

## 6. Estado

Catálogo femenino: 0/15 fabricados. F01 es el prototipo. Los 15 masculinos ordinarios y M16 han sido reportados como fabricados y exportados por el usuario; la validación modular conjunta sigue pendiente. Este documento fija objetivos de diseño, no certifica resultados ni modifica recursos Unreal.
