# S05 — GDO-07: auditoría de suficiencia operativa, cobertura y dimensionamiento

**Fecha:** 11/12/2026. **Estado:** APROBADO Y CERRADO EN DISEÑO por Control Maestro General (véase resolución vigente al final); profundidad ALTA, no implementación. [Orden completa de Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7629507867); [dictamen GDO-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7629433693) ratifica +0 y 136 GDO. **+12 SG de reserva cualificada ratificados (12 tenientes), 148 GDO aprobados en diseño.** [Anexo A: calendario 42 días](./GDO-07_ANEXO_CUADRANTE_42_DIAS.md) y [Anexo B: carga/escenarios](./GDO-07_ANEXO_ESCENARIOS_CARGA.md) son parte inseparable de la entrega. Solo #288.

## 1. Censo reconciliado y objetivo de cobertura

| Servicio | Rotatorios | Equipos SG | Agenda | Total aprobado | Rango mínimo TC/T/TJ/A |
|---|---:|---:|---:|---:|---|
| GDO-01 jefe/OPS | 6 | 0 | 1 | 7 | 1/6/0/0 |
| GDO-02 megahangar | 18 | 0 | 1 | 19 | 0/7/6/6 |
| GDO-03 tierra | 0 | 54 | 0 | 54 | 0/0/9/45 |
| GDO-04 transportadores | 24 | 0 | 1 | 25 | 0/7/6/12 |
| GDO-05 aprovisionamiento | 12 | 18 | 1 | 31 | 0/1/12/18 |
| GDO-06 función transversal | 0 | 0 | 0 | 0 | 0/0/0/0 |
| **Base ratificada** | **60** | **72** | **4** | **136** | **1/21/33/81** |

6 OPS ya en 48 puente, 130 GDO fuera puente, 291 Ingeniería con 6 puente; unión 291+48−6+130=463. No plantilla total nave. Megahangar 73. Por franja nominal 10 rotatorios +12–18 tierra +3–6 distribución =25–34; no agendas, ausencias, disponibilidad ni actores. Anexo A muestra 25/28/31 en calendario concreto, sin afirmar máximo real.

## 2. Matriz de cobertura por puesto

Régimen R=3×3 seis titulares por plaza, S=SG fijo 5×8, J=agenda. Cobertura objetivo de dirección de servicio no equivale a consola estática. Nominal antes de ausencias; presencia efectiva P y capacidad utilizable U **desconocidas en universo real**, en fixture B se inyectan explícitamente. P exige llegada/ubicación; U exige además aptitud, competencia, autoridad, tiempo libre de tarea incompatible, recursos, acceso y receptor. Nunca convertir programado en utilizable por defecto.

| Puesto/servicio | Rango / competencia | Régimen / nominal por franja | Objetivo mínimo y carencia | Sustituto legítimo y dependencias |
|---|---|---|---|---|
| OPS | T, OPS y mando temporal | R /1 | Permanente, crítico; una ausencia sin relevo es déficit | Técnico breve CIENCIA/INGENIERÍA/otro habilitado y origen liberable; prolongado titular pleno o relevo MANDO; política puente |
| H01 | T, dirección hangar | R /1 | Dirección local durante servicio; sin ella restringir | Titular institucional o T designado apto; no H02 por rango; controlador vuelo independiente |
| H02 | TJ, plazas/ventanas | R /1 | Reserva/ocupación según operaciones; sin aptitud congelar nuevas incompatibles | H03/H01 solo cualificación, autoridad y cobertura origen; no asumir doble tarea |
| H03 | A, coordinación tierra | R /1 | Preparación/entrega cuando operación activa | Otro habilitado con origen cubierto, H01 prioriza; no estibador simultáneo |
| TR01 | T, dirección transporte | R /1 | Coordinación y activación prioritaria continua; sin dirección restringir | Responsable T o T habilitado designado, no TR02 automáticamente |
| TR02 | TJ, personas A | R /1 | Capacidad de personas prioritaria cuando apta; segunda TP según demanda | TR03 si licencia y libre; operador apto de reserva si existe; plataforma/energía |
| TR03 | A, personas B | R /1 | Segunda capacidad o soporte según demanda, no siempre crítica | TR02 si compatible; TR04 solo licencia específica y origen cubierto |
| TR04 | A, carga | R /1 | Carga a demanda, criticidad contextual | Operador habilitado, no transporte personas por defecto; receptor |
| AL01 | TJ, suministro/autoridad delegada | R /1 | Coordinación crítica de pedidos cuando necesaria; falta bloquea autorizaciones | Responsable T u otro TJ+ apto y designado; AL02 no hereda |
| AL02 | A, registro/almacén | R /1 | Registro/preparación según demanda, doble control si requerido | Operador apto o equipo si origen cubierto; AL01 no duplicado |
| Tierra jefe equipo | TJ, liderazgo habilitado | S /2–3 | Dos equipos objetivo nominal; equipo incompleto según tarea | Jefe apto de otro equipo solo si origen cubierto, H01 reorganiza |
| Tierra manipuladores (2/equipo) | A, carga/medios | S /4–6 | Según masa/medio y requisitos, no asumir 1 equivale 2 | Formación cruzada demostrada, equipo compatible, ruta/medio |
| Tierra operador traslado | A, medios | S /2–3 | Una competencia por equipo cuando necesaria | Operador licenciado y libre, medio apto |
| Tierra registro | A, manifiesto | S /2–3 | Registro y recepción efectiva | Operador con competencia, sin doble custodia |
| Tierra pasajeros | A, tránsito/atención | S /2–3 | Atención según demanda y acceso | Operador apto, Seguridad/Medicina conservan competencia |
| Distribución jefe | TJ, dirección equipo | S /1–2 | Un equipo objetivo nominal; jefe requerido según tarea | TJ+ habilitado, origen cubierto |
| Distribución preparación | A, recepción/material | S /1–2 | Preparación y recepción según tarea | Cualificado cruzado libre; condición/custodio |
| Distribución traslado | A, medio/ruta | S /1–2 | Entrega según carga, ruta y medio | Operador apto, no reemplazar por rango |
| Jefe GDO | TC, dirección | J /0 fijo (1 adscrito) | Planificación institucional, no 24/7 por presencia | Interino legítimo; OPS/responsables conservan guardia |
| Responsables H/TR/AL | T, competencia de cada servicio | J /0 fijo (3 adscritos) | Gestión/inspección/formación, no guardia fija | T designado apto, origen cubierto, no crear ayudante |

GDO-06 es carga de coordinación, no plaza; OPS recibe resumen y conflictos, no cada movimiento. El tiempo de supervisión continua no es una bolsa de ocho horas libres. La asignación efectiva no implica actor 3D.

## 3. Cuadrante y comprobación cuantitativa

Anexo A generado con calendario 42 días y comprobaciones aritméticas: seis turnos con siete A, siete B, siete G cada uno, 21 guardias/persona y 168 h; 72 SG de equipos con 30 jornadas/persona y 240 h. 27360 h nominales totales excluidas agendas; tierra 12960, distribución 4320, rotatorios 10080. Tierra 15 jornadas-equipo/semana/franja contra 14 mínimas de diseño (una de margen); distribución 10 contra 7 (tres de margen). Si falta equipo tierra toda su semana, 10 contra 14, faltan 4; si falta distribución, 5 contra 7, faltan 2. No extrapolar porcentajes a cobertura, anexo inyecta ausencias por rol y día, vacaciones, baja, formación, simultaneidad y relevo. No imponer política anual.

Conclusión documental: **cobertura nominal demostrada sin ausencias; suficiencia efectiva no demostrada.** Base resiste cola ordinaria si medios y ventanas compatibles, pero carece de sustitución dedicada comprobada para OPS prolongado y dirección local, y equipos incompletos/medios únicos introducen déficits. Vacaciones conocidas permiten programar relevo si existe candidato; baja imprevista requiere llegada y transferencia; no ocultar hueco.

## 4. Resultados de carga

[Anexo B](./GDO-07_ANEXO_ESCENARIOS_CARGA.md) incluye matriz de roles, minutos hipotéticos, rutas, recursos, exclusividad, ventanas, preparación, recepción, prioridad y 9 escenarios. Resumen:

| Caso | Base 136 | Cuello de botella | Respuesta de menor coste |
|---|---|---|---|
| A tranquila/noche | PASS documental | No carga incompatible demostrada | +0, no relleno |
| B llegada/salida | CONDICIONADO | 2 equipos completos, plazas, rutas/medios, vuelo | Ventanas/serializar, medio si plazo rígido |
| C 2 personas + carga | CONDICIONADO / DÉFICIT si medio prioritario nulo | Plataforma/energía compartida, receptor | Priorizar medicina, alternativa válida; personal no crea capacidad |
| D pedido crítico + recepción + rutina | CONDICIONADO | Un equipo distribución, 160 min para ventana 120 | Diferir rutina, segundo equipo solo por demanda crítica |
| E misiones compiten | CONDICIONADO | Exclusividad nave/piloto/stock/plaza | MANDO prioriza, alternativa real |
| F ausencia dirección/operador + equipo incompleto | DÉFICIT | Falta T/TJ habilitado y operador de equipo | RL para dirección, operador apto o limitar servicio |
| G OPS asume MANDO | DÉFICIT sin titular pleno/relevo válido | Cobertura crítica puente | RO titular pleno, o relevo MANDO legítimo; técnico breve condicionado |
| H vacaciones y relevo | DÉFICIT | Vacantes por rol, no promedio | RO/RL según guardia, relevo anticipado; doble ausencia mismo perfil no garantizada |
| I contingencia prolongada | CONDICIONADO / DÉFICIT | Ruta/medio bloqueado, continuidad y descanso | Replanificar, restituir medio, relevos distintos |

No hay evidencia de necesidad de ayudante GDO ni de coordinador GDO-06 separado: en B/E, O ocupa 15 minutos de coordinación hipotética, no dedicación completa ni medición de carga; cuando OPS asume MANDO, responsables conservan ejecución. En G/H la carencia es cobertura de puesto/autoridad, no volumen de informes. Carga de coordinación se mide por interrupciones, colas, trabajo aplazado y cobertura crítica, no por porcentaje libre inventado. GDO-06 +0 permanece.

## 5. Alternativas: primero reutilización y luego reserva

Aplicar +0 antes de ampliar: escalonar ventanas, priorizar tareas críticas, formación cruzada verificada de SG existente, redistribución sin dejar origen crítico, automatización solo acreditada, aplazar rutina, relevos programados, agendas y coordinación distribuida. Jefaturas agenda pueden sustituir si presentes y aptas, no reserva permanente. OPS crítico no abandona estación para cubrir local; CIENCIA/INGENIERÍA solo técnico breve conforme política, no titular prolongado por defecto. No apropiarse de 24 refuerzos de Ingeniería ni de Mando/Seguridad/Medicina/PED.

| Alternativa | Incremento y régimen | Cobertura nominal adicional por franja | Resuelve / no resuelve |
|---|---|---|---|
| A0 redistribuir | +0 | 0 garantizada; depende agenda y licencia | A–E si condiciones; F/G/H no garantizados; I medio no se crea |
| A1 ayudante de jefe | +1 T SG agenda | Ninguna fija | Informes si cuello probado; no continuidad crítica, no justificado |
| A2 RO solamente | +6 T SG (2 por franja, 5×8) | 1–2 RO, 240h semanales totales | G y vacaciones OPS; no dirección local F/H ni equipos |
| A3 RL solamente | +6 T SG | 1–2 RL, 240h/sem | F/H dirección local si cualificado; no OPS titular ni operador físico |
| A4 RO+RL (recomendada) | +12 T SG | 1–2 por perfil, 2–4 total, 480h/sem nominales | G/H y F dirección, separación crítica simultánea OPS+local; no doble falta mismo perfil, equipo incompleto o fallo de medio |
| A5 plazas rotatorias específicas | +6 T por perfil, +12 ambos | 1 por perfil/guardia, 168h/sem por perfil | Similar separación con 3×3, sin solapes de SG; ausencia del reserva deja cero. Considerar si debe integrarse plenamente en guardia |
| A6 A4 + RE ejecución | +18 (12 T +6 A SG) | 2–4 dirección +1–2 A, +720h/sem total | Puede cubrir operador único habilitado o completar equipo F; no dos licencias incompatibles simultáneas ni equipo completo; condicionar a carga crítica medida |
| A7 ampliar equipo tierra | +18 (3 TJ+15 A SG, un equipo por franja) | 0–1 equipo adicional según 5×8, 720h/sem | Reduce huecos de equipo entero, no cubre OPS ni licencia transporte; no garantiza cada día sin escalonar |
| A8 ampliar distribución | +9 (3 TJ+6 A SG, uno por franja) | 0–1 equipo adicional según 5×8, 360h/sem | Reduce cola D y vacaciones de equipo, no crítica OPS/dirección; justificar por plazos críticos |
| A9 reducción de plazas | No propuesta | Disminuye cobertura nominal | No hay evidencia de exceso; A no prueba que una plaza de guardia sea prescindible |

Para perfiles SG de cobertura diaria, dos adscritos por franja ×5 =10 jornadas semanales frente a 7, uno solo deja 2 días sin servicio. Por tanto **6 por perfil** es mínimo aritmético con régimen SG fijo 5×8 para objetivo de un candidato diario en tres franjas antes de ausencias. Para objetivo explícito propuesto de **una cobertura OPS titular y otra de dirección local independiente simultáneas** (F/G/H), 12, no 6 personas multiuso; un candidato no puede ocupar ambos. No se afirma que 12 sea mínimo universal ni resuelve todas las bajas. A5 también 12 y continuidad ordinaria, A4 preferida por margen de tres jornadas/semana/franja/perfil para formación planificada y solapes (no horas libres aseguradas). No cambiar 3×3 base. Si Maestro decide que reserva crítica debe ser rotatoria, A5 es alternativa documentada. A6 solo si déficit de operador/entrega prioritaria no puede resolverse por habilitación cruzada/medio/ventana sin sacrificar origen; no añadir ahora. No usar representación 3D para reducir ni aumentar dotación. No estimar tasa anual sin datos.

## 6. Reserva propuesta: definición concreta y límites

| Perfil propuesto | Plazas y adscripción | Competencia mínima | Tarea ordinaria compatible / activación |
|---|---|---|---|
| RO: reserva OPS | 6 T GDO SG, dos por franja fija | Todos titulares potenciales OPS: rango T, cualificación OPS y mando temporal vigente, aptitud y designación autorizada | Cerca del puente en zona de trabajo autorizada, revisar estado y formación/planificación diferible; no nueva consola ni segundo al mando. MANDO/autoridad competente ordena cobertura, con relevo efectivo; jefe GDO gestiona agenda |
| RL: reserva dirección de servicios | 6 T GDO SG, dos por franja fija | Rango T y acreditación específica H01, TR01, AL01 según destino; para garantía de cubrir cualquiera, cada candidato de servicio debe acreditar las tres, no inferir por rango | Base funcional compartida GDO próxima a dependencias según arquitectura, inspecciones, previsión, formación y revisión diferibles; jefe GDO designa relevo local legítimo, comunica OPS/MANDO cuando afecte prioridad. No segunda jefatura ni autoridad de vuelo |

Si triple habilitación RL no es viable, **A4 no garantiza indistintamente H/TR/AL**: programar perfil según riesgo y mapa real, declarar brecha y evaluar reserva específica rotatoria/SG por especialidad. No inventar habilitaciones, NPC ni años/XP. RO no es nuevo titular puente salvo asignación temporal válida; seis OPS ordinarios permanecen seis y los 48 no cambian. RO y RL están fuera del puente en plantilla y no se contabilizan otra vez cuando sustituyen. Vestuario de reserva reglamentario mostaza con insignias/comunicador, conforme dictamen; protección específica si actividad lo exige.

Activación: detectar hueco/criticidad → autoridad solicita candidato de perfil → Core verifica identidad, agenda, aptitud, cualificación, ubicación, exclusividad y servicio de origen → orden válida → tránsito real → relevo y transferencia efectiva de autoridad/estado → ejecución → relevo de retorno, restablecer tarea y descanso. No prometer llegada instantánea. Fixture X=15 min de tránsito y R=15 de preparación/entrega (no tiempos medidos); ausencias previstas requieren anticipación contabilizada; imprevistas pueden dejar déficit antes de llegar. Si reserva ya ocupada, no disponible; si descansa o está saliente, no contar. Trabajo normal diferible se aplaza/redistribuye; no nueva carga crítica en reserva; formación interrumpible segura, mantener cobertura real. Registrar tiempos, fatiga, compensación y recuperación según agenda legítima, no imponer horas extra. Cobertura de titular OPS nunca se reemplaza por técnico indefinido. Si no hay candidato, MANDO aplica contingencia sin falsificar estado, H/TR/AL restringen servicio; emergencia médica y vuelo dependen de otras competencias.

Calendario A4 en anexo A: 2–4 programados/franja antes de ausencias, +2880h/42 días; nominal del fixture concreto **27–33**: 54 guardias de 27 (lunes/martes/sábado civil), 54 de 32 (X/J/V), 18 de 33 (domingo); no sumar máximos incompatibles. Envolvente teórica base 25–34 +2–4 =27–38, no personas libres. Si un perfil pierde una jornada en día de cobertura simple, hueco; ausencia prolongada de reserva reduce capacidad; no afirmar cobertura de todas vacaciones.

## 7. Decisión cuantificada y criterios de cierre

| Concepto | Ratificado | Incremento GDO-07 propuesto | Condicionado |
|---|---:|---:|---:|
| Rotatorios | 60 | 0 | 60 |
| Equipos SG | 72 | 0 | 72 |
| Jefaturas SG/agenda | 4 | 0 | 4 |
| Reserva SG RO | 0 | 6 | 6 |
| Reserva SG RL | 0 | 6 | 6 |
| **Total GDO** | **136** | **12** | **148** |
| Fuera puente | 130 | 12 | 142 |
| Unión sin duplicados | 463 | 12 | 475 |

Rangos mínimos condicionados 1 TC/33 T/33 TJ/81 A =148; 60 rotatorios, 88 SG/agenda; megahangar 73 intacto. Reserva transversal GDO no nuevo servicio orgánico, adscripción no implica plaza de otro departamento. GDO-06 +0 aprobado, no ayudante. Solicitar dictamen sobre +12 como protección proporcionada de OPS y dirección, con límites declarados, o mantener +0 y aceptar explícitamente dependencia de sustitución aún no acreditada. No declarar suficiencia absoluta. A6 +18 alternativa futura, no propuesta simultánea ni total autorizado.

**Validación pendiente:** obtener demanda real por franja y criticidad, duraciones P/E/R y tránsito medidos en geometría, capacidad y dependencia de plazas/plataformas/rutas/medios/recepción, mapa de habilitaciones real incluidos RO/RL y operadores, relevo/agenda/ausencias/aptitud, política de permiso y reserva anual, atomicidad/custodia/contratos Core. Probar fixture y casos con variaciones, registro de déficit, cola y prioridades; verificar +0 GDO-06 no desguarnece OPS. Si doble ausencia de perfil recurrente o falta operador crítico sin alternativa, revisar incremento específico; si demanda menor y capacidad probada, revisar redistribución sin reducir unilateralmente. No prometer capacidad ni QA.

Integración: CoreRPG conserva identidades, turnos, agendas, cualificaciones, autoridad, ubicación, tareas, tiempos, inventario, decisiones y consecuencias; reutilizar F04/F11/UD-03.06 I2/I3 y contratos existentes, no motor de agenda o reserva paralelo. HOST/UE proyecta relevancia, continuidad y presupuesto CPU/GPU/VRAM; plantilla, personal de servicio, simulación lógica y actores UE separados, sin duplicados ni desaparición visible. Presupuesto MSI solo tras QA. Control vuelo Mando posterior a Ciencias; conservar 6 CONN, necesidad de controladores/pilotos sin dimensionar aquí, no maniobra sin habilitación. PED independiente. GDO-08 consolidará organigrama, interfaces, registro de pendientes y dictamen, sin iniciar hasta revisión y luz verde. No tocar #274, workflows, runtime, CoreRPG, Codex/MSI, ni fusionar.


### Resolución vigente de Control Maestro — 11/12/2026

[Dictamen oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7630147997): GDO-07 aprobado y cerrado en diseño; +12 T SG, 6 RO y 6 RL, 2 por perfil/franja 5×8, sin ayudante ni +6 A ejecución. 148 GDO ratificados (60 R, 72 SG equipos, 4 agendas, 12 reserva), 1 TC/33 T/33 TJ/81 A; 142 fuera puente, unión 475. Triple habilitación RL para cobertura indistinta, competencia/aptitud/tránsito/relevo reales, déficits residuales intactos. Correcciones §6 y escenario G aplicadas. Fixture 54 guardias de 27, 54 de 32 y 18 de 33; envolvente potencial 27–38. Uniforme reserva mostaza reglamentario. Prevalece sobre estados históricos. [GDO-08](./GDO-08_CONSOLIDACION_CIERRE_GESTION_OPERACIONES.md) autorizado; [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md) obligatoria. No suficiencia certificada ni implementación.
