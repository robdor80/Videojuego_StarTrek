# F06-B — Primera porción de universo materializable (referencia)

**Estado:** trabajo de referencia, no cierre F06-B ni F06/F12/F13. Base main a325c54221806b0f45d29ff7acd4b77ca9e7d208. ASTER probado a534480f216d33e6abc4b40603a738704f208ad1; Core fijado 76a7b7b485616d8c4994f384a90f123bf333591d. No modifica PR #206/#212/#213/#215 ni Core/HOST/UE.

## B01. Inventario y fronteras

| Fuente reutilizada | Papel | Límite |
|---|---|---|
| astro_physics_v1.py (blob f8111892c9c655c84b45c1a42978473eea9a14f0 recuperado de #215 sin cambios) | estrella, planeta, luna, física privada | aproximaciones, no simulación orbital temporal completa |
| generate_v0_0_1_system.py | referencia histórica | no reemplazar ni alterar su oráculo |
| generate_starship_instance.py | clase, configuración, dotación, turnos, identidad | no inventario físico ni manifiesto vivo |
| generate_civilian_starship.py | diseño reutilizable e instancia civil | no carga real ni instalación física |
| perfiles de clase, especies, tecnología y staffing | definiciones y límites | no son por sí solos instancias ni mediciones |
| generate_civilization_first_contact.py; P2 B01–B10; F12 | referencias futuras para causas, economía, población y evolución | no afirmar integración real; no duplicar sus propietarios |
| Core WorldState y F04/F05 | autoridad, identidad, tiempo, población, hechos, persistencia | materialización de este paquete pendiente B11/C |
| F06 / H09-P02 | observación y publicación autorizada | jamás leer directamente este JSON privado desde LCARS |

## Decisiones de alcance

Primer corte deliberadamente acotado a una estrella con planetas/lunas, una D'deridex y cargueros procedurales; catálogo admite Oberth si la selección original la devuelve. Si una clase, diseño, tecnología, especie o rol carece de perfil aprobado, rechazar en lugar de rellenar silenciosamente. La geometría es una descripción paramétrica privada, no un GLB ni una reconstrucción de sensores. Catálogo QA no canónico: valores físicos/energéticos/sistemas de ejemplo, no especificaciones aprobadas del juego. El usuario no ha fijado esos balances; exigir revisión antes de importación productiva. La clase M original se conserva como candidato climático histórico, se añade un cribado humano explícito que evita presentar un M no respirable como apto; no se cambia el canon ni se fuerza O2. La decisión definitiva de nomenclatura/respirabilidad por especie corresponde al autor y Ciencia. La vida planetaria detallada, yacimientos, meteorología, civilizaciones y evolución social siguen fuera de este corte.

## B02–B10

Se añade una composición ejecutable de referencia, con módulos identificables, perfiles por diseño, población individual de ejemplo, asignación a compartimentos, carga vinculada a necesidad y oferta finita, ruta, estado inicial y evolución explícita sin observador. Identidad, revisión, unidades, procedencia y validación son obligatorias. Nunca genera hechos al escanear. Las pruebas verifican tanto invariantes como casos negativos. No es una segunda campaña, ni un simulador F13 completo. El JSON de salida es candidato PRIVADO, no entrada de UE o IA ni archivo de partida.

## Puerta B11 — encargo nativo (Codex, Sol 6.2 medio según preferencia de autor)

1. Auditar primero la costura real de producto H09/F04/F05 y el pin Core. Reconciliar #215, esta PR y main sin mover pines, ni cambiar formatos/oráculos históricos sin aprobación diferenciada.
2. Demostrar materialización y lectura de un candidato validado en el único WorldState y el reloj existente. No tratar el JSON de referencia como autoridad persistente paralela. Las nuevas instalaciones, personas, inventarios, geometría y eventos deberán conservar identidad y procedencia.
3. Diseñar migración, compatibilidad de guardados antiguos, deduplicación y validación al restaurar. Desarrollar adaptador privado, no endpoint público de verdad oculta.
4. Si el pin no admite las propiedades o la evolución transaccional sin comprometer invariantes, detener esa parte y elevar propuesta precisa de ampliación Core al propietario. No improvisar otro motor.
5. Ejecutar pruebas Linux/Windows, guardado/carga, reproducción, aislamiento, regresiones históricas y medir recursos. Las pruebas de sensores y el proveedor galáctico completo pertenecen a C/D; no marcar B como producción por un test Python.
6. Aplicar AGENTS.md: conservar evidencia ligera, eliminar solo laboratorios propios regenerables.
7. Respetar la norma transversal de unidades de este documento: preservar la física interna y definir conversiones explícitas, sin romper compatibilidad; presentación métrica española y °C en D/E/F.

El [acta de integración nativa B11](F06_B11_INTEGRACION_NATIVA_20261129.md) recoge el corte QA en Core/HOST, la reproducción y las condiciones pendientes para producto.

## B12

ChatGPT revisará diff, resultados sobre SHA exacto, procedencia, compatibilidad y bloqueos. B11 y B12 de producto no se certifican hasta ejecución nativa real. No fusionar automáticamente. No usar datos sintéticos como canon ni autorizar su filtración a observadores.

## Revisión de código y límites del corte ampliado

- Se corrige una regresión detectada en la suite histórica: Odyssey no entra antes de 2383, y una fecha objetivo de Valhalla no equivale a puesta en servicio. Se conserva el oráculo de identidad Oberth.
- Se reutiliza la dotación de 700 plazas de F04-SOVEREIGN-01 únicamente para la configuración de referencia post-Némesis en 2383+, no como dato universal de clase. No se modifica la plantilla C++ ni se asignan personas canónicas.
- El catálogo QA incluye seis clases militares Starfleet/romulana de ejemplo, tres tamaños de carguero y tres tamaños de diseño experimental. No cubre todas las clases/facciones ni sus variantes; la selección falla explícitamente si falta perfil físico. La evidencia de instanciación de cada diseño no se infiere de comprobar su geometría y presupuesto.
- Se distingue design_id de ship_id; geometría por primitivas delimitadoras, eslora/manga/altura, masa estimada QA, topología funcional conectada y capacidades. No es una malla, ni una vista sensorial. Las tripulaciones de ejemplo son adultas, identificadas y persistentes en el candidato; etiquetas QA no son nombres propios ni personajes completos. No se afirma simulación social, turnos individuales en vivo o fisiología detallada.
- La carga parte de stock finito y necesidad autorada. Llegada no descarga automáticamente; la economía autoritativa B04 de Planificación 2 será integración de C/F13, no esta copia. Los movimientos son segmentos lineales de QA; los acontecimientos de prueba son acciones explícitas con causas y autoridades sintéticas resueltas, no un universo autónomo. Se separa instalación previa de un emisor y su energización posterior, se conserva la identidad y se prueba cese de emisión y lesión individual.
- La salida incluye verdad privada, catálogo y hash de inputs. El hash no concede autoridad. verify_candidate recalcula desde solicitud de autoría suministrada por separado. Los consumidores de D deberán observar esta realidad con procedencia y límites; no se exporta ninguna API de observador en B.
- Las fases B02–B10 tienen un primer corte ejecutable; no se cierran los objetivos de producción hasta B11/B12 ni se da por exhaustivo el universo/catálogo. Los perfiles no cubiertos, evolución física/orbital completa, recursos geológicos detallados, civilizaciones, nombres y estado médico/social profundo quedan explícitamente pendientes.

## Coherencia espacial e identidad

El encuentro privado tiene un origen local explícito en metros, a una UA más allá del mayor eje X absoluto de los cuerpos del sistema generado; los desplazamientos locales están acotados a ±10^9 m. Se publica internamente la conversión baricéntrica y la velocidad racional delta_m/interval_s; las posiciones planetarias son una fotografía de época, no órbitas evolucionadas. La patrulla gira por un waypoint de misión, independiente de Sensores. El eje local de geometría X proa no debe confundirse con +Y de los radares QA actuales. El futuro adaptador B11/C debe transformar, no reinterpretar unidades.

La identidad incluye designación/registro temporal, transpondedor hardware persistente y estado explícito broadcasting/silent. Un transpondedor silencioso no divulga su registro; toda esta estructura sigue siendo verdad privada. La suma biológica se deriva de las personas, incluidos los cambios médicos, sin crear un censo paralelo ni equiparar verdad con observación.

## Norma transversal de unidades — decisión del propietario, 28/11/2026

Obligatoria para los datos que se publiquen al jugador, interfaces ASTER/LCARS, informes de oficiales, voz y exportaciones legibles de F06 y consolas futuras. Castellano de España, sistema métrico decimal y unidades SI o de uso admitido con el SI. No usar unidades imperiales, millas terrestres o náuticas, pies, pulgadas, nudos, libras, Fahrenheit ni temperaturas en kelvin en la presentación ordinaria.

| Magnitud | Presentación preferente |
|---|---|
| Temperatura absoluta de una lectura | °C (T_C = T_K - 273,15) |
| Dimensiones y distancia | mm, cm, m, km; para distancias enormes, millones de km o prefijos métricos apropiados |
| Velocidad | m/s o km/s en el espacio; km/h cuando resulte intuitivo en superficie |
| Masa y carga | g, kg, t |
| Gravedad y aceleración | m/s²; equivalencia en g terrestre solo como ayuda complementaria |
| Presión | Pa, kPa o hPa según escala |
| Densidad | kg/m³ |
| Energía y potencia | J, W y sus múltiplos SI, cuando exista calibración física real |
| Tiempo | s, min, h, días |
| Atmósfera y proporciones | % con base explícita (p. ej. fracción molar); presión parcial en Pa/kPa |
| Ángulos | grados en detalle técnico cuando proceda; no sustituir interpretaciones útiles por radianes o nanorradianes |

No se confunde un índice QA o una unidad energética ficticia con vatios/julios: no hay conversión sin calibración aprobada. Los factores warp son magnitudes ficticias, no velocidades SI; no inventar su equivalencia. La UA puede permanecer en el cálculo astronómico privado; la presentación ordinaria prioriza kilómetros. Los cálculos termodinámicos conservan kelvin internamente cuando lo requieran, puesto que es la unidad base SI de temperatura absoluta. No alterar fórmulas, nombres de campos históricos, guardados, pines ni oráculos por motivos de presentación; transformar de manera explícita y comprobable en el límite de publicación autorizado. Diferencias de temperatura en K y °C tienen la misma magnitud numérica, no restar 273,15 a incrementos. Mantener valores ausentes/no observables como tales, nunca convertirlos a cero.

Formato es-ES: coma decimal, agrupación legible de cifras, espacio entre magnitud y símbolo (19,2 °C, 1 040 m), símbolos correctos y precisión adecuada a la incertidumbre. Guardados y JSON canónicos mantienen números y unidades explícitas, sin localización de números en almacenamiento. Los avisos de operación priorizan el significado sobre las cifras.

**Puertas de aceptación B11/C/D/E/F/G:** inventariar unidades de entrada y salida, definir conversiones únicas y probar límites, redondeo, signos, cero, ausencias y no doble conversión; incluir 273,15 K → 0 °C, 292 K → 18,85 °C, 1 bar → 100 kPa, 1 UA → 149 597 870,7 km y 1 m/s → 3,6 km/h. Verificar que UI, guiones de voz e informes no muestran unidades imperiales ni kelvin en lecturas ordinarias. Mantener evidencia de valores originales y conversiones en diagnóstico técnico privado. Esta norma no certifica una conversión aún no implementada.
