# PARAMETRIC — Conversor de vestuario paramétrico MetaHuman

Star Trek Legends / UE 5.8.4. Centro de control documental.

**Estado 2026-12-08:** hoja de ruta aprobada. F01 y F02 cerradas en su alcance experimental; F03 autorizada. Sin conversor completo.

## Objetivo

Convertir prendas externas en vestuario paramétrico nativo de MetaHuman: analizar la geometría, identificar pose y diseño, elegir una referencia compatible del catálogo cerrado de 30 cuerpos ordinarios, preservar holguras y materiales, y aprovechar CA/OA/WI y el redimensionado de Epic. Los dos cuerpos especiales son opcionales. No se exige compatibilidad universal. El producto es el conversor, no las prendas de prueba.

## Hoja de ruta aprobada

| Fase | Objetivo | Estado |
| --- | --- | --- |
| 01 | Inspeccionar prendas funcionales y API/grafos nativos; comparar con el código existente | Superada — [F01](F01.md) / [PR #252](https://github.com/robdor80/Videojuego_StarTrek/pull/252) |
| 02 | Reconstruir prendas conocidas; comparar StaticMeshImport + transferencia con SkeletalMeshImport preponderada | Superada — [F02](F02.md) / [PR #257](https://github.com/robdor80/Videojuego_StarTrek/pull/257) |
| 03 | Analizar prendas externas: escala, pose, geometría, materiales, regiones de sujeción y holgura | Autorizada |
| 04 | Probador anatómico inverso: seleccionar y justificar referencia compatible | Bloqueada |
| 05 | Automatizar la parametrización nativa de prendas compatibles | Bloqueada |
| 06 | Integrar y demostrar el conversor con entradas independientes | Bloqueada |
| 07 | Completar LOD, máscaras seguras, ensamblado y empaquetado utilizable | Bloqueada |

Una fase cada vez, una conversación por fase. Dentro de cada fase se permiten correcciones y experimentos razonables sin microautorizaciones. Se avanza tras resultado funcional y aprobación del propietario. ChatGPT investiga, diseña, prepara código y revisa; Codex Local ejecuta lo que requiere Unreal/Blender y el entorno del proyecto. Preferir Python y funciones nativas; C++ solo cuando sea necesario. No crear GUI, IA, dependencias comerciales ni infraestructura innecesaria.

## Registro y trabajo en GitHub

- Este README es el índice y registro de estado. Añadir F01.md a F07.md cuando se ejecute cada fase: resultado, mecanismo, evidencias esenciales, limitaciones, instrucciones y enlace a PR.
- Crear subcarpetas únicamente cuando haya archivos que las necesiten. No duplicar código ni laboratorios; reutilizar desarrollo/tools/metahuman/ y el laboratorio existente. Enlazar aquí los scripts y resultados.
- Una PR por fase como regla general; mantener borrador durante el desarrollo y revisar código, resultados y pruebas visuales pertinentes antes de autorizar fusión. No iniciar la fase siguiente sin aprobación.
- Antecedente: [PR #248](https://github.com/robdor80/Videojuego_StarTrek/pull/248), abierta en borrador, HEAD comprobado 9edd967a3b92488bf5936e26aeda8f23b7fb2bb9. No fusionar, cerrar ni trasladar en bloque sin decisión específica. Determinar en F01 la base adecuada para conservar las piezas válidas sin arrastrar experimentos descartados.
- Pruebas iniciales pequeñas con prendas/cuerpos representativos; ampliar al demostrar reutilización y compatibilidad final declarada. No confundir contacto interno invisible con defecto visible ni utilizar máscaras para esconder deformaciones graves.
- Documentar solo lo necesario; conservar originales. No subir prendas comerciales, texturas ni datos locales privados al repositorio público.

## Referencias de partida

- HANDOFF y REF-VIDEO-01/02 del proyecto ChatGPT (fuentes de planificación, no pruebas propias).
- [Epic: Creating Parametric Clothing](https://dev.epicgames.com/documentation/metahuman/creating-parametric-clothing-for-metahuman)
- [Epic: Building an Outfit Asset](https://dev.epicgames.com/documentation/metahuman/building-an-outfit-asset-in-unreal-engine)
- [Olar Krjukov](https://www.youtube.com/watch?v=-lK4hKoL9vU) y [Joey Lombardi](https://www.youtube.com/watch?v=InknBH1e_i0): rutas candidatas de preparación esquelética anterior al Cloth Asset; pendientes de reproducción en UE 5.8.4.
- [Garment Tool](https://garmenttool.thuanksqs31.workers.dev/docs/) y [MetaBridge Forge](https://mayalhc.github.io/MetaBridgeForge_Wiki/): referencias técnicas, sin integración ni compra autorizada.

**Siguiente actuación:** F03, analizador de prendas externas (sin fitting ni selección automática de cuerpos todavía). F02 selecciona Ruta A con malla auxiliar, transferencia nativa y recálculo de normales; pruebas de producción, LOD, simulación activa cuando proceda y ensamblado final quedan pendientes. PR #248 intacta. F02 aprobada sobre `59ebb105268dfd3b12d51de638d6671699cbf99e` con aceptación artística del propietario; cambio de valor predeterminado de A documentado al cierre.
