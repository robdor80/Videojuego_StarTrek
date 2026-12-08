# Sistema modular de pieles MetaHuman — prototipo

Fecha: 2026-12-08. Proyecto Star Trek Legends. Laboratorio NPC_MetaHuman_LAB. Recurso de prueba MHC_BODY_M_01. Evidencia: capturas y comprobaciones visuales del propietario en el editor, no ensayo automatizado ni build empaquetada.

## Resultados observados

- ADN corporal y Body Skeletal Mesh exportados sin generar rig completo; malla independiente MHC_BODY_M_01_Body, con cuatro LOD y material inicial M_GrayTexture_Body.
- Materiales > Piel > Tono de piel expone U/V. Exportar > Exportación de materiales requiere descargar fuentes de textura; se usaron 2K, Apply as Overrides desactivado.
- Exportación genera MHC_BODY_M_01_MaterialsExport/Body y Face, con Materials y Textures. Body incluye MI_Body_Skin y 11 texturas. Face incluye MI_Face_Skin_LOD0, LOD1, LOD2, LOD3, LOD4, LOD5to7 y otros materiales no cutáneos (ojos, dientes, etc.).
- El material corporal exportado tiene padre MI_Skin_Body_MHC. Use Baked Material desactivado en la captura.
- En Preview Mesh del editor de material se seleccionó MHC_BODY_M_01_Body; la piel clara se visualizó correctamente sin alterar la geometría. Es una previsualización, no asignación persistente ni prueba runtime.
- Ajustes temporales: Basecolor Global Value 1.0 -> 0.65 -> 0.05 oscureció la piel; Basecolor Global Hue 0 -> 0.05 produjo un matiz amarillento; Basecolor Global Saturation 0 -> 0.25 aumentó la saturación hacia naranja. Restaurar valores neutros y desactivar overrides de prueba. Estos controles no son el mecanismo principal propuesto para piel natural.
- Al sustituir los seis escalares RGB de SKIN_01 por los de SKIN_07 en su instancia corporal, sin cambiar referencias de texturas ni geometría, el propietario confirmó visualmente el cambio al tono oscuro. Posteriormente restauró los seis originales. No se ha medido equivalencia pixel a pixel ni comprobado identidad binaria entre texturas de ambas exportaciones.

## Perfiles de referencia medidos

| Parámetro | SKIN_01 (muy clara) | SKIN_07 (oscura) |
|---|---:|---:|
| U | 0.05 | 0.75 |
| V | 0.50 | 0.50 |
| gbias | 81.783287 | 10.812387 |
| ggain | 24.640112 | 5.0 |
| bbias | 62.488979 | 4.567814 |
| bgain | 17.60008 | 4.0 |
| rbias | 163.702545 | 36.666779 |
| rgain | 50.180241 | 15.0 |
| Roughness UI Multiply | 1.06 | 1.06 |

Los seis escalares se encuentran en 012 - UI Specific Inputs. Para SKIN_01 coinciden exactamente en Body y Face LOD0; para SKIN_07 coinciden en Body, Face LOD0 y Face LOD5to7. Roughness UI Multiply también coincide en las capturas. No se afirma que coincidan todos los parámetros de los materiales ni que los LOD intermedios ya hayan sido revisados. El material facial referencia Color_CHEST, Normal_CHEST y recursos de ropa interior/máscaras del pecho; conservar dependencias apropiadas. La previsualización de un material facial sobre una malla corporal no demuestra su compatibilidad facial.

## Diseño propuesto

CoreRPG guarda skin_id separado de body_id y face_id. UE resuelve los seis escalares del perfil y los aplica a materiales corporales y faciales compatibles, conservando texturas propias de cada identidad/variante anatómica y los detalles regionales. Usar instancias dinámicas por personaje o instancias predefinidas compartibles si las pruebas lo permiten; nunca modificar globalmente una instancia compartida para personalizar un único NPC. No duplicar geometría por tonalidad. Compartir texturas solo cuando se demuestre que son compatibles; diferentes índices de textura, sexo, edad o identidad pueden requerir variantes. No sustituir las texturas faciales de todos los personajes por las de M01. Conservar máscaras de ocultación corporal necesarias para vestuario.

Ruta experimental: /Game/NPC/Pieles/SKIN_01 y /Game/NPC/Pieles/SKIN_07. Catálogo documental: assets/personajes/metahumans/pieles/. La carpeta de piel no define etnia ni anatomía.

## Paleta de diseño provisional

| ID | Descripción | U | V | Estado |
|---|---|---:|---:|---|
| SKIN_01 | Muy clara | 0.05 | 0.50 | RGB observado |
| SKIN_02 | Clara | 0.15 | 0.50 | Propuesta |
| SKIN_03 | Clara cálida | 0.25 | 0.20 | Propuesta |
| SKIN_04 | Mediterránea | 0.35 | 0.35 | Propuesta |
| SKIN_05 | Bronceada | 0.50 | 0.50 | U/V inicial del M01; RGB pendiente |
| SKIN_06 | Oliva | 0.35 | 0.80 | Propuesta |
| SKIN_07 | Oscura | 0.75 | 0.50 | RGB observado |
| SKIN_08 | Muy oscura | 0.95 | 0.50 | Propuesta |

No inventar escalares de los perfiles restantes ni asumir una interpolación lineal. Obtenerlos del editor y comprobar apariencia.

## Pendientes antes de certificar

1. Conservar los recursos exportados y restablecer el tono inicial del M01 (U/V 0.50/0.50), verificando que no se guardan overrides temporales.
2. Revisar LOD faciales intermedios y continuidad cuello/pecho con cabeza y cuerpo correctamente ensamblados bajo iluminación común.
3. Verificar otros cuerpos y rostros, especialmente femeninos, índices de textura y máscaras.
4. Probar en PIE y build empaquetada la aplicación de los seis escalares, independencia entre dos NPC simultáneos, cambios LOD y persistencia de skin_id. Comprobar si los materiales optimizados/baked exponen y usan los parámetros o necesitan una ruta distinta.
5. Medir almacenamiento, memoria y coste de renderizado antes de decidir optimización definitiva. No dar por aprobado el sistema runtime a partir de las pruebas de editor.
