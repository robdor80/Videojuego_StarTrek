# S05 — SEG-06: Preparación profesional, medios, instalaciones y apoyo departamental

**12/12/2026 | Profundidad MUY ALTA | Entrega documental para dictamen.** [Dictamen vinculante SEG-05 y autorización SEG-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7652816000), registro aa1898e35a19008d8b4889602f57a7f724cef073. SEG-05 cerrado en diseño A3, +84 R; base **355 Seguridad y 908 unión parcial ratificados**, 342 R, 12 SG investigación, 1 Brixon; 57 R/guardia. El propietario ordena desarrollo exclusivo en #288. LEG-01–06 y S22 ratificados conforme referencias de [SEG-05](./SEG-05_EQUIPOS_INTERVENCION_EMERGENCIAS_DEFENSA_INTERIOR.md); [hoja de ruta](./HOJA_RUTA_SEGURIDAD_SEG01_SEG08.md). SEG-07 no autorizado. Sin implementación.

## 1. Objetivo y propuesta

Mantener cualificaciones, preparación, medios, instalaciones y dirección de un departamento autónomo, sin convertir al jefe de Seguridad en operador de todos sus servicios. Separar jefatura institucional, dirección de guardia, especialidad profesional, apoyo de agenda, custodia, mantenimiento y capacidad física. Proponer infraestructura funcional y agenda, no planos, compras, armas, procedimientos coercitivos, tácticas operativas, contratos ni implementación. Los NPC trabajan, aprenden, descansan y mantienen recursos aun sin jugador; no inventar empleo para poblar escenas.

**A3 +4 oficiales SG fijo 5×8**, no rotatorios: segundo jefe profesional de apoyo e interinidad (TC), responsable de preparación profesional (T), oficial de medios (TJ), ayudante despacho/agenda (TJ). Sin nueva guardia ni centro adicional independiente. 359 Seguridad =342 R +16 SG fijo (12 investigadores+4 apoyo) +1 Brixon agenda; 912 unión parcial condicionada. La interinidad requiere nombramiento legítimo, no hereda Segundo Oficial institucional. SEG-07 resolverá reservas, cobertura crítica, noches de investigación y suficiencia global; no convertir los cuatro en reserva 24/7.

## 2. Inventario documental recuperado y límites

| Fuente | Hallazgo y reutilización |
|---|---|
| [Distribución Enterprise-D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | Ocho cubiertas A–H, funciones, anillos y dependencias pendientes. No ubicación aprobada del conjunto Seguridad, brig, armería ni centro. Respetar geometría existente, huecos multicubierta, tránsito y prioridades J/A/L. |
| [Inventario salas 05/11](../../../PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md) | Referencias de sala de observación, enfermería, Centro Táctico de Control, holodeck Galaxy, transportadores y otros interiores. Holodeck Galaxy envolvente medida 6,08×10,76, altura 4,90 en inventario; escala/orientación y adaptación requieren QA. Holocubierta Voyager registrada sin escala validada; no convertir unidades a metros. Centro Táctico de Control no pasa a Seguridad por nombre. Ninguna referencia certifica brig, depósito de evidencias o sala de Seguridad lista para Enterprise. |
| [Biblioteca modular Voyager](../../../PROYECTO%20VALHALLA/Cubiertas%20Enterprise%20G/CATALOGO_BIBLIOTECA_MODULAR_VALHALLA.md) | Rectos, curvas, intersecciones, accesos, camarotes, módulos técnicos, conexiones verticales y distribuidores VY_INT_006/007 generales: reutilizar derivados compatibles con estética Galaxy Refit A2; no asignar sector ni alterar originales. Distribución antigua Enterprise-G no sustituye ocho cubiertas D actual. |
| [Biblia Galaxy Refit A2](../../../proyecto/docs/valhalla/BIBLIA_ESTILOS_GALAXY_REFIT_A2.md), [vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md) | Lenguaje material y uniforme existentes, adaptación y compatibilidad por comprobar; no crear vestuario nuevo por simetría. |
| [S14 CONTROL](../S14_Holocubierta/CONTROL.md) | Concepto aprobado, creación e integración por verificar. Reutilización futura condicionada; no presumir simulador, salas libres, licencias o entrenamiento runtime. |
| [Consola Seguridad](../../gameplay/ship_operations/consoles/security/README.md), [Seguridad/S18](../../gameplay/security/README.md) | Familia funcional pendiente de detalle; identidad/permiso compartidos S18 y S12; no segunda identidad ni consola autoritativa. |
| [Modelo interiores](../../gameplay/ship_operations/interior_location_model.json) | Tipo security_armory existente; otros espacios necesitan instancias y clasificación compatibles cuando se implemente. Capacidad, ocupantes, accesos, daño, ambiente y sistemas son estado real. |
| [SG y turnos](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [ING-07](./ING-07_AYUDANTES_ORGANIZACION_JEFATURA.md) | Tres ayudantes del jefe dual Ingeniería/Operaciones ya contabilizados: apoyo divisional, no absorben oficina Seguridad ni se cuentan otra vez. |
| [Cualificación/mentoría](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json), [currículo SEC](../../gameplay/careers/academy_path/curriculum/branches/security_tactical/branch_curriculum_v1_0.json), [F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json) | Formación y evidencia existentes, no cursos ni licencias universales nuevos. |
| [Inventario](../../gameplay/logistics/resource_inventory_state.json), [objetos únicos](../../gameplay/inventory/persistent_unique_object_contract.json), [GDO-05](./GDO-05_APROVISIONAMIENTO_ALMACENES_DISTRIBUCION.md), [ING-05](./ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md) | Stock, condición, custodia, reservas, reposición y mantenimiento existentes; no segunda base de recursos. |

Inventario de documentos, no inspección de archivos 3D, licencias, geometría, MetaHumans, MSI ni código CoreRPG. No afirmar activo ausente globalmente por no hallarlo en estas fuentes. Conservar referencia y estado de validación individual, buscar biblioteca existente cuando se autorice construcción. No comprar ni modificar originales.

## 3. Preparación profesional y cualificaciones

| Perfil | Base formativa existente | Evidencia y requisitos de destino |
|---|---|---|
| Todo oficial Seguridad | SEC-201-U03 seguridad interna, U04 juicio/proporcionalidad; SEC-102-U03 desescalada, U04 transferencia | Autoridad LEG/S22, S18, protección, privacidad, comunicación, asistencia, ubicación y agenda; observación y evaluación autorizada. |
| Patrullas SEG-02 | SEC-201-U03, SEC-202-U04 equipo, SEC-203-U04 evidencia | Atención de avisos, conocimiento parcial, relación profesional, asignación/entrega y exclusividad; jefe TJ demuestra dirección local. |
| Accesos SEG-03 | SEC-201-U03, SEC-203-U02 planificación, U03 incidente complejo | Identidad, permiso, autorización de emisor y estado físico separados; visitantes, privacidad, coordinación GDO y S18. No facultad de operación por acceso. |
| Incidentes/custodia SEG-04 | SEC-201-U03/U04, SEC-102-U03/U04 | Hechos/declaraciones/inferencia, evidencia y derechos, autoridad y relojes LEG-05, cuidado, entrega, privacidad y conflicto de interés. No título de juez. |
| Investigación SG | Base anterior + juicio SEC-203-U04 | Evidencias pertinentes y contradictorias, informes, autorización de consulta, revisión imparcial; no licencia forense universal ni acceso clínico. |
| Respuesta SEG-05 | SEC-202-U03/U04, SEC-203-U03, SEC-102-U02/U04 | Protección abstracta, ayuda y coordinación multidisciplinar, aptitud y medios, evaluación de necesidad/autoridad y recuperación; sin instrucción operativa de combate. |
| Dirección T/TC y Brixon | SEC-101-U01/U04, SEC-203-U04, SEC-102-U02/U04 | Dirección de servicio, asignación, prioridades, cobertura/relevo, autoridad F04, informes y juicio; requisitos del cargo institucional separados. |
| Apoyo SG SEG-06 | SEC-101-U01/U04, F11, competencias logísticas/agenda pertinentes | Evidencia de planificación, mentoría, control de medios, privacidad y servicio; no inventar curso. |
| TÁCTICA | Currículo común SEC, perfil específico de consola PUESTO_04_TACTICA | Formación común no equivale a habilitación TÁCTICA ni TÁCTICA a licencia de investigación/custodia; expediente posterior. |

Rótulos de trabajo, no IDs de licencia. El currículo SEC-201/202/203/101/102 ya existe como diseño de unidades. No reescribir contenido ni banco académico. Formación no equivale automáticamente a cualificación de puesto, ascenso, autorización de acceso o competencia institucional. Reutilizar ciclo post-Academy: not_started → theory_in_progress → simulation_ready → supervised_practice → operational_evidence_accumulating → assessment_ready → qualified; suspended_or_expired_when_applicable / revoked_when_authorized cuando proceda según autoridad. Mentor asignado legítimamente con ámbito, fechas, revisión y evidencia; mentoría separada de amistad, no autoasignar por rango ni conceder licencia unilateral. La familiarización Valhalla puede requerirse al cambiar clase/destino. No imponer años/XP, títulos, frecuencia universal o caducidad inexistente. Formación no simula un accidente real ni produce antecedentes por evento de ejercicio.

### Agenda y capacidad de aprendizaje

Fixture, no requisito curricular: ventana por profesional R de 4h cada 42 días, SG investigación de 4h cada 42 días, más apoyo específico y familiarización según necesidad. **342 R×4=1368h**, 12 investigadores×4=48h, total 1416h-participante; cuatro SG apoyo aparte. La formación ocupa tiempo de participante y mentor, preparación, tránsito y medios; no añadir horas gratis a guardia ni descontar descanso. Grupo hipotético de seis en 4h =24h-participante +4h-instructor; 354/6=59 grupos y 236h-instructor si todos reciben sesión en grupos de seis. Responsable T dispone de 240h nominales/42 días, no puede ser único instructor de todo el programa más su agenda: coordina mentores cualificados reales, formación distribuida y ventanas según disponibilidad, sin sumar nuevas plazas de instructor por defecto. Si no existen capacidad holocubierta, instructor o relevo, reprogramar o registrar déficit para SEG-07; no promover persona como apta para cubrir hueco.

Módulos de evaluación documental: caso de acceso privado, caso de testimonio contradictorio, atención y entrega clínica, relevo de custodia y revisión de autoridad, coordinación de emergencia ficticia y recuperación, pérdida de equipo/medio, conflicto de interés. Evaluar dimensiones F11 de juicio, procedimiento, comunicación, trabajo en equipo, integridad, fiabilidad y liderazgo según rol. Instructor observa hechos autorizados, feedback, evidencia y evaluación final; simulación falla de forma legítima sin daño real, no inventar hechos de campaña. No sanción por resultado didáctico aislado, salvo proceso legítimo por conducta real independiente. Entrenamiento especial solo con sistema/medios y aprobación futura; no detallar técnicas.

## 4. Apoyo departamental: cuatro plazas propuestas

Brixon (C) → segundo jefe profesional de apoyo (TC, SG) + responsable preparación (T) + oficial medios (TJ) + ayudante agenda (TJ). Los cuatro reportan a Brixon; TC puede coordinar por delegación expresa, no se interpone automáticamente entre Brixon y SGd-01. SGd-01 continúa al mando de Seguridad de guardia 24/7; jefes SEG-03/04/05 y patrullas conservan cadena. Ayudantes no son superiores por cercanía a jefe, no aprueban permisos/sanciones ni califican fuera de competencia.

| Puesto | Nº | Mínimo | Régimen | Función y límites |
|---|---:|---|---|---|
| Segundo jefe profesional de Seguridad / apoyo de dirección | 1 | TC | SG Alpha 5×8 | Planificación, control de calidad y coordinación, preparar decisiones, candidato a interinidad formal si apto, autorizado y disponible; no segundo oficial institucional automático, no reemplaza SGd-01 ni actúa como reserva ubicua. |
| Responsable de preparación profesional | 1 | T | SG Beta 5×8 | Planes de cualificación, mentorías, simulación y ventanas, evidencias F11, coordinar instructores y revisar carencias; no único instructor ni emite credenciales por cargo. |
| Oficial de medios y disponibilidad material | 1 | TJ | SG Alpha 5×8 | Conciliar inventario, condición, solicitudes, disponibilidad, inspecciones administrativas y seguimiento GDO/ING, coordinar custodios legítimos; no opera almacén GDO ni certifica reparación, no custodia jurídica de evidencias por defecto. |
| Ayudante de despacho, agenda y comunicaciones | 1 | TJ | SG Beta 5×8 | Gestionar solicitudes, documentación pertinente, agenda, informes y seguimiento de plazos; no autoridad, no lectura universal de casos ni datos médicos. |
| **Total** | **4** | **1 TC/1 T/2 TJ** | **SG, no 3×3** | **160h nominales/semana, 960h/42 días** |

TC candidato interinidad SEG-01 (mínimo TC), no titular por mera ausencia, necesita acto competente y alcance, aptitud, disponibilidad y entrega. Si Brixon asume mando institucional, SGd-01 dirige guardia y TC puede asumir interinidad profesional formal; si TC libre/no apto, no se declara cubierto: candidato alternativo cualificado o carencia, SEG-07. Si TC ejerce interinidad, suspende/reasigna tareas propias, no duplica 8h. En noche, fin de semana o ausencia SG, guardia continúa con SEG-02–05 y sus responsabilidades delegadas; trámites diferibles esperan, urgentes escalan directamente por canal legítimo; no despertar ayudante por rutina. ING-07 apoya a jefe divisional en interfaz y coordinación agregada, no contabilizar sus tres como apoyo interno. No nuevo secretario de guardia, responsable de holodeck, almacenero GDO, técnico ING, vigilante de puerta ni jefe de brig adicional.

### Alternativas y carga ilustrativa

| Variante | Nuevos SG | Evaluación |
|---|---:|---|
| A0 | 0 | Brixon absorbe planificación, calidad, formación, medios, agenda y continuidad de jefatura; SGd-01 no puede ser adjunto y guardia a la vez. |
| A1 | 1 TC | Facilita interinidad profesional, pero acumula preparación/medios/agenda con dirección. |
| A2 | 2–3 | Separar TC y preparación; combinar medios/agenda en una plaza (3) o absorber ambas en TC/T (2). Factible si carga real baja, pero confluyen competencias y ventanas. |
| A3 | 4 | Recomendada: responsabilidad profesional, preparación, medios y agenda diferenciados. |
| A4 | 5+ | Solo si datos acreditan demanda persistente, custodia dedicada o preparación que no pueda compartirse; no predimensionar reserva. |

Fixture semanal hipotético de trabajo neto: TC 27h (planificación/seguimiento 12, revisión e informes 8, reuniones/inspecciones 7); T 29h (programación 12, mentoría/evidencia 10, coordinación recursos 7); TJ medios 25h (conciliación 10, solicitudes/seguimiento 9, disponibilidad/inspecciones 6); TJ agenda 24h (agenda/solicitudes 10, documentación 9, coordinación 5). Total 105h netas supuestas. Capacidad individual ilustrativa 425min×5/60=35h25min/semana tras 20+35min/día coordinación/pausa; tres ≈106h15min agregadas pero medios+agenda 49h>35h25, déficit 13h35 de rol combinado, salvo redistribución real, automatización y ventanas compatibles; cuatro ≈141h40 agregadas, margen 36h40 no fungible. Si TC interino toda una semana, 27h propias pasan a aplazar/reasignar por autoridad; no garantía de respaldo. +30% T=37h42 >35h25 por 2h17; revisar agenda, no convocar libre. A3 hipótesis a validar, no carga medida ni obligación de cuatro escritorios simultáneos.

## 5. Programa funcional de instalaciones

**Un complejo departamental de Seguridad como propuesta de agrupación funcional**, no centro nuevo por rama. Dirección, coordinación y atención administrativa pueden compartir recursos de oficina compatibles; separar funciones que requieren privacidad, custodia o condiciones técnicas diferentes. No fijar cubierta, planta, dimensiones, accesos físicos, distribución de elementos sensibles, capacidad real ni detalles de seguridad operativa. Confirmar con propietario/arquitectura antes de construir. Programa expresa necesidades de ocupación concurrente y calidad de servicio, no puestos fijos ni modelos físicos aprobados.

| Dependencia funcional | Uso y relación de servicio | Capacidad de diseño a verificar / representación |
|---|---|---|
| Despacho Brixon | Decisiones, reuniones privadas, entrevistas de personal y mando; agenda, privacidad | 1 jefe y visitantes autorizados; reutilizar lenguaje y módulos de despacho/ready room adaptados sin duplicar despacho Capitán. J/A |
| Área apoyo jefatura | TC, preparación, medios y agenda, reuniones y trabajo compartido | Cuatro perfiles, 0–4 programados según agenda, espacios compartibles con privacidad; no cuatro despachos obligatorios. A/L |
| Centro de coordinación Seguridad | SGd-01/02/03 y responsables/seguimiento SEG-03/04/05; atención y comunicaciones de guardia | Hasta 9 funciones de coordinación simultáneas (3+2+2+2), no nueve consolas físicas obligatorias ni todos inmóviles. Una instalación compartida con privacidad/roles, verificar ergonomía y canales. J prioritario |
| Área investigación/expedientes | SG 4–6 investigadores A/B y personal de seguimiento compatible | 6 investigadores programados máximo por franja, no todos simultáneamente en oficina; acceso de caso, no segundo centro de mando. A/J |
| Sala(s) atención/entrevista | Atención a personas y declaraciones, privacidad, accesibilidad | Función separada de zona pública y custodia, número por demanda simultánea y derechos; no diseño coercitivo. J/A |
| Brig / custodia temporal | SEG-04, cuidado y continuidad de responsabilidad, asistencia clínica y entrega | Dos parejas por guardia ratificadas, **no** número de celdas/detenidos derivado de ellas. Capacidad, condiciones, permisos, supervisión/cuidado y recepción real a validar con Medicina/S12/S18/LEG; si no apta, declarar no disponible. J |
| Depósito evidencias | Custodia jurídica de objetos vinculados al expediente SEG-04, acceso restringido por legitimidad | Objetos únicos S15, responsabilidad de custodio autorizado, sin acceso general de medios, propiedad/custodia separadas. A/L; representación cuando caso lo requiere |
| Armería / recursos restringidos | Custodia y disponibilidad autorizada por dominio Seguridad/Táctica conforme futuro reparto | Tipo security_armory existente; no inventario, armas, cantidades, ubicación, especificaciones o distribución. No fijar autoridad final de Táctica ni guardia dedicada. A/L |
| Almacén medios de servicio/preparación | Medios asignados, devoluciones, inspección de disponibilidad, entrega/solicitud GDO/ING | Capacidad a partir de inventario y demanda, sin duplicar almacenes generales o técnicos; áreas compartibles solo si compatibles. A/L |
| Espacio preparación/descanso guardia | Agenda, vestuario, descanso, briefing y recuperación | Reutilizar salas de reunión, servicios comunes, comedor/camarotes y espacios compartidos; no barracón propio, no inmovilidad. A/L |
| Formación | Holocubierta, sala compartida o entorno autorizado de evaluación | Reserva real S14 y agenda, instructor/participantes disponibles, medios aptos. No holocubierta exclusiva por defecto. J/A cuando S14 disponible |

J=jugable prioritario propuesto, A=accesible después, L=lógico, sujeto a integración con plan existente; no cambiar categoría ya aprobada de otras salas. J significa necesidad de interacción, no obliga a modelar todo de inmediato. Dependencia L puede tener capacidad y eventos lógicos solo si autorizados por estado de nave. Centro Táctico de Control inventariado pertenece a referencia a contrastar con Táctica; no apropiarlo ni duplicar puente. Centro de coordinación no añade mando de nave, despacho no es nuevo puente, sala entrevista no es tribunal. No definir cantidades de puertas, detalles de encierro, dispositivos ni rutas de intervención. Priorizar reutilización de geometría modular y mobiliario compatible, áreas comunes y holocubierta; adaptar copias y comprobar licencias/materiales/escala, colisiones y rendimiento cuando se autorice UE. Programa separado de plano y activos; fichas de espacio finales requerirán identidad, función, capacidad, estado y permisos Core/S12/S18.

## 6. Medios, vestuario e inventario

| Familia funcional | Fuente y responsable | Requisito y límite |
|---|---|---|
| Uniforme ordinario y distintivos | Política vestuario S05, biblioteca MetaHuman aprobada por propietario | Reglamentario mostaza #BF952F, negro #242424; rango/insignias/comunicador coherentes. Aplicar variantes ya aprobadas según personaje; no crear uniforme Marine ni imponer mono naranja. |
| Protección por actividad | Capacidad/equipo real, ING/GDO y Medicina según contexto | Solo medio apto y autorizado para condiciones y tarea; no afirmar prenda protectora por apariencia, ni definir equipo operativo/armas; stock y compatibilidad pendientes. |
| Comunicaciones y terminales | S02/computadora, Comunicaciones, S18 y familia security | Canal y acceso autorizados, mensajes con fuente y recepción, privacidad y continuidad; no acceso universal por terminal, ni consola de mando nueva. |
| Asistencia y cuidado | Medicina/GDO, medios disponibles | Necesidades y aptitud verificadas, no tratamiento ni capacidad clínica por uniforme. |
| Medios de trabajo/registro | Log, F11, S22, S15 | Referencias y permisos, integridad de caso, no duplicar expediente o copia universal de datos. |
| Recursos restringidos | Custodio legítimo y política de acceso, futuro Táctica | Solo categoría conceptual, autorización y estado de recurso; sin selección, especificación, cantidad, manejo o procedimiento de armas. |
| Recursos entrenamiento | S14, medios compartidos, instructor | Disponibilidad, reserva y separación simulación/campaña; no adquisición automática ni contenido operativo real. |

Ciclo conceptual de medio: solicitud autorizada → comprobar categoría/configuración/stock/condición/capacidad → reserva real → entrega/aceptación y estado de actor/objeto → uso permitido → devolución/conciliación → mantenimiento/retirada/reposición por dominio. Reutilizar inventory state (owner_entity_id, resource_entries, quantity/availability/condition/location/source, reservations) y objeto persistente cuando individualizado; no crear segunda base ni ID paralelo. Stock general y reposición GDO-05, mantenimiento y certificación ING-05, custodia evidencia SEG-04, acceso S18, estado real Core. Oficial medios prepara y verifica información disponible, informa carencias, no muta por texto ni emite permiso por cargo. Guardia responsable mantiene entrega/recepción legítima de recursos de su servicio fuera de SG según permisos; no cobertura administrativa nocturna inventada. No cambiar objeto, propiedad o ubicación sin acción autoritativa; inventario no aparece por replicación si faltan capacidad/recursos; no contar recurso reservado libre. Si medio dañado, ausente, no autorizado o no apto, declarar limitación, alternativa legítima y solicitud; no materializar sustituto ni obligar actuación imposible.

Vestuario por función: Brixon, SG, guardia y patrullas ordinarias reglamentario mostaza; accesos, investigación y custodia igualmente; respuesta especializada según actividad y protección autorizada, sin fijar nueva prenda ni confundir uniforme Defiant/Marines. Cambios por preparación real y agenda, no instantáneos en tránsito. QA futuro UE: equipar/retirar/re-equipar, anclajes PIP/comunicador, máscaras y tonos, cuerpos/LOD, colisión/cloth cuando proceda, persistencia y rendimiento; activos no inspeccionados en MSI. No tocar política global salvo referencia de este expediente.

## 7. Mapa de tareas NPC

| Función | Trabajo autónomo ordinario | Límite/entrega |
|---|---|---|
| Brixon | Dirección, reuniones, inspecciones, valoración preparación, informes y vida privada; sucesión legítima | No cada guardia ni resolver caso propio; LEG/S22/F04 |
| TC apoyo | Preparar plan, revisar capacidad y prioridades, proponer cobertura, reuniones, interinidad si formal | No doble rol ni autoridad de nave por cargo |
| T preparación | Programar formación, contrastar licencias/evidencias, reservar recursos/instructores, revisar déficit | Mentor y participante ocupan agenda; no credencial automática |
| TJ medios | Conciliar disponibilidad, preparar solicitudes, seguimiento entrega/avería, revisar estado | GDO/ING/custodio conservan competencias |
| TJ agenda | Gestionar solicitudes/citas, preparar documentos autorizados, seguimiento, comunicaciones | No bloquear atención urgente por ausencia ni divulgar expedientes |
| SGd-01/02/03 y ramas | Guardia y atención ya aprobadas, relevo, preparación y registro pertinente | No duplicar puestos, formación o apoyo en guardia |
| Investigadores SG | Investigación autorizada, revisión y entrega, formación compatible | No reserva automática de intervención, Gamma especializado pendiente |
| Equipos SEG-05 | Preparación, asistencia y recuperación según SEG-05 | No patrulla ordinaria permanente ni simulación de emergencia por llenar agenda |

Ejemplo: falta medio de protección apto; oficial medios recibe estado autorizado y eleva solicitud GDO/ING; responsable guardia replanifica según capacidad real, Brixon prioriza dentro de competencia. Si hay tarea crítica incompatible, no simular equipo listo. Formación: TJ propone seis participantes, T comprueba mentor, disponibilidad S14, autoridad y agenda; si cuatro están de guardia sin relevo, no confirmar curso; conservar pendientes y reprogramar. Si Brixon en mando institucional, TC formalmente interino si procede, agenda registra transición; SGd-01 mantiene guardia. No interacción obliga presencia del jugador; Core conserva tiempos/actores/estado, HOST/UE materializan por relevancia. S22 un expediente y derechos; ningún apoyo crea sanción/permiso por lectura. S06 relaciones, F11 evaluación y afinidad separadas.

## 8. Censo y cierre

| Concepto | Ratificado SEG-05 | SEG-06 propuesto |
|---|---:|---:|
| Brixon agenda | 1 | 1 |
| R SEG-02–05 | 342 | 342 |
| SG investigación SEG-04 | 12 | 12 |
| SG apoyo SEG-06 | 0 | 4 |
| **Seguridad** | **355** | **359** |
| C/TC/T/TJ/A | 1/6/30/156/162 | 1/7/31/158/162 |
| **Unión parcial** | **908** | **912** |

912=48 puente+342 ING fuera+145 GDO fuera+18 reserva Mando+1 Brixon+162 SEG-02+48 SEG-03+60 SEG-04+84 SEG-05+4 SEG-06. No duplicar seis TÁCTICA, prestados, ING-07, PED, reservas, Riker/Data, actores o interinos. 57 R/guardia intactos; A/B 61–63 con investigación y 0–2 apoyo según calendario de referencia, Gamma57, Brixon aparte. 4×30×8=960h SG/42 días; 60336+960=61296h nominales Seguridad sin Brixon, no disponibilidad efectiva. [Anexo](./SEG-06_ANEXO_AGENDA_CAPACIDAD_Y_ACEPTACION.md). 912 propuesta, no plantilla final; **908 ratificados hasta dictamen**.

Pendientes: ratificación SEG-06, cobertura real por rol y relevos, bajas, vacaciones, mentoría/tiempos, investigación especializada nocturna, capacidad de brig y necesidades clínicas, infraestructura/ubicación/recursos, permisos y medios reales, integración S14/S18/S22/F11/Core/HOST/UE y QA. SEG-07 auditoría integral no iniciada, no predimensionar reservas ni certificar suficiencia. SEG-08 posterior. Sin Codex, MSI, implementación, cambios contratos/workflows, #274/#320/#321, CoreRPG ni fusión.
