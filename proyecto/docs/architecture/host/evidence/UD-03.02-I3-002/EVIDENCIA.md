# HOST — UD-03.02-I3-002 — Dictamen de recertificación

**CERTIFICADO en compatibilidad histórica Windows x64 · NO FUSIONADO · PRODUCCIÓN NO AUTORIZADA.**

Fecha: 2026-12-01. Autorización `HOST-COMPAT-UD-03.02-I3-002`. CoreRPG PR #35, candidato exacto `83bbecce496bbdd664caf4ce6871ed951229218f`. HOST PR #241, revisión probada `76221a3edb6547eb673e120649a4f052f79efa18`, baseline `d49024854eb0eda5cbbe9c96432e1f995d5bbcca`. Alcance `f04-historical-validation-only`.

## Evidencias y auditoría

Se inspeccionó el JSON original aportado por el usuario (64.450 bytes, SHA-256 `3001f726b744404c8e033f226dcce5556eaa7a8be3786eabcbb36f372b2ccd6f`). Se recalculó la huella de su suite embebida y coincidió con la registrada: `4614c3f91fa49c23632adc8e2e5cea916aa28cd640a5ab099f4b5c3b3b1f6b3e`. Los 27 comandos terminaron con código 0. Se recalcularon desde los bytes GitHub la huella del registro de autorizaciones y del manifiesto; ambas coinciden con el informe local. Las dos autorizaciones previas se preservaron. La comparación del SHA probado con main mostró sólo cinco archivos de preparación de certificación; ningún cambio de producción, pin, ejecutor, auditor u oráculo.

| Perfil/días | Bloques | Hechos | Futuro | Estado |
|---|---:|---:|---:|---|
| 1-365 | 53 | 41123 | 372 | PASS |
| 2-365 | 53 | 47500 | 372 | PASS |
| 3-365 | 53 | 177697 | 372 | PASS |
| 4-365 | 53 | 382087 | 372 | PASS |
| 5-365 | 53 | 433616 | 372 | PASS |
| 5-730 | 105 | 866849 | 737 | PASS |
| Total | 370 | 1948872 | 6/6 | PASS |

Las seis continuaciones coinciden en día, identidad y hash con la última línea de los seis oráculos originales y con I3-001. Los hashes de los registros locales de continuación y auditoría coinciden entre cada campaña oficial y su correspondiente campaña estricta con pin histórico. La auditoría repetida de 730 días reprodujo el hash del primer registro (866.849 hechos). Máximo residente: 21.218 hechos.

MSI: Windows build 26200, AMD64, Python 3.10.11, CMake 4.4.3, MSVC 19.51.36256.0, Release x64. Referencia, compatibilidad, CLI de referencia y regresiones estrictas locales terminaron con código 0. El registro estructurado adjunto conserva huellas y resultados sin publicar las rutas personales del JSON original.

## CI independiente

26/26 comprobaciones aprobadas en el SHA de código. Siete workflows completados satisfactoriamente. El [job oficial](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/46675960767/job/142743746980) comprueba el SHA exacto de CoreRPG y registra PASS en las seis campañas, 22 pruebas de referencia y 22 de compatibilidad (incluye seis rechazos cruzados dentro de un caso). Artefacto 15503962532, SHA-256 registrado `59ad34cffe3dc21e59ef9c052f618f81cfc9aada7759c9329874bdcbde65a86b`.

## Dictamen y límites

Aceptación histórica favorable para el candidato exacto, sin autorizar su integración en producción. La revisión de los resultados locales y los logs de CI sustenta la certificación. No se han extraído los bytes del ZIP de CI ni se han recalculado los hashes de los binarios, inventario de fuentes o logs brutos locales; los hashes de éstos provienen del JSON. El resto de regresiones productivas se cubrió mediante CI, no por una nueva ejecución local. Unreal interactivo y Android/ARM64 físico fuera de alcance. Conservar el informe original y los elementos locales necesarios hasta la publicación y aceptación; limpieza acotada del laboratorio pendiente. No cerrar #27 ni fusionar CoreRPG desde HOST. Fusión de #241 pendiente de autorización expresa y comprobación del HEAD documental.
