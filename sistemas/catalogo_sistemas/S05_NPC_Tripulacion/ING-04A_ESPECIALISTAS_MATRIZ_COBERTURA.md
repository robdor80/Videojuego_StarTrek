# S05 — ING-04A: especialistas técnicos y matriz de cobertura

**Fecha:** 11/12/2026. **Estado:** propuesta para dictamen delegado de Control Maestro General. ING-01–03 cerrados en diseño; 258 plazas ratificadas, 252 fuera del puente. Incremento neto propuesto para especialización de servicio: **+0**, condicionado a comprobaciones de cualificación/carga; I+D dedicada se dimensiona por separado en [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md). No implementado.
**Ámbito:** Enterprise-D modernizada (Valhalla). Aplicar [orden ING-04](./HOJA_RUTA_INGENIERIA_ING01_ING08.md) y [ampliación I+D](./ING-04_ORDEN_AMPLIACION_ID_TECNOLOGICA.md).

## 1. Inventario de plazas únicas (no de cualificaciones certificadas)

| Origen | Plantilla | Disponibilidad nominal en diseño |
|---|---:|---|
| Sala Ingeniería Principal (01–07) | 42 | 7 por guardia; seis turnos, 3×3 |
| Reactor (08–11) | 24 | 4 por guardia; seis turnos, 3×3 |
| Ingeniería del puente | 6 | 1 por guardia; ya dentro de los 48 |
| Jefe de Ingeniería | 1 | Agenda propia, no turno |
| ING-01 tres binomios | 36 | 6 por guardia: 2 A, 2 B, 2 C |
| ING-02 equipos | 108 | 18 equipos de seis; 4–5 equipos programados por franja SG antes de ausencias |
| ING-02 coordinación | 6 | 2 adscritos por franja, 1–2 programados; un coordinador efectivo |
| ING-03 equipos | 32 | 8 equipos de cuatro, 5 Alpha/3 Beta adscritos, mínimo programado 3/2 equipos antes de ausencias; sin Gamma fija |
| ING-03 dirección/planificación | 3 | SG/agenda propia, no cobertura administrativa permanente |
| **TOTAL** | **258** | **252 fuera del puente** |

Fuentes: [puestos](./INGENIERIA_PRINCIPAL_PUESTOS_DE_GUARDIA.md), [ING-01](./ING-01_EQUIPOS_MOVILES_REPARACION.md), [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md), [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md), [jefe](./CARGO_ESPECIAL_JEFE_INGENIERIA.md), [ingeniería del puente](./PUESTO_08_INGENIERIA.md). Los responsables 01, coordinador efectivo ING-02 y responsable ING-03 son pares bajo el jefe. La matriz siguiente reutiliza esas mismas personas; NO sumar filas. Cantidades por familia = puestos adscritos/documentados, no personas ya generadas, habilitadas o disponibles simultáneamente.

## 2. Criterio de especialización

Tres descripciones conceptuales, no niveles de rango ni nuevos IDs: **general** (fundamentos y tareas comunes permitidas); **especializada** (sistema/familia, operación técnica, diagnóstico e intervención dentro de habilitación); **avanzada** (diagnóstico complejo, diseño, validación, asesoría, intervención de riesgo según permisos y medios). Una competencia avanzada no concede jefatura, mando ni autorización universal. Un alférez puede poseer conocimientos profundos pero no asumir un cargo para el que carece de rango/habilitación. Un comandante no domina automáticamente todos los sistemas.

Reusar [currículo ENG](../../gameplay/careers/academy_path/curriculum/branches/engineering/branch_curriculum_v1_0.json), ENG-201 potencia/propulsión, ENG-202 reparación/daños, ENG-203 Ingeniería operacional, ENG-101/102 profundización; [cualificación y mentoría](../../gameplay/careers/post_academy/qualification_and_mentorship_model.json) (teoría, simulación, práctica supervisada, evidencia operativa, evaluación, suspensión/revocación); [F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json), catálogos existentes de rango, puesto y departamento. Son referencias de diseño, no catálogo de habilitaciones específicas ya certificado. No convertir cursos en permisos automáticamente. Se requiere familiarización con clase/configuración, evidencias pertinentes, evaluación y alcance autorizado. No fijar años, XP, títulos ni nuevas claves runtime.

## 3. Matriz de especialistas por sistemas

Clave de disponibilidad: **R** = destino rotatorio de seis turnos, un profesional o binomio de referencia por guardia según fila, antes de ausencias; **D** = equipos ING-02 de emergencia, 18 totales/4–5 programados por franja, composición complementaria, no reserva ordinaria; **M** = equipos ING-03, familias adscritas, SG Alpha/Beta con descansos, no garantía diaria por especialidad. En cada fila el personal indicado puede repetirse en otras filas; todas las competencias están sujetas a verificación. 03 diagnóstico (6 R), Ingeniería puente (6 R) y 01 (6 R) son coordinación/diagnóstico transversal, no 18 especialistas adicionales por sistema.

| Sistema | Puesto y efectivos ya contados; cobertura nominal | Competencia requerida y alcance | Relevo/apoyo y carencia |
|---|---|---|---|
| Núcleo Warp, alimentación materia/antimateria, reacción, dilitio, contención | 06 (6 R), 08–11 (24 R, cuatro/guardia); 09 mínimo teniente, 06 teniente | Reactor, seguridad, telemetría, intervención local específica; 09 avanzada; 06 viabilidad y enlace, no pilotaje | Cruzar 08–11 solo habilitados y sin pérdida crítica; 06/07 posible cobertura técnica del control, no sustitución automática de reactor. A/ING-02 apoyo dentro de competencia. Carencia potencial: trabajos avanzados simultáneos y relevo crítico específico |
| Barquillas, bobinas, campo Warp | 06 (6 R); A ING-01 (12 R, 2/guardia); M energía/propulsión (8, 1 equipo por franja A/B adscrito) | Diagnóstico de campo/propulsión, inspección, límites, reparación de subsistema; distinguir núcleo de barquillas | 07 si habilitado para control y cobertura; apoyo M programado, especialista reactor solo si relevo real. Reparación profunda no garantizada 24/7; posible astillero |
| Impulso y maniobra | 07 (6 R); mismos A (12) y M energía/propulsión (8) | Fusión/impulso/maniobra técnica, diagnóstico, pruebas; CONN conserva vuelo | 06 si habilitado, cobertura del origen; A primera intervención, M trabajos programados. No concurrencia ilimitada Warp/impulso |
| Generación, reservas, auxiliares, EPS | 02 (6 R), 11 (6 R), A (12 R), M energía/propulsión (8); D perfil energía/sistemas (18, 4–5 programados) | Capacidad y distribución global (02), transferencia local (11), diagnóstico/reparación; OPS asigna prioridades | 03 si habilitado para gestión, no concede OPS; apoyo A/M/D según alcance. No contar equipo A disponible en dos daños simultáneos |
| Soporte vital, atmósfera, presión, clima, gravedad, inercia | 04 (6 R), B ING-01 (12 R, 2/guardia), M habitabilidad/estructura (8), D perfil vital/ambiental (18, 4–5 programados) | Diagnóstico técnico, recuperación, pruebas y seguridad; Medicina conserva salud | 05 si habilitado y cobertura; B reparación ordinaria, D emergencia, M programado. Amortiguación avanzada y redundancia específicas pendientes |
| Integridad estructural, casco, compartimentación | 04 (mismos 6 R), B (12), M habitabilidad (8), D estructura/contención (18, 4–5 programados) | Inspección, evaluación de daño, estabilización y reparación compatible; Seguridad evacúa/protege | Cooperación D con B/M; acceso, protección y medios condicionantes; trabajo estructural pesado puede exigir dique |
| Computadora, redes, electrónica, automatización | 05 (6 R), C ING-01 (12 R, 2/guardia), M electrónica/general (8, uno adscrito por franja A/B) | Diagnóstico, infraestructura, redundancia, recuperación, verificación; acceso a datos autorizado aparte | 04 cobertura de supervisión si habilitado; C/M especialistas. Carencia potencial: arquitectura central, software específico, fallo complejo nocturno; no asumir dominio por electrónica general |
| Sensores e instrumentación | 05 (mismos 6 R), C (12), M electrónica (8) | Reparación técnica/calibración conforme a contrato; SENSORES observa, CIENCIA interpreta | Solicitud interconsola y operador para prueba; apoyo especialista de Ciencias solo si cualificado y disponible. No doble cuenta de personal científico; reparación profunda pendiente |
| Comunicaciones y subespacio | 05 (6 R), C (12), M electrónica (8) | Equipos físicos, redes, diagnóstico y reparación, no mensajes/clasificación | Operador COMUNICACIONES para pruebas, cifrado y acceso propios. Especialización subespacial a acreditar |
| Escudos, armamento y defensas | 05 (6 R), C (12), A (12 cuando energía), M electrónica/energía (8+8 ya contados); D energía si daño | Reparación y pruebas técnicas autorizadas, interfaz energía y defensa; TÁCTICA opera y valida funcionalmente | No permiso de empleo de armas. Especialidad avanzada de sistemas defensivos, pruebas y acceso restringido por acreditar; escalado a Táctica y apoyo Flota |
| Transportadores | 05 (6 R), C (12), M auxiliar (4, Alpha adscrito) | Estado técnico, diagnóstico, calibración y validación con operador | No materializar por pertenecer a Ingeniería. C primera respuesta, M planificado; intervención profunda nocturna no acreditada |
| Hangares, lanzaderas y equipos auxiliares | 05 (6 R), A/C (12+12 según tarea), M auxiliar (4 Alpha), M polivalente (4 Alpha) | Infraestructura y equipamiento técnico instalado, interfaces energía/servicios; operación de vuelo/transportes ajena | Coordinación con operador/CONN y Gestión de Operaciones futura; mantenimiento especializado de lanzadera/propulsión y talleres a conciliar, no asumir dotación independiente |
| Turboascensores, replicadores, holocubiertas | 05 (6 R), C (12), B (12 cuando habitabilidad), M electrónica (8), auxiliar/polivalente (4+4 Alpha) | Instalación, diagnóstico y revisión; recursos, accesos, seguridad y limitaciones | C ordinario, M programado; no replicación gratuita ni asumir que simulación modifica realidad. Especialistas profundos compartidos |

D = 18 personas por perfil porque hay uno por cada equipo; todos los 18 equipos tienen jefe, segundo, estructura, energía, vital y apoyo. No duplicar 108 ni 6 coordinadores. M = 8 equipos (2 energía, 2 habitabilidad, 2 electrónica, 1 auxiliar, 1 polivalente), 32 personas; sus tres plazas de dirección/planificación no son otros especialistas disponibles automáticamente. No afirmar que los 4 miembros de un equipo tengan la misma cualificación avanzada. Todas las filas son inventario funcional de diseño a validar con habilitaciones individuales futuras.

## 4. Carencias y tratamiento antes de añadir plazas

| Carencia concreta | Consecuencia | Respuesta propuesta y criterio de escalado |
|---|---|---|
| Ausencia 06/09 o trabajo crítico simultáneo | Riesgo de pérdida de control técnico de propulsión/contención | Formar candidatos cruzados realmente aptos dentro de dotación, asegurar cobertura de origen, usar SG cualificado si existe; en ING-06 comprobar mínimo efectivo. Si no alcanza, plantear plaza neta específica |
| Dos incidencias de la misma familia en la noche | Un binomio no puede acudir a ambas | Asignación por prioridad, apoyo cruzado autorizado, ING-02 solo para emergencia pertinente, posponer no urgente. Medir carga y tiempo; si persistente, justificar refuerzo |
| Fallo profundo de computadora/defensas/transportadores | Supervisión/primera respuesta no equivale a reparar diseño especializado | Formación avanzada de candidatos existentes, familiarización, colaboración con operador y especialista autorizado, ventana SG; no certificar capacidad inmediata ni inventar conocimiento; apoyo Flota si no hay competencia |
| Trabajo pesado de barquilla/casco/hangar | Medios, acceso o nivel de reparación exceden nave | Evaluar repair_requirement y facility; recurrir a astillero/servicio externo, no compensar falta de capacidad con NPC adicionales |
| Equipo M de una sola especialidad en descanso | No hay garantía diaria de especialidad auxiliar/polivalente | Programar según disponibilidad, formación complementaria, apoyo compatible; ING-05/06 revisan medios/reserva |
| Personal comprometido con emergencia/misión | No se puede prestar simultáneamente apoyo o formación | Agenda exclusiva, liberación/reasignación autorizada, proteger 01/ING-02 y registrar trabajo aplazado |

Propuesta +0 de especialistas de servicio **ahora**, no afirmación de suficiencia final. No hay inventario de cualificaciones individuales ni mediciones de carga y geometría. Crear matriz de habilitaciones por identidad/destino real en futura I3; en ING-06 evaluar ausencias, formación y refuerzo, ING-08 reconciliar. Si persiste una carencia crítica, documentar sistema, horario, competencia, trabajo, alternativas y justificación de plaza; ratificación de Control General. No trasladar automáticamente 405 plazas históricas ni fijar techo.

## 5. Forma de trabajo y aceptación futura

Especialistas conservan adscripción orgánica y agenda; solicitan apoyo horizontal por autoridad correspondiente, no rama nueva ni supervisor adicional. El jefe puede ordenar asesoría o mentoría con límites, 01/coordinador/Responsable M conservan sus servicios; no alterar prioridades o competencias ajenas. La colaboración con I+D se programa, no resta cobertura ni concede acceso a secretos. Registrar tareas, evidencias F11 y resultados reales. UD-03.06 I2/I3, HOST/UE para ejecución, no crear motor ni contratos aquí.

Casos de aceptación (no ejecutados): 09 ausente sin relevo válido; demanda simultánea Warp/impulso; fallo avanzado nocturno de transportador; reparación de sensores con operador; mantenimiento de defensa sin permiso de empleo; especialista SG descansando; reparación exige dique; ingeniero de guardia propuesto para investigar pero no liberable; relevo con cualificación insuficiente. Comprobar rechazo, aplazamiento, escalado o cobertura legítima, sin duplicar plazas ni inventar resultados.

**Dictamen solicitado:** validar matriz, +0 provisional de especialización operativa, formación cruzada condicionada y comprobaciones pendientes. Evaluar separadamente [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md) (I+D, +6 propuestos). No abrir ING-05 hasta dictamen de ambos apartados; sin Codex/MSI, runtime, pruebas ni fusión.
