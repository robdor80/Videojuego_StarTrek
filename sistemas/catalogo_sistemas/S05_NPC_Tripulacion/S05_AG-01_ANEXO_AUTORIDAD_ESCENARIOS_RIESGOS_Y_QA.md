# AG-01 — Autoridad, escenarios interdepartamentales, riesgos y QA
[Expediente](./S05_AG-01_AUDITORIA_GLOBAL_INTEGRACION_TRIPULACION.md). Criterios comunes, no nuevos contratos.
## 1. Matriz de autoridad y competencia
| Acto | Autoridad/ejecutor | Interfaz y límites |
|---|---|---|
| Orden estratégica/reservada/despliegue PED | CO efectivo | XO coordina ejecución; MANDO sólo competencia delegada, no PED por rango |
| Mando de guardia | MANDO habilitado y designado | OPS segundo de guardia, no segundo institucional; relevo explícito, origen protegido |
| Sucesión | CO→XO→Segundo Oficial Brixon→sucesor designado conforme F04 | Brixon adscrito SEG/Operaciones, vínculo institucional directo CO; no duplicar cargo ni persona |
| Navegación Enterprise | CONN/RC | CV no pilota Enterprise; COM/SENSORES préstamo sólo habilitado y origen cubierto |
| Misión auxiliar | Autoridad delegada/CO según alcance | CV permiso/secuencia profesional, piloto ejecuta/aborta, GDO plaza/tierra, SEG acceso, ING aptitud, COM enlace, MED prioridad clínica; cuatro permisos distintos |
| Táctica/alerta | MANDO/CO y TAC en competencia | SEG protección/investigación, no confundir defensa nave con custodia; Sensores información, ING capacidad |
| Ingeniería y mejora | ING certifica y repara | Mejora operativa requiere CO y Flota, astillero real; CIE/ING I+D no alta automática |
| Medicina y ciencia | MED diagnóstico, aptitud y tratamiento; CIE investigación | Confidencialidad, dato mínimo, DG pruebas clínicas, ING calibra, GDO suministra; mando no diagnóstico |
| Investigación/custodia/justicia | SEG hechos/custodia según LEG/S22; autoridad judicial independiente | Mando no sanción por rumor ni juez por rango; plazos no reinician por relevo; F11 sólo evidencia legítima |
| Formación/recursos | Jefatura competente y mentor acreditado; Core registra | S14 medio y agenda, F11 evidencia, S18 acceso; no autoridad por CSV |
## 2. Casos integrados y resultados esperados
Aplicar reserva exclusiva actor/medio, intervalos y recibos Core; identidad, aptitud, credencial, lugar, permiso, disponibilidad, transferencia efectiva y origen protegido antes de aceptar. Si falta condición, bloquear nueva actividad, preservar activos y comunicar hueco real, no reset por turno/LOD. No sumar escenarios como tasa.
| Caso | Demanda coincidente | Resultado documental |
|---|---|---|
| I1 | D3G pérdida MANDO/OPS y CONN; baja clínica | RM/RO/RC distintos y elegibles; no OPS incapacitado como sucesor. Si faltan relevo/acceso, déficit real hasta entrega; MED atiende, no suplencia |
| I2 | Alerta táctica + pérdida COM en guardia sin RT + SENSORES crítico | 66 guardias sin RT, no prestar SENSORES a COM y TAC ni abandonar origen; automatismo legítimo, prioridad y escalado; DÉFICIT si atención humana indispensable |
| I3 | Aterrizaje activo + evacuación clínica + plaza bloqueada | MANDO/CONN preservan Enterprise, CV mantiene tráfico, PL no abandona vuelo, GDO plaza/tierra, ING aptitud, SEG acceso, MED prioriza. No vehículo inventado ni dos vuelos por par |
| I4 | D3B expedición AST/PLA/BIO + MC/EN/DG fuera | MED3/4/3→2/3/2; pérdida posterior rompe margen; DC-01 cero4/5/4, no préstamo PED ni ejecución sin mandato/medio; posponer o reducir equipo |
| I5 | Incidente daños + mantenimiento programado + mejora I+D | ING-02 prioridad según criticidad, proteger RB puente y siete perfiles, GDO stock, CIE/ING evidencia; A4+8 sólo ante necesidad persistente, sin upgrade a bordo no autorizado |
| I6 | CO/XO no disponibles y Brixon investigación/SEG crítica | MANDO efectivo dentro de delegación; sucesión sólo con aptitud, nombramiento y origen SEG protegido; no doble autoridad ni expediente nuevo |
| I7 | DEF desplegada, INF misión, emergencia Enterprise | 90 PED separados, no préstamo gratuito; sala5 en Enterprise no es tripulación embarcada, COM automático ≠ respuesta humana; no mandato que exceda tripulación/autonomía |
| I8 | Curso TAC en D21A + dos MDO + baja CV/PL | Solape temporal80/85min; carril alternativo si real, cancelar/reprogramar si no. Curso y mentor descuentan agenda, no recuperar instantáneo |
| I9 | Baja y vacaciones simultáneas + relevo nocturno | No llamar libre/saliente, registrar hueco y recuperación; perfiles/credenciales específicas, descansos y pausas reales |
| I10 | Brig saturado y paciente detenido | SEG custodia LEG/S22, MED prioridad y confidencialidad, GDO medio; no sanción ni ingreso ficticio, revisar plazo y alternativa legítima |
| I11 | Replicador averiado y stock escaso en emergencia | ING diagnóstico/reparación, GDO reserva y entrega, MANDO prioridad autorizada; no recurso infinito por replicador |
| I12 | NPC fuera de escena y retorno del jugador | Core misma identidad/agenda/resultado, HOST/UE representan, no vuelo/curso/incidente artificial ni NPC regenerado |
## 3. Registro de riesgos y puerta de subsanación
| ID | Hallazgo/estado | Acción proporcional | Evidencia necesaria para cerrar |
|---|---|---|---|
| F01 | DÉFICIT agenda documental de medio único,17 pares | Carriles testigo y reserva global; replanificar sin tocar CSV | Inventario medio, calendario S14, mentor, cobertura y ocio, prueba reserva exclusiva |
| F02 | COM66 sin RT y competencia cruzada limitada | Prioridad automatismo y no préstamo incompatible | Medir demanda humana, continuidad y latencia; evaluar A3/A4 sólo déficit recurrente |
| F03 | DC-01 expedición sin margen conjunto, clínica/diagnóstico | Escalonar/limitar misión, proteger urgencias | Demanda, aptitud, equipo, clínica y recepción real |
| F04 | Flota y medios hangar no certificados, PL3−45/CV4 punta−80/prolongada−140, PL4−10/−170 | Serializar/restringir, medir necesidad antes de P4+6/+6 | Inventario y prestaciones, tasas/duración, tiempos y medios reales |
| F05 | Interinidad y autoridad, jefes con déficit punta | Acto por autoridad y origen, no cargo por organigrama | Pruebas F04/F11/S22, nombramientos, aptitud, agenda y sucesión |
| F06 | Carga/pausa/traspaso/recursos simultáneos, PED clínica y alta sostenida, ING A4 pendiente | Proteger origen, priorizar, recuperar y medir | Calendarios reales, credenciales, vacaciones, geometría, flota, demanda y rendimiento |
| F07 | Riesgo importador portal de crear csv-MDO-CO/XO | Mapeo explícito previo a importación, preservar retratos/alias/historial | Prueba del importador y Pages sólo con orden posterior |
No todas las deficiencias son nuevas ni justifican plazas. Criterios documentales MDO-05, DC-01, PED-03, SEG-07, ING auditoría, GDO-07, TAC-06, COM-06 preservados; no N-1/N-2 integral, no certificación física.
## 4. Oráculos técnicos futuros — NOT_RUN
|1|1282 plazas únicas y sin conflicto|NOT_RUN|
|2|11 fuentes intactas|NOT_RUN|
|3|48 puente sin doble conteo|NOT_RUN|
|4|Riker/Data/Brixon identidad única|NOT_RUN|
|5|59 equivalencias organizativas|NOT_RUN|
|6|autoridad no deriva del CSV|NOT_RUN|
|7|CO/XO sucesión y origen SEG|NOT_RUN|
|8|MANDO/OPS relevo efectivo|NOT_RUN|
|9|CONN y CV ámbitos separados|NOT_RUN|
|10|CV piloto permiso y aborto|NOT_RUN|
|11|GDO plaza/manifiesto|NOT_RUN|
|12|ING aptitud y reparación|NOT_RUN|
|13|COM automatismo y humano distintos|NOT_RUN|
|14|SENSORES no doble préstamo|NOT_RUN|
|15|CIE vs MED privacidad y competencia|NOT_RUN|
|16|SEG/S22 custodia y justicia|NOT_RUN|
|17|I+D CO+Flota y astillero|NOT_RUN|
|18|PED mando directo y origen|NOT_RUN|
|19|1192 agendas ordinarias sin solape|NOT_RUN|
|20|Gamma civil y COM operativo|NOT_RUN|
|21|PED misión y descanso real|NOT_RUN|
|22|pausas y fronteras descontadas|NOT_RUN|
|23|vacaciones sin libre como reserva|NOT_RUN|
|24|recurso compartido exclusivo|NOT_RUN|
|25|17 solapes formativos detectados|NOT_RUN|
|26|carriles sólo medios reales|NOT_RUN|
|27|mentor no alumno ni reserva gratuita|NOT_RUN|
|28|ocio y descanso preservados|NOT_RUN|
|29|simulación separada de estado real|NOT_RUN|
|30|inventario flota y autonomía|NOT_RUN|
|31|geometría/acceso/tránsito|NOT_RUN|
|32|carga y déficit con recuperación|NOT_RUN|
|33|Core autoridad y persistencia|NOT_RUN|
|34|HOST/UE proyección sin LOD causal|NOT_RUN|
|35|portal mapea identidades antes de importar|NOT_RUN|
|36|ratificación y cierre independiente|NOT_RUN|
Ejecución documental: unión, grafo, reconstrucción ordinaria, ventanas formativas y propuesta de carriles; escenarios de integración son criterios de aceptación, no pruebas runtime.
