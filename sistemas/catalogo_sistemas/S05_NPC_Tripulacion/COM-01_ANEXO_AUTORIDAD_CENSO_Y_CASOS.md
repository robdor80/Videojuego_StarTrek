# S05 — COM-01: anexo de autoridad, censo y escenarios

13/12/2026 | [Expediente](./COM-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), [hoja de ruta](./HOJA_RUTA_COMUNICACIONES_COM01_COM07.md). Fixture documental, no runtime. Base `c9acb653f722f3bfec825353ad737fa2163099ff`, [TAC-07 ratificado](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7670700308).

## A. Conciliación real de catálogos

Se leyeron los cinco CSV en la referencia fijada, con comprobación de cabecera exacta común, 18 campos entrecomillados por fila, unicidad local y coincidencias literales de claves compartidas. 66 puente,348 ING,151 GDO,484 SEG,22 TAC; 1071 filas−18 compartidas exactas=1053. Las seis COM existen una sola vez en la unión. Ningún CSV se modifica. Copia de valores de plaza:

| plaza_id | Turno | Mínimo | División / departamento | Régimen | Contabilización |
|---|---|---|---|---|---|
| BR-T1-05 | Turno 1 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| BR-T2-05 | Turno 2 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| BR-T3-05 | Turno 3 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| BR-T4-05 | Turno 4 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| BR-T5-05 | Turno 5 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| BR-T6-05 | Turno 6 | Alférez | Operaciones / Comunicaciones | Rotatorio 3×3 | Ya en puente |
| Jefe (etiqueta pendiente de export) | Agenda propia | Teniente propuesto | Operaciones / Comunicaciones | SG | +1 neta condicionada |

Seis filas fuente permanecen exactas, nombres/rango real/historial se respetan. La jefatura no posee ID técnico específico en positions.json; communications_officer existente es base, no equivalencia de autoridad automática. En COM-07, copiar las seis filas o equivalencia expresamente autorizada; supervisor orgánico documentado sin romper identidad. No añadir campos al estándar CSV. Si solo se aprueba A2 actual, siete COM y unión1054=1053+1; fórmula futura 66+348+151+484+22+7−24=1054 (seis compartidas adicionales). No predimensionar resto de COM ni cifra final de Enterprise.

## B. Calendario y agenda de contraste

Ciclo R desde D1 lunes08. Franja A/B/G, Gamma día civil siguiente. Seis días:
| Día ciclo | Alpha | Beta | Gamma |
|---:|---|---|---|
|1|T1|T2|T3|
|2|T6|T1|T2|
|3|T5|T6|T1|
|4|T4|T5|T6|
|5|T3|T4|T5|
|6|T2|T3|T4|
Repetir siete veces; titular=1+mod(f−d+1,6), f=0/1/2, d=1…42; inicio relativo=((d−1)×3+f)×480. Comprobación JS ejecutada:126 guardias, seis claves existentes,21 jornadas por plaza,7 por franja,1008h nominales, sin solapes y descanso cíclico mínimo24h. No cobertura efectiva ni solape frontera validado. Si hipotéticamente10min adicionales cada entrega, 21h extra en42 días; no incluida ni SLA. Jefe agenda propia 30 jornadas×8=240h hipotéticas, no segundo titular. 27h carga dirección de ejemplo,35h25 netas con55min/día propios; saldo8h25, pico+10h déficit1h35. Si el jefe cae y no existe candidato competente/nombrable, escalar al jefe divisional, preservar guardia y redistribuir legítimamente; no contar interino por rango mínimo ni horas libres.

Caso de A1: D1 A T1 está asignado a estación; MANDO la eleva a crítica por emergencia, coincide revisión de agenda/evidencia de1h fuera de consola. Sin relevo, tarea no ejecutable en paralelo, puede diferirse si no vence; si hay necesidad inmediata debe resolver autoridad competente. No inventar una segunda persona, ni afirmar que en guardia tranquila no haya tiempo compatible. En A2 jefe agenda de ejemplo puede asumir revisión si está disponible, sin convertirse en operador, ni garantizar 24h. La situación nocturna debe gestionarse por titular y mando efectivo, no esperar agenda de jefe. COM-02/06 cuantifican carga/ausencias y posibles relevos; este ejemplo no fija tiempo de respuesta.

Formación fixture 7×4h=28h actividad, 7×0,5h tránsito=3,5h, total31,5h agenda. Dos grupos teóricos de hasta6 (6+1 u otra agrupación):9h sala y10h mentor; no se prueba que los seis titulares puedan coincidir sin afectar guardia/descanso, ni se acredita aforo, mentor o reserva real. No usar libres como reserva, combinar o aplazar sesiones conforme agenda real. COM-05/06 deben construir testigo de sesiones y recalcular con censo aprobado.

## C. Matriz de autoridad y casos documentales

| Caso | Inyección abstracta | Criterio / estado |
|---|---|---|
| C01 | Seis BR + jefe propuesto | PASS cálculo; 7/1054 condicionados, 6/1053 aprobados. |
| C02 | Alférez cualificado no piloto | Titular ordinario válido con asignación/aptitud; PASS regla. |
| C03 | Titular con grado superior, sin habilitación vigente | No ocupa por rango; CONDICIONADO. |
| C04 | Jefe propuesto T en reunión, titular A recibe aviso | Titular resuelve dentro de competencia, no espera rango; PASS regla. |
| C05 | Jefe TC o T llega a puente | No ocupa estación ni MANDO por cargo. |
| C06 | A1 jefe acumulado y estación crítica | Tareas incompatibles; diferir/transferir, DÉFICIT potencial. |
| C07 | Jefe ausente, candidato A sin mínimo T | No interino según propuesta, elevar al divisional; no ascenso automático. |
| C08 | Candidato T habilitado, guardia crítica | Nombramiento y origen protegido, descontar agenda; CONDICIONADO. |
| C09 | Mensaje privado rutinario | Automático si autorizado, COM no recibe contenido por defecto. |
| C10 | Aviso general solicitado por actor sin permiso | No transmitir como oficial sin autoridad; verificar. |
| C11 | Canal interno degradado | Informar y solicitar alternativas permitidas/ING/OPS; no reparar por cargo. |
| C12 | MANDO pide abrir canal legítimo | Selección autorizada, intento y resultado real, no respuesta forzada. |
| C13 | Destino ambiguo | Aclarar, no escoger identidad inventada. |
| C14 | Relé no disponible | Retraso/pérdida o alternativa real del contrato, no conexión instantánea. |
| C15 | Receptor rechaza o ignora | Respetar estado y registrar; no generar conversación falsa. |
| C16 | Enviado pero no recibido | No insertar contenido en conocimiento destinatario. |
| C17 | Traducción literal correcta pero metáfora ambigua | Informar limitación y pedir apoyo/muestras permitidas. |
| C18 | Mensaje clasificado con traducción de alta confianza | Traducción no concede acceso ni permiso de retransmitir. |
| C19 | Origen aparentemente conocido, autenticidad incierta | Separar observación de certeza, no convertir identidad probable en autoridad. |
| C20 | Orden revocada antes de transmisión | Revalidar y respetar revocación; preservar historia. |
| C21 | Señal de socorro sin autenticidad confirmada | Priorizar informe y análisis autorizado; MANDO decide respuesta. |
| C22 | Primer contacto propuesto por COM | Recomienda y prepara; autoridad/Primera Directriz decide. |
| C23 | Rendición comunicada | Informar MANDO, no aceptarla por iniciativa propia. |
| C24 | Pausa COM no crítica, automatismos válidos | Solo liberación autorizada y seguimiento; CONDICIONADO. |
| C25 | COM elevada a crítica | Relevo efectivo antes de salida prevista; si no existe, déficit y gestión. |
| C26 | SENSORES cubre TÁCTICA y COM solicita pausa | No doble NPC ni prioridad fija; MANDO busca alternativa real. |
| C27 | COM cualificado CONN, ambos puestos críticos | No salir sin cobertura COM; habilitación vuelo no sustituye disponibilidad. |
| C28 | Curso de titular y mentor también relevista imprescindible | Exclusividad, posponer si origen/mentor/sala no protegidos. |
| C29 | NPC fuera de cámara o restauración de partida | Core conserva enlace, recepción, autoridad, agenda y consecuencias; HOST/UE proyectan. |
| C30 | PED/Seguridad/RT Táctica disponibles en organigrama | No reserva automática COM ni doble cómputo; préstamo solo legítimo y origen protegido. |

Los casos son oráculos de diseño, no simulación funcional, ni procedimientos de transmisión/seguridad reales. Identificación inmediata de contactos ordinarios según DEC-0021 no significa traducción perfecta ni aceptación de mensaje. Suficiencia efectiva no acreditada.

## D. Criterios de aceptación futura — todos NOT_RUN

1. Adscripción, cargo existente communications_officer, jefatura documental y conciliación técnica legítima, sin ID inventado; censo y mínimos.
2. Nombramiento, interinidad, autoridad efectiva, origen protegido, no mando institucional por rango.
3. Seis titulares BR exactos, R3×3, 42 días y frontera, pausas y entrega efectiva.
4. CONN complementaria no universal; sustitución real exige habilitación; conflicto SENSORES/TÁCTICA/COM sin doble actor.
5. Criticidad variable, liberación autorizada y automatismos reales; ausencia prolongada, hueco por incapacidad y cobertura.
6. Autonomía NPC en canal interno/externo, privacidad, actividad no artificial, información autorizada.
7. Modelos enlace/subespacio separados, recepción efectiva, latencia, relés, negativa y pérdidas, no conexión universal.
8. Traducción/idiomas con evidencia persistente, incertidumbre semántica y apoyo especializado, no permisos por traducción.
9. Seguridad de información S18, autenticidad, permisos, revocación y registro, no investigación/autoridad duplicada.
10. Emergencias, primer contacto, alertas, MANDO y DEC-0021, comunicación no equivale a decisión o resultado.
11. Interfaces ING/GDO/OPS/SEG/SENSORES/CIENCIA/CONN/PED/Medicina, sin reservas prestadas automáticas.
12. Formación S14/F11, mentor/sala/agenda/cobertura reales, no XP/licencia automática.
13. CoreRPG estado/identidad/agenda/conocimiento/autoridad/resultado; HOST/UE/S02 proyección legítima, QA posterior.
14. Auditoría integrada COM-06 y CSV COM-07, censo único, revisión por Maestro y no avanzar sin autorización.

PASS documental de lectura, calendario y aritmética; disponibilidad, carga, permisos, mentor, integración y jefatura CONDICIONADOS. No certificar suficiencia ni cerrar COM-01 sin dictamen.


### Ratificación formal COM-01 — 13/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671628811). **COM-01 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; hoja de ruta COM-01–07 ratificada.** HEAD auditado `8da3d4c4a6b40101998aa5eb28b6a69906492c8c` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49101162214)). A2 exclusivamente: +1 jefe Comunicaciones, teniente mínimo, Operaciones/Comunicaciones, SG agenda propia, titular por asignar; grado superior elegible. `communications_officer` existente es perfil profesional; conciliación técnica del cargo/competencias y permisos pendiente, sin inventar ID runtime. Interinidad desde T con competencia, nombramiento y origen protegido; si no hay candidato válido, escalado divisional. Se conservan seis BR-Tn-05, mínimo alférez y cualificación vigente, R3×3; CONN complementaria no universal, suplencia real requiere habilitación y origen cubierto; criticidad variable, liberación breve solo autorizada, SENSORES técnico condicionado sin duplicar Táctica. **7 plazas COM identificadas, incremento neto +1, unión parcial ratificada 1054=1053+1**, Táctica22 y cinco CSV previos intactos. Verificación independiente:1071 filas−18 compartidas exactas=1053; seis COM ya en puente;126 guardias,21/titular,7/franja,1008h y descanso nominal mínimo24h; agenda jefe hipotética27h/sem frente35h25 netas, pico37h déficit1h35. Ratificadas competencias, autonomía NPC, privacidad, traducción e incertidumbre, enlaces y recepción efectiva, separación autoridad/contenido, DEC-0021, vestuario mostaza, formación lógica y CSV final COM-07. Fixture inicial7×4h,31,5h agenda, mínimo teórico2 sesiones/9h sala/10h mentor, no agenda aprobada. Sin reserva, adjunto, instructor ni centro anticipados; COM-02–06 justifican necesidades. 30 casos y14 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. COM-02 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta; preservar evidencias. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni otros sistemas/portal.


## Directriz vinculante — Comunicaciones automáticas y jugabilidad secundaria (13/12/2026)
[Orden expresa del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7671679767). **Comunicaciones es un servicio automático, permanente y funcional del videojuego, no una mecánica de manejo manual de consola por el jugador.** Esta directriz prevalece sobre interpretaciones anteriores que impliquen micromanejo o trabajo manual ordinario innecesario. Se conserva COM-01 ratificada: 7 COM, 1054 plazas únicas parciales, sin incremento ni reducción en esta decisión.

- Jugador: solicita comunicación con X (persona, nave, estación o departamento) o recibe aviso de comunicación entrante de Y; accede directamente al intercambio autorizado. El juego gestiona establecimiento, enrutamiento, selección de canales, parámetros técnicos, traducción y presentación. No minijuegos, procedimientos manuales obligatorios, manipulación de frecuencias/cifrados ni dependencia de que el jugador opere la consola. No exigirle manejarla aunque su destino profesional sea Comunicaciones.
- Servicio funcional permanente: disponibilidad ordinaria para cursar solicitudes y avisos, independientemente de cámara, pausas, animaciones o atención individual de un NPC. Esto no obliga al destinatario a responder, ni anula permisos o limitaciones narrativas/técnicas legítimas ya existentes; el sistema gestiona e informa esas excepciones sin trasladar micromanejo al jugador. No inventar averías, demoras o interrupciones para generar actividad.
- NPC: oficiales y jefatura conservan actividad profesional autónoma, tanto visible (LCARS, presencia, interacciones, desplazamientos, relevos, informes) como lógica fuera de cámara, según agenda y estado autorizado. Supervisan, atienden excepciones y tareas profesionales pertinentes, se forman y coordinan; no simulan hechos falsos ni son mero atrezo. La automatización de la operación ordinaria no equivale a eliminar la tripulación ni a convertir cada mensaje en trabajo manual. No duplicar estado o efectos: CoreRPG autoritativo; HOST/UE proyectan.
- COM-02–04: concentrar el diseño en continuidad automática, solicitudes y avisos al jugador, actividad NPC útil, excepciones significativas y competencias; no desarrollar un simulador técnico de telecomunicaciones. Mantener autoridad, privacidad, criticidad variable y cobertura real de tareas que requieran intervención.
- COM-05: formación y medios proporcionados a las funciones realmente simuladas; sin centro o instructor específico por defecto. COM-06: recalcular carga humana residual tras automatización, separar tráfico de mensajes e intervención profesional, justificar refuerzos/relevos mediante demanda residual y contingencias, sin copiar Táctica ni recortar arbitrariamente. COM-07: consolidar estas decisiones y entregar CSV de 18 campos con plazas ratificadas, conciliación y referencias compartidas.

Criterios futuros (NOT_RUN): solicitar contacto saliente y recibir entrante sin manejo de consola; continuidad ordinaria durante pausa o ausencia de NPC sin dependencia de cámara; negativa o incidencia legítima comunicada automáticamente; NPC profesional visible y offscreen coherente con Core; carga residual sin contabilizar como tarea manual cada operación automatizada. Se mantienen los requisitos profesionales, cualificación, turnos y ratificaciones anteriores. Sin implementación, nuevos contratos ni cambio de otros sistemas. COM-02 sigue pendiente de autorización específica.
