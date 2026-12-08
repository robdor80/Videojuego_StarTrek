# HOST — Conciliación de deuda histórica y traspaso a Control Maestro
Fecha: 08/12/2026. Revisión de alcance documental, sin Codex ni MSI. **No equivale a certificación integral H13.**

## Regla de precedencia
La auditoría de la PR #183 (20/11, corte 57fcc1c) es una **fotografía histórica**. Las PR posteriores y sus actas prevalecen para estado actual, sin reescribir los hallazgos originales. «Cerrada» en GitHub no demuestra por sí sola «fusionada»; las cifras de pruebas citadas en descripciones son evidencias históricas declaradas, no nuevas ejecuciones de esta revisión.

## Conciliación individual AH-01 a AH-20
Estados: **SUBSANADO SEGÚN ENTREGA POSTERIOR** = evidencia documental específica, pendiente verificación integral; **PARCIAL** = subsanación limitada; **PENDIENTE** = falta alcance original; **ADMIN** = no exige nuevo código para esta limpieza.

| Hallazgo original | Evidencia posterior y conciliación | Estado |
|---|---|---|
| AH-01 Bootstrap Academia PERSON/guardar/restaurar UE | #189 crea PERSON; #191 vínculo; #192 SAVE/RESTORE; #194 ABI; #195/#197 integración UE; #201 M1 limitado | SUBSANADO en M1 limitado |
| AH-02 Protagonista S04 v2 | #188 contrato, #189 PERSON canónica con F10 v2 | SUBSANADO según entregas |
| AH-03 M1/H06-P06 no cerrados | #197 menú; #201 acta M1 **limitada**; #205 corrección técnica de ventana | PARCIAL: aceptación visual H06 independiente |
| AH-04 Candidato ≠ admitido | #189 documenta candidatura sin plaza, rango ni permisos navales; F11 conserva autoridad | SUBSANADO en frontera de candidato; admisión futura no certificada |
| AH-05 H03/H04 solo naval | #190/#191/#192 implementan vínculo y slot Academia tipados, preservando naval | SUBSANADO según entregas |
| AH-06 IA-03B/C sin cadena UE | #189–#197, #201; integración de nueva partida, ficha y continuar | SUBSANADO en alcance M1 |
| AH-07 IA central sin NPC/computadora reales | #185 corrige servicio y cola; consumidores H10 no acreditados | PENDIENTE H10, no deuda administrativa |
| AH-08 OpenAI LIVE no probado | #185 solo pruebas offline; no evidencia LIVE nueva | PENDIENTE prueba controlada, no cierre documental |
| AH-09 límite 200 llamadas permanente | #185 elimina tope de vida, ventana deslizante y fairness; no presupuestos monetarios | SUBSANADO técnicamente según PR; coste real pendiente |
| AH-10 H07 sin lector HOST | #203 contratos; #204 lectura F11; #205 UE y corrección DPI; emisión permanece SERVICE_UNAVAILABLE deliberadamente | SUBSANADO lector; emisor fuera de alcance |
| AH-11 H08–H11 no integrados | #207–#210 eventos/reloj; #211/#225 H09-P01; #231/#233/#235 CONN lectura/rutas; F06 y H10/H11 pendientes | PARCIAL |
| AH-12 CI no vigila UE ni main | #185 amplía triggers push main y rutas UE | SUBSANADO según PR; obligatoriedad de checks depende de ruleset |
| AH-13 índices HOST obsoletos | #185 actualiza estados, .uproject y trazabilidad; #201, #225 actas posteriores | PARCIAL: este documento fija precedencia, verificar índice único |
| AH-14 aceptación UX MSI | #201 certifica M1 solo en pantalla completa; #205 corrige ventana y documenta pruebas técnicas | PARCIAL: aceptación visual personal H06/H07 pendiente |
| AH-15 mapa UE generado/excluido | #186 reparación de autoría UE, #195/#197 uso real; no prueba explícita de clon limpio de mapa | PENDIENTE prueba de reconstrucción si sigue aplicando |
| AH-16 F04_SCAN no es F06 | #225 mantiene bloqueo H09-P02 hasta F06; #235 CONN no afirma sensores F06 | ADMIN: distinción preservada, integración F06 pendiente |
| AH-17 protección main sin checks/reviews obligatorios | #185 CI no cambia ruleset; no consta cambio de reglas | PENDIENTE decisión administrativa del propietario |
| AH-18 autenticidad persistencia offline | #192 preserva compatibilidad naval; no convierte integridad en defensa ante dueño local | ADMIN: límite reconocido, sin defecto explotable acreditado |
| AH-19 privacidad/costes/observabilidad IA | #185 límite/fairness; LIVE, presupuesto monetario y H12 sin acreditar | PARCIAL |
| AH-20 dependencias/pins | #205 declara pin Core 76a7b7 intacto; #235 compatibilidad histórica; #238/#240/#241/#247 compatibilidad posterior | PARCIAL: seguimiento por candidato y contrato, no mover pin aquí |

**Importante:** «subsanado según entrega» no implica que esta revisión haya vuelto a ejecutar CI, ni que todas las PR citadas se hayan verificado como fusionadas en main. No borrar el texto histórico de #183.

## R0–R7, estado reconciliado
| Etapa | Situación actual | Cierre pendiente |
|---|---|---|
| R0 índice y precedencia | Matriz AH y precedencia añadidas aquí | Fusionar acta; verificar índice de main |
| R1 F10/S04 | #188/#189 entregas posteriores | No reabrir diseño; confirmar estado de fusión en revisión de producto |
| R2 M1 productivo | #190–#201; M1 certificado **limitado**; #205 corrige DPI | Aceptación visual H06 separada |
| R3 IA/CI | #185 subsana límite/fairness/triggers | LIVE opt-in, presupuesto y reglas GitHub |
| R4 H07/F11 | #203–#205 lector/proyección, no emisor | No inventar emisión; aceptación visual H07 |
| R5 H08–H11 | #207–#210 H08; #211/#225 y #231–#235 H09 parcial | F06 H09-P02, H10/H11 fases propias |
| R6 H12 | Sin cierre integral acreditado | Rendimiento prolongado/observabilidad |
| R7 H13 | No procede certificación global | Integración y aceptación final por alcance |

## PR antiguas: criterio de disposición
- #183: preservar como auditoría histórica, cerrar **sin fusionar** únicamente una vez que esta matriz quede incorporada a main y se confirme que no se pierde evidencia; enlazar acta nueva en su cuerpo.
- #110: documentación preparatoria F11; no cerrar por antigüedad sin cotejo con entregas institucionales.
- #143: rendimiento Valhalla/H06 transversal; no cerrar sin comprobar si la documentación está preservada.
- #236: ensayo B11, no integración productiva; mantener separado.
- #91/#96/#97/#206/#212/#213/#215: F06 y UX, no cerrar en lote ni declarar aceptadas.
- Las PR activas de NPC, menú, narrativa y assets quedan fuera de limpieza HOST.

## Bloqueos clasificados
**MSI/propietario:** aceptación visual H06/H07 y F06. **Funcionales futuros:** OpenAI LIVE, H09-P02/F06, H10/H11, H12/H13 y emisor F11 según su contrato. **Administrativos:** precedencia #183, índice de estado, ruleset main, decisiones de PR antiguas. Ninguno justifica Codex para este informe.

## Evidencias enlazadas
Auditoría [#183](https://github.com/robdor80/Videojuego_StarTrek/pull/183); límite/CI [#185](https://github.com/robdor80/Videojuego_StarTrek/pull/185); Academia [#189](https://github.com/robdor80/Videojuego_StarTrek/pull/189), [#192](https://github.com/robdor80/Videojuego_StarTrek/pull/192), [#197](https://github.com/robdor80/Videojuego_StarTrek/pull/197), [#201](https://github.com/robdor80/Videojuego_StarTrek/pull/201); H07 [#205](https://github.com/robdor80/Videojuego_StarTrek/pull/205); H08 [#207](https://github.com/robdor80/Videojuego_StarTrek/pull/207); H09 [#225](https://github.com/robdor80/Videojuego_StarTrek/pull/225), [#235](https://github.com/robdor80/Videojuego_StarTrek/pull/235).

## Registro de ejecución
Se actualiza documentalmente esta matriz en PR #262. No se modifican CoreRPG, pins, código ni laboratorios. Las fusiones/cierres de PR se consignarán solo tras respuesta confirmatoria de GitHub.
