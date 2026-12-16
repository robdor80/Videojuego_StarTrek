# S05 — TAC-01: Organización, autoridad y jefatura departamental de Táctica

12/12/2026 | Profundidad ALTA | Ratificada y cerrada en diseño. [Orden vinculante](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653989851), [cierre Seguridad](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653745399), base 80091da5048882572f8af93f0c2d98fd20c1da7b. Seguridad cerrada 484 (342 R+141 SG+1 Brixon), unión parcial 1037. [Hoja de ruta TAC-01–07](./HOJA_RUTA_TACTICA_TAC01_TAC07.md). Solo TAC-01; TAC-02 pendiente autorización. Exclusivo #288, sin Codex/MSI, implementación, contratos, workflows, fusión ni cambios #274/#320/#321/S14/CoreRPG/portal.

## 1. Propósito y base reutilizada
Táctica prepara, supervisa y opera profesionalmente defensas y sistemas tácticos ficticios de la nave, interpreta información conocida, asesora al mando efectivo y ejecuta decisiones autorizadas dentro de competencia. TÁCTICA del puente es su puesto crítico operativo; el departamento gestiona preparación, disponibilidad, personal y continuidad profesional. No es Seguridad interior ampliada, taller, estado mayor con mando autónomo ni fuerza Marine.

| Fuente comprobada | Reutilización |
|---|---|
| [Departamentos](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json), [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json) | Operaciones/tactical y chief_tactical_officer existen; no añadir ID. chief_security_officer distinto. Catálogo no fija rango de jefatura. |
| [PUESTO_04_TACTICA](./PUESTO_04_TACTICA.md), [auditoría puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md), [política puente](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json) | Seis R, uno/guardia, mínimo teniente Operaciones, Táctica+Seguridad, siempre crítico. SENSORES habilitado y liberable primera opción técnica breve; no cubre automáticamente titular pleno. |
| [CSV puente](./PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv), [norma CSV](./CATALOGOS_PLAZAS_WEB_CONTROL.md) | Seis filas BR-T1-04…BR-T6-04 existentes, sin nombres confirmados. Conservar exactas y compartir en futuro CSV Táctica, no duplicar 1037. |
| [Estado táctico](../../gameplay/tactical/tactical_state.json), [dominio táctico](../../gameplay/tactical/README.md), [consola](../../gameplay/ship_operations/consoles/tactical/README.md), [S09 CONTROL](../S09_Combate_Espacial/CONTROL.md) | Contactos conocidos, capacidad/estado, postura, restricciones y resultados; modelos documentados, no runtime acreditado. S09 resuelve combate/efectos, S05 dotación y comportamiento profesional. |
| [ROE](../../gameplay/conflict/war_authority_rules_of_engagement_contract_v0.1.json), [reconocimiento Valhalla](../../gameplay/conflict/enterprise_d_valhalla_threat_recognition_v0.1.json), [alerta](../../gameplay/ship_operations/alert_state_model.json) | Autoridad, incertidumbre, reconocimiento sin omnisciencia ni encuentros forzados. No estado paralelo, alerta no permiso automático. |
| [F04-P03](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md), [autoridad capitán](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), [F04-P04](../../../proyecto/docs/roadmap/master/fases/F04/LIMITES_MEDICOS_NORMATIVOS_P04.md) | Nombramiento, guardia, autoridad, delegación, revocación, capacidad, aptitud; decisiones de mando no se trasladan por cargo. |
| [SEG-08](./SEG-08_CONSOLIDACION_CIERRE_SEGURIDAD.md), [ING-07](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md), [PED](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md) | Competencias y censos ratificados, continuidad Brixon, ayudantes divisionales existentes, unidad especial independiente. |
| [LEG-01–06 #320](https://github.com/robdor80/Videojuego_StarTrek/pull/320#issuecomment-7652591142), [S22 #321](https://github.com/robdor80/Videojuego_StarTrek/pull/321#issuecomment-7652601942) | Legalidad, competencia, necesidad/proporcionalidad, órdenes válidas, responsabilidad y justicia independiente; ramas normativas fijadas por SEG-05, no copiar ni modificar. |
| [Currículo SEC](../../gameplay/careers/academy_path/curriculum/branches/security_tactical/branch_curriculum_v1_0.json), [mentorías](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json), [F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) | Reutilizar cualificaciones, evidencias, formación y carrera. Curso, rango y autorización distintos. |
| [Inventario salas](../../../PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md), [distribución D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | Centro Táctico de Control inventariado (envolvente 5,71×11,69; altura 3,95 según documento), no activo validado ni puesto adicional. Evaluación funcional en TAC-05; no fijar cubierta, geometría ni compra. |

No inspección modelo 3D, licencias, MSI, código CoreRPG o portal. Se comprueba documentación, no estado vivo.

## 2. Organización y titularidad propuesta
Capitán/CO institucional efectivo → jefe de Ingeniería/jefe división Operaciones (C) → cinco departamentos hermanos: Ingeniería, GDO, Seguridad (Brixon C, Segundo Oficial institucional), Táctica (TC mínimo propuesto), Comunicaciones (posterior). Primer Oficial mantiene dirección ejecutiva transversal. Jefe Táctico → seis titulares TÁCTICA 04/08 (mínimo T, R, uno por guardia).

Organigrama orgánico, no cadena operativa del puente. Jefe Táctico reporta a jefe divisional, colabora con XO y capitán en informes, preparación y asesoramiento directo cuando corresponda; XO no intermediario obligatorio. Durante guardia titular TÁCTICA subordinado a mando efectivo. Jefe puede emitir instrucciones de su departamento y organizar preparación, no apropiarse de consola por ser superior; transferencia efectiva y habilitación. Brixon no superior orgánico por ser jefe Seguridad, ni Jefe Táctico lo es de Seguridad; si Brixon asume mando institucional legítimo, ejerce autoridad de nave sobre ambos. No nuevo escalón de órdenes, cargo institucional ni ceremonia. Jefe divisional C supervisa recursos/organización, no opera consola ni certifica una decisión táctica por cargo.

| Concepto | Propuesta TAC-01 |
|---|---|
| Denominación | Jefe de Táctica / Jefe Táctico, chief_tactical_officer existente |
| Adscripción | Operaciones / Táctica |
| Titular | Por asignar; no consta nombramiento nominativo ratificado en fuentes consultadas; no inventar nombre, edad, retrato, especie, historial ni character_id |
| Rango mínimo | Teniente comandante (TC) propuesto, compatible con nombramiento superior válido; no rango personal confirmado |
| Régimen | +1 plaza SG/agenda propia dedicada, fuera seis R; horario flexible por dirección, reuniones, preparación y vida privada; fixture 5×8 de referencia, no guardia fija |
| Interinidad profesional | Teniente (T) mínimo propuesto, solo con competencia directiva, Táctica+Seguridad, acto formal, alcance, vigencia y disponibilidad; si no se acredita, no asumir cobertura |
| Puente | Seis T mínimos ya en 48; Jefe Táctico puede relevar excepcionalmente con requisitos de titular y cobertura de origen, no séptimo R |
| Vestuario | Operaciones mostaza #BF952F, negro #242424; rango/insignia/comunicador coherentes. Protección por actividad autorizada, no uniforme Marine. [Política vigente](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md) |

Justificación: jefatura requiere experiencia de dirección, planificación, evaluación, conocimiento profesional de sistemas/autoridad y coordinación entre departamentos; mínimo TC diferencia responsabilidad estable de titular T, sin exigir comandante adicional por simetría con Brixon (C además Segundo Oficial institucional) ni duplicar C jefe divisional. Grado no garantiza competencia. No adjunto, ayudante, operador de sala ni reserva en TAC-01.

| Alternativa | Neto | Evaluación |
|---|---:|---|
| A0 acumular en jefe divisional | 0 | Confluyen cinco departamentos y especialidad propia; riesgo agenda, no sustituir cualificación por autoridad orgánica. |
| A1 acumular en uno de seis titulares | 0 | Titular solo 21 guardias/42 días, no abandonar puesto crítico por entrevista, reunión o inspección; dependencia de libres inaceptable. |
| A2 jefatura dedicada | +1 | Preferida: agenda propia, preserva seis R, apoyo divisional existente; no cobertura efectiva acreditada. |
| A3 jefe y adjunto/ayudante | +2 o más | No justificar ahora; TAC-05/06 por tareas, carga, ausencia/interinidad y capacidad real. |

Si interino proviene de guardia crítica, primero reemplazo pleno legítimo o carencia, no transferir hueco. Ausencia breve: titular conserva operaciones dentro de órdenes vigentes, asuntos diferibles esperan y urgentes escalan directamente. Ausencia prolongada: nombramiento formal interino con competencias y límites, informar cadena; no prorrogar informal indefinidamente. Tres ayudantes ING-07 pueden preparar información divisional compatible, sin contarse Táctica ni asumir autoridad.

## 3. Matriz de autoridad y competencias
| Decisión o función | Titular profesional / autoridad | Límite |
|---|---|---|
| Personal, preparación, propuestas agenda y cobertura | Jefe Táctico, política mando/XO y recursos divisionales | No cambiar política general, permisos, destinos o cualificaciones por texto. |
| Información y recomendación profesional | Jefe y titular TÁCTICA según agenda, información conocida y función | No acceso a WorldState oculto ni convertir hipótesis en hecho; no declarar enemigo por especie o reputación. |
| Disponibilidad profesional | TÁCTICA y personal habilitado, ING certifica estado técnico | No reparar, crear recursos ni declarar sistema instalado por lore. |
| Preparar/proponer postura defensiva ficticia | TÁCTICA dentro de órdenes/habilitación; MANDO decisión reservada | No imponer alerta por informe; automatismos autorizados conservan límites. |
| Cambio alerta general | MANDO competente o automatismo autorizado | No atribución universal del jefe; alerta no permiso de fuego. |
| Autorización de acciones de combate ficticio | MANDO legítimo, órdenes vigentes, ROE y excepciones de emergencia aplicables | Hostilidad o grado no bastan; no autoridad política de declarar guerra. |
| Ejecución acción táctica ficticia | Actor habilitado, permiso/orden y estado/capacidad real; S09 resuelve | Autorización no garantiza resultado; no duplicar motor ni especificar procedimientos operativos de combate. |
| Incidentes interiores | Brixon/SGd-01 y responsables SEG-02–07 | TÁCTICA enlace, no dirige patrullas, custodia, investigación ni sanción por destino. |
| Despliegue/misión Defiant | CO institucional efectivo; comandantes propios PED | No puede ordenar por jefatura, jefe divisional ni mero MANDO guardia; Marines no subordinados. |
| Ascenso, cualificación, investigación disciplinaria o justicia | Autoridades F04/F11/LEG/S22 según ámbito | Jefe evalúa/recomienda y tramita, no asciende ni adjudica por informe. Rourke no juez. |
| Incapacidad y aptitud médica | Medicina; sucesión/nombramiento por autoridad competente | No volver apto por necesidad, ni transmitir mando al médico. |

F04/F05: identidad, cargo, destino, guardia, delegación y competencia independientes. Orden verbal autenticada puede ser legítima con registro, no por voz/rango. Revocación/caducidad revalidada antes de ejecución. Modos manual, proposal_requires_approval, delegated_autonomous según contrato, propuesta IA no permiso. Si falta autoridad, rechazar/elevar según reglas; si acción no autorizada físicamente posible bajo modelo ROE y violación de jugador, registrar legalidad separada de posibilidad física y consecuencias mediante S09/Core/LEG/S22, no inventar bloqueo universal ni legitimarla. Jefe Táctico no añade eslabón a sucesión Riker→Data→Brixon→sucesor designado cualificado; solo podría asumir por acto/sucesión válida independiente.

## 4. Fronteras interdepartamentales
| Dominio | Aporta y conserva | Táctica coordina sin duplicar |
|---|---|---|
| Seguridad | Protección interior, acceso, patrullas, custodia, investigación, equipos SEG-05; 484 | Solicitudes legítimas, protección coordinada; no apropia 111 reservas ni altera censo. |
| Ingeniería | Estado, reparación, diagnóstico y seguridad técnica; 348 totales | Estado conocido y limitaciones, solicita revisión y recuperación; no técnico nuevo por sistema. |
| Gestión de Operaciones/OPS | Asignación operativa recursos/energía, stock y transferencias | Solicitud de disponibilidad, reserva y entrega conforme autoridad/estado; no inventario duplicado. |
| MANDO/CONN | Decisión legítima de nave, órdenes y maniobra por actor competente | Asesoramiento y coordinación autorizada; no pilotar ni asumir mando por consola. |
| Sensores/Ciencia | Detectar y seguir, incertidumbre y fenómenos | Interpretación profesional contactos conocidos, no segundo sensor; suplencia técnica breve condicionada. |
| Comunicaciones | Canales, mensajes, identidad y recepción autorizada | Informes/solicitudes, sin acceso universal ni doble puesto. |
| Medicina | Aptitud, atención y privacidad clínica | Estado pertinente y aptitud; no diagnóstico ni retorno obligatorio. |
| Marines/Defiant (PED) | Dos comandantes propios, autoridad CO para despliegue; censo separado | Coordinación autorizada de misiones y defensa ficticia; no reserva de TÁCTICA. |
| S09/CoreRPG | Combate espacial, efectos, autoridad, identidad, tiempo, estados y persistencia | Preparación, recomendaciones y decisiones de actores habilitados, no motor ni resultado por animación. |

No crear servicio inteligencia separado; asesoramiento pertenece a Táctica en su ámbito, información de misiones y permisos existentes. No describir vulnerabilidades, armas o procedimientos reales.

## 5. Preparación y actividad autónoma
Jefe Táctico: cualificación plena Táctica+Seguridad para posible titular, dirección profesional y evaluación F11, familiarización Valhalla, ROE/LEG/S22/F04, coordinación preparación y conocimiento de limitaciones. Reusar SEC-201 (sistemas/amenaza/seguridad/juicio), SEC-203 (guardia y operaciones integradas), SEC-101 (supervisión y asesoramiento), SEC-102 (evaluación y entrega). No nuevo ID de curso/licencia, años obligatorios o XP. Interino requiere evidencia dirección, no solo mayor rango. Titular mínimo T y habilitaciones ratificadas intactos.

| Rol | Actividad habitual y resultado |
|---|---|
| Jefe Táctico | Revisa preparación y limitaciones, coordina solicitudes ING/GDO/OPS, analiza informes, organiza agenda/mentoría, propone mejoras, asesora mando, reuniones, inspecciones legítimas, evalúa evidencias y descansa. |
| Titular TÁCTICA | Relevo, informes, supervisión y preparación según órdenes, evaluación de información conocida, coordinación, acciones autorizadas y entrega; no inventar incidentes ni abandonar estación. |
| Interino profesional | Dirección temporal formal con alcance y entrega, pendientes y cese; no duplicar agenda de origen. |
| Jugador | Puede informar, asesorar, formarse u ocupar función cuando apto, habilitado y legítimamente asignado; capitán decide dominio propio, no autoridad por UI. |

Prácticas en holocubiertas compartidas conforme [dictámenes SEG-06/07](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653078314): reserva real de recurso/agenda, participantes, instructores cuando corresponda, tránsito y cobertura origen, ejecución lógica sin representar 3D obligatoriamente, evidencias y mejoras profesionales individuales/colectivas evaluadas por capacidad, experiencia, preparación y contexto. No licencia, ascenso, XP ni mejora automática por reservar horas. Reusar mentoría/F11 y Core; S14 futuro, no modificación aquí. Horas y número de salas se calculan TAC-05/06 y global S05. No fijar cupo ni predimensionar personal formativo ahora.

## 6. Continuidad y agenda
Jefe SG/agenda propia no guardia 24/7. Fixture 42 días: seis titulares R×21×8=1008h nominales, 126 guardias y una plaza crítica. Hipótesis jefatura 5×8, 30 jornadas×8=240h, no compromiso fijo ni disponibilidad continua. Trabajo dirección ilustrativo 27h netas/semana: 8 revisión preparación, 7 planificación personal/mentoría, 6 coordinación interdepartamental, 6 informes/reuniones; capacidad ilustrativa 35h25 tras 20+35min/día preparación/entrega/pausas; margen8h25 no fungible automáticamente. +40% demanda 37h48 excede capacidad 2h23; si semana completa de relevo/interinidad o ausencia se pierde dirección efectiva, requiere agenda, titular habilitado y protección origen, no trabajo doble. Acumulación A1: 27h dirección fuera de guardia exigiría agenda separada y descansos; tarea incompatible en guardia no cubre estación. No medir suficiencia por saldo agregado.

Pausa/ausencia breve de titular: SENSORES primera opción técnica breve ratificada, condicionada a permiso, aptitud, habilitación suficiente para acciones necesarias, disponibilidad y origen liberable. No exigir por defecto T/Operaciones para suplencia brevísima, sí para titular ordinario o sustitución plena prolongada; no permiso de fuego por ocupar puesto. Si alerta/pico hace crítico SENSORES, o cubre otra estación, no puede contarse; buscar reemplazo pleno real y gestionar déficit. Brixon puede ocupar TÁCTICA con requisitos completos y Seguridad cubierta, no si ejerce CO o tarea incompatible. Jefe Táctico solo si habilitado/disponible, autoridad y origen protegido. Si falta relevo, carencia explícita; no atención plena ficticia ni negar descansos como régimen. Auditoría puente exige verificar capacidad titular completo por franja y segunda respuesta ante coincidencia; TAC-02 estudia servicio, TAC-06 dimensiona reservas. No añadir reservas ahora.

## 7. Conciliación de censo
| Concepto | Base ratificada | Propuesta TAC-01 |
|---|---:|---:|
| Titulares TÁCTICA incluidos en puente | 6 | 6 |
| Jefe Táctico SG/agenda | 0 | 1 |
| Táctica identificada | 6 | 7 |
| Incremento neto fuera del puente | 0 | 1 |
| Seguridad | 484 | 484 |
| Unión parcial Enterprise | 1037 | 1038 |

1038=48 puente+342 ING fuera+145 GDO fuera+18 reserva Mando+484 Seguridad+1 Jefe Táctico. Táctica 6 R T mínimo+1 TC mínimo propuesto; no 1044 (no sumar otra vez los 6). No sumar Riker/Data, PED, prestados, interinos, actores, plazas ni reservas no autorizadas. Censo parcial ratificado 1037 hasta dictamen, 1038 condicionado. Reutilizar IDs locales BR-T1-04…BR-T6-04; futura plaza jefe referenciada solo al cerrar catálogo TAC-07, no nuevo ID Core. [Anexo](./TAC-01_ANEXO_AUTORIDAD_CENSO_Y_CASOS.md) verifica seis filas y casos. SEG-08 y CSV históricos intactos.

Pendientes: ratificar hoja ruta siete bloques, +1 y rangos mínimos/interinidad, titular nominativo y retrato si propietario confirma, matriz habilitaciones, cobertura plena y apoyo TAC-02, medios/agenda TAC-03–05, auditoría TAC-06, CSV y cierre TAC-07, S09/F04/F05/F11/S18/Core/HOST/UE y QA. No suficiencia efectiva, no implementación ni TAC-02 iniciado.


### Ratificación formal TAC-01 — 12/12/2026
[Acta del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7654313482). **TAC-01 RATIFICADA Y CERRADA EN DISEÑO; hoja de ruta TAC-01–07 ratificada.** Auditoría favorable del HEAD `97c4f460155f6546e943cb73b7092019e03133cc` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48990920494)). A2 +1 Jefe Táctico, mínimo TC, SG/agenda propia, titular por asignar; interinidad formal desde T con competencia y origen protegido. Seis titulares TÁCTICA BR-T1-04…BR-T6-04, mínimo T, ya incluidos en puente. **7 plazas Táctica identificadas, unión parcial ratificada 1038 = 1037 + 1**; Seguridad 484 y puente 48 intactos. Se ratifican competencias, autoridad, formación lógica, vestuario y CSV final TAC-07; sin adjunto ni reservas nuevas. Cobertura plena y suficiencia pendientes TAC-02/06, instalaciones TAC-05, doce criterios futuros NOT_RUN. No implementación ni garantía efectiva. TAC-02 pendiente autorización específica. Esta resolución prevalece sobre estados históricos de propuesta o espera de dictamen, sin alterar sus evidencias. Solo #288; sin Codex/MSI, workflows, contratos, runtime, fusión ni modificación de otros sistemas o portal.
