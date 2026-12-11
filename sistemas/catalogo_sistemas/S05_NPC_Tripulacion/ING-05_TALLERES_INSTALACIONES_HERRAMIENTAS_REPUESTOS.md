# S05 — ING-05: talleres, instalaciones, herramientas y repuestos

**Fecha:** 11/12/2026. **Estado:** desarrollo documental remitido a revisión de Control Maestro General. Propuesta de capacidades e instalaciones, no plano aprobado, no implementación ni aceptación visual. **Incremento de plantilla propuesto: +0.**
**Ámbito:** USS Enterprise NCC-1701-D modernizada (Valhalla), Galaxy Refit A2. PR #274.
**Base:** [hoja de ruta](./HOJA_RUTA_INGENIERIA_ING01_ING08.md), [ING-01](./ING-01_EQUIPOS_MOVILES_REPARACION.md), [ING-02](./ING-02_CONTROL_DANOS_EMERGENCIAS.md), [ING-03](./ING-03_MANTENIMIENTO_PREVENTIVO_CORRECTIVO.md), [ING-04A](./ING-04A_ESPECIALISTAS_MATRIZ_COBERTURA.md), [ING-04B](./ING-04B_ID_TECNOLOGICA_A_BORDO.md).

## 1. Misión y criterio de dimensionamiento

Proporcionar a los 264 profesionales de Ingeniería ya aprobados lugares de trabajo, herramientas, repuestos, protección, bancos de ensayo y medios de traslado coherentes con sus tareas. Una instalación no es automáticamente una plaza permanente; un puesto de trabajo no equivale a una consola siempre ocupada. Los medios se comparten por agenda, disponibilidad, competencia, seguridad y prioridad. El objetivo es que un NPC o jugador pueda recibir un trabajo, recoger material, llegar al sistema, intervenir, probar y devolver recursos con consecuencias reales, no una animación decorativa.

Concentrar las capacidades especializadas costosas; distribuir los medios de primera intervención donde reducen tiempo y riesgo. Evitar 18 salas para ING-02, ocho talleres exclusivos para ING-03 y un laboratorio por especialidad. No duplicar las instalaciones de Ciencias, almacenes generales ni mantenimiento de otras dependencias. El diseño no presupone capacidad ilimitada de reparación o fabricación; las reformas tecnológicas se instalan en astillero conforme a LORE-02 D/B06, salvo futura decisión expresa del propietario.

## 2. Evidencias arquitectónicas y recursos disponibles

Fuentes verificadas en la rama de PR #274:
- [Distribución interior de la Enterprise-D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), consolidada documentalmente en PR #265. Ocho cubiertas A–H, sin cubierta 0, continuidad megahangar–Ingeniería/reactor, F como antecedente de laboratorios/técnica, G de mantenimiento/almacenes/logística. Ubicación exacta sigue pendiente de aprobación; no trasladar automáticamente estos antecedentes a planos definitivos.
- [Inventario de dimensiones de salas, 05/11/2026](../../../PROYECTO%20VALHALLA/Administrativo/INVENTARIO_MEDIDAS_SALAS_2026-11-05.md): referencias a recursos locales Blender, medidas históricas de envolvente, no área útil. No se han abierto modelos en MSI.
- [Cobertura presencial de Ingeniería Principal](./INGENIERIA_PRINCIPAL_COBERTURA_PRESENCIAL.md) y [Biblia Galaxy Refit A2](../../../proyecto/docs/valhalla/BIBLIA_ESTILOS_GALAXY_REFIT_A2.md). Respetar originales, usar derivados; validar escala, alturas, puertas, colisiones y tránsito.

| Recurso documentado | Medidas históricas de envolvente (m), si constan | Decisión de ING-05 |
|---|---|---|
| Sala Ingeniería Galaxy D | 29,36 × 25,42 × 8,77 | Prioridad jugable, control, coordinación y despacho; no asumir espacio libre para un taller |
| Reactor Warp D | 17,96 × 23,82 × 7,91 | Prioridad jugable; comprobar cuatro niveles previstos: altura histórica no los acredita |
| Megahangar, contorno 132×210 | 140,81 × 210 × 25,00 | Candidato para acceso y apoyo a equipos voluminosos, no hangar terminado |
| Control de hangar | 61,30 × 47,83 × 6,17 provisional excluyendo objeto alejado | Medida no certificada, revisar geometría; no usar como taller |
| Supercomputadora V07 | 47,39 × 54,65 × 9,34 | Candidato de dependencia técnica, variantes no acumulables; aceptación visual pendiente |
| Sala transporte | 21,28 × 10,10 × 3,13 | Sistema a mantener, no almacén/taller por defecto |
| Holodeck Galaxy | 6,08 × 10,76 × 4,90 | Posible simulación autorizada, no banco físico ni recurso ilimitado |
| Corredores/anillos | Referencias en distribución interior | Derivados para rutas técnicas; no acreditar acceso por cubierta sin inspección |

El inventario no acredita un taller central, almacén técnico, banco de pruebas, laboratorio I+D o armario de emergencia completos. Son **capacidades propuestas a diseñar/reutilizar**, no activos existentes verificados. El GLB nx_class_starship_corridor no acredita un laboratorio; no sumar módulos o variantes de supercomputadora. No asignar cotas, superficie útil, metros de tránsito ni geometría ficticia.

## 3. Programa funcional de instalaciones

Clasificación J/A/L de la distribución interior: J = jugable prioritario, A = accesible después, L = lógico con identidad y tránsito. La propuesta J/A/L es de trabajo, no orden de construcción 3D definitiva. Cada capacidad puede ocupar un sector de una dependencia compartida si el uso y seguridad lo permiten.

| Dependencia/capacidad propuesta | Cantidad funcional inicial | Función y usuarios | Representación | Ubicación orientativa, no aprobada |
|---|---|---|---|---|
| Ingeniería Principal, despacho y reactor | Existentes en diseño | 01–11, jefe, enlace, diagnóstico, control y coordinación | J | Continuidad con megahangar; fijar tras geometría |
| Taller central de Ingeniería | 1 | Reparación de componentes desmontables, preparación, diagnóstico, montaje, calibración y pruebas de servicio; ING-01/03, especialistas | J propuesto | Próximo a Ingeniería/servicios G y acceso técnico, sin fijar cubierta |
| Área técnica de preparación y consignación de equipos | 1 compartida, integrable en taller | Recogida, devolución, limpieza, revisión y preparación de instrumental y kits; ING-01/02/03 | J/A | Adyacencia a taller/almacén, salida a rutas técnicas |
| Almacén técnico de Ingeniería | 1 función central | Repuestos de reparación, componentes especializados, herramientas de préstamo y reservas autorizadas; control de accesos e inventario | A/L inicialmente; mostrador jugable si útil | G como antecedente logístico, conexión a taller y abastecimiento |
| Puntos de intervención y armarios técnicos | Distribuidos según sectores y demanda; número pendiente | Herramientas comunes y repuestos de rotación, paneles de mantenimiento; equipos móviles | J en zonas jugables, L resto | Rutas técnicas y sistemas existentes, no uno por consola |
| Depósitos/puntos de preparación de emergencia | Distribuidos por sectores de respuesta; número pendiente | Kits de control de daños, protección y rescate técnico, reposición y verificación; ING-02 | J/A/L según sector | Evitar depender de un único acceso o del almacén central |
| Área de trabajo técnico en hangar | 1 capacidad compartida | Acceso a elementos voluminosos, equipos auxiliares y lanzaderas dentro de competencia; ING-03 y operadores | A/J si aporta interacción | Hangar, no invadir pistas, circulación ni operaciones de vuelo |
| Laboratorio de I+D aplicada | 1 | Seis investigadores, análisis, diseño, documentación, prototipos y experimentación segura | J propuesto o A si primer circuito no lo incluye | F como antecedente científico/técnico, cerca de Ciencias y taller |
| Banco de ensayo aislable | 1 capacidad inicial | Pruebas de prototipos y componentes, medición, reproducibilidad y verificación; I+D y mantenimiento | J/A integrado en taller/lab si compatible | Separación funcional del sistema operativo, control de acceso y medios |
| Instalaciones científicas compartidas y simulación | Según catálogo Ciencias futuro | Instrumentación, análisis, computación y simulación autorizada; no adjudicar nuevo laboratorio científico | Según expediente Ciencias | F como antecedente; no fijar modelos ni apropiarse de holocubierta |
| Accesos técnicos y rutas de servicio | Según red real | Tránsito, transporte de material, acceso a sistema, rutas alternativas | J/A/L | Conectar anillos, pasos radiales y turboascensores, validar puertas y dimensiones |

No crear nuevas instalaciones separadas para cada familia técnica. **Propuesta de circuito jugable:** Ingeniería Principal ↔ taller ↔ almacén/punto de entrega ↔ pasillos técnicos ↔ intervención; laboratorio/banco de pruebas conectado a taller y Ciencias. Favorecer que el jugador vea NPC preparar material, trabajar en mesas, transportar componentes, contrastar resultados y salir a una reparación.

## 4. Taller central: capacidad de trabajo, no número definitivo de muebles

Proponer cuatro posiciones de trabajo multifunción compartidas y una capacidad de ensayo aislable (puede integrarse físicamente en el mismo complejo o en laboratorio I+D). No reservar una mesa por cada profesional. Las posiciones son **recursos de ocupación concurrente**, no puestos de dotación ni cotas físicas. Funciones: diagnóstico eléctrico/electrónico, componentes mecánicos/estructurales desmontables, calibración y montaje general, trabajo transversal y preparación; la asignación depende de capacidad y seguridad, no del rótulo.

Cada posición tiene requisitos de equipo, acceso, energía, espacio, herramientas, cualificación, seguridad y duración; admite equipo completo o trabajo de uno/dos cuando proceda. El banco aislable permite ensayos que no interfieran con la operación, únicamente dentro de capacidad certificada; no es reactor Warp experimental ni astillero. Para pruebas incompatibles, bloquear posiciones afectadas; no presuponer cuatro trabajos simultáneos de cualquier tipo.

Justificación inicial: ING-03 programa 3–4 equipos Alpha y 2–3 Beta en el ejemplo aprobado; no todos trabajan en taller, pues muchos intervienen in situ. ING-01 tiene tres binomios por guardia; ING-02 precisa preparación y reposición, no acaparar taller; I+D tiene seis profesionales en SG/agenda propia. Cuatro posiciones permiten compartir carga normal de preparación/montaje, no garantizan concurrencia máxima. Si están ocupadas: reservar ventana, trabajar in situ si viable, usar otro medio compatible o aplazar/escalar. ING-06/08 contrastarán ocupación, frecuencia, tiempos, especialidad, incidentes, ausencias y colas; aumentar capacidad solo por evidencia. No determinar metros cuadrados, distribución de bancos o mobiliario antes de revisar modelos.

## 5. Herramientas y medios por tipo de tarea

Catálogo funcional inicial, no lista de assets ni compra/inventario exacto. Los elementos son familias de medios ficticios de Flota, no procedimientos reales de riesgo.

| Familia de medios | Usuarios y funciones | Ubicación/gestión |
|---|---|---|
| Instrumental portátil de diagnóstico (tricorder técnico o equivalente habilitado), terminal de servicio y comunicaciones | ING-01/02/03 y especialistas; lectura, diagnóstico, informes | Kit asignado o préstamo; requiere estado, batería/energía y acceso válidos |
| Herramientas generales y de precisión | Montaje, sustituciones, calibración, preparación de componentes | Taller y puntos técnicos; compatibles con sistema y cualificación |
| Instrumental avanzado por especialidad | Propulsión/energía, materiales, electrónica, ambiente, sensores | Taller/banco/lab, asignación exclusiva cuando se requiera; no competencia automática |
| Medios de protección y respuesta de emergencia | ING-02 y colaboradores autorizados; protección ambiental, señalización, rescate técnico | Depósitos distribuidos, inspección y reposición; no retirar reserva crítica para trabajo rutinario |
| Medios de aislamiento y diagnóstico de zonas dañadas | Personal autorizado; control técnico de riesgo y apoyo a estabilización | Según instalación y tarea, no uso universal ni anulación de protecciones |
| Carros/soportes y traslado de piezas | Traslado físico de material, montaje, recuperación | Taller, almacén y hangar; validar dimensiones, rutas y capacidad de transporte |
| Computación y simulación | I+D/Ciencias; análisis, modelado, pruebas y evidencia | Reserva de computación autorizada, datos filtrados y disponibilidad; no modificar estado real por simulación |
| Bancos de ensayo e instrumentación de prototipos | I+D/ING-03; prueba controlada, repetibilidad y revisión independiente | Banco aislable compartido; requisitos específicos, no certificación por apariencia visual |
| Replicación/fabricación compatible | Producción de pieza autorizada si existen patrón, material, capacidad, energía y tiempo | Capacidad existente a verificar; no fabricar componentes especializados o restringidos por defecto |

Propuesta de kit básico por binomio ING-01 y kit de equipo de emergencia ING-02 como asignación funcional, no seis/dieciocho copias de cada herramienta avanzada. Distinguir equipo individual, equipo compartido, consumible y repuesto; dimensionar cantidades en función de concurrencia y pérdida/daño. No introducir IDs, nuevos enums o contrato de herramientas en esta ficha. Registrar carencia si contrato actual no representa préstamo, condición o bloqueo de capacidad; mapear en fase correspondiente de CoreRPG.

## 6. Repuestos, logística y abastecimiento

Reutilizar [inventario operativo](../../gameplay/logistics/resource_inventory_state.json): propietario, categorías, cantidad, capacidad, disponibilidad, calidad/condición, ubicación, fuentes, reservas de misión y restricciones de almacenamiento. Categorías aplicables: repair_parts, specialized_components, emergency_supplies, replicator_or_synthesizer_feedstock, eva_and_survival_equipment y otras existentes según sistema/configuración. No inventar capacidades canónicas, stocks exactos ni recursos ilimitados.

- Reserva central: piezas comunes de sustitución, componentes especializados, materiales compatibles y consumibles; separar físicamente o lógicamente incompatibles, dañados, contaminados o en cuarentena.
- Existencias locales: pequeña disponibilidad de uso frecuente, consumibles y kits de respuesta inmediata; forman parte del mismo inventario de la nave, no segunda reserva duplicada.
- Reserva de emergencia: protegida por prioridad; uso rutinario solo con autorización válida y reevaluación de disponibilidad. Reposición y revisión tras intervención.
- Componentes de alto valor/restringidos: permisos, compatibilidad, condición, trazabilidad; no acceso por uniforme/rango general.
- Repuestos fabricables: verificar patrón autorizado, capacidad de fabricación, materiales, energía y tiempo; si no, pedir suministro, recuperar material autorizado o acudir a proveedor/dique. No permitir que replicadores eliminen logística.
- I+D: recursos asignados por proyecto, prototipos identificados y segregados del inventario de piezas operativas hasta aprobación; no instalar prototipo de laboratorio como repuesto ordinario.

**Separación de responsabilidades:** Ingeniería identifica necesidad técnica, especificación, criticidad, compatibilidad y aceptación; Gestión de Operaciones/logística (expediente posterior) organiza suministro, almacenamiento general, traslado y reposición según autoridad y prioridades de OPS/MANDO. Custodia/entrega de material técnico mediante personal ya adscrito y procedimientos; no crear almacenero, jefe de taller o cargo de logística nuevo por defecto. ING-06/07 revisarán si la carga real requiere personal adicional. No anticipar plantilla de Gestión de Operaciones.

Flujo: orden de trabajo → comprobar requisito/compatibilidad/stock → reservar para un trabajo real → autorizar retirada y entrega → traslado real → consumo solo al usar o pérdida confirmada → prueba → devolver sobrante/herramientas, registrar condición y actualizar inventario → solicitar reposición si procede. La reserva impide asignación incompatible; cancelación libera si el material no está consumido o perdido. Si falta pieza, la tarea queda bloqueada, parcial o diferida de acuerdo con contrato. Transferencia de trabajo y material en relevo sin doble consumo. No reponer stock por cambio de guardia, visita o carga de partida.

## 7. Control de Daños y distribución de emergencia

Conservar la dotación 114 y mínimo planificado 25 por franja de ING-02, no asignar automáticamente otros 114 a los puntos de preparación. Diseñar áreas de recogida rápida y material distribuido para que varios equipos puedan desplegarse a sectores distintos. Evitar un único punto de fallo: un incendio, descompresión o puerta bloqueada puede impedir acceso al almacén; evaluar rutas alternativas y depósitos disponibles. No inventar ubicaciones por cubierta ni tiempos de llegada; dimensionar número y capacidad de depósitos mediante mapa de sectores, incidentes concurrentes, volúmenes y rutas cuando se valide geometría.

En cada franja, el coordinador ING-02 controla preparación y disponibilidad de los equipos; jefes de equipo verifican material y solicitan reposición. Revisiones y simulacros cuentan como tareas reales, no disponibilidad simultánea garantizada. Alarma: asignación de equipo, selección de punto accesible, recogida del medio, desplazamiento y actuación autorizada. Un recurso dañado/inaccesible puede obligar a estabilizar, esperar, pedir apoyo o cambiar ruta. Mantener separación entre stock ordinario y protegido sin doble cómputo.

## 8. I+D: laboratorio, prototipos y ensayos

La célula de seis profesionales ING-04B necesita capacidad de reunión/análisis y trabajo experimental, no seis laboratorios. Proponer un laboratorio aplicado con estaciones de análisis compartidas y acceso planificado a taller y banco de ensayo aislable; colaboración con Ciencias para instrumental especializado, sin atribuirle capacidades ya verificadas. No exigir presencia fija de seis en sala. Ejemplos:
- Propulsión/EPS: modelar datos y configuración en simulación, analizar rendimiento y validar prototipo aislado si medios existen; no alterar reactor ni red operativa.
- Materiales: preparar muestra, estudiar propiedades con instrumental autorizado y repetir pruebas, registrar incertidumbre y compatibilidad.
- Electrónica: desarrollar y comprobar algoritmo/prototipo en entorno separado, probar requisitos y efectos secundarios; no desplegar en computadora operativa por guardar código.
- Integración: documentar versiones, banco, instrumentos, condiciones, recursos y resultados; revisión independiente cuando proceda. Fallos y resultados negativos persistentes.

Asegurar ventanas de ensayo y no usar el mismo banco simultáneamente para pruebas incompatibles; si la capacidad requerida no existe, esperar, solicitar instalación científica/externa o astillero. Reutilizar [B06](../../universe/generation/science_technology_discovery_reference_contract_v0.1.json) como referencia offline y [computation_holography_replication_contract](../../gameplay/technology/computation_holography_replication_contract.json). La simulación no cambia World State; un prototipo exitoso no es una mejora operativa. Mantener doble autorización Capitán + Mando de la Flota para toda mejora operativa y la regla de instalación en astillero vigente. No aprobar aquí excepción menor a bordo. Reparación y ajuste ordinario dentro de capacidades instaladas mantienen reglas propias.

## 9. Accesibilidad, seguridad y agenda

Cada recurso tiene identidad lógica, localización, capacidad, estado y requisitos verificables en futuro contrato; no inventar campos definitivos. Reutilizar autoridad, agendas, órdenes, reservas espaciales y recursos de CoreRPG cuando existan; HOST/UE representa estado, no lo autoriza. Definir accesos por función, habilitación, orden y condiciones; bloquear áreas dañadas o restringidas, conservar rutas alternativas, no permitir teletransporte por cambio de escena. Zonas L conservan tránsito, duración y efectos lógicos; al volverse J/A, mantienen identidad persistente. Distinción entre personal disponible, herramientas libres, banco accesible y capacidad efectiva. Una sala libre no permite trabajos incompatibles por riesgo o equipo insuficiente.

Estilo Galaxy Refit A2: claridad de señalética, superficies técnicas, LCARS coherente, herramientas accesibles y espacio para actividad de NPC, preservar assets originales y no construir aún. Revisar pasos multicubierta, altura útil, interacción con puertas/ascensores, manipulación de componentes, visibilidad, interacción y navegación. No fijar coordenadas, radios de paso ni dimensiones de utilería sin modelos verificados. UD-03.06 I2/I3 desarrollarán secuencias ejecutables, HOST/UE navegación, interacción, animación y QA.

## 10. Casos jugables y criterios de aceptación futura

| Caso | Resultado esperado |
|---|---|
| Replicador averiado | ING-01 obtiene kit/pieza compatible, acude, repara si viable, prueba y devuelve herramientas; stock actualizado |
| Trabajo programado de barquilla | ING-03 prepara material/banco, acuerda ventana y especialista, interviene o solicita astillero si falta capacidad |
| Dos equipos solicitan misma herramienta avanzada | Reserva exclusiva, uno espera/reprograma; no duplicado espontáneo |
| Falta repuesto especial | Bloqueo/estabilización y solicitud a Gestión de Operaciones; no replicación automática |
| Daño grave corta acceso a almacén | ING-02 busca depósito/ruta disponible; cobertura y limitaciones reales, sin material teleportado |
| Equipo devuelve herramienta dañada | Condición registrada, no disponible hasta revisión; pérdida y reposición trazables |
| Experimento I+D fracasa | Consume recursos legítimos, conserva evidencia, no mejora operativa |
| Capitán autoriza prototipo y Flota no autoriza instalación | Sin modificación operativa; proyecto/resultado persiste |
| Reparación excede capacidad a bordo | Aplicar repair_requirement y proveedor/astillero adecuado; no reparación mágica |
| Relevo, guardado/carga, jugador ausente | Orden, material, reservas, condición, lugar y progreso persistentes, sin doble consumo |
| Taller/banco saturado | Repriorizar, reservar, usar alternativa compatible o aplazar; no capacidad ficticia |
| Trabajo en zona no 3D | Misma identidad y consecuencia lógica, sin aparición instantánea al hacerse visible |

Pruebas no ejecutadas. Comprobar inventario y capacidades de activos en MSI/Blender/UE, rutas y escala, interacción NPC, concurrencia de bancos, stock, tiempos, disponibilidad y trazabilidad. No certificar física ni runtime por documento.

## 11. Plantilla, dependencias y decisión

| Concepto | Profesionales únicos |
|---|---:|
| Base Ingeniería ratificada ING-01–04, sala/reactor, puente y jefe | 264 |
| Incremento ING-05 propuesto | 0 |
| Subtotal de Ingeniería | 264 |
| Subtotal fuera del puente | 258 |

Sin nuevo jefe de taller, almacenero, operario permanente de banco o personal de depósito por defecto. Los equipos ejecutan sus tareas, cada responsable organiza disponibilidad y el Jefe de Ingeniería prioriza instalaciones compartidas. Revisar carga de custodia y preparación en ING-06/07, no asumir que es gratuita. Seis ingenieros de puente siguen dentro de los 48. No plantilla final.

**Entrega a Control Maestro General:** ratificar o corregir programa funcional, centralización/distribución, cuatro posiciones multifunción y banco aislable como hipótesis inicial, clasificación J/A/L, política de herramientas/repuestos y +0 plazas. Mantener localizaciones, cotas y número de depósitos pendientes de arquitectura/MSI; no bloquean revisión documental, no equivalen a aprobación de planos. ING-06 deberá medir cobertura, disponibilidad, carga de mantenimiento, preparación y reservas a partir de este programa; ING-07 revisará organización/ayudantes; ING-08 conciliará. Dependencias futuras Gestión de Operaciones, Ciencias, Seguridad, F11, B06/LORE, UD-03.06 I2/I3, HOST/UE. Reutilizar [engineering_loop](../../gameplay/engineering/engineering_loop.json), [maintenance_state](../../gameplay/logistics/maintenance_state_model.json), [repair_requirement](../../gameplay/logistics/repair_requirement_model.json), inventario y contratos vigentes; no crear motor paralelo. Sin Codex, MSI, implementación, cambios de contratos, pruebas, fusión ni apertura de ING-06 sin dictamen independiente.
