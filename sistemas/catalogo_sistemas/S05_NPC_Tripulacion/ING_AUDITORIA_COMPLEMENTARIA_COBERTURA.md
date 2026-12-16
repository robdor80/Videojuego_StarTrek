# S05 — Auditoría complementaria de suficiencia de Ingeniería de Valhalla

**11/12/2026 — Entrega documental ALTA, pendiente de ratificación de Control Maestro General.** [Orden específica y dictamen puente](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7631260153), [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md). Base SHA 6059477f201cb1bd9c0041a38cf3a45c10c0a10e. No reabrir diseño funcional ING-01–08, ni 11 puestos sala/reactor, tres binomios, tres ramas pares, I+D, jefatura dual, ni ocho estaciones del puente. No runtime, CoreRPG, MSI/Codex ni fusión. Ámbito Enterprise-D Valhalla, no Defiant.

## 1. Hallazgo y conciliación

**PASS de calendario; DÉFICIT documental en contingencias de especialidad y pérdida de equipo de daños; suficiencia efectiva CONDICIONADA.** ING-08 ratificó 291 (108 R, 183 SG/agenda; 285 fuera del puente). 18 rotatorios/guardia: 7 sala, 4 reactor, 1 puente, 6 móviles. Los 24 reservistas ING-06 ya existen: 6 R1 TC, 6 R2 T, 6 R3 T, 6 R4 TJ. No son 24 libres simultáneamente: 5–6 programados/franja, solo 1–2 por perfil, sin garantía de licencia. Ingeniería del puente puede ser crítica justo cuando reactor/energía requieren refuerzo. R3 no puede cubrir puente y 02/04/05 a la vez. A3 del puente ratificada +21 netos; GDO151, Mando reserva18, unión parcial 496=48+285+145+18. No reutilizar RM/RC/RO/RL como reserva de Ingeniería; 6 ingenieros de puente ya contados en 48.

| Expediente consultado | Comprobación y efecto de auditoría |
|---|---|
| [Sala/reactor](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md) y [presencia](./INGENIERIA_PRINCIPAL_COBERTURA_PRESENCIAL.md) | 11 puestos, movilidad real, no inmovilidad ante pantalla. Relevo por función y criticidad, no pérdida de protección |
| [ING-01](./ING-01_EQUIPOS_MOVILES_REPARACION.md) | 36, tres binomios/guardia A energía/propulsión, B vital/estructura, C general/electrónica; dos personas cuando procedimiento lo exige, no dividir binomio sin verificar |
| [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md) | 114, seis equipos×6 y dos coordinadores por franja, 4–5 equipos programados. Una semana de pérdida de equipo deja 25 frente a 28 jornadas mínimas; propone séptimo equipo por franja |
| [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md) | 35, 5 equipos Alpha/3 Beta, tres agendas. Ausencias producen cola, no cobertura crítica universal; +8 alternativa si trabajos no admiten aplazamiento |
| [ING-04A](./ING-04A_ESPECIALISTAS_MATRIZ_COBERTURA.md) | 13 familias, cualificaciones reales pendientes; separar reactor/propulsión, energía/vitales, puente; no licencias universales |
| [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md) | 6 I+D según agenda; no convertirlos en guardia. Preservar astillero, contraste independiente y Capitán+Flota |
| [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md) | 4 posiciones hipotéticas y banco aislable condicionado, custodia 24/7 por personal existente; déficit de medios no se resuelve con más plantilla |
| [ING-06](./ING-06_SERVICIO_GENERAL_REFUERZOS_CONTINGENCIAS.md) | 24 reservas, calendario 5–6, cuellos por perfil; ampliar sin duplicarlas |
| [ING-07](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md) | 3 ayudas/agenda, no operadores ni jefaturas suplentes por título; no secretaría nocturna |
| [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md) | Censo conciliado, mínimos nominales A60/B56/G48, sin suficiencia certificada |

[Anexo A](./ING_AUDITORIA_ANEXO_CUADRANTE_42_DIAS.md) calcula 126 guardias; [anexo B](./ING_AUDITORIA_ANEXO_ESCENARIOS.md) prueba contingencias y exclusividad. 
## 2. Matriz de cobertura de cada función

Rango mínimo del titular aprobado: C comandante, TC teniente comandante, T teniente, TJ teniente júnior, A alférez. R=rotatorio, SG=Servicio General. Relevo pleno exige requisitos de titularidad, destino/asignación, aptitud, competencia específica, permisos, disponibilidad, acceso y entrega; técnico breve no adquiere autoridad del titular. Criticidad depende estado, no pantalla; 01 dirección continua, reactor y demás funciones no se abandonan si estado exige atención.

| Puesto/función | Nominal | Relevo breve condicionado | Relevo pleno propuesto / déficit residual |
|---|---|---|---|
| 01 dirección técnica | 1 TC | 02 si habilitado, origen cubierto, delegación válida | R1, jefe solo apto/disponible/designado, no reserva permanente |
| 02 gestión energética | 1 T | 03 habilitado, origen cubierto | R3E, no autoridad OPS por competencia técnica |
| 03 diagnóstico/custodia | 1 TJ | 02 u otro solo con origen cubierto; custodia puede escalonarse | R3E habilitado diagnóstico, R3V solo si licencia; no abandonar crítico por herramienta |
| 04 vitales | 1 A | 05 habilitado y origen cubierto | R3V, licencia vital específica; no aptitud médica |
| 05 generales | 1 A | 04 habilitado y origen cubierto | R3V y R3E si licencia concreta |
| 06 Warp | 1 T | 07 habilitado y origen cubierto | R2P, no piloto |
| 07 impulso | 1 TJ | 06 habilitado y origen cubierto | R2P, no licencia por rango |
| 08 materia | 1 A | Solo relevo local habilitado, sin pérdida de otro crítico | R2R específico 08 |
| 09 reacción/contención | 1 T | Solo persona acreditada 09; no puente de minutos sin competencia | R2R avanzado; no licencia automática de 08/10/11 |
| 10 antimateria | 1 A | Solo relevo local acreditado | R2R específico 10 |
| 11 transferencia | 1 A | Solo relevo local acreditado | R2R específico 11, no R3E por afinidad sin licencia |
| Puente Ingeniería | 1 T | Liberación autorizada cuando contexto permite, o relevo habilitado; no OPS por afinidad | RB exclusivo para puente; experiencia y evaluación F11, no OPS/mando automáticos |
| ING-01 A/B/C | 3×2 (TJ+A) | Reorganizar solo si tarea compatible, no dejar binomio incompleto | R4 según familia y rango, R2/R3 solo si aptos y sin consumir cobertura crítica |
| ING-02 coordinación | 1 TC efectivo, 1–2 SG programados | segundo coordinador designado si presente | R1 con licencia propia de daños; 01 par, no doble dirección |
| ING-02 equipos | 4–5×6 base, 5×6 A3 | Sustituir perfil de equipo real, no sumar fragmentos | Nuevo equipo completo por franja; R4 solo perfiles permitidos, jefe de equipo mínimo T (R4 TJ no lo cubre) |
| ING-03 A/B | 3–4 / 2–3 equipos | Reprogramar y parar seguro; mantenimiento urgente pasa a servicio competente | Titular cualificado, otra ventana, apoyo si compatible; no Gamma fija; +8 alternativa condicionada |
| ING-03 dirección/planificación | 3 agendas | Delegación válida, 01/03 atienden urgencia de su servicio | No nueva dirección ni guardia administrativa |
| I+D | 6 agendas | Pausar proyecto/transferir estado | Especialista disponible para consulta, no reserva habitual |
| Jefe Ingeniería/Operaciones | 1 C | Interinidad legítima según ficha, mínimo TC habilitado | Un actor para cargo dual, no sumar uno por división; R1 si designado y origen protegido |
| Ayudantes | 3 agendas | Priorizar encargos, aplazar no críticos | No licencia de dirección automática; sin cobertura fija nocturna |

## 3. Propuesta A3: reserva ampliada y daño estructurado

Objetivo documental propuesto, no SLA: al menos dos profesionales **programados** por cada grupo crítico de reserva/franja, separación de demandas que antes competían por el mismo perfil, y cinco equipos de daños nominales para preservar cuatro ante una ausencia semanal de un equipo completo. No garantía de dos especialistas efectivos ni N-2. Reorganizar primero: escalonar pausas/formación, liberar tareas diferibles, usar cobertura interna legítima, redistribuir equipos respetando descanso, proteger especialidades críticas. El calendario de ING-06 por sí solo no alcanza objetivo dos diarios por perfil (10 jornadas/franja frente a 14) y no separa puente de 02/04/05. No elevar arbitrariamente requisito de cada tarea.

| Perfil de reserva | Base total | Propuesta total | Incremento | Rango mínimo / régimen |
|---|---:|---:|---:|---|
| R1 dirección técnica/daños | 6 | 9 | +3 | TC, SG 5×8 fijo |
| R2R reactor (subperfil R2) | parte de 6 R2 | 9 | — | T, específico 08–11/09 |
| R2P propulsión (subperfil R2) | parte de 6 R2 | 9 | — | T, 06/07 |
| R2 total | 6 | 18 | +12 | T, SG fijo |
| R3E energía/diagnóstico (subperfil R3) | parte de 6 R3 | 9 | — | T, 02/03 |
| R3V vitales/general (subperfil R3) | parte de 6 R3 | 9 | — | T, 04/05 |
| R3 total | 6 | 18 | +12 | T, SG fijo |
| R4 móvil/daños | 6 | 9 | +3 | TJ, SG fijo |
| RB Ingeniería puente | 0 | 9 | +9 | T, SG fijo, experiencia F11 |
| **Reserva única (sin sumar subfilas)** | **24** | **63** | **+39** | 9 TC, 45 T, 9 TJ |
| ING-02 séptimo equipo por franja | 108 técnicos | 126 técnicos | +18 | 3 T, 3 TJ, 12 A |
| **Incremento neto** | | | **+57** | **3 TC, 36 T, 6 TJ, 12 A** |

Cada uno de siete perfiles tiene 3 personas/franja, 2–3 programadas con descansos escalonados; nuevas 39 plazas de reserva, no 63 nuevas. Se conserva adscripción de los 24 actuales: por franja R1 y R4 dos existentes+uno nuevo; R2 dos existentes repartidos según acreditación entre R2R/P +4 nuevos, R3 igual E/V +4 nuevos; RB tres nuevos. No reasignar sin evaluación y consentimiento/orden válida; si licencias actuales no permiten reparto, formar/reclutar correctamente o declarar déficit, no cambiar identidad. R1 objetivo de doble habilitación 01/coordinación daños, no mando orgánico extra. RB dedicado a cobertura de puente (no novena estación); tareas compatibles interrumpibles, ubicación próxima por validar. R2R exige 09 avanzada; candidatos 1/2/3 de ejemplo acreditados respectivamente 08/09/10, 09/10/11, 08/09/11. Es matriz objetivo de selección/formación, no licencias otorgadas; al menos dos candidatos por 08/10/11, todos 09, una ausencia puede anular cobertura particular. R2P acreditar 06/07 en al menos dos de tres por franja; R3E 02 y 03 al menos dos por función, R3V 04 y 05 al menos dos por función; no garantizar simultaneidad solo por suma. R4 objetivo dos de tres por familia A/B/C, no todos universalmente; acreditar rango y protección para tarea. RB tres por franja plenamente habilitados al puesto puente. R1 dos demandas simultáneas solo si candidatos distintos aptos/designados. No imponer nuevas habilitaciones universales a titulares existentes.

ING-02: +1 equipo de seis por franja (7×6+2 coordinadores =44 por franja, 132 total; 126 técnicos +6 coordinadores), rango/estructura aprobados. Descansos de siete equipos escalonados a cinco diarios; perder equipo completo una semana aún deja cuatro diarios antes de otras ausencias. Si un miembro falta, sustituir de otro equipo solo si perfil y no falsear otro completo; el quinto se utiliza para relevo/descanso/entrenamiento/urgencias según asignación, no simultáneamente para dos frentes. Si cinco frentes prolongados o medios insuficientes, se puede agotar. Sin nueva jefatura ni dependencia. Los nuevos equipos SG llevan vestuario/medios de ING-02, reservas según destino y protección; uniforme reglamentario Operaciones mostaza, protección efectiva según tarea.

## 4. Alternativas y justificación de no sumar por reflejo

| Alternativa | Neto | Resultado |
|---|---:|---|
| A0 reorganización de 291 | +0 | Mejora pausas y carga diferible, pero no crea licencias, 1–2 por perfil y déficit 3 jornadas-equipo ante ausencia semanal de daños |
| A1 reforzar 4 perfiles existentes +3 cada uno, RB +9 | +21 | Dos programados/perfil, protege puente, pero R2 y R3 siguen compitiendo en dos especialidades, sin quinto equipo |
| A2 A1 +18 para dividir R2/R3 en subperfiles plenos | +39 | Siete perfiles con 2–3; resuelve caso independiente puente/reactor/energía si aptos; aún déficit ING-02 por pérdida de equipo |
| A3 A2 +18 daños | **+57** | Cinco equipos diarios, preserva cuatro ante pérdida semanal de uno; deja mantenimiento diferible y capacidades de medios pendientes |
| A4 A3 +8 mantenimiento (un equipo Alpha y uno Beta) | +65 | 30/20 jornadas-equipo por semana, pérdida de uno deja 25/15 frente a 21/14; justificar solo si backlog/ventanas no admiten recuperación o repetición de déficit |

A3 recomendada. No fijar plantilla total de nave, no reducir por GPU. ING-03 no exige 24/7 por equipo; su objetivo es programación antes de ausencias, no capacidad real ni mínimo crítico. No recomendar +8 sin medir inventario, vencimientos, especialidades y cola; activar si trabajo crítico diferible deja de serlo, vencimiento protegido o demanda sostenida incompatible con ventanas y reorganización, documentar horas y licencias; si dictamen desea cobertura protegida de objetivo durante pérdida de equipo, alternativa A4 explícita. No usar I+D, ayudantes, GDO, Mando ni descansos para maquillar. Ninguna adición resuelve por sí sola software profundo, especialidad externa, acceso bloqueado, protección, repuesto o banco. 

## 5. Trece familias de especialistas (ING-04A)

| Familia | Reserva/servicio a contrastar | Límite |
|---|---|---|
| Núcleo y contención | R2R 08–11, 09 avanzada | cobertura de dos puestos depende asignación distinta y acceso, no control físico real |
| Barquillas/campo Warp | R2P 06, A móvil, M energía | trabajo profundo puede exigir astillero |
| Impulso/maniobra | R2P 07, A/M | no CONN ni dos reparaciones con mismo binomio |
| Generación/EPS | R3E 02/03, R2R 11, A/D/M | energía física de Ingeniería, prioridades OPS |
| Vitales/ambiente/gravedad | R3V 04, B/D/M | no competencia clínica |
| Estructura/casco | B/D/M, R4 si acreditado | daños graves requieren medios, posible dique |
| Computadora/electrónica | R3V 05, C/M, R4 | arquitectura central y software avanzado por acreditar |
| Sensores | C/M y 05 | operador Sensores necesario para validación, no observación automática |
| Comunicaciones/subespacio | C/M y 05 | licencia técnica avanzada y operador de comunicaciones separados |
| Escudos/defensas | C/A/M/D y 05 | no empleo de armas ni duplicar Táctica |
| Transportadores | C/M auxiliar y 05 | GDO opera; no materializar por ser ingeniero |
| Hangar/lanzaderas | A/C/M auxiliar/polivalente | vuelo Mando y logística GDO; taller y especialidad de lanzadera pendientes |
| Ascensores/replicadores/holocubiertas | C/B/M y 05 | capacidad real, no reparación gratuita |

Mantener técnicos especialistas de agenda, no crear trece nuevas ramas. Si fallo nocturno profundo no tiene habilitado, registrar bloqueo/tiempo, solicitar apoyo autorizado o dique. Carga de especialista consultivo y ejecución son diferentes. 

## 6. Relevos y pausas, contingencia sostenida

Fixture: 10 min aseo, 20 comida, 5 hidratación por guardia; dos transferencias de 3 min por pausa; tránsito supuesto 5 min sala/puente, 10 reactor/acceso técnico, 15 sector móvil/daños, preparación/kit 10 min; no SLA ni geometría medida. Para 12 funciones sala/reactor/puente, 12×35=420 min pausas +216 min transferencias si requieren sustituto =636 min de trabajo de relevo (10,6 h-persona repartidas por competencias) antes de tránsito; no implica 12 siempre críticas, no contar reserva universal. Tres binomios y equipos daños escalonan pausas cuando tarea admite, si tarea exige equipo completo no operar con miembros ausentes. Para un equipo seis, seis pausas×35=210 min-persona; si pausa exige pausa de equipo completo, programar rotación con otro equipo válido, no declarar cobertura por número bruto. En alerta todas las funciones elevadas requieren cobertura compatible; si incapacidad instantánea, registrar duración del hueco, aplicar contingencia autorizada y medir prevención/cobertura en QA, nunca aceptar latencia supuesta como objetivo. Presencia y movilidad real: supervisión continua no exige pantalla fija; el oficial puede moverse en su zona cuando control/alertas/competencia lo permiten. No confundir desplazamiento con disponibilidad. Relevo entrante 5+5 min anticipado/entrega, contabilizar agenda y descanso; si incidente atraviesa cambio, entregar mando, riesgos, tareas, herramientas y persona real. No abandonar guardia a hora nominal si relevo inexistente; extensión solo aptitud/autorización y descanso, no infinita. Medicina evalúa aptitud y urgencias; no retener incapacitado.

## 7. Censo y aceptación

| Concepto | Ratificado | Condicionado A3 |
|---|---:|---:|
| Ingeniería total | 291 | 348 |
| Ingeniería fuera puente | 285 | 342 |
| R / SG+agenda | 108 / 183 | 108 / 240 |
| Reservas ING | 24 | 63 |
| ING-02 | 114 | 132 |
| Rango C/TC/T/TJ/A | 1/20/69/65/136 | 1/23/105/71/148 |
| Puente titulares | 48 | 48 |
| GDO fuera puente (151 total ratificado) | 145 | 145 |
| Reserva Mando ratificada | 18 | 18 |
| Unión parcial | **496** | **553** |

553=48+342+145+18, sin duplicar seis ingenieros puente, seis OPS, 9 RO, 6 RL, 18 RM/RC, jefe dual, ayudas, interinos ni colaboradores. 348 ING no significa 348 simultáneos. A4 sería 356 ING, unión 561, no propuesta acumulativa con A3. Mantener cifras ratificadas hasta dictamen. No decidir rango jefe Seguridad por inferencia. Criterios futuros: verificación de agenda, cualificaciones F11/licencias, autoridad F04/F05, seguridad/medicina, tiempo y ubicación de reserva, equipos completos, continuidad ante incapacidad súbita, acceso y protección, medios/stock, taller/banco, límite de trabajo y fatiga, pruebas runtime y QA visual. CoreRPG único autoritativo en identidad/agenda/ubicación/estado/autoridad/órdenes/recursos/persistencia; HOST/UE proyectan actividad y relevancia, no nuevo motor ni contratos. Los resultados son documentales y bajo hipótesis. Seguridad solo tras ratificación de esta revisión.

### Resolución final de Control Maestro — 11/12/2026

[Dictamen oficial ratificado por el propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7632581755). **Ingeniería CERRADA EN DISEÑO (ING-01–08 y auditoría complementaria); A3 ratificada +57 efectivos netos.** Censo vigente **348 Ingeniería (342 fuera del puente), 108 rotatorios +240 SG/agenda; mínimos 1 C/23 TC/105 T/71 TJ/148 A.** Reservas 63: R1 9, R2R 9, R2P 9, R3E 9, R3V 9, R4 9, RB 9; tres por perfil/franja SG fijo 5×8. ING-02 132 (21 equipos de seis y 6 coordinadores), cinco equipos nominales por franja/día, cuatro tras pérdida semanal de uno antes de otras ausencias. Unión parcial vigente **553 = 48 titulares puente +342 ING fuera puente +145 GDO fuera puente +18 reserva Mando**; GDO151 intacto. A4 (+8 mantenimiento) no ratificada, revisar solo si carga/ventanas lo justifican. Los censos, propuestas y estados anteriores se conservan como evidencia histórica y quedan supersedidos por este dictamen en lo relativo a dotación y cierre. Sin subsanaciones documentales pendientes de Ingeniería; permanecen pendientes habilitaciones, medios, ubicación, tiempos, carga y QA efectiva, no garantía N-2. Próximo expediente Seguridad, previa autorización específica; rango de jefe Seguridad pendiente. Sin implementación, fusión ni cambio de workflows.
