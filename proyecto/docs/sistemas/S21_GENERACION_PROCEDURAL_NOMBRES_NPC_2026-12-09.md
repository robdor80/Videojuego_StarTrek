# S21 — Generación procedural de nombres e identidad onomástica de NPC

**Decisión del autor:** 09/12/2026. **Estado:** sistema conceptual incorporado a Star Trek Legends; contrato **propuesto**, no implementado ni certificado. Las distribuciones porcentuales y las bibliotecas masivas quedan expresamente pendientes de decisión y elaboración conjunta. **No se modifican CoreRPG, HOST, Unreal ni los sistemas S01–S20**.

## 1. Objetivo

Crear nombres cultural y lingüísticamente coherentes para NPC nuevos, según especie, planeta, origen cultural/nacional y reglas configurables. No se trata de generar dos sílabas aleatorias: cada identidad debe resultar creíble, reproducible, estable y adecuada a su población. La misma infraestructura genérica debe poder aprovecharse en otros videojuegos mediante paquetes de reglas y datos independientes de Star Trek.

S21 es un **sistema de definición de reglas, bibliotecas y contratos de consumo**. No constituye un segundo registro de personajes: CoreRPG sigue siendo dueño de la identidad persistente y de la admisión de la entidad.

## 2. Distribución jerárquica de poblaciones

La asignación se realiza en dos o más niveles, no en una única tabla plana:

1. **Contexto de generación**: nave, base, planeta, época, organización o población. Cada contexto puede heredar una plantilla predeterminada y aplicar excepciones justificadas.
2. **Especie**: porcentajes de humanos, vulcanos, andorianos, etc. La suma de los pesos de especie de la plantilla válida será 100 %. No se asume ahora ninguna cifra para nuestra Enterprise-D.
3. **Si es humano**: porcentaje por procedencia nacional/cultural **dentro del subconjunto humano**; total normalizado al 100 %. El porcentaje humano no se confunde con el de españoles, franceses o estadounidenses.
4. **Si es extraterrestre**: especie → planeta o región/cultura de origen, si existen diferencias relevantes → estilo onomástico; pesos normalizados en cada nivel.
5. **Reglas de nombre**: elegir un patrón permitido y extraer piezas de bibliotecas compatibles; verificar restricciones y fijar el resultado en la identidad CoreRPG.

Los porcentajes se aplican al **conjunto de nuevas identidades de la plantilla**, no son cuotas rígidas que reescriban tripulantes ya existentes. Para plantillas pequeñas podrán usarse sorteos ponderados y/o cuotas aproximadas con desempate determinista; el criterio técnico se decidirá cuando se implemente. Debe ser posible tener dotaciones especializadas y configurar distribuciones diferentes entre Enterprise, Academia, colonias y otras naves. No imputar porcentajes históricos actuales a una Flota Estelar ficticia de 2383–2387 sin aprobación del autor.

**Regla social:** procedencia, nacionalidad, especie, lengua, sexo/género, aspecto físico y personalidad son dimensiones diferentes. Un nombre jamás determina automáticamente personalidad, inteligencia, capacidades, profesión, nacionalidad legal o apariencia. Se admiten identidades culturales mixtas o de diáspora mediante reglas explícitas, no por una asociación automática de fenotipo y apellido.

## 3. Humanos: bibliotecas separadas por país y tradición

**Convención deseada por el autor:** preferentemente **nombre + apellido, dos componentes**, combinados a partir de listas amplias. Debe haber bibliotecas separadas por país, incluso cuando compartan idioma o apellidos; se permitirá reutilización controlada y diferenciación de frecuencias. Para nombres compuestos, partículas y apellidos de varias palabras, distinguir **dos campos lógicos** de **dos palabras separadas por espacios**. El modo normal de visualización será sencillo, pero no se deben deformar nombres culturalmente correctos.

| Biblioteca inicial candidata | Norma principal propuesta | Ejemplos ilustrativos, no catálogo validado |
| --- | --- | --- |
| Estados Unidos | Nombre habitual en inglés de EE. UU. + apellido apropiado; admitir diversidad de tradiciones del país | William Carter; Emily Brooks |
| Reino Unido | Inglés británico + apellido; variantes regionales posibles | Arthur Bennett; Charlotte Hughes |
| Australia | Biblioteca propia inglés australiano + apellido | Jack Sullivan; Olivia Clarke |
| Canadá | Inglés canadiense o francés canadiense por subperfil, sin confundirlo con Francia | Liam Anderson; Émilie Tremblay |
| España | Nombre de España + apellido de España; **no sustituir por catálogo latinoamericano** | Alejandro Salgado; Lucía Fernández |
| México | Nombres y apellidos propios de usos mexicanos; biblioteca independiente | Diego Hernández; Valeria Mendoza |
| Argentina | Biblioteca propia argentina | Nicolás Ferreyra; Martina Quiroga |
| Colombia | Biblioteca propia colombiana | Andrés Restrepo; Laura Cárdenas |
| Chile, Perú y otros países latinoamericanos | Bibliotecas separadas por país, aunque haya piezas compartidas; ampliar por decisión editorial | Pendientes de catálogo |
| Francia | Nombre y apellido franceses | Étienne Laurent; Camille Dubois |
| Alemania | Nombre y apellido alemanes | Lukas Schneider; Hannah Weber |
| Italia | Nombre y apellido italianos | Marco Bellini; Giulia Moretti |
| Portugal y Brasil | Dos bibliotecas diferenciadas, no una sola «portuguesa» | Pendientes de catálogo |
| Irlanda y Nueva Zelanda | Bibliotecas independientes, con subtradiciones cuando proceda | Pendientes de catálogo |
| Japón | Nombres y apellidos japoneses; orden visible configurable según tradición y localización | Haruto Tanaka; Yui Nakamura |
| Otras procedencias | Incorporación progresiva: China, Corea, India, países africanos, Europa oriental, Oriente Próximo y demás países que se acuerden | Pendientes de selección y catalogación |

**Acordar con el propietario, antes de asignar pesos:** lista definitiva de países/subtradiciones representados, porcentaje de tripulación humana por cada uno, alcance por nave/servicio y qué excepciones al patrón de dos componentes se permiten. España y cada país latinoamericano deben poder recibir pesos distintos. EE. UU., Reino Unido, Australia y Canadá también son entradas distintas, aunque se ofrezca una vista agregada «anglosajones».

Las bibliotecas finales no se crean mediante una mezcla indiscriminada de palabras: cada entrada tendrá país/cultura, grafía UTF-8, campo nombre/apellido, variantes y restricciones relevantes; podrá registrar frecuencia relativa aproximada **solo si está fundamentada o elegida editorialmente**. Se podrán ofrecer opciones masculinas, femeninas y no marcadas según el uso cultural sin obligar a inferir identidad de género a partir del nombre.

## 4. Extraterrestres: reglas fonéticas y culturales por especie/planeta

Las reglas de una especie nunca serán una transformación automática de nombres humanos. Cada paquete podrá especificar patrón, fonotáctica, sílabas permitidas, consonantes, prefijos, terminaciones, separadores, frecuencia de formatos y excepciones de canon. El origen puede diferenciar subculturas del mismo planeta.

**Vulcanos — primer perfil candidato**:
- **Nombre único** de una sola pieza: ejemplos canónicos Sarek, Soval.
- **Prefijo + apóstrofo + nombre**: ejemplos canónicos T'Pol, T'Ralis. La grafía del apóstrofo se normaliza al mostrar/guardar; no se concatena texto sin validar.
- Nombres originales nuevos mediante combinaciones acotadas de fragmentos **revisados artísticamente**, para evitar secuencias absurdas y colisiones con personajes conocidos.
- Las formas que parezcan frecuentes en el canon no se convierten sin más en leyes universales ni se asignan por sexo/género sin decisión y evidencia. Los personajes canónicos y los ya definidos manualmente se mantienen protegidos.
- Distinguir **especie vulcana**, **planeta Vulcano** y posibles colonias/culturas; no son campos sinónimos.

**Perfiles posteriores candidatos**, no activos por el mero registro de S21: klingon, romulano, andoriano, bajorano, trill, ferengi, cardasiano, tellarita y otros de Lore. Cada incorporación requiere sus propias listas, estructura nominal y revisión de coherencia. Para la primera biblioteca de NPC de producción se prioriza **humano + vulcano**, sin fabricar ahora todos los alfabetos galácticos.

## 5. Contrato de integración propuesto (NO implementado)

| Dueño / consumidor | Competencia |
| --- | --- |
| **S21, datos Star Trek** | Paquetes de origen, bibliotecas, distribuciones, patrones culturales, reservas y ejemplos; versionados y revisables. |
| **CoreRPG** | Servicio **genérico** de generación/admisión de nombre, RNG determinista si procede, unicidad acotada, registro persistente asociado al EntityID y serialización. Sin porcentajes Star Trek incrustados en el núcleo. |
| **Dominio Star Trek / F04/F10/F11/S04/S05** | Solicitar una identidad para el contexto real, conocer la especie/procedencia asignada y respetar nombramientos, expedientes y personajes narrativos. |
| **HOST** | Consultar/proyectar identidad ya confirmada; no renombrar por recomposición ni proponer un segundo nombre autoritativo. |
| **UE5/LCARS/S01** | Mostrar nombre autorizado (con grafía y localización), buscarlo en la ficha y utilizarlo en diálogo; IA generativa no introduce mutaciones de identidad. |
| **Lore** | Registrar nombres reservados de personajes existentes y excepciones de la continuidad. |

**Entradas mínimas candidatas**: contexto de población, especie o catálogo de especies elegible, planeta/cultura/origen opcional, perfil nominal, semilla/estado RNG autorizado, lista versionada de bibliotecas y nombres protegidos. **Salidas**: identidad nominal confirmada, EntityID existente/nuevo según flujo de admisión, componentes y visualización, origen elegido, ID/versión del paquete y código explícito de fallo si no se puede generar. Los IDs y tipos exactos se definirán en el gate CoreRPG, sin modificar aquí los contratos existentes.

**Persistencia**: no regenerar en cada carga, teletransporte, cambio LOD, vista de cámara o reaparición. El nombre asignado permanece ligado a la identidad del NPC; actualizar la biblioteca o porcentajes afecta a futuros NPC y no renombra a los ya existentes. El cambio nominal legítimo (p. ej. alias o evento narrativo) es una operación de dominio autorizada e histórica, distinta de regenerar.

**Familias y vínculos**: cuando se requiera, no crear parentesco por compartir apellido ni obligar a que esposos compartan apellido; se puede heredar/componer según reglas explícitas de linaje. En NPC con biografía predefinida respetar nombre, apellido y tratamiento originales.

**Colisiones**: detectar nombres completos repetidos dentro de la misma dotación, con una política de intentos limitados y alternativas reproducibles. No exigir unicidad global ficticia (dos personas pueden llamarse igual). Normalizar Unicode, diacríticos, mayúsculas y comparación sin destruir las grafías originales. Proteger nombres canónicos/reservados según política editorial. Si agota opciones, registrar fallo o usar una alternativa de biblioteca permitida: **no inventar nombres sin validación**.

**Escalabilidad**: generar solo al admitir/materializar identidades requeridas; coste lineal o acotado por lote, índices de nombres usados por contexto, sin crear una entidad por palabra ni llamar a LLM/TTS por nombre. Los perfiles NPC no materializados podrán conservar únicamente los datos compatibles con el contrato CoreRPG hasta su admisión; no asumir que ya tienen nombre oficial.

## 6. Catálogo editable a construir juntos

Para cada nacionalidad/cultura se elaborarán **dos listas grandes independientes: nombres y apellidos**, además de reglas de combinación. Dimensión objetivo y posibles frecuencias se acordarán posteriormente, sin fijar miles de entradas ficticias en esta ficha. Para cada perfil extraterrestre: fragmentos validables, patrones, nombres manuales reservados y restricciones.

Campos editoriales mínimos candidatos:
- ID estable de biblioteca y versión; especie, planeta, origen nacional/cultural, variante lingüística.
- Nombres y apellidos en campos separados; grafía original y forma para visualización; categorías de uso opcionales.
- Patrones permitidos y pesos relativos si se aprueban; excepciones de varias piezas y orden de nombre/apellido.
- Exclusiones, nombres reservados y pruebas con ejemplos que **deben** ser aceptados o rechazados.
- Procedencia editorial y responsable de aprobación.

No introducir porcentajes de ejemplo como si fueran oficiales. No asignar una composición a la Enterprise-D hasta decisión expresa del autor.

## 7. Aceptación futura: pruebas necesarias, sin ejecutarlas ahora

1. **Determinismo**: mismo contexto/semilla y versiones reproducen el mismo resultado; SAVE/LOAD en nuevo proceso mantiene la identidad exacta.
2. **Separación cultural**: España no toma de forma accidental nombres de bibliotecas latinoamericanas; Canadá/Francia y EE. UU./Reino Unido/Australia pueden compartir elementos solo de forma explícita.
3. **Distribuciones**: en poblaciones de referencia las frecuencias convergen a la configuración; en dotaciones pequeñas no se prometen cuotas exactas sin algoritmo específico.
4. **Vulcanos**: aceptar patrones de nombre único y prefijo-apóstrofo, rechazar sintaxis inválida y no reproducir sin autorización nombres protegidos.
5. **Uniquidad local**: límite de intentos, registro de colisiones, fallback seguro y nombres familiares legítimamente repetidos.
6. **Compatibilidad**: personajes ya creados, biografías, renombres legítimos, expedientes, HOST/LCARS, migración de catálogos y otros juegos CoreRPG.
7. **Rendimiento**: prueba por lotes y casos adversos con bibliotecas grandes, sin multiplicación de entidades ni cargas de memoria desproporcionadas.

## 8. Decisiones y estado de traspaso

**Aprobado como propuesta creativa:** crear S21; nombres humanos basados en origen y dos componentes habituales; separar país español de Latinoamérica; bibliotecas propias EE. UU./Reino Unido/Australia/Canadá/Francia y demás países; porcentajes configurables por tripulación; reglas extraterrestres por planeta/especie; patrón vulcano simple o con apóstrofo; mecanismo genérico reutilizable en CoreRPG.

**Pendiente de decisión conjunta:** composición de especies de la Enterprise; composición de países dentro de los humanos; catálogo de nacionalidades/subculturas, tamaños de listas y excepciones; detalles de patrones vulcanos; perfil por otras naves. **Pendiente técnico:** revisión de contratos CoreRPG, implementación, pruebas y aceptación de integración. Ninguna fase Fxx, UD ni otro sistema Sxx se considera concluido por este documento.

**Siguiente trabajo recomendado sin Codex ni MSI:** decidir primero los porcentajes de especie y, únicamente dentro de la cuota humana, los pesos por país. Después iniciar las listas de nombres y apellidos revisadas por el autor. No abrir una macroplanificación ni una investigación nueva para este sistema de datos.
