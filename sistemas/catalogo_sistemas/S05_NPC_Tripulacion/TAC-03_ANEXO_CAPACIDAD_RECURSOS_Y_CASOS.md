# S05 — TAC-03: anexo de capacidad, recursos y escenarios de disponibilidad

12/12/2026. [Expediente](./TAC-03_DISPONIBILIDAD_DEFENSAS_RECURSOS_COORDINACION.md), [ratificación TAC-02](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7655627796), [cuadrante ratificado](./TAC-02_ANEXO_CUADRANTE_RELEVOS_Y_CASOS.md). Fixture documental, no estado real, simulación de combate ni procedimiento de sistemas reales. Se mantienen los mismos 16 puestos; no generar un cuadrante diferente por cada bloque.

## A. Comprobaciones de agenda y conciliación

Lectura de las 42 filas del anexo TAC-02, 126 guardias: 108 con 2 RT, 18 con 3 RT, 270 jornadas RT, 2160h nominales y 1912,5h netas ilustrativas. Comprobación JS de esta entrega: todas las guardias admiten aritméticamente pausas titulares de83min y apoyo ordinario según franja; no acreditación física. Carga anterior 17640min/294h; nueva 23520min/392h (+98h), no dos cargas superpuestas. Total neto 114750min; pausas titulares 10458min, saldo 80772min/1346,2h. No sumar como disponibilidad efectiva ni como segunda bolsa de reserva. No incluye tiempo de jefatura, curso, ausencia, tránsito extra, fronteras y futura TAC-04/05. 

| Caso de carga en mínimo 2 RT | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Pausas titular + apoyo | 283 | 303 | 223 |
| Ausencia titular + apoyo | 690 | 710 | 630 |
| Saldo con ausencia (850 menos carga) | 160 | 140 | 220 |
| Ausencia + doble apoyo | 890 | 930 | 770 |
| Saldo (negativo = déficit) | -40 | -80 | 80 |

Si 3 RT programados, neto1275 antes de compromisos; si uno de mínimo2 se ausenta,425<480 de titular completo; no sumar capacidad de titular ausente, ni formación o jefatura simultánea. Si carga de informe se difiere, registrar espera, responsable, ventana y limitación persistente; una carencia crítica no se trata como cola ordinaria. Si tránsito/entrega aumenta, descontar y reevaluar; no SLA.

### Testigo abstracto de ausencia titular y apoyo Beta

Intervalos relativos 0–480 de jornada, solo prueba de exclusividad de agenda; C responsabilidad continua de titular ausente, O preparación/pausas propias (55), P apoyo diferible del bloque. Sin ubicación, tiempo de llegada o procedimiento operativo real.

| RT | Intervalos | C+P | O |
|---|---|---:|---:|
| 1 | C 0–245; O 245–300; P 300–410 | 355 | 55 |
| 2 | O 0–55; P 55–165; C 235–480 | 355 | 55 |

Verificación JS: ninguna superposición de tareas de mismo actor, cobertura C completa, solape10 de entrega, P220, 710≤850; 140min saldo total, no libre universal. La agrupación O es representación de indisponibilidad, distribuir descansos reales y entrega antes de ejecutar; no afirmar tiempos fisiológicos ni ruta. Si no puede existir entrega de frontera, registrar déficit real. Si la demanda P necesita simultáneamente a ambos RT, el testigo no la cubre: diferir o solicitar apoyo compatible, no contar C dos veces. Si P Beta se duplica 440, 930>850, déficit80. Una reserva comprometida en holocubierta, interinidad o tarea incompatible no computa; en mínimo2 queda una. La jefatura no se presume sustituto. No N-1/N-2. 

## B. Fixtures de conciliación de recursos (abstractos, sin dotación real)

Utilizar unidades genéricas de cuenta exclusivamente para comprobar conservación de inventario, no cantidad de munición, equipamiento instalado ni capacidad de almacenamiento. 

- R recurso ficticio genérico con 10 unidades contables, 4 reservadas legítimamente a una misión: disponible libre6, no10. Solicitud de5 de otro servicio se aprueba solo con prioridad/permiso y capacidad; reservar5 deja libre1 sin transferir ni consumir. Si se cancela antes de transferencia, liberar5 y volver a6. Si una entrega de3 de las5 se ejecuta a unidad distinta: origen7 (4 reservadas primera misión,2 pendientes segunda,1 libre), destino+3; conservar total10 entre origen/destino. No afirmar transferencia de5. Si se trata de traslado interno, no duplicar stock total de nave: cambian localización/custodia y reservas según evento real. El ejemplo no fija políticas de reserva ni inventario de armamento.
- A recurso genérico necesario para recuperación, proveedor no disponible: petición abierta/denegada según resultado; no inventar stock por autorización. Si el mismo recurso ya tiene solicitud abierta, consultar antes de duplicarla. Si entrega parcial, preservar pendiente y disponibilidad real; recepción no implica aceptación técnica ni recuperación.
- O objeto persistente con referencia existente cambia de ubicación/custodio legítimo: misma identidad; condición y propiedad no cambian por traslado automáticamente. No materializar segundo objeto desde inventario agregado sin conciliación. 

## C. Escenarios documentales

| Caso | Inyección abstracta | Criterio / resultado de diseño |
|---|---|---|
| C01 | DEC-0021 prevé capacidad, no instalación comprobada | No declarar utilizable; IDEA-0005 histórica no redefine clase; PASS regla |
| C02 | Capacidad ficticia instalada y estado técnico no conocido | Informe pendiente de confirmar, no falsa disponibilidad ni daño inventado |
| C03 | Informe técnico anterior contradice información posterior autorizada | Fuente/tiempo/alcance, solicitar aclaración, corrección referenciada |
| C04 | Sistema conocido operativo pero recursos reservados a otra finalidad | Disponibilidad contextual limitada, OPS/GDO/mando resuelven según dominio |
| C05 | Orden válida, recurso insuficiente | No crear recursos por orden; informar y aplicar validación existente |
| C06 | Recursos disponibles pero actor sin permiso | No habilitación por grado o consola; autoridad F04/S18 |
| C07 | Alerta roja y contacto clasificado hostil | No permiso automático ni cambio político, ROE/S09 |
| C08 | Capacidad conceptual de blindaje/consumible avanzado | No materializar por diseño o animación; configuración y estado requeridos |
| C09 | Rayo tractor compartido solicitado por dos dominios | Un recurso y estado, prioridad legítima, no dos controladores |
| C10 | Diagnóstico solicitado a ING, sin confirmación aún | Solicitud no prueba de daño ni reparación, pendiente |
| C11 | Mantenimiento aplazado por autoridad dentro de límites | Riesgo/limitación persistente, no fallo automático ni silencio |
| C12 | Reparación parcial restaura parte de capacidad | Aceptación técnica con alcance; no restablecer capacidades ajenas |
| C13 | Recuperación requiere instalación externa no disponible | Reutilizar repair/support, no finalizar por estar en starbase |
| C14 | Fixture R10/4 reservadas, solicitud5 | Libre6→1 bajo reserva válida, no consumo; PASS conservación |
| C15 | Fixture entrega3 de5 a otra unidad | Origen7/destino+3, pendiente2, total10; PASS conservación |
| C16 | Cancelar reserva no transferida | Liberar saldo legítimo, no revertir transferencia efectiva |
| C17 | Solicitud ya abierta por otra persona | Conciliar referencia y propietario, no doble petición/stock |
| C18 | Reaprovisionamiento parcial, aceptación técnica pendiente | No declarar todo operativo, pendientes sobreviven |
| C19 | Objeto cambia custodia/ubicación | Misma identidad, propiedad/condición separadas; S15 |
| C20 | GDO entrega material a custodio no acreditado | Bloquear/gestionar según permisos; no acceso universal |
| C21 | Medio de Seguridad confundido con recurso táctico de nave | Custodia por dominio; no armería/guardia/plaza nueva |
| C22 | RT realiza apoyo cuando titular requiere relevo | Transferencia/agenda real; no doble rol, apoyo diferible conserva pendiente |
| C23 | D1 Alpha: 2 RT, pausas titular y apoyo200 | 283≤850, PASS aritmética; disponibilidad física condicionada |
| C24 | D2 Beta: 2 RT, ausencia titular y apoyo220 | Testigo710≤850, PASS agenda abstracta/CONDICIONADO |
| C25 | Beta ausencia titular + apoyo440 | 930>850, déficit80; diferir/elevar según prioridad |
| C26 | Mínimo2 RT, uno incapacitado y titular ausente | 425<480, déficit55 antes de tránsitos; Medicina y mando |
| C27 | RT asignado interino de jefe o mentor | Descontar agenda/origen, no declarar disponible |
| C28 | Curso lógico en holocubierta, reserva o instructor no disponible | No comenzar, reprogramar, no evidencia ni licencia automática |
| C29 | Solicitud de apoyo PED o uso de medios Marines | CO/comandantes propios, autorización/recursos reales, censo independiente |
| C30 | Cambio de guardia con limitación y solicitud abiertas | Referencias conocidas y aceptadas, sin reinicio o omnisciencia |
| C31 | Corrección de informe y evaluación F11 | Registro append-only, evidencia autorizada; no sanción/mérito automático |
| C32 | Save/load de transferencia, orden y recuperación | Core conserva cantidad, estado y causalidad; sin duplicación ni reinicio |
| C33 | Consulta portal/LCARS | Proyección de alcance autorizado en castellano, no estado inventado |
| C34 | Cierre parcial de bloque | +0, 16 Táctica/1047 parcial, seis BR compartidas, SEG intacto |

## D. Criterios de aceptación futura — todos NOT_RUN

1. Configuración instalada diferenciada de concepto y representación, DEC-0021 vigente, sin clase nueva.
2. Estado técnico, capacidad, recursos, permiso y resultado independientes; desconocido explícito.
3. Ingeniería, GDO/OPS, Táctica, Seguridad y mando conservan competencia, sin duplicar roles.
4. Solicitud/orden/reserva/entrega parcial/reparación y aceptación referenciadas a modelos existentes.
5. Conservación de recurso/objeto, reservas reducen libre, sin existencia creada por orden ni doble custodia.
6. Relevo titular pleno y SENSORES técnico breve conforme TAC-02; no actor doble ni abandono de estación.
7. Agenda y carga conjunta (42 días) con pausas, tránsito, relevo frontera y doble pérdida; medir y ajustar TAC-06.
8. Información conocida, fuentes, entrega y correcciones persistentes, sin nuevo motor ni evento.
9. Autoridad/ROE/LEG/S22, S18/S12 y aptitud, sin permiso por grado o alerta.
10. Formación lógica S14/F11, cobertura origen, instructor/recurso, resultados y no licencia automática.
11. Vestuario, medios, instalación y QA posteriores; ningún activo validado ni número de instalaciones.
12. Censo 16/1047, +0, CSV TAC-07 obligatorio, seis BR compartidas y ninguna identidad inventada.
13. Core/HOST/UE/S09 integración futura, pruebas de save/load, no mutación por proyección.
14. Medición de picos y recurrencia, alternativas A1/A2/A3 no aprobadas; no suficiencia certificada ni TAC-04 iniciado.

Resultado: PASS aritmético y coherencia documental de A0 bajo hipótesis; disponibilidad material, agenda, licencias, entrega y concurrencia CONDICIONADAS. No ejecución funcional.


### Ratificación conjunta TAC-03, TAC-04 y TAC-05 — 12/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7657020351). **TAC-03, TAC-04 y TAC-05 RATIFICADAS Y CERRADAS EN DISEÑO, sin subsanaciones obligatorias; TAC-01/02 intactas.** A0 +0 exclusivamente en cada bloque; 16 Táctica (6 R ya en puente,9 RT SG,1 jefe TC), **1047 plazas únicas parciales ratificadas**, Seguridad484 y puente48 intactos. TAC-03: disponibilidad profesional, recursos, competencias y aceptación técnica diferenciadas; 392h apoyo/42 días, sustituidas por TAC-04. TAC-04: autonomía profesional, alertas, misiones, autoridad y conocimiento, S09/Core y PED independiente; DEC-0021 vinculante: identificación/análisis inmediato completo de contactos ordinarios detectables, incertidumbre de intención no justifica degradación artificial. 518h apoyo integrado/42 días; 72/126 guardias con déficit aritmético en hipótesis de ausencia titular y doble apoyo, no frecuencia observada. TAC-05: formación lógica S14/F11, matriz de preparación, medios, uniforme mostaza y PIP real; Centro Táctico de Control apoyo compartido A/L, sin segundo mando ni plaza permanente; envolvente histórica 5,71×11,69×3,95m, no activo, ubicación o aforo acreditado. Fixture 16×4h/42 días: tres sesiones mínimo teórico 13,5h sala/15h instructor; nueve sesiones testigo conservador comprobado 40,5h sala/45h instructor,72h agenda participante, no sumar ni afirmar agenda aprobada. Déficits 238min agregado con pérdida de RT en sesión R Beta y 1h05 jefatura con formación propia y mentoría adicional. No se aprueban ayudante, instructor dedicado ni otras alternativas de incremento. 14/15/15 oráculos NOT_RUN; sin suficiencia efectiva/N-1/N-2 ni implementación. CI documental PASS de los tres HEAD auditados: [TAC-03](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48999222620), [TAC-04](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49000082452), [TAC-05](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49006816146). TAC-06 pendiente autorización específica, profundidad recomendada MUY ALTA; integrar carga, formación, pausas, fronteras, relevos, ausencias, interinidad y alternativas reproducibles. TAC-07 conserva CSV de18 campos y conciliación seis BR compartidas. Esta resolución prevalece sobre estados históricos de propuesta o aceptación para continuar; se preservan las evidencias originales. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni otros sistemas/portal.
