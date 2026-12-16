# Valhalla — Insignia de vicealmirante para William T. Riker

**Fecha:** 11/12/2026. **Estado:** **requisito de diseño aprobado por el propietario; recurso 3D y aplicación en Unreal PENDIENTES**. Integración de vestuario posterior, sin Codex ni modificación de UAssets.

## 1. Objetivo exacto

Crear la **insignia de rango de vicealmirante** para Riker: **TRES PIPS DORADOS DENTRO DE UN MARCO DORADO**. Se entiende como **un conjunto de tres pips dentro de un marco dorado común**, no como tres pips ordinarios de comandante sin marco. El marco debe distinguir de forma inequívoca un grado de bandera del grado de comandante, que usa también tres pips dorados sin enmarcar.

- Rango de la persona: `vice_admiral` (rango existente en el catálogo de Flota).
- Cargo: `commanding_officer` de la Enterprise-D modernizada de Valhalla, **por petición expresa del almirante de la Flota Jean-Luc Picard**.
- Tratamiento verbal permitido en la nave: «Vicealmirante» y «Capitán», sin alterar rango ni insignias.
- **No** equipar cuatro pips de capitán para representar el cargo. **No** degradar a Riker.
- El rango comandante de Data continúa representándose por **tres pips dorados ordinarios sin marco**, con uniforme granate de Mando.

## 2. Integración prevista

La biblioteca de vestuario ya contempla PIPs de oficiales y el componente de insignias. **No se debe afirmar que este diseño concreto de vicealmirante exista ya en 3D**. Al implementarlo:
1. Reutilizar, cuando sean compatibles, las dimensiones y materiales base de los pips ordinarios previamente validados (pips individuales de 11 mm), sin imponer medidas finales del marco no aprobadas todavía.
2. Modelar un **marco dorado común** que abarque y separe con claridad tres pips dorados del conjunto de comandante. Controlar proporciones, separación, orientación y acabado para que sea legible a distancia de juego.
3. Preparar variante de rango específica y parámetros de equipar/retirar/re-equipar, anclajes y compatibilidad con poses/LOD. No sustituir el uniforme de oficial de bandera por el uniforme de capitán.
4. Vincular presentación visual al **rango real** (`vice_admiral`), no al cargo de capitán. La denominación «Capitán» procede de `commanding_officer` y de tratamiento narrativo, no del número de pips.
5. Validar visualmente en Unreal antes de certificarla. El vestuario/UE representará el estado autorizado por CoreRPG.

**Pendiente de ejecución:** geometría definitiva de marco y pips, materiales PBR, integración con sistema de insignias, colocación en uniforme de oficial de bandera, equipamiento runtime, pruebas en varios planos de cámara y verificación de escala/anclaje. No iniciar automáticamente tareas de Codex o MSI desde esta aprobación documental.

**Documentación relacionada:** [CAPITÁN](./CARGO_ESPECIAL_CAPITAN.md) · [Primer Oficial / Data](./CARGO_ESPECIAL_PRIMER_OFICIAL.md) · [Política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) · [Rangos de Flota](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json).

**Decisión aprobada:** «Tres PIPs dorados enmarcados en dorado»; **el recurso aún NO está fabricado ni validado en juego**.
