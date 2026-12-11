# S05 — ING-04B: investigación, desarrollo e innovación tecnológica a bordo

**Fecha:** 11/12/2026. **Estado:** APROBADO Y CERRADO EN DISEÑO por Control Maestro General delegado (11/12/2026). Concepto I+D, doble autorización, dotación y organización ratificados bajo política vigente de astillero; posible excepción menor reservada al propietario. No implementado.
**Ámbito:** Enterprise-D modernizada (Valhalla). Complementa [ING-04A matriz](./ING-04A_ESPECIALISTAS_MATRIZ_COBERTURA.md) y [orden I+D](./ING-04_ORDEN_AMPLIACION_ID_TECNOLOGICA.md).

## 1. Recuperación obligatoria del trabajo ya realizado

Se ha encontrado un antecedente directamente equivalente; **no crear otro sistema de investigación**:
- [Decisiones de autor LORE-02 D, 22/10/2026](../../../proyecto/docs/decisions/lore_02_d_author_decisions_v0.1.md): ciencia autónoma, accesibilidad, evidencia, legado persistente y arco descubrimiento → validación → evaluación Flota → ingeniería → instalación en astillero → ensayos → adopción gradual.
- [Política de legado](../../../mundo/lore/science/lore02_d_scientific_legacy_policy_v0.1.json): ocho pasos, conocimiento individual, autoría, compatibilidad, prohibición de viaje temporal jugable y transferencia Omega ordinaria. Estado editorial NEEDS_REVIEW, no importación runtime.
- [Plan B06](../../../proyecto/docs/roadmap/procedural_science_technology_discovery_plan_v0.1.md), [estado B06](../../../proyecto/docs/roadmap/procedural_science_technology_discovery_status_v0.1.json) y [contrato de referencia](../../universe/generation/science_technology_discovery_reference_contract_v0.1.json): 18/18 COMPLETE_REFERENCE; 54 pruebas nuevas históricas declaradas en manifiesto, no pruebas ejecutadas en esta entrega; adaptador offline con hechos y recursos sintéticos preaceptados, no scheduler autónomo ni CoreRPG/HOST/UE funcional. ST001–018 cubren actores, permisos, observación, hipótesis, revisión, proyectos, reforma, pruebas, difusión, autoría y LOD.
- [Capacidad tecnológica](../../gameplay/technology/technology_capability_contract.json): época, operador, configuración de plataforma, modificación individual, permisos y estado vivo; ninguna tecnología universal por estar conocida.
- [Dominio científico](../../../mundo/lore/science/scientific_domain_contract.json), [conocimiento por personaje](../../gameplay/knowledge/character_knowledge_state.json), [computación y simulación](../../gameplay/technology/computation_holography_replication_contract.json), [ingeniería](../../gameplay/engineering/engineering_loop.json), [inventario](../../gameplay/logistics/resource_inventory_state.json), [autoridad capitán](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json), F11 y agenda. No inventar API o estados runtime.

ING-04B aporta **consumidor profesional de B06 a bordo**, tareas, equipo, iniciativa, colaboración y decisiones del capitán. B06/LORE conservan reglas de evidencia y reforma. Reutilizar, no sustituir la historia previa.

## 2. Organización: célula dedicada de seis personas (ratificada +6)

| Cargo | Rango mínimo propuesto | Personas | Función y cualificación |
|---|---|---:|---|
| Responsable de I+D tecnológica | Teniente comandante | 1 | Dirección de proyectos, criterio técnico avanzado, liderazgo, evaluación de riesgos, priorización, evidencias F11 y experiencia pertinente; coordina propuestas y responde al jefe |
| Especialista propulsión y energía | Teniente | 1 | Warp/impulso, transferencia, consumo, campo y rendimiento; diseño, modelado y análisis de viabilidad |
| Especialista materiales y estructuras | Teniente | 1 | Materiales, integridad, masa, durabilidad y comportamiento en condiciones de servicio |
| Especialista computación y electrónica | Teniente | 1 | Procesamiento, redes, algoritmos, infraestructura y compatibilidad |
| Especialista sistemas y tecnología aplicada | Teniente | 1 | Interfaces entre sistemas, sensores, transportadores, defensas y aplicaciones; coordinación con expertos/operadores, no competencia universal |
| Especialista prototipos, integración y pruebas | Teniente júnior | 1 | Preparar banco de pruebas, instrumentación, prototipos, reproducibilidad y verificación; no autoaprobar su diseño |
| **Total** | | **6** | |

Todos Operaciones/Ingeniería, Servicio General diurno o agenda propia, sin 3×3 ni obligación de cobertura 24/7. Rangos mínimos, superiores admisibles; especialización avanzada/experiencia acreditada y valoración favorable conforme a función. No imponer títulos o años, ni nuevos IDs. La dirección del proyecto no concede mando de puente, acceso universal o autoridad científica. Suplencia temporal del responsable por especialista teniente con capacidad y delegación acreditadas, si disponible; no promoción automática. Si no hay, el jefe reasigna o aplaza. Proyectos pueden continuar sin simultaneidad de seis; ventanas y descansos explícitos. Jornada de referencia 5×8 = 240 horas-persona/semana nominales si todos programados, incluyendo dirección, preparación, formación, ausencias y coordinación; no 240 horas de experimentos. Sin mínimos arbitrarios de descubrimientos.

**Justificación de +6:** los 258 existentes tienen tareas de operación, emergencias, mantenimiento y dirección ya dimensionadas; reservarlos permanentemente a investigación reduciría capacidad aprobada. Célula pequeña con cinco perfiles complementarios y un responsable aporta continuidad, análisis multidisciplinar y verificación de propuestas; no constituye un laboratorio universal. Alternativa +0 mediante proyectos ocasionales compartidos es válida para ideas puntuales, pero competiría con trabajos esenciales y carecería de continuidad. No se requiere un equipo por tecnología, ni noches fijas, ni un segundo mando institucional; si no hay recursos/proyecto, no inventar descubrimientos para justificar efectivos. El incremento es una hipótesis razonada por la nueva función aprobada, no carga medida. Control General puede optar por menos, más o compartidos justificadamente.

**Encaje aprobado en diseño:** célula de apoyo directo al Jefe de Ingeniería, con responsable de proyectos y dirección de sus seis plazas, no cuarta rama de mando operativo ni autoridad sobre 01/ING-02/ING-03. Las tres ramas ya aprobadas conservan sus competencias. El jefe prioriza trabajos dentro de delegación; Ciencias conserva su jefe y autoridad científica. Colaboración de especialistas de 258 mediante asignación explícita, agenda compatible y cobertura real; no cuentan como plaza nueva. No presupone que los seis puedan ejecutar simultáneamente proyecto, mantenimiento y guardia. No añadir responsable adicional en ING-07 por esta célula sin justificación.

## 3. Origen de proyectos y autonomía

Ciencia: observación y descubrimiento válido, hipótesis, experimentos, revisión. Ingeniería: análisis de tendencias, anomalías, diagnóstico, experiencias, prototipos y optimización. Jugador: participar desde cualquier destino autorizado, aportar datos, hipótesis, propuestas, colaboración y trabajo real; como capitán decidir prioridades/recursos y autorizaciones sin examen de física real. NPC autónomos pueden proponer una investigación o no hacerlo según conocimiento, curiosidad, inteligencia, creatividad, experiencia, personalidad, intereses, oportunidades, competencia, recursos y prioridades. No garantizar innovación por inteligencia alta, rango, amistad o presencia del jugador.

Activación propuesta por eventos pertinentes (hallazgo, informe, nueva evidencia, solicitud, problema repetido, fin de tarea, cambio de medios) y revisión planificada cuando corresponda; no lanzar investigación aleatoria continua de todos los NPC. Valorar alternativas: registrar observación, pedir datos, colaborar, proponer, posponer, rechazar/abandonar. Reusar mecanismos de intención/tareas/agenda y diseño INV-10 (referencia, no runtime); no nuevo motor de motivación ni LLM obligatorio. Propuesta es información, no mutación de estado. Una hipótesis puede ser falsa o incompleta, un investigador puede desconocer hechos reales. CoreRPG conserva verdad y validación, conocimiento del actor filtrado, no omnisciencia.

Sin proyectos activos: revisar resultados e informes reales, estudiar datos, formación, documentación, evaluar propuestas, preparar y calibrar medios justificados. No fabricar trabajos, averías, fenómenos o bonificaciones. Utilizar laboratorios/simuladores y talleres compartidos según disponibilidad; ubicación, capacidades y herramientas a ING-05, Ciencias a su expediente. No prometer laboratorio 3D existente.

## 4. Ciclo de trabajo trazable, compatible con B06

Estados expresados conceptualmente, **no nuevo enum ni sustitución de contrato B06**:

| Paso | Responsable / decisión | Resultado posible |
|---|---|---|
| Observación/propuesta | Actor autorizado, fuente previa, instrumentos válidos, fecha, autoría y evidencia | Idea, hipótesis provisional, falta de datos, rechazo temprano |
| Evaluación de mérito y viabilidad preliminar | I+D con especialistas y Ciencias cuando corresponda; objetivos, alternativas, restricciones, riesgos, coste, compatibilidad | Priorizar, reformular, aplazar o descartar |
| Proyecto autorizado | Jefe de Ingeniería/Ciencias en ámbito; capitán/autoridad competente según impacto y recursos; asignación real de personal, instrumentos, tiempo y materiales | Proyecto en marcha, espera o denegación; no autorización de despliegue |
| Investigación y experimentación | Equipo cualificado, pruebas en simulación/laboratorio autorizado, hipótesis rivales | Evidencia positiva, negativa, parcial, contradictoria o inconclusa; coste real |
| Reproducción y revisión independiente | Investigadores/instrumentos independientes cuando procedimiento lo exija; resolver discrepancias | Validación científica/técnica o nueva iteración, abandono |
| Evaluación Flota y adaptación de Ingeniería | Revisión institucional, seguridad, era, clases y nave concreta; diseño versionado y prototipo autorizado | Diseño viable, condicionado, bloqueado o rechazado |
| Solicitud de instalación | Informe de diseño, evidencias, recursos, ventana, lugar, riesgos, reversión, compatibilidad. **Autorización expresa del Capitán Y Mando de la Flota** | Dos autorizaciones válidas para mismo alcance/versión/nave; espera, rechazo o revisión |
| Obra e integración | Personal e instalación competentes; recursos y tiempo reales; astillero cuando corresponda a regla vigente | Instalado no equivale a operativo; parcial, fallo, suspensión |
| Ensayos y puesta en servicio | Pruebas independientes cuando exigidas, criterios de aceptación, comprobación de restricciones y autorización de activación | Activación individual, degradación, aislamiento o reversión |
| Persistencia y adopción | CoreRPG registra configuración real, efectos, historial, mantenimiento, crédito y conocimiento; Flota decide difusión posterior | Mejora persistente en nave concreta, no desbloqueo universal |

Respetar B06: observaciones previas aceptadas por autoridad, instrumentos válidos, evidencia trazable; en fixture conservador dos corroboraciones positivas con instrumentos/investigadores distintos, no fórmula universal. Evidencia contradictoria utilizable bloquea validación hasta resolver. Ningún experimento genera automáticamente fenómeno, crisis o misión (B07/08/09). B06 offline no demuestra scheduler ni verdad de observaciones; runtime deberá validar. No generar hechos por narración de IA.

**Separación de aprobaciones:** autorización de proyecto, prueba de prototipo, aprobación de diseño y permiso de instalación/activación son distintas. Un capitán puede aprobar investigar sin autorizar instalar. Flota puede rechazar por compatibilidad o seguridad; capitán no sustituye Flota y viceversa. Registrar solicitudes, alcance, evidencia, versión y condiciones, comprobar vigencia y revocación en momento de ejecución. No confundir respuesta recibida por un personaje con aprobación autoritativa. Sin canal válido a Flota, esperar para modificación operativa; no inventar respuesta ni imponer plazos. Un cambio material del diseño exige nueva evaluación de alcance/permisos. Las pruebas sobre sistemas operativos que impliquen modificación también requieren ambas autorizaciones. Pruebas de simulación/laboratorio aislado no son modificaciones operativas, pero requieren permisos según riesgo.

## 5. Conciliación con regla histórica de astillero

La decisión de autor LORE-02 D y B06 **exige instalación en astillero real para reformas tecnológicas**, con pruebas antes de activación. La ampliación actual dice investigar a bordo y aplicar mejoras con doble autorización; no autoriza inequívocamente eliminar ese requisito. Por tanto:
- Investigación, diagnóstico, prototipo, pruebas de laboratorio y diseño **a bordo** si medios y permisos reales.
- Reparación, mantenimiento y configuración ordinaria dentro de capacidades ya instaladas: reglas existentes, no convertir cada ajuste en investigación ni exigir autorización de Flota por tarea rutinaria.
- Nueva mejora tecnológica operativa: doble autorización; **conservar ruta de astillero del diseño previo para instalación**, salvo modificación expresa de esa política. No habilitar ahora atajo de instalación a bordo mediante aprobación, diálogo, software o simulador. Si la mejora requiere dique/astillero por capacidad, se mantiene incluso ante futura autorización de trabajos menores a bordo.
- **Decisión reservada para Control Maestro/propietario:** estudiar si se admite categoría acotada de adaptación menor realizable a bordo, con capacidad certificada, doble autorización y ensayos, sin relajar reformas mayores. Si se desea, conciliar expresamente LORE-02 D/B06 y contratos de referencia antes de implementación. Hasta entonces no declarar esa vía aprobada. La doble autorización es obligatoria para toda mejora operativa, con independencia del lugar.

Este hallazgo evita contradecir decisión previa del propietario o presentar instalación local como ya permitida. No modificar B06/LORE en esta PR; elevar discrepancia concreta.

## 6. Ejemplos jugables, sin prestaciones de balance prefijadas

| Proyecto ilustrativo | Evidencia y colaboración | Posible efecto, no garantizado |
|---|---|---|
| Campo Warp y bobinas | Tendencia detectada por 06/ingeniería; simulación y contraste | Eficiencia o estabilidad, con límites y posibles compromisos |
| EPS | Datos de pérdidas y capacidad; especialistas energía, mantenimiento | Menores pérdidas o mayor fiabilidad, sin energía inventada |
| Material estructural | Ciencias caracteriza material, I+D evalúa resistencia, masa, fatiga y compatibilidad | Durabilidad o masa mejorada, necesidades de fabricación/mantenimiento |
| Sensor de largo alcance | Ciencias formula hipótesis, SENSORES aporta mediciones, I+D adapta procesamiento | Precisión, alcance o discriminación sujeto a consumo, ruido y pruebas |
| Escudos y puntería | I+D modela alternativa, Táctica verifica funcionalidad, OPS evalúa recursos | Mejora posible de eficiencia/precisión; no acceso a armas por investigar |
| Computación y electrónica | Cuello de botella real, diseño de algoritmo/equipo, pruebas | Rendimiento, fiabilidad o coste de procesamiento |
| Transportadores y auxiliares | Operadores y técnicos aportan evidencias, pruebas con seguridad | Fiabilidad, precisión o disponibilidad; no capacidad universal |

Ejemplo de informe al capitán (ficticio): «Hemos reproducido una reducción de pérdidas energéticas en el banco de pruebas, pero aún no sabemos si el comportamiento se mantiene en todas las condiciones Warp. Solicitamos repetir ensayos con la configuración de Valhalla y tiempo del especialista. No recomendamos modificar sistemas operativos todavía». El capitán puede aprobar recursos, pedir nueva evidencia, reducir prioridad o rechazar dentro de su autoridad; el informe no produce mejora. Tras validación, expediente de instalación presenta resultado, incertidumbre, recursos, riesgos, compatibilidad y ruta de obra. La interfaz mostrará información comprensible, no porcentajes mágicos ni obligatoriedad de fórmulas. Si la Flota deniega, conocimiento/prototipo siguen en historia autorizada, no capacidad instalada.

Reconocimiento F11: registrar autores, colaboradores reales, fechas, resultados, informes y evidencias; ascensos, destinos, condecoraciones y nombre honorífico requieren autoridad/procedimiento. Un fracaso honesto puede producir evidencia útil; no premiar automáticamente todo fracaso. Reutilizar legado LORE-02 D: «Sensores Rise» solo ejemplo de futura denominación, no ya existente ni premio automático. El crédito persiste si investigador cambia de nave, asciende o fallece; información accesible solo a quien la conoce y puede consultarla. No transferir mérito al capitán por autorizar un proyecto.

## 7. Efectos, persistencia, recursos y riesgo

Distinguir conocimiento, diseño aprobado, componente fabricado, instalado, probado, activado y estado vivo. La mejora afecta solo a sistemas realmente instalados en nave compatible; resolver por época, operador, configuración, modificación individual, permisos y estado actual según technology_capability_contract. El diseño no crea recursos, no aumenta una banda tecnológica global ni capacidades por diálogo. Componentes, herramientas, energía, tiempo, instalaciones, personas y disponibilidad reales; prototipo no es producción ilimitada. Registrar coste y consumo a través de contratos existentes. Controlar compatibilidad de revisiones, dependencias, restricciones, balance, mantenimiento, rendimiento y efectos secundarios; no imponer bonus acumulativo. Si un ensayo falla, preservar resultado negativo y estado previo si reversión viable; si no, estado degradado, reparación/astillero y consecuencias. Reversión también requiere autorización, recursos y tiempo; no resetear estado por guardar/cargar. Una modificación aprobada pero no instalada/activa no afecta telemetría ni juego.

## 8. Transferencia potencial a CoreRPG: recomendación condicionada

**Sí merece elevarse como propuesta portable**, si Control General ratifica el diseño y CoreRPG confirma necesidad/encaje. No abrir PR/fase ni cambiar código CoreRPG ahora. Ya existen precedentes genéricos consultados en CoreRPG main:
- [ADR-0004 conocimiento/proyecciones](https://github.com/robdor80/CoreRPG/blob/main/docs/adr/0004-observer-knowledge-projections.md), integrado para hechos cerrados y vistas por observador; no soporta por inferencia hipótesis complejas o cualquier atributo científico.
- [ADR-0005 acciones](https://github.com/robdor80/CoreRPG/blob/main/docs/adr/0005-actions-explicit-simulation.md) y persistencia/acciones genéricas existentes como base a verificar para consumidores; no afirmar soporte de proyectos/experimentos.
- [RFC-0001 iniciativa y autoridad](https://github.com/robdor80/CoreRPG/blob/main/docs/proposals/npc-initiative-authority-delegation.md), necesidad multiuniverso justificada, arquitectura/implementación no aprobadas por ese documento.
- [INV-10](https://github.com/robdor80/CoreRPG/blob/main/docs/investigacion/INV-10-personalidad-identidad-conducta.md), [cognición](https://github.com/robdor80/CoreRPG/blob/main/docs/investigacion/INV-10_Cognicion/01_Arquitectura_inteligencia_aprendizaje.md), referencia documental de conducta y aprendizaje. UD-03.04–.06 y ejecución I2/I3 requieren conciliación con roadmap real; no modificar prioridades.

| Genérico candidato | Reutilización y carencia a verificar | Star Trek / consumidor |
|---|---|---|
| Proyecto, actor/equipo, objetivos, tareas y agenda | Identidad, acciones, tiempo, delegación; verificar proyecto persistente y reanudación, exclusividad | Departamentos, cualificaciones, agendas Valhalla |
| Observaciones, hipótesis, evidencia, conocimiento | Proyecciones por observador, acciones y registros; verificar incertidumbre, procedencia y validación independiente sin property bag arbitrario | Fenómenos e instrumental, LORE/B06, ciencia |
| Experimentación, recursos y resultados | Acciones, inventario/consumo, simulación y persistencia; verificar coste, requisitos, variación y resultados reproducibles | Warp/EPS, bancos de pruebas y compatibilidad |
| Autoridades configurables | Reutilizar alcance de órdenes y permisos; comprobar aprobaciones múltiples, revocación y alcance de versión | Capitán + Flota, seguridad, épocas |
| Integración, capacidades, versiones y reversión | Cambios autorizados y persistentes; verificar configuración, instalación/ensayo/activación, rollback no destructivo | Naves, astillero, límites físicos y mantenimiento |
| Autoría, mérito y difusión | Identidad y registro de eventos, conocimiento; verificar contribuciones compartidas y historial | F11, legado de Flota, denominación honorífica |

Ejemplo portable a RPG medieval: herrero descubre tratamiento de metal mediante experimentos; tiene taller, herramientas, materiales y tiempo; prototipo falla o mejora durabilidad, prueba y autoridad del gremio/señor solo si reglas de ese universo lo exigen; cambio se aplica a objeto concreto, no a todas las espadas. Agricultura: ensayos de cultivo y aprendizaje local, sin árbol universal. No trasladar reglas de Flota ni exigir doble autoridad universal. HOST valida sesiones y entrega proyecciones; UE representa acciones, informes y ensayos sin autoridad. Reutilizar B06 como caso de consumidor y pruebas offline, no como motor universal.

Propuesta de fases futuras para evaluar (sin crear IDs ni modificar roadmap): 1 inventario de capacidades CoreRPG y contratos B06, elegir mínimo genérico con dos consumidores; 2 caso vertical determinista con proyecto, costes, evidencia, autorización y persistencia; 3 autonomía/agenda, colaboración y LOD con UD-03.06 I2/I3; 4 integración de configuración/ensayos, revisión y pruebas negativas, HOST/UE cuando corresponda. Coste cualitativo medio-alto por consistencia de estado, permisos, simulación y pruebas; no estimación temporal ni rendimiento inventado. Evitar simulación exhaustiva por NPC: proyectos escasos justificados, eventos y agenda, reevaluación contextual, detalle según relevancia, sin dependencia continua de LLM; mismas consecuencias causales con/sin escena. Medir carga, reproducción, save/load, duplicidad de acciones y determinismo antes de ampliar.

## 9. Casos de aceptación de diseño (no ejecutados)

| Caso | Resultado exigido |
|---|---|
| NPC o jugador inicia proyecto válido | Autoría y evidencia reales; competencia, permiso y agenda; ningún cambio de tecnología por iniciativa |
| Observación sin instrumento, hipótesis contradictoria o falsa | Rechazo/espera/resultado negativo; conservar incertidumbre y procedencia |
| Proyecto sin tiempo, piezas, laboratorio o especialista | Bloqueo, aplazamiento o reasignación autorizada, sin recursos gratis |
| Investigación durante emergencia | Pausar y priorizar servicio, no doble asignación; retomar con estado |
| Prototipo parcialmente útil o perjudicial | Registro, revisión, repetición/abandono, sin bonus garantizado |
| Capitán aprueba y Flota rechaza o no responde | No modificación operativa; conocimiento persiste |
| Flota aprueba y Capitán rechaza | No modificación; no bypass |
| Autorización caducada, revocada o para otra versión/nave | Rechazo hasta alcance válido |
| Trabajo mayor o instalación a bordo no autorizada por política | Ruta de astillero; no atajo |
| Obra completada pero pruebas fallidas | No activación; revertir/aislar si viable, conservar daño y costes |
| Instalación y prueba positiva autorizadas | Activar en nave concreta, persistir configuración, efectos y mantenimiento; otras naves sin mejora |
| Cambio de rango/destino, carga/guardado, jugador ausente | Mantener crédito, proyecto y progreso; no repetir consumo ni conocimiento omnisciente |
| Difusión o nombre honorífico | Procedimiento institucional, conocimiento filtrado, no apropiación de mérito |

## 10. Recuento, dependencias y dictamen

| Concepto | Personas únicas |
|---|---:|
| Base ratificada ING-01–03 y sala/reactor/puente/jefe | 258 |
| Especialización de servicio ING-04A | +0 ratificado |
| I+D dedicada ING-04B | +6 ratificado |
| **Subtotal identificado de Ingeniería** | **264** |
| **Subtotal identificado fuera del puente** | **258** |

Seis ingenieros de puente siguen dentro de 48; no duplicarlos. No plantilla definitiva, no se multiplican seis de I+D por seis turnos. 264 es subtotal aprobado en diseño tras dictamen (258 fuera del puente). No contar colaboradores de Ciencias ni técnicos prestados como nuevas plazas. Dependencias ING-05 medios e instalaciones, ING-06 reserva/carga, ING-07 ayudantes, ING-08 conciliación; expediente Ciencias, B06/LORE-02 D, F11, INV-10, UD, CoreRPG, HOST/UE. Casos no ejecutados ni pruebas runtime, no uso Codex/MSI.

**Petición a Control General:** ratificar o corregir +0 de matriz y +6 célula, rangos, dirección, colaboración, autonomía, ciclo y doble autorización; resolver/elevar la cuestión reservada de adaptación menor a bordo versus ruta de astillero. Proponer transferencia genérica a CoreRPG únicamente tras dictamen e instrucción específica, sin abrir PR ni fase. ING-04 cerrado en diseño bajo política vigente; ING-05 autorizado. Mantener puente 8/48, turnos y tres ramas operativas; sin fusión ni implementación.


### Resolución de Control Maestro — ING-04 (11/12/2026)

**Resolución vigente (11/12/2026): ING-04A/B APROBADOS Y CERRADOS EN DISEÑO por Control Maestro General delegado.** Matriz de 13 familias y +0 especialistas de servicio ratificados provisionalmente, sin certificar suficiencia individual ni cobertura efectiva; comprobaciones ING-06/08. Célula I+D +6 plazas SG/agenda propia ratificada (1 responsable mínimo teniente comandante, 4 tenientes, 1 teniente júnior), apoyo directo al Jefe de Ingeniería sin mando sobre las tres ramas operativas. Subtotal identificado 264 (258 fuera del puente). Investigación autónoma de NPC/jugador, colaboración Ciencias, ciclo de evidencia/prototipo/pruebas, doble autorización Capitán Y Flota, persistencia, autoría y reversión aprobados en diseño. Reutilizar LORE-02 D/B06 (18/18 COMPLETE_REFERENCE, no runtime). **Conservar instalación de reformas tecnológicas en astillero conforme a decisión autoral de 22/10/2026.** La eventual excepción para mejoras menores instalables a bordo queda reservada al propietario, no se presume aprobada y no bloquea ING-05 bajo política vigente. Recomendación favorable de transferencia portable a CoreRPG, condicionada a encargo específico y contraste de arquitectura; no nueva fase ni PR CoreRPG ahora. ING-05 autorizado: concretar medios/talleres, acceso, laboratorios y bancos de pruebas compartidos, capacidades de prototipo y verificación, distinguir instalación en astillero y trabajo a bordo; no inventar activos o certificar geometría. Mantener plantilla y jerarquía, sin runtime, Codex/MSI, pruebas ni fusión.
