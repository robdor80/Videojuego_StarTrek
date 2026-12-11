# S05 — Acta de cierre del diseño funcional del puente de Valhalla

**Fecha:** 11/12/2026. **Autoridad:** decisión expresa del propietario del proyecto.  
**Estado:** **PUENTE CERRADO EN DISEÑO (8/8 estaciones y protocolo de mando/ceremonial)**. **No equivale a implementación, aceptación visual en UE5 ni fusión de PR #274.**  
**Ámbito:** puente principal de la USS Enterprise NCC-1701-D reconstruida y modernizada, Proyecto Valhalla / Galaxy Refit A2.

## 1. Decisión de cierre y límites

El propietario confirma que **todas las decisiones de organización y funcionamiento del puente quedan consolidadas en diseño**, incluyendo los anuncios de entrada, la toma/devolución explícita de MANDO, el despacho privado anexo y la jornada profesional ordinaria del capitán. **No reabrir el diseño sin una nueva decisión explícita**. El cierre respeta arquitectura multiproyecto: Star Trek configura reglas de la nave, CoreRPG conserva estado/autoridad, HOST/UE representa.

Este cierre **NO** significa:
- que el puente físico, consolas, personajes, animaciones, sonidos, acceso al despacho o comunicaciones estén programados, integrados o validados visualmente;
- que el sistema S05 completo (departamentos, Ingeniería principal, Seguridad, tripulación, vida NPC) esté cerrado;
- que la ficha **general** de CAPITÁN esté plenamente ratificada: mantiene dictamen favorable pendiente de aprobación integral, sin afectar a las reglas ya aprobadas del puente ni a la decisión singular de Riker;
- que la PR #274 pueda fusionarse sin revisión y CI correspondientes.

## 2. Dotación definitiva — 8 estaciones y 48 oficiales rotatorios

| Nº | Estación | Ficha aprobada |
|---|---|---|
| 01/08 | MANDO | [MANDO](./PUESTO_01_MANDO.md) |
| 02/08 | OPS | [OPS](./PUESTO_02_OPS.md) |
| 03/08 | CONN | [CONN](./PUESTO_03_CONN.md) |
| 04/08 | TÁCTICA | [TÁCTICA](./PUESTO_04_TACTICA.md) |
| 05/08 | COMUNICACIONES | [COMUNICACIONES](./PUESTO_05_COMUNICACIONES.md) |
| 06/08 | SENSORES | [SENSORES](./PUESTO_06_SENSORES.md) |
| 07/08 | CIENCIA | [CIENCIA](./PUESTO_07_CIENCIA.md) |
| 08/08 | INGENIERÍA (puesto de puente) | [INGENIERÍA](./PUESTO_08_INGENIERIA.md) |

**8 puestos por guardia × 6 titulares por puesto = 48 profesionales de base**, mediante organización aprobada de tres guardias de ocho horas y patrón 3×3/6 días con rotación Mañana–Tarde–Noche–Saliente–Libre–Libre. Capitán, Primer Oficial y Consejero personal opcional **no son plazas rotatorias**. El Jefe de Seguridad/Segundo Oficial institucional tampoco genera una novena consola ni un funcionario duplicado. Se conservan las reglas aprobadas de criticidad, relevos breves cualificados, ausencias largas y descansos. OPS = segundo **de guardia**, nunca segundo oficial institucional automático.

**Fuentes:** [dotación y criticidad](./DOTACION_PUENTE_Y_CRITICIDAD.md), [guardias y Servicio General](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [política JSON Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json).

## 3. Mando institucional y operativo

- **Capitán institucional previsto:** **William T. Riker**, vicealmirante por rango, capitán de Valhalla por cargo `commanding_officer` y petición expresa del almirante de la Flota Jean-Luc Picard, **solo al entrar efectivamente en servicio la nave**. Más adelante el jugador le sucederá mediante nombramiento y relevo legítimos. Riker conserva rango e insignia aprobada: tres pips dorados con marco dorado común, aún sin recurso 3D.
- **Primer Oficial institucional previsto:** **Comandante Data**, división Mando y uniforme granate por traslado formal aprobado en diseño; cargo `first_officer`, con agenda propia.
- **Tercero institucional:** cargo **Jefe de Seguridad** vinculado a `second_officer`, siempre que el titular esté habilitado y disponible. Su desarrollo detallado corresponde a la fase de Seguridad y **no bloquea el cierre del puente**.
- **Oficial MANDO 01/08:** ejerce **el mando operativo real del puente durante su guardia**. Capitán y Primer Oficial mantienen sus atribuciones institucionales, pero **su entrada física no desplaza** al oficial de guardia.
- **Autoridad verificable:** orden/legitimación válidas, aptitud y relevo efectivo; un solo mando operativo activo, informes al mando real y no a quien ostenta mayor rango por mera presencia. Reutiliza [verificación y relevos](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md) y F04/F05/F11/S18, no un motor nuevo.

## 4. Frases y protocolo ceremonial definitivamente fijados por el propietario

- Acceso real **desde fuera del área del puente a su sala operativa** de capitán: **«¡Capitán en el puente!»**.
- Entrada análoga de Primer Oficial: **«¡Primer oficial en el puente!»**. **Sustituye expresamente** «¡Oficial en el puente!» del borrador anterior.
- Los anuncios **son cortesía sin transmisión de MANDO**. No interrumpir servicios críticos ni multiplicar anuncios por animaciones, cambio de cámara o transiciones internas.
- Toma **expresa** por capitán o XO: ejemplo **«Tomo el mando de la nave, señor Rodríguez»**; significa asumir temporalmente la **guardia operativa del puente**, no recibir nuevamente capitanía institucional. Requiere comprobación, breve entrega de situación y registro del relevo.
- El oficial MANDO relevado **se aparta físicamente**, pero **sigue disponible en su guardia para recibir órdenes**; no desaparece ni se crea otro oficial.
- Devolución **expresa**: ejemplo **«El puente es suyo, señor Rodríguez»**, con aceptación y relevo válidos al oficial realmente presente, apto y habilitado. Apellidos son ejemplos dinámicos, no cadenas rígidas ni autoridad por voz sin autenticar.
- Entrada o salida del capitán/Primer Oficial **no** equivale por sí misma a relevo de la guardia. Cuando entra uno mientras el otro ejerce mando operativo, se mantiene mando hasta transferencia válida.

**Documento normativo de este diseño:** [Protocolo de entrada y relevo](./PROTOCOLO_ENTRADA_Y_RELEVO_PUENTE.md).

## 5. Despacho privado anexo y jornada diaria: aprobado definitivamente

El **despacho privado anexo al puente está dentro de la misma área ceremonial del puente**. Cruzar entre despacho y sala operativa es un movimiento **INTERNO**: **no se anuncia al capitán cada vez que sale del despacho**. Un acceso exterior al despacho que no atraviese la sala no dispara el anuncio de la sala; su eventual geometría definitiva se concretará sin repetición artificial.

**Jornada ordinaria ejemplo:** el capitán sale de su camarote, llega a su lugar de trabajo y se dirige al despacho anexo para revisar informes, atender reuniones, planificar misiones y tramitar su responsabilidad institucional. Si atraviesa la sala operativa **desde el exterior**, recibe el anuncio ceremonial **una sola vez**. **No tiene que tomar MANDO**, y durante esas tareas el oficial de guardia sigue dirigiendo el puente.

Si el capitán **había tomado expresamente MANDO** mientras estaba en la sala, **antes de retirarse al despacho lo devuelve** al oficial de guardia habilitado, mediante orden y relevo válidos. Si nunca lo tomó, no hace falta devolución ficticia. Al regresar desde el despacho **no se anuncia ni recupera automáticamente MANDO**. Desde el despacho puede ejercer atribuciones institucionales sin ser el titular del mando operativo de guardia. Se preserva la continuidad durante emergencias y cambios de turno conforme a autoridad vigente.

## 6. Pendientes posteriores — NO reabrir el diseño

**Control General / CoreRPG:** revisión técnica de eventos exterior/interior, autenticación de órdenes verbales o comandos estructurados, guardias/relevos efectivos, cobertura y contingencias, incluidos cambios de turno, emergencia y acceso exterior directo al despacho. Resolver detalles **sin alterar decisiones cerradas**.  
**HOST/Unreal:** geometría real del acceso, modelado del despacho, voces, animaciones, ocupación de asientos, cobertura y aceptación visual.  
**Integración:** identificadores de cualificaciones, permisos, F04/F05/F11/S18, vida/agenda de NPC y verificación de pruebas; sin afirmar integración realizada.  
**Fuera de alcance de este cierre:** aprobación integral de la ficha CAPITÁN, diseño interno de Seguridad, dimensionamiento de Ingeniería principal y otros departamentos S05.

## 7. Verificación documental y estado

**Base documental verificada el 11/12/2026:** ocho fichas de puestos marcadas aprobadas en diseño; contrato JSON con 8 estaciones, 48 profesionales, patrón 3×3 y protocolo de anuncios/relevos; fichas y protocolo de mando coherentes con despacho y sucesión. Cierre **en diseño** decidido por el propietario. **PR #274 abierta Draft y pendiente de validación técnica/CI para futura fusión**.

**Orden para S05:** dar **PUENTE = CERRADO EN DISEÑO**; conservar la implementación y pruebas como tareas de integración posteriores, sin equipararlo al cierre del sistema completo.
