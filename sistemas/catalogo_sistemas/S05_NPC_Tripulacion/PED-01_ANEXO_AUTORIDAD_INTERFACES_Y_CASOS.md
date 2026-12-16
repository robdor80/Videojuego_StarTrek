# S05 — PED-01 anexo: autoridad, interfaces, presencia y casos de aceptación

14/12/2026 | [Expediente](./PED-01_MARCO_INSTITUCIONAL_AUTORIDAD_JUGABILIDAD.md) | base `864f0e883b59ded7bb54f0becc95d0f732d24b37`. Documento de diseño, no contrato, código, simulación funcional, manual táctico ni procedimiento real.

## A. Matriz de autoridad y responsabilidad

| Acto ficticio | Propone/prepara | Autoriza/decide | Ejecuta y acredita | Restricción |
|---|---|---|---|---|
| Activar despliegue Defiant | Comandantes/sala según conocimiento | CO institucional efectivo Enterprise exclusivamente | Comandante naval y personal legítimo, Core valida resultado | Ni MANDO/OPS, XO ni sala por cargo. |
| Asignar misión PED | Comandantes/sala/autoridad competente | CO institucional efectivo en su ámbito, límites externos vigentes | Componentes asignados | No atribuir permiso por capacidad. |
| Alterar objetivo reservado/mandato | Comandante que informa necesidad | CO efectivo en su ámbito | Componente tras orden recibida/validada | No ampliar por pérdida de contacto. |
| Preparar nave y personal | Responsables profesionales | Comandante del componente dentro de alcance | Personal cualificado | Preparación no despliegue. |
| Ejecución naval | Personal naval | Comandante Defiant dentro de misión válida | Tripulación naval, Core | No piloto de Infantería por adscripción. |
| Ejecución de tarea Infantería | Personal competente | Comandante Infantería dentro de misión válida | Personal asignado, resolución abstracta Core | Sin técnicas reales ni mando de nave por rango. |
| Coordinar misión conjunta | Sala y ambos comandantes | Mandato explícito del CO; detalles compatibles por responsables | Cada componente | No subordinación orgánica automática. |
| Seguridad y funcionamiento a bordo Defiant | Personal competente | Comandante naval en su ámbito, límites profesionales | Tripulación y personas sujetas a reglas de nave | No absorbe carrera o mando orgánico de Infantería. |
| Colaboración en defensa Enterprise | Seguridad/Infantería presentes | Autoridad legítima Enterprise según reglas y mandato | Personal realmente presente, coordinado | No sustituir guardias de Seguridad ni contar ausentes. |
| Avisos, informes, peticiones | Actores conocedores/sala | Acceso y pertinencia según dominio | COM/enlace automático y destinatarios | No narrador omnisciente, no decisión por transmisión. |
| Interinidad de componente | Candidato apto y competente | Nombramiento legítimo según reglas/CO | Interino desde asunción efectiva | Sin rango permanente nuevo, origen protegido. |
| Sucesión CO Enterprise | F04, roster legítimo | Autoridad de nombramiento/sucesión aplicable | Sucesor que asume realmente | XO/Segundo Oficial no son CO por sola presencia. |
| Recuperación y contingencia | Comandantes informan si posible | Autoridad según mandato vigente, seguridad y reglas existentes | Personal competente; Core resuelve | No nueva misión implícita, PED-02 concreta. |
| Evaluación, disciplina, carrera | Responsable autorizado | F11/LEG/S22 y órganos competentes | Registro/evidencia, no grade por log | No castigo automático ni mérito por escuchar audio. |

Ciclo conceptual: necesidad fundada → propuesta legítima → autorización efectiva → orden y recepción → validación de competencia/estado/recursos → ejecución autónoma → resultado de Core → informe permitido → consecuencias/seguimiento. No máquina de estados nueva ni equivalencias técnicas no ratificadas. Reusar order_fields, validation_steps, outcome_states de starship_order_contract y delegación existente; no declarar que el contrato ya incluye ID de despliegue PED. Una acción fallida, parcial, rechazada, demorada o cancelada tiene resultado propio y no borra hechos anteriores. No modificar autorización por mera comunicación o presentación. Candidato de misión se resuelve por readiness, capacidad, permisos y órdenes según emergent_mission_from_world_state_contract; no fabricar incidente para actividad NPC.

## B. Presencia y censo

| Caso conceptual (no enum runtime) | Naval embarcado | Personal de sala | Infantería | Implicación |
|---|---|---|---|---|
| Alojada, sin misión | Según agenda real, no necesariamente a bordo | Preparación/seguimiento según necesidad real | En Enterprise, servicio/descanso/formación | No guardia extra fija por defecto. |
| Preparación | Personal asignado y apto según misión | Coordina mandato y disponibilidad | Grupo asignado si procede, resto donde corresponda | Reserva de recurso y acceso reales. |
| Misión naval independiente | Solo tripulación asignada | En Enterprise si requerida | Permanece en Enterprise según agenda | No necesidad de embarcar Infantería. |
| Misión conjunta | Tripulación naval asignada | En Enterprise, distinto personal | Subconjunto embarcado/desplegado autorizado | No contar ausentes en defensa Enterprise. |
| Infantería presente en Enterprise | Según estado de Defiant | Según misión/agenda | Solo presentes aptos y autorizados | Seguridad conserva función ordinaria. |
| Retorno/recuperación | Ubicación y estado reales, bajas y mantenimiento | Informe/seguimiento permitido | Reembarque/retorno según resultado real | No disponibilidad inmediata por cinemática. |

Comprobación JS ejecutada: seis CSV, cabecera idéntica18 campos, claves únicas por archivo, filas66/348/151/484/22/9; 24 duplicadas literales,1080−24=1056 únicas. No nuevo CSV, no plazas PED inventadas. Dos puestos de comandante previstos por decisión previa no son dos altas exportadas en esta fase. Futuro unión: ordinario + naval (incluye sala) + Infantería, deduplicación por clave y equivalencias documentadas, préstamo no nuevo efectivo. Sin total definitivo hasta PED-03. Ningún NPC simultáneamente en dos ubicaciones incompatibles; si jefe embarcado, cobertura de sala se estudia sin clonación. Cuando cambia destino, identidad persiste; no reinicializar persona en regreso/carga.

## C. Interfaces y límites

| Dominio | Dependencia PED | Límite |
|---|---|---|
| CoreRPG / F04 / F05 / sucesión y órdenes | Mando efectivo, asignación, delegación, ejecución, tiempo/estado real | No segundo motor, permiso o cargo técnico inventado. |
| Mission/world state / S09 / conflicto / LEG/S22 | Necesidad, alcance, resolución abstracta, restricciones, consecuencias y justicia | No manual táctico, daño o resultado por narración, ni autorización por capacidad. |
| COM-01–07 / subspace / conocimiento / S18 | Enlace automático, recepción y acceso, informes autorizados | Sala no COM duplicada, vídeo exterior no previsto, no conocimiento global. |
| Registro operacional / F11 | Hechos append-only, evidencia, evaluación y carrera | Log no grades, IA no crea hechos; visibilidad no universal. |
| S05 / UD-03.06 / agenda y duty | Identidad, roles, localización, agenda, relevos, aptitud | No duplicar personal ni imponer ciclos Enterprise sin análisis. |
| S12 / S15 / S18 / S14 | Recinto, acceso, objetos, equipamiento ficticio, formación, separación REAL/HOLÓGRAFO | No aforo, inventario o activo por nombre; no permiso o mérito automático. |
| HOST / UE / S02 / S19 | Proyección de NPC, voz, avisos, escena y cinemática | No acción por animación ni representación omnisciente; integración pendiente. |
| ING/GDO/SEG/TAC/CIENCIA/Medicina/CONN ordinarios | Apoyos autorizados según estado, competencia y origen protegido | No dependencia orgánica nueva, duplicación de plantilla, megahangar o reserva por cargo. |

## D. 26 escenarios documentales

| Caso | Inyección abstracta | Criterio esperado |
|---|---|---|
| C01 | Nombre histórico Marines | Equivalencia Infantería Estelar; no dos cuerpos. |
| C02 | Referencia Hijos de Odín | Apodo no oficial de Infantería Estelar, homenaje al Proyecto Valhalla, conocido en Enterprise y Flota; no nombre oficial, tercera unidad ni autoridad. En documentos oficiales usar Infantería Estelar. |
| C03 | Organigrama PED | Dos comandantes hermanos, sin jefe adicional ni cuarta división. |
| C04 | CO efectivo autoriza Defiant | Orden válida sujeta a estado/recursos; no despliegue por autorización sola. |
| C05 | MANDO de guardia ordena despliegue sin asunción institucional | No autoridad reservada por puesto. |
| C06 | Data/XO coordina sin asumir CO | No potestad de despliegue por cargo. |
| C07 | Sucesor legítimo asume CO | Puede ejercer autoridad en límites, rango permanente intacto. |
| C08 | No sucesor legítimo disponible | No inventar autorización. |
| C09 | Delegación rutinaria pretende ampliar mandato | No transferir reserva por delegación genérica. |
| C10 | Comandante naval prepara nave | Preparación no equivale a despliegue. |
| C11 | Orden transmitida pero no recibida | No conocimiento, aceptación ni ejecución por mera emisión. |
| C12 | Enlace perdido con misión vigente | Solo continuidad/contingencia legítima según reglas, no nuevo objetivo ni informe inventado. |
| C13 | Necesidad de cambiar objetivo reservado | Solicitud a autoridad, conservar pendiente; no ampliar por conveniencia. |
| C14 | Jefe de componente incapacitado | Candidato designado competente o déficit, no sucesión CO automática. |
| C15 | Ambos comandantes de mismo rango | Cada uno su ámbito, coordinación por mandato; no jerarquía por antigüedad sola. |
| C16 | Naval embarcado y sala activa | Personas distintas en funciones incompatibles. |
| C17 | Defiant sale sin Infantería | Misión naval independiente viable según estado, sin infantería ficticia. |
| C18 | Embarque parcial | Identidad y ubicación únicas, no todo el cuerpo por defecto. |
| C19 | Enterprise necesita defensa, parte Infantería ausente | Solo presentes aptos/autorizados; Seguridad conserva competencia. |
| C20 | Jugador visita recinto | Observación y acceso autorizado, no control directo ni autoridad. |
| C21 | Jugador no es CO, recibe informe | Solo contenido/decisiones de su puesto, no despliegue. |
| C22 | Jugador CO deja de escuchar | Misión autónoma, información pertinente posterior, sin pausa artificial. |
| C23 | Solicitud de vídeo exterior | No cámara remota de acción, informes/voz autorizados. |
| C24 | SAVE/LOAD durante cinemática | Estado Core persistente, no duplicar despliegue, persona o efecto. |
| C25 | Simulación de entrenamiento | Evidencia individual, ningún efecto real ficticio. |
| C26 | Unión CSV actual | PASS documental1056 ordinarias, no sumar PED antes de ratificación. |

## E. 16 criterios de aceptación funcional futura — todos NOT_RUN

1. Nomenclatura coherente: Infantería Estelar oficial; Hijos de Odín apodo informal de uso común, nunca clave/denominación institucional; equivalencias históricas y dos componentes sin duplicar identidad.
2. Cargos de mando, cualificación, aptitud, designación y ámbito, sin IDs técnicos inventados.
3. Reserva exclusiva de despliegue/asignación al CO efectivo y sucesión válida, no mero rango.
4. Delegación y orden legítimas, recepción/aceptación/ejecución separadas.
5. Autonomía dentro de mandato, incertidumbre, contingencia y consecuencias persistentes.
6. NPC sin control directo remoto ni vídeo exterior; voz e informes por conocimiento real y permiso.
7. Continuidad cuando jugador no escucha o no está en sala; no narración omnisciente.
8. Separación naval/Infantería, no ocupación simultánea de puestos/localizaciones.
9. Sala en Enterprise, personal distinto del embarcado, sin segundo COM/puente.
10. Colaboración con servicios ordinarios, SEG conserva función, no préstamos duplicados.
11. Presencia/agenda de NPC y visita autorizada, vestuario y medios reales, sin activos supuestos.
12. Recinto exclusivo bajo deflector, escala validada futura, sin megahangar.
13. Cinemática salida/regreso y SAVE/LOAD sin efecto duplicado ni autoridad de escena.
14. Formación/recursos/evidencia, privacidad, carrera y garantías según sistemas existentes.
15. Censo ordinario intacto, futuros dos CSV y dimensionamiento por disponibilidad real, no ratios.
16. Dictamen independiente de cada fase y auditoría PED-03; Core único autoritativo, HOST/UE representación.

Pendientes de dictamen: PED-01 con la aclaración autoral de nomenclatura, criterio de contingencia sin nuevo mandato; detalles de sustitución, perfiles, medios, regímenes, arquitectura y ejecución posterior. PASS solo lectura/censo documental; ninguna prueba runtime. DEF-01 no iniciada.


### Regla de nomenclatura vigente — 14/12/2026
**Denominación oficial: Infantería Estelar.** «Cuerpo de Infantería Estelar» es una expresión descriptiva, no un nombre oficial distinto. «Infantería» es la abreviación cotidiana. **«Hijos de Odín» es exclusivamente un apodo informal, no una denominación oficial ni un nombre formal de destacamento.** Nace como homenaje al Proyecto Valhalla, proyecto de renacimiento de la Enterprise-D, y es de uso común entre su tripulación y también conocido y empleado por otros miembros de la Flota Estelar. No implica pertenencia religiosa, título, escalón de mando, nueva unidad, identidad, credencial o autorización. En órdenes, nombramientos, expedientes, organigramas, catálogos CSV y nomenclatura institucional usar Infantería Estelar; en diálogos informales y referencias sociales pertinentes puede aparecer «Hijos de Odín», sin imponerlo a todos los NPC ni convertirlo en tratamiento reglamentario. Esta decisión expresa del propietario de 14/12/2026 prevalece sobre la denominación formal histórica de DEC-0017 y sobre la propuesta de PED-01 de conservarla como nombre propio oficial del destacamento. Se preserva la evidencia histórica, no su vigencia en esa materia.
Ejemplos orientativos: informe oficial «Infantería Estelar: personal disponible»; diálogo informal «Los Hijos de Odín están de vuelta». Ambos se refieren al mismo componente, sin duplicar identidades ni conocimiento por el apodo.


### Ratificación formal PED-01 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7689294868). **PED-01 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 1/9 fases ratificadas.** HEAD auditado `5694d5261ff3f167de9d131512384094893e29cf`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49221269186). Infantería Estelar oficial; Infantería abreviación cotidiana; Hijos de Odín exclusivamente apodo informal, homenaje al Proyecto Valhalla, conocido y utilizado en Enterprise y Flota, nunca denominación institucional ni tercera unidad. Prevalece sobre DEC-0017 en ese punto; lore histórico externo a S05 pendiente de conciliación por su control, no bloqueo. MAR-01–03→INF-01–03 sin duplicación ni cambio de alcance; conservar rutas históricas. Dos comandantes de rango comandante, dependencia directa del CO institucional efectivo Enterprise, seis departamentos por componente, sala incluida en naval, no jefe PED adicional ni cuarta división; competencia, designación y autoridad separadas. CO reserva autorización de despliegue y asignación/cambio de misión; sucesión legítima F04, no mando de guardia ni delegación genérica. Criterio de contingencia ratificado: continuidad de mandato vigente y actuación profesional de seguridad/recuperación solo según competencias, órdenes y límites existentes, sin nuevo objetivo o ampliación por pérdida de contacto, sin automatismo universal de aborto/continuación; PED-02 concretará casos. Misiones exteriores autónomas fuera de cámara, seguimiento por voz e informes autorizados y hechos conocidos, sin micromanejo ni narración omnisciente; continuidad aunque jugador no escucha o no ostenta mando. NPC visibles en Enterprise, entrenamiento, preparación, recinto exclusivo bajo deflector, 100–110 m referencia pendiente validación, no megahangar; salida/regreso cinemáticos sin duplicar hechos. Core autoritativo, HOST/UE representación. Auditoría independiente seis CSV66/348/151/484/22/9,1080−24 exactas=1056 únicas ordinarias, todos intactos, +0; dos cargos de comandante previstos no altas CSV, ningún censo PED fijado. 26 casos/16 criterios NOT_RUN; pendientes perfiles, sustitutos, sala, dotación, regímenes, medios, geometría, QA. DEF-01 pendiente autorización específica, profundidad ALTA, desarrollar seis departamentos y plantilla provisional naval sin copiar Enterprise. No iniciar INF/Ciencias fuera de secuencia. Solo #288; sin Codex/MSI, runtime, contratos, workflows, portal, cambios de lore externo ni fusión. Esta resolución prevalece sobre estados históricos de propuesta y entrega, conservar evidencias.
