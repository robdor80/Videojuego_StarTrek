# S05 — Cargo institucional no rotatorio: CONSEJERO DEL CAPITÁN

**Fecha:** 11/12/2026. **Estado:** **APROBADO EN DISEÑO** por Control Maestro General tras revisión de 11/12/2026. Redefinición del propietario ratificada como asesor personal, no consejero clínico. **No implementado**.  
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Valhalla, Galaxy Refit A2).  
**Precedencia:** sustituye el borrador anterior centrado en consejería psicológica. No elimina servicios sanitarios ni generaliza esta redefinición a otras naves, épocas o cargos de Flota.  
**Base:** [dotación del puente](./DOTACION_PUENTE_Y_CRITICIDAD.md), [agenda y Servicio General](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [autoridad y relevo](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md), [autoridad del capitán](../../gameplay/chain_of_command/captain_operational_decision_authority_contract_v0.1.json) y [expediente profesional F11](../../gameplay/careers/starfleet_service/professional_evidence_model.json).

## 1. Identidad, requisitos y dotación

CONSEJERO DEL CAPITÁN es un asesor personal de confianza del capitán titular, no un terapeuta de la tripulación ni un segundo Primer Oficial. Referencia creativa: Kenny O'Donnell, interpretado por Kevin Costner en *Trece días*, como interlocutor próximo, leal, independiente y capaz de expresar desacuerdo al máximo responsable. Es inspiración funcional, no reproducción de instituciones históricas.

| Concepto | Criterio definitivo aprobado en diseño |
|---|---|
| Existencia | Opcional; puede permanecer vacante indefinidamente |
| Rango mínimo | Comandante (`commander`) |
| División | Cualquiera de las tres: Mando, Operaciones o Ciencias |
| Uniforme | El de su división y rango efectivos |
| Perfil | Experiencia, criterio profesional, personalidad y confianza personal |
| Nombramiento y cese | Libre designación y cese por el capitán titular, dentro de sus facultades y reglas de destino |
| Dependencia | Directa del capitán |
| Agenda | Individual, no rotación 3×3 |
| Dotación | Fuera de las ocho estaciones y 48 oficiales rotatorios |
| Criticidad | No requiere cobertura permanente ni sustituto obligatorio |

Se aprueba **como máximo un consejero personal titular simultáneo para el capitán de Valhalla**, o ninguno; puede dejarse vacante indefinidamente. Esto no limita que el capitán consulte a otras personas, entre ellas especialistas y Primer Oficial. Se reutilizan [rangos](../../../mundo/lore/federation/starfleet/ranks/officer_ranks.json), [divisiones](../../../mundo/lore/federation/starfleet/departments/divisions_and_departments.json) y [cargos](../../../mundo/lore/federation/starfleet/positions/positions.json). El identificador global existente `counselor` figura en el catálogo de cargos de Flota **solo con el nombre genérico «Consejero»**: ese registro **no acredita por sí mismo la existencia de otro cargo médico, clínico o psicológico**, ni define atribuciones sanitarias. Para Valhalla ya está aprobado el cargo institucional específico **Consejero del Capitán**. Antes de implementarlo habrá que decidir cómo expresar esta especialización en los datos (reutilización del identificador genérico con contexto o identificación técnica específica), **sin duplicar cargos por suposiciones ni sobrescribir semánticas usadas por otros proyectos**. No se crea ahora un ID nuevo, un segundo consejero, ni se presuponen competencias clínicas o de mando.

## 2. Naturaleza personal y opcional

El capitán decide si desea este cargo y a quién nombra entre oficiales elegibles. Puede no disponer nunca de consejero, mantenerlo vacante durante años, elegir a un compañero de carrera, nombrar a una persona que haya ganado su confianza durante misiones o cesarla cuando ya no desee contar con ella.

El nombramiento debe ser válido, registrar persona, emisor, alcance y vigencia; no crea rango, cualificaciones, traslado ni disponibilidad. Si el candidato está destinado a otra nave o comprometido en una función incompatible, se tramita el destino/asignación legítimos antes de hacerlo efectivo. La confianza no sustituye requisitos profesionales, ni obliga a la persona a sentir amistad, afecto o lealtad.

El rango mínimo de comandante se justifica por madurez profesional, reconocimiento institucional y capacidad de interlocución con oficiales superiores y jefaturas. No se fija un umbral de años, puntos de experiencia o amistad. El historial profesional real y las relaciones existentes sirven de contexto para decidir.

## 3. Diferencia entre capitán, primer oficial y consejero

| Cargo | Competencia |
|---|---|
| CAPITÁN | Dirección y decisión final dentro de autoridad legítima; responde de sus consecuencias |
| PRIMER OFICIAL | Dirección ejecutiva, coordinación departamental y sucesión conforme a sus atribuciones |
| CONSEJERO | Asesoramiento personal e independiente; facultades consultivas y, si se conceden, delegaciones concretas |
| MANDO de guardia | Dirección operativa efectiva del puente en cada momento |

El consejero no es un segundo Primer Oficial, no ocupa OPS ni MANDO por presencia o rango, no se sitúa por encima del Primer Oficial en la cadena de mando y no entra automáticamente en la sucesión. Puede reunirse con el capitán o asistir al puente cuando proceda, sin transferencia de mando ni nueva plaza rotatoria. Cualquier otro cargo, mando o función simultánea requiere nombramiento/habilitación propios, compatibilidad de agenda y reglas de relevo; no se presume compatibilidad.

## 4. Responsabilidades profesionales

| Área | Función consultiva |
|---|---|
| Estrategia | Valorar decisiones, alternativas y consecuencias |
| Diplomacia | Aconsejar sobre negociaciones y relaciones |
| Táctica | Aportar perspectiva adicional sobre conflictos, sin sustituir especialistas |
| Personal | Asesorar sobre nombramientos, destinos, liderazgo y organización |
| Ética | Advertir sobre dilemas y consecuencias morales |
| Política e instituciones | Valorar repercusiones para la Flota y la Federación |
| Liderazgo | Evaluar decisiones del capitán desde una perspectiva independiente |
| Relaciones | Ayudar a comprender situaciones personales y profesionales a partir de información legítima |
| Confianza | Actuar como interlocutor privado del capitán, escuchar y plantear cuestiones difíciles |

Puede asesorar sobre cualquier materia solicitada; amplitud temática no implica competencia técnica universal. Cuando una cuestión exceda su formación, debe poder reconocer incertidumbre, consultar especialistas autorizados o abstenerse de una conclusión. No sustituye a Medicina, Ingeniería, Ciencia, Táctica, Seguridad ni a sus responsables.

## 5. Autoridad y límites

Distinguir tres fuentes de autoridad:

- **Jerárquica:** las facultades que correspondan a su rango y situación conforme a reglas de Flota; tener más galones no concede titularidad ni control sobre servicios ajenos.
- **Institucional consultiva:** acceso directo al capitán y posibilidad de solicitar informes, recabar opiniones y convocar reuniones de asesoramiento dentro del ámbito autorizado del nombramiento. No es una autorización general de acceso a expedientes, ni para ordenar trabajos fuera de competencia o desviar recursos.
- **Delegada:** facultades específicas conferidas por el capitán competente para una tarea o misión, verificadas con identidad, ámbito, vigencia, límites y posibles revocaciones.

No puede apropiarse del puente, contradecir operativamente órdenes legítimas del Primer Oficial, emitir órdenes en nombre del capitán sin autorización, vetar decisiones, ascender/destituir personal ni modificar políticas por iniciativa propia. No se atribuye autoridad clínica, diplomática, técnica, disciplinaria o de seguridad por el mero nombramiento. Una discrepancia expresada no equivale a revocación ni desobediencia operativa. Ante orden ilícita o peligro se aplican los cauces legítimos ya existentes, no una excepción creada para el consejero.

Cualquier delegación que implique ejercicio real de mando exige además los requisitos del puesto y el procedimiento de relevo efectivo ya aprobado. No se crea un motor nuevo de autoridad; CoreRPG verifica la autorización y los límites.

## 6. Capacidad de discrepar y conducta autónoma

El consejero no debe comportarse como un NPC complaciente ni como una voz infalible. Su aportación es poder expresar desacuerdo razonado, advertir riesgos, confrontar argumentos y proponer alternativas, incluso sin petición previa cuando considere relevante solicitar una conversación.

Reutilizar personalidad, inteligencia, conocimientos, experiencia, valores, asertividad, lealtad, integridad, confianza y relaciones reales del personaje en la medida en que existan en CoreRPG y los contratos de INV-10/S06. Estos son factores de comportamiento, no una lista de atributos técnicos nuevos ni una fórmula de puntuación. La confianza facilita sinceridad, no garantiza acuerdo; lealtad no equivale a obediencia intelectual. Puede equivocarse, callar, tener sesgos, cambiar de opinión o discrepar en intensidad/forma según su personalidad, contexto y conocimiento.

No imponer una oposición artificial a cada decisión del capitán, una respuesta positiva constante ni una recomendación óptima conocida por el motor. Los consejos solo utilizan información que el personaje conoce o puede consultar legítimamente. La IA, si interviene, expresa consejo dentro del conocimiento autorizado, no inventa hechos, vínculos o autoridad.

## 7. Ejemplo de jugabilidad

El capitán jugador considera adoptar una decisión arriesgada. El consejero solicita hablar en privado:

> —Capitán, sabes que cuentas con mi lealtad, pero creo que estás cometiendo un error. No tenemos suficiente información y estás poniendo en peligro a la tripulación. Si decides continuar, respetaré tu decisión legítima, pero necesitaba decírtelo.

El jugador puede escuchar, discutir, pedir evidencias/alternativas, aceptar o rechazar el consejo. Una recomendación no ejecuta por sí misma una decisión. El capitán conserva sus facultades legítimas y responde de los resultados; CoreRPG resuelve efectos y consecuencias. La relación puede mejorar, deteriorarse o mantenerse según hechos, personalidad y experiencias, sin cambio obligatorio por discrepar o por tener razón. El mismo principio rige para un capitán NPC.

## 8. Nombramiento, carrera y confianza persistente

Ejemplo: el jugador conoce a un oficial durante su carrera, comparte destinos y misiones, desarrolla confianza, y años después puede nombrarlo consejero cuando ambos cumplan las condiciones respectivas. Se conserva la identidad y el historial de ese NPC: no crear un acompañante nuevo, inventar amistad retroactiva ni forzar una promoción para hacerlo elegible.

F11 aporta rango, destinos, cualificaciones y evidencias de experiencia; S06 y CoreRPG conservan relaciones y experiencias relevantes; INV-10 orienta comportamiento y personalidad. No duplicar memorias ni inventar un indicador de amistad mínimo. La elección corresponde al capitán, dentro de requisitos y disponibilidad; un capitán NPC podrá valorar candidatos reales mediante sus decisiones autorizadas, sin nombramientos automáticos por una puntuación oculta. La confianza puede cambiar con el tiempo, sin activar un cese automático.

## 9. Agenda y vida cotidiana

Agenda propia: reuniones privadas, preparación de informes, estudio, asistencia a reuniones o al puente cuando proceda, comidas, descanso, ocio y relaciones personales. Puede proponer una reunión, atender una consulta o acompañar al capitán cuando sea pertinente y autorizado. No permanece permanentemente en el puente ni sigue al jugador como acompañante obligatorio. No ocupa una de las seis rotaciones, no se finge disponibilidad permanente, ni se cancela sistemáticamente su vida personal.

Si está ausente, enfermo o de permiso, no hay sustitución obligatoria; el capitán mantiene la capacidad de consultar a Primer Oficial y otros especialistas. Si tiene simultáneamente otra asignación válida, esta mantiene sus reglas de cobertura por separado.

## 10. Cese y continuidad

El capitán puede cesar al consejero en su cargo personal conforme a las facultades y normas de destino de la Flota. Registrar cese y revocación de permisos derivados del cargo; no borrar identidad, historial, rango ni relaciones. El cese no implica automáticamente sanción, degradación, expulsión, desaparición, ruptura de amistad ni reasignación específica. La nueva situación profesional depende de destinos válidos y reglas existentes.

**Cambio de capitán titular:** el mandato personal del consejero **no se transfiere automáticamente al sucesor**. Al producirse el relevo institucional, deberán quedar claros el cese o la ratificación/renovación expresa por el nuevo capitán, con los permisos derivados debidamente actualizados. Mientras no exista nombramiento válido del sucesor, no se ejercen atribuciones propias de su consejero personal. Esto no expulsa del servicio al oficial ni cancela sus otros nombramientos; la agenda, destino y situación administrativa se resuelven por las reglas normales de personal. Un cambio de oficial MANDO de guardia **no** altera el vínculo del consejero con el capitán titular.

## 11. Separación de asistencia psicológica, privacidad y conocimiento

Esta definición sustituye el modelo de consejero psicológico de Troi en Valhalla. La asistencia psicológica y sanitaria de la tripulación se conserva dentro del ámbito clínico/profesionales habilitados, cuyo dimensionamiento se estudiará con Enfermería y Medicina. El cargo personal no exige título psicológico, médico ni especie/capacidad empática determinada. Si el individuo tiene habilitación clínica real, sus facultades provienen de ella y de la asignación válida, no de ser consejero.

No se concede acceso a historiales clínicos, conversaciones privadas, pensamientos, expedientes restringidos ni datos clasificados por mera confianza con el capitán. S18 y CoreRPG aplican permisos, finalidad y conocimiento autorizado. Mantener confidencialidad de las consultas según reglas vigentes; no convertir la intimidad en herramienta de espionaje. La autoridad médica sobre aptitud para servicio permanece en su ámbito conforme a [normativa médica](../../../mundo/lore/federation/starfleet/regulations/medical_command_authority.md). El consejero no diagnostica ni destituye al capitán por su consejo. Los deberes legítimos de informar riesgos se conservan.

## 11 bis. Propuesta de conducta autónoma: ¿cuándo decide un capitán NPC tener Consejero?

**Estado de este apartado:** **PROPUESTA DE DISEÑO PARA ANÁLISIS**, aún no ratificada como algoritmo ni implementada. La **facultad** del capitán NPC de nombrar Consejero sí queda aprobada, también para Riker. El mecanismo concreto reutilizará **CoreRPG/S06/INV-10** cuando existan sus contratos funcionales.

El nombramiento **no es una obligación de cubrir vacante**, ni un sorteo porcentual, ni una reacción fija a «tres problemas» o a una estadística de estrés. El capitán puede **nunca** desear un Consejero. La toma de decisión tendrá cuatro fases razonadas:

1. **Situación real y motivación del capitán:** valorar si desea una voz independiente distinta de su Primer Oficial. Puede aumentar la pertinencia ante dilemas estratégicos, controversias diplomáticas, aislamiento en el mando, errores pasados o necesidad de interlocución personal; no implica incapacidad, diagnóstico psicológico ni que «necesite terapia». También puede sentir que su XO y jefaturas proporcionan asesoramiento suficiente.
2. **Personalidad y memoria:** su estilo de mando, autoconfianza, tolerancia a la crítica, propensión a delegar, experiencias previas y relaciones persistentes influyen en **si desea** confiar institucionalmente en alguien, sin parámetros mágicos de «necesidad» ni modificación forzada de su voluntad. La IA no conoce hechos que el NPC no ha podido conocer.
3. **Candidatos reales:** si decide que quiere Consejero, considerar **oficiales reales identificables**, con mínimo comandante, división libre, aptitud, criterio, confianza profesional y disponibilidad. Puede solicitar referencias, conversar o renunciar si nadie es adecuado. No fabricar amistad, ascenso, historia profesional o candidato ideal al surgir una necesidad; F11 y S06 conservan las evidencias y relaciones reales.
4. **Decisión y validación autoritativa:** elegir **no nombrar**, **posponer**, **proponer a un candidato** o **nombrar** a uno que cumpla condiciones y acepte un destino válido. Solo CoreRPG/F04/F11/S18 autorizan, registran y hacen efectivo el nombramiento, los permisos y las consecuencias. Revalorar con motivo significativo, no cada minuto; no generar reuniones ni cambios de Consejero artificiales. Si la confianza evoluciona o desaparece, el capitán también puede conservar, reemplazar o cesar al oficial conforme a normas, sin cese automático por una puntuación.

**Ejemplo de Riker:** durante su etapa como capitán de Valhalla, puede concluir que su historial compartido con **Data** le da el asesoramiento suficiente y dejar la plaza indefinidamente vacante. Años después, una situación política o un antiguo compañero con experiencia pertinente podría convencerlo de nombrar a una persona concreta. También puede mantener la plaza vacante aunque existan candidatos excelentes. **No se fija un Consejero predeterminado para Riker** ni se fuerza una escena de nombramiento por guion.

**Jugador:** si el jugador es capitán titular, decide él mismo si quiere Consejero y a quién nombra; CoreRPG valida los requisitos, **sin elección autónoma del NPC en su lugar**. Cuando el jugador releve a Riker, cualquier Consejero de Riker necesita ratificación explícita del nuevo capitán si se desea conservar el cargo.

**Prohibiciones de diseño:** crear un motor independiente de Consejeros; introducir porcentajes aleatorios o un marcador obligatorio de «necesidad de Consejero»; inferir síntomas de salud o aptitud del capitán; usar relaciones románticas como requisito; conceder nombramientos y autorizaciones mediante texto IA; elegir un candidato no conocido por Riker; ocupar automáticamente puestos rotatorios; invalidar el principio de un solo consejero opcional.

## 12. Integración y petición de dictamen

| Sistema | Competencia |
|---|---|
| CoreRPG | Identidad, nombramiento, autoridad, conocimiento, agenda, decisiones, memoria y consecuencias autoritativas |
| S05 | Definición del cargo, requisitos, tareas, competencias y encaje en organización de la nave |
| S06 | Relaciones personales, confianza e interacciones; respetar estado real |
| INV-10 | Investigación sobre personalidad, conducta autónoma y criterio; no certifica implementación |
| F11 | Rangos, historial profesional, experiencia y destinos |
| F04/F05/S18 | Autoridad, órdenes, delegación, autenticación y permisos |
| HOST / Unreal | Presentación y acceso a interacciones autorizadas |

No crear un sistema independiente de consejeros, un motor de confianza, memoria o mando paralelo. Las funciones psicológicas clínicas no se trasladan al cargo de asesor personal. Mantener sin cambios los ocho puestos y 48 rotatorios, 3×3, política JSON y cadena de sucesión aprobadas. El catálogo global de Flota no se modifica hasta resolver identidad técnica del cargo.

**DICTAMEN DE CONTROL MAESTRO GENERAL — APROBADO EN DISEÑO (11/12/2026):** validada la redefinición del propietario: asesor personal y opcional del capitán, **mínimo comandante**, de **cualquier división**, **libre designación y cese** dentro de atribuciones válidas; **un titular como máximo** y posibilidad de plaza vacante; autoridad consultiva y solo delegada cuando proceda, con acceso directo, lealtad crítica y libertad para discrepar. No ejerce mando automático, no reemplaza al Primer Oficial, no entra en sucesión y no adquiere atribuciones sanitarias/psicológicas. La sucesión de capitán requiere **ratificación/renovación expresa** si se desea conservar el consejero, sin castigar al oficial ni borrar historial. La confianza es contextual, no obliga a NPC a complacencia ni exige umbrales de amistad. **Pendiente técnico no bloqueante:** mapear el identificador genérico `counselor`, que el catálogo **no define como cargo clínico**, al cargo específico de Consejero del Capitán en Valhalla. No existe aquí un segundo puesto médico de consejero acreditado y **no se crea uno** por esta decisión. No se altera el catálogo global ni se inventa un nuevo ID. CoreRPG/F04/F05/F11/S06/S18/INV-10 y permisos/agenda siguen pendientes de integración y pruebas. **Siguiente ficha autorizada: PRIMER OFICIAL**, después CAPITÁN. Ingeniería principal continúa aplazada por prioridad. PR #274 sigue Draft; sin implementación ni Codex.
