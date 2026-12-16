# S05 — TAC-04: anexo de escenarios, agenda y autoridad

12/12/2026. [Expediente](./TAC-04_EVALUACION_ALERTAS_MISIONES_COORDINACION.md), [cuadrante TAC-02](./TAC-02_ANEXO_CUADRANTE_RELEVOS_Y_CASOS.md), [TAC-03 capacidad](./TAC-03_ANEXO_CAPACIDAD_RECURSOS_Y_CASOS.md). Fixture documental de gestión de personas e información, no simulación de enfrentamiento ni instrucciones tácticas reales. Todos los oráculos funcionales NOT_RUN.

## A. Carga integrada reproducible
Lectura JS de 42 filas/126 guardias existentes:108 con2 RT,18 con3; 270 jornadas SG,2160h nominales y1912,5h netas ilustrativas. Apoyo previo23520min/392h, revisado31080min/518h (+126h); 114750min netos -31080 -10458 pausas titular =73212min/1220,2h saldo teórico sin otras cargas. No sumar casos de pausa y ausencia completa del mismo titular. No sumar TAC-03 íntegro ni horas formativas repetidas. 

| Mínimo dos RT | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Normal,83+apoyo |343|383|263|
| Saldo de850 |507|467|587|
| Ausencia titular,490+apoyo |750|790|670|
| Saldo de850 |100|60|180|
| Ausencia titular+doble apoyo |1010|1090|850|
| Saldo de850 | -160 | -240 | 0 |

Tres RT aportan1275 netos agregados antes de tareas, no disponibilidad constante. Un RT solo425<480, déficit55; dos responsabilidades continuas independientes960>850, déficit110 antes de transferencias. Una reserva en curso, interinidad, descanso o trabajo no liberable no disponible simultáneamente. Con tres guardias hipotéticas de alta demanda Beta y dos RT mínimos, ausencia titular +doble apoyo produce 3×240=720min déficit si no hay recuperación ni redistribución; es sensibilidad agregada, no calendario observado. Separar carga diferible y responsabilidad crítica; informar limitaciones, entregar pendientes, no cancelar descansos o forzar horas. TAC-06 debe probar ventanas, licencias, recursos, trayecto y cobertura global.

### Testigo abstracto de ausencia titular y apoyo Beta
Jornada relativa 0–480, C=responsabilidad continua de plaza ausente, O=55min propios de preparación/pausas, P=apoyo diferible compatible. No emplazamiento, tiempos de llegada ni acción de combate.
| RT | Intervalos | C+P | O |
|---|---|---:|---:|
| 1 | C 0–245; O 245–300; P 300–450 |395|55|
| 2 | O 0–55; P 55–205; C 235–480 |395|55|

Comprobación JS: sin solape individual, unión C480, transferencia interna10, apoyo300, carga790≤850, saldo60. O representa indisponibilidad agregada; distribuir pausas fisiológicas y preparación antes de ejecución real. Llegada previa y frontera no acreditadas. Si P requiere simultáneamente los dos RT durante C, el testigo no lo prueba; diferir/elevar según competencia y necesidad. Duplicar P a600 da1090>850; con un RT no se cubre C. Si se programan cursos, sustituir agenda y reservar recurso real, no mantener RT simultáneo. 

## B. Fixtures de información, autorización y resultado
- Información narrativa: contacto X detectado, identidad probable y mensaje ambiguo; TÁCTICA informa observación e hipótesis por separado, pide aclaración. Si mensaje autorizado posterior modifica interpretación, nuevo informe referenciado. No afirmar intención verdadera ni cambiar afiliación política por hipótesis. Si no hay combate y misión de contacto alcanza objetivo por evento Core, no generar encuentro adicional.
- Alerta narrativa: un automatismo existente cambia estado bajo regla aplicable; TÁCTICA recibe estado, informa restricciones y reorganiza apoyo según órdenes. El capitán puede revisar dentro de política; condición de seguridad no sobreescribible permanece si declarada. No inventar condición nueva. Cese no restaura daños ni elimina pendientes.
- Misión ficticia: objetivo y tareas existentes enlazados a actores diferentes; una tarea bloqueada por falta de recurso queda bloqueada sin fallar objetivo salvo sus condiciones. Orden modificada o revocada conserva historia; revalidar antes de ejecutar. Resultado de objetivo solo Core; debrief puede documentar conducta competente con misión fallida, o revisión disciplinaria tras éxito, sin sanción ni ascenso automático. 
- Actores fuera de escena: el mismo estado/evento autoritativo y conocimiento disponible gobierna proyección; al cargar o materializar no repetir consecuencia, no generar nueva amenaza para el jugador. Contrato offscreen candidato no certifica implementación.

## C. Matriz de casos documentales
| Caso | Inyección abstracta | Criterio / resultado de diseño |
|---|---|---|
| C01 | Contacto desconocido | Informar incertidumbre y solicitar dato; no inferir hostilidad. |
| C02 | Identificación probable, fuente desactualizada | Fuente/vigencia/alcance; no certeza por rango. |
| C03 | Informe contradictorio posterior | Corrección referenciada y conocimiento actualizado, no borrar evento. |
| C04 | Contacto perdido | Pérdida de seguimiento no destrucción ni ausencia real. |
| C05 | Rumor o información clasificada no accesible | No revelar ni usar verdad oculta; canal autorizado. |
| C06 | SENSORES detecta, CIENCIA interpreta fenómeno | Táctica evalúa relevancia conocida, no segundo sensor. |
| C07 | Comunicación legítima resuelve incertidumbre | Actualizar informe; no combate forzado. |
| C08 | Otra nave reconoce Valhalla y evita interacción | Decisión legítima propia; no miedo universal ni ataque obligatorio. |
| C09 | Superioridad de diseño, sistemas propios limitados | Usar estado real TAC-03; no victoria automática. |
| C10 | Condición normal sin avisos | Guardia y preparación compatibles; no inventar incidentes. |
| C11 | MANDO ordena alerta amarilla legítima | Preparación según modelo, no permiso de fuego. |
| C12 | Alerta roja por emergencia no bélica | Preparación máxima, no ataque automático. |
| C13 | Alerta azul no aplicable a configuración | No inventar transición ni escala superior. |
| C14 | Automatismo existente con autoridad válida | Estado persistente, revisión según dominio; no UI autoritativa. |
| C15 | Condición de seguridad no sobreescribible declarada | Respetar límite, no anular por rango. |
| C16 | Jefe Táctico recomienda cambio de alerta | Propuesta no orden; MANDO/automatismo competente. |
| C17 | Contacto hostil, ROE restrictivas | No fuego por clasificación; permiso/estado independientes. |
| C18 | Peligro inmediato | Solo excepción existente aplicable; no regla universal nueva. |
| C19 | Orden revocada antes de ejecución | Revalidar y registrar, no conservar permiso caducado. |
| C20 | Orden lícita subóptima con advertencia | Aplicar reglas y consecuencias; no corrección invisible. |
| C21 | Infracción físicamente posible según modelo | Separar legalidad y resultado, LEG/S22; no legitimación. |
| C22 | Briefing queda obsoleto durante misión | Nueva información autorizada, no reescribir objetivo por informe. |
| C23 | Tarea bloqueada, objetivo aún alcanzable | No fallo automático, condiciones Core. |
| C24 | Misión cumplida con conducta cuestionable | Debrief/evidencia, revisión competente no sanción automática. |
| C25 | Misión fallida con conducta competente | Evaluación separada, no culpa ni pérdida automática de rango. |
| C26 | CONN, OPS, ING reciben solicitudes | Cada dominio decide su función; TÁCTICA no pilota/repara. |
| C27 | Incidente interior concurrente | Seguridad conserva competencia; no usar reservas SEG por defecto. |
| C28 | Solicitud de Defiant/Marines | CO efectivo y comandantes propios, censo independiente. |
| C29 | Brixon asume CO legítimo | No operador simultáneo, SEG guardia e interinidad conforme norma. |
| C30 | SENSORES ocupado o crítico en alerta | No relevo breve sin origen y habilitación; RT pleno o déficit. |
| C31 | Dos RT, ausencia titular y apoyo Beta300 | Testigo790≤850; PASS aritmética, condicionado físico. |
| C32 | Doble apoyo Beta600 y ausencia titular | 1090>850, déficit240; medir/diferir/escalar. |
| C33 | Un RT ausente y titular ausente | 425<480, déficit55; no N-2. |
| C34 | Dos responsabilidades críticas continuas | 960>850, no crear segunda estación por hipótesis. |
| C35 | Alerta prolongada y tres guardias de déficit | Recuperación/entrega y prioridades; no horas gratuitas ni negar descanso. |
| C36 | Fin de alerta legítimo | Mantener estado/daños/pendientes, recuperar agenda. |
| C37 | Curso lógico de RT coincide con necesidad de relevo | Descontar agenda, reprogramar/contingencia; recurso y mentor reales. |
| C38 | Guarda/carga o NPC fuera de cámara | Persistencia de orden, resultado, conocimiento, agenda; no repetición. |
| C39 | Información restringida en LCARS/portal | Proyección autorizada en español, no secretos ni datos inventados. |
| C40 | Censo al entregar | 16/1047, +0, seis BR intactas, Seguridad484. |

## D. Criterios de aceptación futura — todos NOT_RUN
1. Conocimiento por fuente/vigencia/permiso, hecho e hipótesis separados, no omnisciencia.
2. SENSORES/CIENCIA/COMUNICACIONES aportan dominio, Táctica evalúa relevancia sin duplicar.
3. Reputación y decisión autónoma legítima, no encuentro forzado ni superioridad artificial.
4. Cuatro alertas existentes y autoridad/automatismo legítimos, no alerta como permiso.
5. ROE/F04/F05/LEG/S22, revocación y separación de autoridad, capacidad, ejecución y consecuencia.
6. Misión/objetivo/briefing/tarea/debrief existentes, estados solo Core.
7. Tareas NPC compatibles con guardia, relevo pleno y breve condicionados, no doble actor.
8. Interfaces MANDO/CONN/OPS/ING/GDO/SEG/Medicina/PED con fronteras y origen.
9. Ausencias, alerta prolongada, colas, formación y picos, tiempos reales y relevo frontera en TAC-06.
10. Carga integrada 42 días, 270 jornadas RT, 518h apoyo hipotético; no doble cuenta ni N-1/N-2.
11. Evidencia profesional F11, misión y conducta separadas, no XP/sanción/ascenso automático.
12. Formación lógica S14 con recurso, agenda, mentor y cobertura; no incrementar fixture sin justificar.
13. Persistencia Core/S09 y proyección HOST/UE, LOD sin cambiar resultado por cámara.
14. 16 Táctica/1047 parcial, +0, seis BR preservadas, CSV TAC-07, no TAC-05 iniciado.
15. A1–A3 no ratificadas, medición futura y QA; no certificación física/runtime.

Resultado PASS aritmético y coherencia documental de A0 bajo hipótesis. Disponibilidad, autoridad, licencias, carga y concurrencia CONDICIONADAS. Ningún oráculo funcional ejecutado.


### Ratificación conjunta TAC-03, TAC-04 y TAC-05 — 12/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7657020351). **TAC-03, TAC-04 y TAC-05 RATIFICADAS Y CERRADAS EN DISEÑO, sin subsanaciones obligatorias; TAC-01/02 intactas.** A0 +0 exclusivamente en cada bloque; 16 Táctica (6 R ya en puente,9 RT SG,1 jefe TC), **1047 plazas únicas parciales ratificadas**, Seguridad484 y puente48 intactos. TAC-03: disponibilidad profesional, recursos, competencias y aceptación técnica diferenciadas; 392h apoyo/42 días, sustituidas por TAC-04. TAC-04: autonomía profesional, alertas, misiones, autoridad y conocimiento, S09/Core y PED independiente; DEC-0021 vinculante: identificación/análisis inmediato completo de contactos ordinarios detectables, incertidumbre de intención no justifica degradación artificial. 518h apoyo integrado/42 días; 72/126 guardias con déficit aritmético en hipótesis de ausencia titular y doble apoyo, no frecuencia observada. TAC-05: formación lógica S14/F11, matriz de preparación, medios, uniforme mostaza y PIP real; Centro Táctico de Control apoyo compartido A/L, sin segundo mando ni plaza permanente; envolvente histórica 5,71×11,69×3,95m, no activo, ubicación o aforo acreditado. Fixture 16×4h/42 días: tres sesiones mínimo teórico 13,5h sala/15h instructor; nueve sesiones testigo conservador comprobado 40,5h sala/45h instructor,72h agenda participante, no sumar ni afirmar agenda aprobada. Déficits 238min agregado con pérdida de RT en sesión R Beta y 1h05 jefatura con formación propia y mentoría adicional. No se aprueban ayudante, instructor dedicado ni otras alternativas de incremento. 14/15/15 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. CI documental PASS de los tres HEAD auditados: [TAC-03](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48999222620), [TAC-04](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49000082452), [TAC-05](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49006816146). TAC-06 pendiente autorización específica, profundidad recomendada MUY ALTA; integrar carga, formación, pausas, fronteras, relevos, ausencias, interinidad y alternativas reproducibles. TAC-07 conserva CSV de18 campos y conciliación seis BR compartidas. Esta resolución prevalece sobre estados históricos de propuesta o aceptación para continuar; se preservan las evidencias originales. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni otros sistemas/portal.
