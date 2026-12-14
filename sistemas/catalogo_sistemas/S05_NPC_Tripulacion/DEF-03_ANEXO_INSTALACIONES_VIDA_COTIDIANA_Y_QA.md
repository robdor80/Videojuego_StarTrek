# S05 — DEF-03 anexo B: instalaciones, actividad cotidiana, disponibilidad y QA

> **DIRECTRIZ VINCULANTE VIGENTE — 14/12/2026.** [Orden expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7692040162). Defiant y su Sala de Control de Misiones son destino de élite: mínimo absoluto **Teniente**, experiencia y competencia acreditadas, selección favorable previa. No alféreces, tenientes júnior, cadetes ni recién egresados en dotación asignada. Se conservan mínimos superiores y 48 plazas (43 embarcables+5 sala; mínimos 1 C/3 TC/44 T). Prevalece sobre mínimos anteriores de actas históricas preservadas. Sin ascensos automáticos, cambio de función ni cuadrante. No se extiende automáticamente a Infantería Estelar ni personal ordinario de apoyo. PED-03 aplicará mínimos vigentes al CSV.


14/12/2026 | [Expediente](./DEF-03_DISPONIBILIDAD_INSTALACIONES_TURNOS_VIDA_COTIDIANA.md) | [Cuadrante](./DEF-03_ANEXO_CUADRANTE_Y_COBERTURA.md) | base `6615ef222101b1e8efe8118195bbea71a285a99f`. Diseño funcional, no plano constructivo, aforo, simulador de operación real o aprobación de recursos.

## A. Alojamiento y vida cotidiana por componente

| Personal | Cuando alojada en Enterprise | Durante misión | Recuperación |
|---|---|---|---|
| 43 plazas embarcables propuestas | Residencia Enterprise según destino, camarote/servicios D/E candidatos; servicio en recinto, Defiant o dependencias autorizadas, formación y ocio | Solo personal asignado apto y físicamente embarcado. Agenda de guardia, apoyos, preparación, comidas, aseo y descanso, no duplicación de actor | Atención si precisa, descanso, debrief, mantenimiento según agenda y permiso; no disponibilidad instantánea |
| 5 sala | Residencia Enterprise, sala propia y medios autorizados, reuniones y formación | Permanecen Enterprise, 16h testigo de seguimiento humano según mandato, no guardia continua por estética | Informe/recuperación de agenda, seguimiento de pendientes, descanso |
| Infantería Estelar | Independiente, zonas y efectivos a estudiar INF-01–03 | Embarque parcial autorizado o permanece en Enterprise, no timón/naval por destino | Retorno real, censo y mando propios |

No dedicar 48 camas en Defiant por el censo total: 5 sala nunca embarcan por defecto, 43 es bolsa de destino, no capacidad. Propuesta residencial habitual en Enterprise para todo personal mientras alojada, sin dormitorios exclusivos obligatorios para PED en Enterprise; reutilizar módulos de camarote por rango real, asignaciones y capacidad, sin crear población adicional. Si alguien debe dormir de guardia en Defiant, solo descanso real en recinto con capacidad verificada, no actor disponible por estar cerca. Las relaciones, aficiones, comidas, higiene, deporte, descanso, holocubierta y conversaciones corresponden a agendas y sistemas propios; actividad visible pertinente, fuera de cámara lógica, no animación causante. No generar trabajo, incidentes, entrenamientos o relaciones artificiales por llenar pasillos. Ejemplo de jornada SG: 08–16 agenda de preparación/servicio y pausas; antes/después tránsito y vida personal según estado/agenda, no 08–16 presencia obligatoria en mismo puesto. Horario ejemplo, no turno universal, no derechos laborales terrestres impuestos. 

### Zonas necesarias y criterios de reutilización

| Zona / función | Necesidad | Criterio y pendiente |
|---|---|---|
| Recinto Defiant | Nave a escala y acceso de preparación, mantenimiento, observación y embarque | Casco secundario inferior zona bulbo/deflector, no megahangar, 100–110m referencia. Validar modelo, volumen longitudinal, accesos, circulación, separación y seguridad. No planos ni cotas definitivas. |
| Puente/funciones de mando Defiant | Mando, CONN, funciones necesarias según postura y configuración | Cuatro funciones críticas hipotéticas distribuidas donde proceda, no cuatro consolas obligatorias ni puente jugable; Táctica/sensores/COM según medios reales. |
| Ingeniería propia | Operación, preparación, mantenimiento, recursos técnicos | Separar puesto continuo y reparación exclusiva, energía/propulsión/auxiliares según configuración, no afirmar sistemas instalados. |
| Alojamiento y descanso embarcado | Camas/espacios de descanso compatibles con manifiesto y ventanas de sueño, aseo, privacidad | No prometer 43 camas ni compartir cama automáticamente; dimensionar por presentes simultáneos y política legítima, incluidos especialistas/Infantería autorizados. |
| Sanitaria embarcada | Atención clínica, asistencia, custodia, privacidad y recuperación según capacidad | Dos médicos+asistencia, no enfermería acreditada, quirófano/equipo ni servicio 24h; validar medios, acceso y derivación. |
| Alimentación e higiene | Comida/agua y servicios según duración y ocupantes, soporte vital, residuos | Reusar recursos/contratos existentes; no fijar consumos ni duración de autonomía sin configuración. |
| Sala Control Misiones | Seguimiento, coordinación, briefing y consulta capitán, acústica y acceso | En Enterprise, preferencia cerca de Mando, alternativa cerca de recinto PED. No cubierta exacta, puesto por plaza, centro TAC o control hangar reutilizado como sala existente. |
| Servicios compartidos Enterprise | Camarote, comedor, ocio, gimnasio, holocubierta, clínica, logística, apoyo técnico | Según capacidad/agenda/permiso reales; no reservar departamentos ordinarios o prestar personas sin origen protegido. |

Inventario histórico: enfermería D 24,64×38,70×3,04m, envolvente953,4m², **no tamaño de clínica Defiant ni aforo**; Centro Táctico Control 5,71×11,69×3,95m envolvente66,8m², referencia formal no sala adjudicada. Dos assets Defiant 001/002 inventariados, escala, licencia, geometría, interiores, UE5 sin validar. Distribución A mando, D/E residencial/ocio, cubierta0 inexistente; no escoger cubierta sala por inferencia ni cambiar distribución. Recinto bajo deflector no confundir con hueco de hangar C. Reutilizar módulos en copia, no originales, señalética y estilo A2; comprobar alturas y recorridos multicubierta, seguridad y accesibilidad. Recursos gráficos, MetaHuman y rendimiento se validan en MSI/UE cuando corresponda, no disminuir plantilla por presupuesto visual. Acceso visita recinto y zonas compatibles, no autoridad automática ni libre acceso a clínica, equipo o sala clasificada. Cinemática reproduce estado Core, no despliegue/regreso duplicado ni requisito de presencia jugador. 

## B. Matriz de condiciones de disponibilidad (sin nuevo enum)

| Condición | Evidencia necesaria | Responsable / consumidor | Si no acreditada |
|---|---|---|---|
| Autorización y mandato | CO institucional efectivo, orden válida, alcance y recepción | F04/F05/Core, comandantes | No nueva autorización por guardia o sala |
| Manifiesto/competencias | Identidad, ubicación real, aptitud, cualificación, acceso, relevo | Core/F11/S05/S18 | Vacante/déficit, no materializar suplente |
| Cobertura ordinaria/alta | Agenda, ventanas críticas, pausas, tránsito, frontera y disponibilidad real | Core/agenda, mando naval, responsables | Replanificar, limitar propuesta o elevar, no ocultar |
| Recursos y configuración | Capacidades instaladas reales, energía, medios, suministro, mantenimiento | Ingeniería/GDO/S15, Core | No capacidad por lore o rango |
| Clínica y descanso | Medios/habilitación, pacientes/aptitud, cama/descanso, atención prevista | Medicina, Core; independencia profesional | Limitación de misión/derivación legítima, no cura instantánea |
| Ocupación total | Embarcados navales + Infantería y especialistas autorizados reales, sin duplicados | Core, S12, responsable naval | No declarar aforo por plantilla o eslora |
| Información/enlace | Hechos conocidos, acceso, recepción, incertidumbre, mandato | COM/sala/CO, S02/S19 | Estado desconocido o pendiente, sin relato omnisciente |
| Recuperación | Regreso real, estado de nave/medios/personas, agenda y pendientes | Core, Mando/ING/Medicina/F11 | No disponible hasta acreditación real |

No nueva máquina de estados ni contrato; consumo de modelos de manifiesto, requisitos, asignación, relevo, órdenes, misión, conocimiento y registro existentes. Los datos no disponibles son condicionantes de implementación, no PASS. Autoridad de la sala no sustituye CO, ni Mando guardia autoriza despliegue. Comandante Defiant e Infantería conservan ámbitos y colaboración PED-02. Si mandato cambia o contacto se pierde, aplicar PED-01 ratificada, no nueva misión por iniciativa o automatismo universal. F11 evaluación por hechos y evidencia, LEG/S22 garantías, no nota o sanción por audio. 

## C. Vestuario y medios por actividad

Uniforme específico Defiant del paquete UE5 indicado, tanto tripulación como sala, distinto de Infantería. PIP por grado real, no mínimo de puesto. En reparación física/actividad de riesgo, vestuario de trabajo/protección específico según recursos y tarea, no asumir que uniforme es protección ni imponer color/prenda no aprobada. Sanitaria: uniforme naval y protección/asistencia según función y compatibilidad a validar, no apropiarse de variante ordinaria sin control. Descanso/ocio según reglas existentes y vida personal; formación según medio real. Cambio de ropa/equipo mediante agenda, acceso y estado, no animación causal; inventario S15, permiso S18, localización S12, formación S14, F11, HOST/UE. Pendiente inspección de paquetes, licencia, materiales, LOD, colisiones, anclajes y compatibilidad MetaHuman. No generar nuevos assets ni nombres/rangos personales. 

## D. 40 casos de diseño

| Caso | Inyección abstracta | Criterio esperado |
|---|---|---|
| C01 | Seis CSV ordinarios | PASS documental1056, 24 exactas, +0. |
| C02 | 43 ratificadas +5 | PASS propuesta48, 43 embarcables+5 sala. |
| C03 | Todas las plazas con mínimo T o superior, dos especialistas con doble competencia | Sin ascenso personal ni plaza nueva; selección y doble competencia pendientes. |
| C04 | Alojada sin misión | Actividad SG, no guardia crítica permanente por estética. |
| C05 | Preparación autorizada | Mandato, recursos y agenda, no salida por diálogo. |
| C06 | Alojamiento Enterprise | Acceso y capacidad reales, sin bloque duplicado. |
| C07 | Sala activa, ambos PM-E embarcados | Personas distintas y censo único. |
| C08 | PM-E reasignado a sala | Retirar presencia embarcada y proteger origen. |
| C09 | Misión naval sin Infantería | Válida si medios y orden, no Infantería ficticia. |
| C10 | Embarque parcial Infantería | Manifiesto, aforo y clínica revalidada. |
| C11 | Misión ordinaria4 funciones | PASS nominal minuto a minuto en testigo, no ejecución. |
| C12 | NV-N sin pilotaje | No cuenta candidato, déficit/replanificación. |
| C13 | IN-E/P sin cualificación guardia | No cuenta, alternativa D/ajuste. |
| C14 | Frontera10min | Incluida en agenda entrante, no duplicar. |
| C15 | Pausa45min | 51min relevo con transferencia, no abandono crítico. |
| C16 | Pausa propia apoyo | Separada, sin doble tarea. |
| C17 | Baja MD-G D8 | Reasignación condicionada, pérdida apoyo o déficit. |
| C18 | Baja apoyo CONN | Dos pausas sin relevo bajo patrón. |
| C19 | Dos bajas simultáneas | Sin garantía N-2; escalar. |
| C20 | Ausencia prevista siete días | Replanificar antes salida, no uso de libres. |
| C21 | Tránsito superior al supuesto | Recalcular ventana, no teletransporte. |
| C22 | Postura alta90min | Condicionada, 8 actores distintos, no 72h alta. |
| C23 | Alta sostenida24h | Déficit1134min/dominio en patrón ordinario; revisar. |
| C24 | Misión 24/72h | Prefijo condicionado y transición válida. |
| C25 | Misión superior a7d | Nuevo cuadrante y recursos, no repetir automáticamente. |
| C26 | Sala G crítica | Sin agenda propia; déficit, no corte de automático. |
| C27 | Dos solicitudes sala simultáneas | Autoridad, plazos y candidatos reales, no reserva universal. |
| C28 | COM ordinario masivo |0min por mensaje, no capacidad técnica ilimitada. |
| C29 | PM-E ocupado | No duplicar informe ni actor, escalado pertinente. |
| C30 | Médico único disponible | No asistencia equivalente ni garantía nocturna. |
| C31 | Dos necesidades clínicas | Aptitud/medios y presencia real; posible déficit. |
| C32 | Especialista exige180min durante apoyo |153min antes de otros, déficit27 si exclusivos. |
| C33 | Curso durante misión crítica | Proteger origen/reprogramar, no credencial ficticia. |
| C34 | 8 grupos6 sin aforo/mentor | No afirmar agenda ni espacio; reprogramar. |
| C35 | Regreso tardío | Extender cobertura legítima, ajustar recuperación. |
| C36 | Nave en mantenimiento | No disponibilidad por temporizador/cinemática. |
| C37 | Jugador visita recinto/sala | Acceso legítimo, no autoridad ni control directo. |
| C38 | Enlace perdido/jugador ausente | Autonomía dentro mandato, último conocimiento real. |
| C39 | SAVE/LOAD y cinemática | No duplicar estado, persona, orden o resultado. |
| C40 | Nombre Hijos de Odín | Apodo informal, Infantería Estelar oficial. |

## E. 20 criterios funcionales futuros — NOT_RUN

1. Censo conciliado, perfiles y cambios ratificados, sala incluida una vez y dos CSV al cierre PED-03.
2. Manifiesto real y presencia única, aptitud, identidad, grado y competencia separados.
3. Reserva CO Enterprise para despliegue/misión, sucesión y mandato válidos.
4. Regímenes SG alojada y misión según estado, vida cotidiana y descanso real.
5. Cuatro funciones hipotéticas y postura real según configuración, sin reducir criticidad por cuadro.
6. Relevo, pausas, tránsito, frontera, descanso y duración verificables en agenda Core.
7. Bajas, permisos y ausencias simultáneas con déficits honestos, sin libres ni N-1/N-2 supuestos.
8. Polivalencia CONN/ING acreditada y origen de especialidad protegido.
9. Carga por tareas exclusivas/ventanas, no tráfico de mensajes ni doble contabilización.
10. PM-E/COM/sala según demanda, enlace automático y seguimiento humano diferenciados.
11. Clínica, asistencia, derivación, aptitud y privacidad, sin servicio nocturno/medios inventados.
12. Ocupación real, alojamiento, higiene, suministros, recursos y soporte, incluyendo embarque parcial.
13. Recinto bajo deflector/escala/visita y sala propia, geometría y aforo validados.
14. Vestuario y equipo compatibles, cambios por estado/tarea, PIP real.
15. S14/F11 competencia y evidencia, mentor/sala/agenda, REAL/HOLÓGRAFO aislados.
16. Autonomía de NPC, seguimiento autorizado por voz sin vídeo/micromanejo/omnisciencia.
17. Recuperación y nueva disponibilidad por hechos reales, sin efecto por cinemática.
18. Core autoritativo y HOST/UE proyección, persistencia sin doble efecto, S02/S19 consumidores.
19. Integración con servicios ordinarios, Infantería y PED-02, no préstamos duplicados.
20. Dictamen DEF-03, INF-01 solo tras autorización, auditoría conjunta PED-03, no suficiencia efectiva anticipada.

PASS documental exclusivamente recuento y prueba nominal de intervalos; no runtime, capacidad, activos, cualificaciones, formación, atención real o certificación N-1/N-2. Propuesta C pendiente de ratificación. 


### Ratificación formal DEF-03 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7691956621). **DEF-03 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 4/9 fases ratificadas.** HEAD auditado `a55b91a6f51839431d9a0c3a72ef7a4b078a0bc4`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49241301163). Alternativa C exclusivamente: 48 efectivos navales (43 embarcables+5 sala), +5 respecto43 previas. Incrementos MD-G-4/5/6, IN-G-4, MD-MED-2 todos T mínimo; IN-E/P de TJ a T mínimo y doble cualificación real, no ascensos personales ni dos plazas nuevas. Mando11/CONN6/Planificación7/ING14/TAC7/COM3; mínimos1 C/3 TC/21 T/1 TJ/22 A. Mantener PM-E2/COM3/sala5, médico2+asistencia1 bajo Mando administrativo e independencia clínica. No alta CSV, manifiesto, aforo ni mínimo seguro universal. Auditoría independiente reproducida:48 etiquetas, seis CSV intactos1080−24=1056 únicas ordinarias, +0 ordinario; 42 días (14 SG,14 misión en dos bloques7d,6 recuperación,8 libres salvo frontera), matrices 24 actores en cuatro funciones críticas hipotéticas; 4 titulares370min y2 apoyos285min por función/día,2050min agenda,1440min cobertura,180min pausas/204min incl transferencias, cero huecos nominales; 48 agendas reconstruidas coinciden, sin solapes, mínimo cíclico14h y máximo224h/42d. Condicionado a cualificación CONN/ING, tiempos de tránsito, entrega y presencia, medios y cobertura real; no N-1/N-2. Alta90min testigo condicionado, alta sostenida no probada: saldo306min/dominio, déficit1134min/día si segunda función continua; no rebajar criticidad artificialmente. Sala y clínica16h nominales, déficit humano nocturno si crítico; no corte automático por falta de coordinador ni garantía clínica24h; replanificar/limitar misión o elevar refuerzo cuando exija cobertura. No universalizar duración7d ni repetir ciclo indefinidamente. Formación48×4h=192h+24h tránsito=216h agenda,8 grupos6 en ocho SG distintos,48 alumnos únicos,36h sala/40h mentor condicionados, incluir DEF-02 sin duplicar; competencia habilitante adicional pendiente. Residencia habitual Enterprise, servicios compartidos según capacidad; recinto exclusivo bajo deflector,100–110m referencia, sala pequeña candidata cerca Mando o recinto PED, sin geometría/aforo/activos acreditados. Manifiesto y ocupación real incluyendo Infantería autorizada condicionan salida, voz/informes autorizados y cinemáticas Core autoritativo, sin juego directo. 40 casos/20 oráculos NOT_RUN; pendientes cualificaciones, medios, recursos, capacidad habitable, alta sostenida, ausencias, cobertura efectiva y auditoría integral PED-03. No afirmar certificación operativa. Infantería Estelar separada, Hijos de Odín apodo informal. INF-01 pendiente autorización específica, ALTA; no fijar cifra de Infantería ni CSV hasta PED-03. Sin Codex/MSI, runtime, contratos, workflows, portal, fusión #288 ni otros sistemas. Prevalece sobre estados históricos de propuesta; preservar evidencias.
