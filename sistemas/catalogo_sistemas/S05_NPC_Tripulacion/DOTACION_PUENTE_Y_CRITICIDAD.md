# S05 — Departamento crítico 1/6: puente principal de la USS Enterprise NCC-1701-D modernizada (Valhalla)

**Decisión del propietario y Control Maestro General — 10/12/2026. Estado: APROBADO DEFINITIVAMENTE EN DISEÑO; NO IMPLEMENTADO.** Sustituye íntegramente las propuestas previas de seis puestos y de ocho con CONN/comunicaciones y Timón separado de PR #274. Se aplica exclusivamente al refit activo Galaxy A2 de esta nave; no recupera ni modifica las nueve estaciones de Galaxy histórica. Contrato específico: [política de puente y guardia](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json).

## Acta de cierre posterior — 11/12/2026

**PUENTE DE VALHALLA CERRADO EN DISEÑO POR ORDEN EXPRESA DEL PROPIETARIO.** Quedan consolidadas las **ocho fichas funcionales** de MANDO, OPS, CONN, TÁCTICA, COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA (puente); **48 profesionales rotatorios, 3×3**, criticidad y cobertura de ausencias, distribución de mando institucional y operativo, anuncios ceremoniales y toma/devolución expresa del puente. Las fórmulas definitivas son **«¡Capitán en el puente!»** y **«¡Primer oficial en el puente!»** solo cuando llegan desde el exterior. El **despacho privado anexo forma parte del área ceremonial**: no hay anuncios al salir/entrar del despacho. El capitán puede trabajar allí **sin tomar la guardia**; si la había tomado, la devuelve al oficial del puente con orden y relevo reales antes de retirarse. Sin salida automática ni mando duplicado.

**Evidencia principal y alcance:** [Acta de cierre del puente](./CIERRE_DISENO_PUENTE_VALHALLA_2026-12-11.md) · [Protocolo de entrada y relevo](./PROTOCOLO_ENTRADA_Y_RELEVO_PUENTE.md) · [Política JSON](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json). **El cierre no implica implementación CoreRPG/Unreal ni aprobación integral de la ficha CAPITÁN ni cierre global de S05**. Continuar con otros departamentos y tareas autorizadas; no reabrir el diseño del puente sin orden expresa.

## 1. Ocho puestos y dotación aprobada

| N.º | Puesto | Responsabilidad principal | Por turno | Seis turnos | Criticidad mínima |
|---:|---|---|---:|---:|---|
| 1 | MANDO | Dirección operativa de la guardia y decisiones | 1 | 6 | Permanente |
| 2 | OPS | Operaciones, coordinación de sistemas y segundo al mando ordinario de la guardia; todos sus titulares deben ser como mínimo tenientes y estar cualificados para OPS y mando temporal (funciones equivalentes a Data en TNG) | 1 | 6 | Permanente |
| 3 | CONN | Pilotaje, navegación, rumbos y maniobras | 1 | 6 | Permanente |
| 4 | TÁCTICA | Armamento, escudos, defensa y coordinación táctica | 1 | 6 | Permanente |
| 5 | COMUNICACIONES | Comunicaciones internas y externas, canales y transmisiones (función inspirada en Uhura) | 1 | 6 | Temporalmente liberable |
| 6 | SENSORES | Detección, vigilancia y seguimiento de contactos | 1 | 6 | Temporalmente liberable |
| 7 | CIENCIA | Investigación, análisis e interpretación científica | 1 | 6 | Temporalmente liberable |
| 8 | INGENIERÍA | Supervisión técnica desde el puente y enlace con Ingeniería principal | 1 | 6 | Temporalmente liberable |
| | **TOTAL** | | **8** | **48** | |

Las ocho plazas se cubren ordinariamente por guardia; cuatro pueden liberarse durante ausencias breves autorizadas. CONN integra pilotaje y navegación, sin consola separada de Timón-Navegación. COMUNICACIONES es un puesto independiente y responsable del servicio ordinario de comunicaciones; ni CONN ni OPS duplican esa responsabilidad. Sensores adquiere y vigila datos; Ciencia los interpreta. No se cuenta dos veces a los profesionales del puente en otros departamentos.

Capitán, primer oficial y consejero/a si existe están fuera de las ocho plazas y los 48 rotatorios, con agenda propia. **Fichas institucionales separadas:** [Consejero del Capitán](./CARGO_ESPECIAL_CONSEJERO.md) **aprobado en diseño** como asesor personal opcional, mínimo comandante de cualquier división, libre designación/cese y capacidad de discrepancia, sin facultades clínicas ni mando automático; [Primer Oficial](./CARGO_ESPECIAL_PRIMER_OFICIAL.md) **aprobado en diseño** (mínimo comandante de Mando, futura designación de Data bajo Riker; traslado a Mando y uniforme granate decididos por propietario, ampliación remitida a ratificación general) y [Capitán](./CARGO_ESPECIAL_CAPITAN.md) **sigue en revisión funcional general**, con decisiones especiales de **Riker capitán por petición de Picard** ya aprobadas: rango de vicealmirante conservado, insignia de **tres pips dorados con marco dorado**, tratamiento «Capitán»/«Vicealmirante» y facultad autónoma de nombrar un Consejero opcional; [PIPs 3D pendientes](./INSIGNIA_VICEALMIRANTE_RIKER.md). El consejero exige ratificación de nuevo capitán si continúa; identificador global `counselor` por conciliar técnicamente. Pueden estar en el puente, y el capitán o primer oficial pueden asumir o devolver el mando conforme a F04/F05, sin crear una novena estación de guardia. La presencia física de un superior no constituye por sí sola transferencia efectiva. **OPS es el segundo al mando habitual de la guardia por requisito obligatorio del puesto:** todos sus titulares tendrán como mínimo rango de teniente y las cualificaciones vigentes de OPS y mando temporal. Nadie podrá ser asignado como titular ordinario de OPS sin cumplir las tres condiciones. El ejercicio temporal de MANDO exige además nombramiento/delegación válida, aptitud y disponibilidad; esto no confiere automáticamente el cargo institucional de segundo oficial de la nave. El oficial al mando dirige operativamente los otros siete puestos.

## 2. Criticidad y autorización contextual

Cobertura efectiva obligatoria en funcionamiento ordinario: **MANDO, OPS, CONN y TÁCTICA**. No se puede rebajar esa criticidad mínima.

Temporalmente liberables: **COMUNICACIONES, SENSORES, CIENCIA e INGENIERÍA**, siempre con autorización y automatización o transferencia válida cuando proceda. El oficial al mando debe valorar la situación antes de autorizar una ausencia o sustitución y puede elevar temporalmente la criticidad de cualquiera de estas estaciones. Una estación elevada a crítica no presta a su oficial si no queda cubierta. No se mantiene una elevación sin necesidad; se revisa al cambiar el contexto.

Ejemplos: negociación o llamada de emergencia (COMUNICACIONES), anomalía peligrosa o contactos de riesgo (SENSORES), análisis científico urgente (CIENCIA), avería grave (INGENIERÍA). Se registra actor autorizado, puesto, motivo y vigencia o condición de revisión. Si surge criticidad mientras un puesto está desocupado, se ordena recuperar cobertura con prioridad; si no es posible se declara carencia real y se adapta la actividad. No se finge ocupación ni automatización inexistente.

La decisión debe funcionar autónomamente para mando NPC y para el jugador autorizado. CoreRPG resolverá y conservará el estado autoritativo, utilizando conocimientos disponibles, órdenes, capacidades y restricciones reales; F04/F05 aportan el contexto específico. HOST/UE representan el resultado. No se introduce otro motor ni una API nueva.

## 3. Formación cruzada aprobada

| Especialidad | Habilitación complementaria de base |
|---|---|
| MANDO | Dirección y coordinación del puente |
| OPS | **Obligatorias para acceder al puesto: cualificación profesional OPS y mando temporal; rango mínimo teniente** |
| CONN | Procedimientos de operaciones |
| TÁCTICA | Seguridad y respuesta a emergencias |
| COMUNICACIONES | CONN |
| SENSORES | COMUNICACIONES; **TÁCTICA para relevo técnico breve solo con habilitación real y permisos autorizados** |
| CIENCIA | OPS y SENSORES |
| INGENIERÍA | OPS, cuando esté habilitado |

Esta tabla define formación, no otorga por sí sola habilitaciones efectivas. Registrar cualificaciones reales por persona, su vigencia, aptitud y autorización. Se conserva la distinción rango, cargo, destino, especialidad y autoridad. La formación complementaria en procedimientos OPS de CONN tampoco autoriza automáticamente a ocupar OPS. La [ficha TÁCTICA 04/08](./PUESTO_04_TACTICA.md) incorpora **SENSORES como primera opción de relevo técnico breve**, aprobada por el propietario y Control Maestro General: solo con habilitación táctica real, permisos aplicables y estación de origen liberable. La formación complementaria por sí sola no acredita competencia ni autorización de fuego. No se asigna a nadie sin cualificación. La antigua secuencia universal Ciencias→Operaciones→Ingeniería→Sensores no se aplica a la configuración definitiva, pues OPS es ahora crítico: la selección depende del puesto concreto, las habilitaciones, criticidad y disponibilidad.

### CONN — Requisitos de acceso al puesto titular (decisión del propietario, 10/12/2026)

Se fija **alférez (`ensign`) como rango mínimo** para ocupar ordinariamente CONN en la Enterprise-D modernizada. Es una plaza de **división Mando** (uniforme de Mando); son admisibles rangos superiores, siempre que exista asignación válida. La **cualificación y habilitación reales de pilotaje/navegación** siguen siendo obligatorias: ni el rango de alférez ni la pertenencia a Mando autorizan por sí solos a pilotar.

Esta plaza está concebida como **destino inicial de aprendizaje profesional**: los oficiales jóvenes de Mando adquieren experiencia real en la operación de una nave, los procedimientos del puente, comunicación de órdenes, trabajo en equipo y responsabilidades progresivas, sin obtener mando operativo automáticamente. Un alférez de Ciencias u Operaciones se especializa inicialmente en su propia rama y **no se asigna como titular ordinario de CONN**. Puede optar a un cambio de destino y división a Mando en otra etapa de su carrera (por ejemplo, siendo teniente), con cualificación de vuelo, autorización y vacante; **ascender de rango por sí solo no cambia de división ni concede CONN**.

**Excepción ya aprobada para suplencias de minutos:** COMUNICACIONES —u otro tripulante con habilitación real de CONN— puede cubrir temporalmente **la consola de pilotaje** aunque pertenezca a otra división, con permiso, aptitud y relevo efectivos, sin convertirse en titular ordinario ni trasladarse de rama. En ausencia prolongada se solicita preferentemente un **sustituto titular cualificado para CONN** a Servicios Generales u otra dotación disponible, respetando la política de bajas. No se rompe la matriz COMUNICACIONES → CONN ni se confunde pilotaje con mando del puente. Las funciones completas del puesto 03/08 están aprobadas en diseño; véase [ficha CONN](./PUESTO_03_CONN.md).

### TÁCTICA — titular y relevo aprobado (10/12/2026)

**Titular ordinario:** rango mínimo **teniente**, división **Operaciones**, cualificaciones/habilitaciones efectivas de **Táctica y Seguridad**. También puede ocupar la plaza el jefe de Seguridad si cumple requisitos y agenda; cargo departamental y estación son distintos. **Suplencia de minutos:** SENSORES será primera opción interna **solo** con formación/habilitación táctica comprobada y si SENSORES puede dejarse temporalmente sin titular sin crear una carencia crítica. Quien solo cubre la consola técnica no es el titular ordinario ni recibe permisos de fuego o mando por ocuparla. Ver [ficha TÁCTICA](./PUESTO_04_TACTICA.md) y contrato de Valhalla. Para bajas prolongadas, sustituir mediante personal cualificado real de Servicios Generales u otra dotación disponible, guardia por guardia.

### COMUNICACIONES — titular, cualificación y cobertura CONN (10/12/2026)

**Titular ordinario:** rango mínimo **alférez**, división **Operaciones**, cualificación profesional de **Comunicaciones**. La formación complementaria en CONN sigue prevista y es recomendable, **pero no se exige a todos los titulares de COMUNICACIONES la habilitación completa de pilotaje** como requisito de acceso al puesto. **Solo quien efectivamente sustituya a CONN debe acreditar habilitación real y vigente de pilotaje/navegación**, aptitud, disponibilidad y autorización. No se presupone que los seis titulares de COMUNICACIONES sean pilotos ni que el respaldo interno exista siempre en cada turno. En ausencia de candidato interno habilitado se busca otro profesional real o Servicio General; nunca se deja CONN sin cobertura crítica. Cuando COMUNICACIONES sea crítica tampoco se abandona sin cobertura efectiva. SENSORES puede cubrir COMUNICACIONES solo con habilitación, autorización y estación de origen liberable, y **no puede cubrir a la vez TÁCTICA y COMUNICACIONES**. Ver [ficha 05](./PUESTO_05_COMUNICACIONES.md) y contrato Valhalla.

### SENSORES — titular, superioridad Valhalla y relevo aprobado (10/12/2026)

**Titular ordinario:** alférez como mínimo, división Ciencias y cualificación profesional efectiva de Sensores. SENSORES obtiene observaciones; CIENCIA interpreta, TÁCTICA evalúa la amenaza, OPS decide recursos y MANDO dirige. Se mantienen F06 y **DEC-0021** para el refit operativo: datos ordinarios observables fiables, correctos, completos e inmediatos sin escaneos artificiales de relleno ni degradación por rango; no se filtra verdad oculta ni se afirma implementación funcional. **Relevo de minutos:** CIENCIA habilitada y liberable es primera opción de cobertura de SENSORES; no se le exige ser titular ordinario ni se presume habilitación automática. Ver [ficha 06](./PUESTO_06_SENSORES.md) y política Valhalla.

### CIENCIA — rango y experiencia acreditada (10/12/2026)

**Titular ordinario del puesto 07/08:** **teniente de Ciencias** como mínimo, cualificación científica vigente, experiencia previa pertinente acreditada y evaluación profesional favorable basada en hechos y registros F11. Pueden valorarse trabajos científicos a bordo, investigación/exploración y experiencia operativa equivalente con responsabilidades demostradas. Una titulación, antigüedad, ascenso o inteligencia por sí solos no sirven. La evaluación comprueba interpretación de evidencias, gestión de riesgos e incertidumbre y comunicación profesional. **Sin mínimos arbitrarios de años/misiones/XP ni carrera obligatoria previa en SENSORES.** La estación conserva criticidad variable y suplencias breves condicionadas. Consultar [ficha CIENCIA §2 bis](./PUESTO_07_CIENCIA.md) y [política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json).

## 4. Ausencias y relevos encadenados

El oficial al mando autoriza ausencias ordinarias, verifica criticidad efectiva y designa relevos válidos. El titular no abandona un puesto crítico hasta que exista cobertura efectiva. Una estación liberable puede quedar desocupada brevemente si las capacidades y circunstancias lo permiten.

- **MANDO:** el titular de OPS, ya cualificado por obligación del puesto, asume mando tras comprobar designación y aptitud, y después de quedar OPS cubierto por CIENCIA habilitada y liberable; si no, INGENIERÍA habilitada y liberable u otro candidato válido. Mantener cobertura durante ambas transferencias. El regreso restablece los puestos habituales.
- **CONN:** COMUNICACIONES habilitado puede asumir el pilotaje. Las comunicaciones quedan atendidas mediante automatización o transferencia autorizada; si es necesario, SENSORES habilitado puede cubrirlas si ello no desatiende una estación crítica.
- **TÁCTICA:** primera opción interna **SENSORES**, solo si posee habilitación táctica real, está disponible, su puesto puede liberarse y tiene competencias suficientes para las funciones tácticas críticas del contexto; en caso contrario, otro oficial habilitado o refuerzo de Servicio General. No obtiene titularidad ordinaria, mando ni autorización de fuego automática; disparar exige habilitación de arma, autoridad válida y reglas de enfrentamiento. Si no puede cubrir realmente las funciones críticas, declarar la carencia y solicitar relevo. TÁCTICA no abandona su puesto para sustituir a otro sin cobertura.
- **Puesto liberable elevado a crítico:** queda fuera de las opciones de cesión sin cobertura; buscar otro candidato válido. Si no hay solución, aplazar una ausencia voluntaria cuando sea razonable; una urgencia o incapacidad obliga a gestionar una carencia real, sin inventar personas.

El relevo y el desplazamiento consumen tiempo; no hay dos asignaciones presenciales incompatibles ni duplicación de NPC. Se transmite información conocida y tareas pendientes. La sustitución no cambia la pertenencia habitual al turno. El Servicio General proporciona refuerzo cualificado y disponible, sin doble conteo ni garantía ficticia de cobertura.

## 4 bis. Dos modalidades de cobertura de ausencias — decisión autoral definitiva (10/12/2026)

**A. Ausencia brevísima o de minutos, con retorno inmediato previsto.** Se resuelve **dentro de los ocho oficiales de la misma guardia** mediante formación cruzada real, criticidad efectiva y relevos autorizados. Ejemplo: MANDO acude al aseo situado junto al puente; OPS ya habilitado pasa a MANDO y CIENCIA habilitada cubre temporalmente la consola técnica OPS. El reemplazo de CIENCIA **no se convierte en segundo al mando**, no asume la titularidad ordinaria de OPS ni la cualificación de mando. Cuando vuelve MANDO, se restituyen de forma ordenada los puestos. Mientras se ocupa MANDO, su ocupante temporal no puede abandonar simultáneamente el puente para una ausencia voluntaria: no se liberan dos puestos críticos sin soluciones reales. El ejemplo de un único aseo ocupado es ilustrativo; no se añade un gestor complejo de aseos o restricciones biológicas artificiales.

**B. Ausencia prolongada, indisposición o imposibilidad de terminar una guardia.** Si MANDO u otro titular debe abandonar el puesto durante el resto de la guardia (por ejemplo, enferma tras 2 de 8 horas y quedan 6), **activar una sustitución formal de duración suficiente, normalmente desde Servicios Generales u otro profesional apto y disponible**. Para MANDO hay dos vías válidas:
1. Llega **un oficial cualificado para MANDO** que asume la plaza hasta el relevo ordinario; OPS continúa en su estación.
2. El titular de **OPS pasa a ejercer MANDO** con relevo autorizado y **un oficial cualificado para OPS llega de refuerzo** para cubrir su consola hasta el relevo ordinario.

Mientras llega el relevo externo puede aplicarse el encadenamiento interno **solo como cobertura transitoria segura** (OPS → MANDO; CIENCIA/INGENIERÍA habilitada → controles OPS). No se mantiene por inercia durante horas una cobertura improvisada que vacíe permanentemente otras estaciones y perjudique su función normal. La baja no altera la adscripción del titular a su turno; se comprueban disponibilidad, aptitud, descanso y cualificación del refuerzo. El Servicio General no es una reserva infinita. Si no hay refuerzo real, se declara la carencia y se escala, sin inventar cobertura.

**C. Baja que alcanza guardias siguientes.** La indisposición se mantiene como **estado persistente de la persona**, no termina automáticamente cuando acaba la guardia en la que apareció. Si el mismo tripulante tiene otra guardia asignada por el 3×3 y sigue enfermo, se tramita **un nuevo relevo cualificado para esa nueva guardia**, preferentemente desde Servicios Generales, conforme a disponibilidad, descanso y aptitud. Puede ser **el mismo sustituto si realmente puede trabajar de nuevo**, u otro distinto; nunca suponer que un único oficial cubrirá guardias consecutivas sin descanso. Si el enfermo no tenía guardia por estar saliente/libre, su baja persiste pero **no se inventa una vacante presencial** para esas horas. La cobertura se replanifica por cada guardia programada mientras dure la baja y cesa con un alta/retorno válido y relevo real, sin regenerar la identidad, alterar la adscripción permanente al Turno 1–6 ni convocar automáticamente a un oficial en descanso.

**Orden ordinario de una baja larga:** buscar primero un **relevo del puesto concreto** (MANDO, OPS, CONN, etc.) en personal cualificado y disponible del Servicio General u otra fuente válida; excepcionalmente, cuando sea mejor operativamente, OPS puede asumir MANDO y el refuerzo cubrir OPS por las horas restantes. La cobertura encadenada entre los ocho puestos es solución de **minutos o puente transitorio**, no dotación de varias guardias.

**Criterio de selección:** duración y retorno previsibles, motivo médico/operativo, criticidad actual, cualificaciones, turnos y recursos reales. No fijar un umbral artificial universal de cinco o diez minutos; si una ausencia inicialmente breve se prolonga, **se reclasifica** y se activa el relevo de larga duración. Una emergencia médica no se retiene artificialmente por falta de relevo: se presta asistencia y se usa la cadena de contingencia. Una sola persona ejerce MANDO efectivo en cada instante, y la cobertura técnica de OPS no concede automáticamente segunda autoridad de guardia.

Estas reglas son específicas de la guardia de Valhalla; **CoreRPG** será el responsable de los mecanismos genéricos de disponibilidad, agenda, sustitución y persistencia cuando se integren. No añaden plazas a los 48 del puente ni alteran el 3×3.

## 5. Guardias y dotación acumulada

Se mantiene íntegramente el [cuadrante 3×3 aprobado](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md): Mañana → Tarde → Noche → Saliente → Libre → Libre; seis turnos estables, tres guardias de ocho horas y relevos coordinados de todos los servicios críticos. No se modifica la tabla temporal ni su interpretación de medianoche.

| Departamento crítico | Personas por guardia | Base de seis turnos | Estado |
|---|---:|---:|---|
| Puente | 8 | 48 | Diseño aprobado definitivamente |
| Ingeniería principal | — | — | Pendiente |
| Seguridad | — | — | Pendiente |
| Enfermería | — | — | Pendiente |
| Ciencias | — | — | Pendiente |
| Control de daños y mantenimiento | — | — | Pendiente |
| Total parcial | 8 | 48 | No es dotación total de nave |

La cifra base no acredita vacaciones, bajas o emergencias simultáneas. Refuerzos y automatismos efectivos pendientes. Los seis servicios críticos y los tres inicialmente localizables mantienen su aprobación previa.

## 6. Autoridad de mando verificada y relevo

**Nuevo criterio institucional aprobado 11/12/2026 — TERCERO AL MANDO:** el **Jefe de Seguridad** (cargo único) es el **Segundo Oficial** institucional de Valhalla por razón de su puesto, **solo con habilitación real de mando, aptitud y disponibilidad**. En la sucesión: capitán/oficial al mando → Primer Oficial → Segundo Oficial (Jefe de Seguridad) → sucesor designado y cualificado. No es el titular de **TÁCTICA 04/08** por definición, ni se suma a las 48 plazas. Si el Jefe de Seguridad no reúne requisitos o está indisponible, la función no se activa para él y se aplica F04 sin improvisar otro nombramiento. OPS continúa siendo segundo **de cada guardia**, nunca tercero institucional por esa función. [Ficha Primer Oficial y regla sucesoria](./CARGO_ESPECIAL_PRIMER_OFICIAL.md) · [Política Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json).

**El rango más alto por sí solo no desplaza al oficial de guardia que ejerce legítimamente MANDO.** Un comandante no primer oficial —con o sin cualificación— solo asume el puente mediante nombramiento, orden o sucesión autorizados, con verificación y relevo efectivos. Un comandante cualificado también puede ser titular ordinario de MANDO sin ostentar el cargo de primer oficial. Capitán y primer oficial pueden asumir mando y asiento cuando ejercen esa atribución; su mera presencia no transfiere automáticamente la guardia.

Una supuesta orden del capitán presentada verbalmente por un visitante **no basta**: verificar origen e identidad en CoreRPG o por comunicación autenticada, vigencia, condiciones y cualificaciones. Si falla la verificación se conserva el mando efectivo, salvo contingencia/sucesión válida y documentada. [Regla transversal aprobada](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md). No añadir nuevo motor de autoridad.

## 7. Contratos y próximos pasos

[Política específica Valhalla](./enterprise_d_valhalla_bridge_watch_policy.v0.1.json), enlazada desde [plantillas de puente](../../gameplay/ship_operations/bridge_templates.json), [modelo de estaciones](../../gameplay/ship_operations/bridge_station_model.json), [contrato de guardias](../../gameplay/duty_system/shipboard_watch_generation_contract_v0.1.json) y [registro de nave individual](../../../mundo/lore/starships/individual_ships/project_valhalla_enterprise_d_v0.1.json). Se preserva la plantilla Galaxy histórica y las referencias F04. El enlace es de diseño, no certifica selección runtime. [F04 autoridad](../../../proyecto/docs/roadmap/master/fases/F04/MANDO_NOMBRAMIENTOS_P03.md), [relevo](../../gameplay/duty_system/watch_handoff_model.json), F05 y F11 se reutilizarán.

CoreRPG: cualificaciones, disponibilidad, sustituciones, decisiones autorizadas, agendas y persistencia genéricas. Star Trek: las ocho estaciones, funciones, formación de Flota, criticidad y reglas particulares. HOST/UE: representación autorizada. No se modifica CoreRPG ni código funcional.

**Seguimiento funcional:** [MANDO 01/08](./PUESTO_01_MANDO.md), [OPS 02/08](./PUESTO_02_OPS.md) y [CONN 03/08](./PUESTO_03_CONN.md) **aprobados en diseño**. [TÁCTICA 04/08](./PUESTO_04_TACTICA.md) **aprobada en diseño**, con relevo técnico de SENSORES condicionado; [COMUNICACIONES 05/08](./PUESTO_05_COMUNICACIONES.md) **aprobada en diseño**, con formación cruzada CONN recomendada pero **no obligatoria para ser titular**; [SENSORES 06/08](./PUESTO_06_SENSORES.md) **aprobado en diseño**, con CIENCIA como relevo técnico breve condicionado; [CIENCIA 07/08](./PUESTO_07_CIENCIA.md) **aprobada en diseño**, con experiencia científica evaluada mediante F11; [INGENIERÍA 08/08](./PUESTO_08_INGENIERIA.md) **aprobada en diseño**: mínimo teniente de Operaciones/Ingeniería, cualificación profesional vigente, experiencia operativa pertinente acreditada y evaluación favorable según F11. **8/8 puestos aprobados en diseño.** La **siguiente prioridad** es revisar los tres cargos institucionales no rotatorios (Consejero/a, Primer Oficial, Capitán) antes de retomar el **estudio y dimensionamiento documental de Ingeniería principal**, que permanece autorizado pero aplazado; implementación funcional aún pendiente. Sin certificación runtime ni pruebas funcionales nuevas.





**Dictamen definitivo 10/12/2026 — COMUNICACIONES:** titular mínimo alférez de Operaciones con cualificación profesional; formación cruzada CONN recomendada, no obligatoria para titulares ordinarios. La habilitación CONN efectiva sí es imprescindible para quien realmente releve CONN. Véase [ficha 05](./PUESTO_05_COMUNICACIONES.md).


**Decisión aprobada 10/12/2026 — SENSORES:** titular mínimo **alférez**, división **Ciencias** y cualificación profesional efectiva; criticidad variable, F06 y DEC-0021 íntegros. Formación cruzada COMUNICACIONES/TÁCTICA solo con habilitación real y permisos autorizados; no se exige nueva cualificación doble universal para ocupar SENSORES. **CIENCIA es la primera opción de relevo técnico breve de SENSORES**, únicamente si está habilitada, disponible y liberable sin desatender otro puesto crítico. No crea titularidad ordinaria ni cambio de rama. La [ficha 06](./PUESTO_06_SENSORES.md) y política JSON quedan aprobadas en diseño. Para bajas prolongadas, personal cualificado real de Servicio General u otra dotación disponible, guardia por guardia.


**Decisión aprobada 10/12/2026 — CIENCIA:** titular ordinario mínimo **teniente de Ciencias**, con cualificación profesional, experiencia científica operativa pertinente **acreditada por evidencias F11 y evaluación profesional favorable**. El requisito responde a madurez de criterio para interpretar y asesorar, **no a criticidad**: CIENCIA continúa temporalmente liberable y mantiene seis plazas rotatorias. No se exigen años, misiones, XP, todos los cursos SCI ni un destino anterior único. La jefatura científica puede ocupar el puesto si cumple requisitos y agenda compatible. Formación cruzada OPS/SENSORES condicionada a habilitación efectiva, sin transmisión de autoridad. Ver [ficha aprobada 07](./PUESTO_07_CIENCIA.md) y contrato JSON actualizado; **diseño, no runtime**.
