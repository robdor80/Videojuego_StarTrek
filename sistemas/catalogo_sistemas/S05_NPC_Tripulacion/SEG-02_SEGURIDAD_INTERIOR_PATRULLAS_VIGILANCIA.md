# S05 — SEG-02: Seguridad interior, patrullas y vigilancia

**Fecha:** 11/12/2026. **Profundidad MUY ALTA. Estado: propuesta desarrollada para ratificación.** Orden expresa del propietario en conversación S05: «Aprobar SEG-01 y dar luz verde a SEG-02 — Seguridad interior, patrullas y vigilancia», «empezaremos a determinar cuántos oficiales de Seguridad necesitamos realmente distribuidos por la Enterprise, sus turnos, responsables y funciones cotidianas». Registrar decisión del propietario, no inventar comentario GitHub. [Hoja de ruta vinculante](./HOJA_RUTA_SEGURIDAD_SEG01_SEG08.md), [SEG-01](./SEG-01_ORGANIZACION_AUTORIDAD_JEFATURA.md), base 44fff6827e26962bac2d69abf49c148ff624258e; solo #288. SEG-01 ratificado por propietario: comandante mínimo para titular, Charles Brixon comandante, +1 jefatura dedicada SG/agenda, interinidad profesional TC mínimo y requisitos; base parcial **554**. No inferir cierre S05 ni integración. SEG-03–08 no iniciados.

## 1. Objetivo y criterio de dimensionamiento

Servicio ordinario de protección interior 24/7 de una nave habitada, no representación de un cuartel ni puestos estáticos para rellenar escenas. Vigilancia, asistencia al personal y visitantes, presencia razonable en espacios comunes, avisos, inspecciones, coordinación y respuesta inicial a sucesos ficticios; gestión profesional posterior de accesos SEG-03, investigación/detención/custodia SEG-04, equipos especializados de emergencia SEG-05, medios/formación SEG-06, reservas y auditoría integral SEG-07. No diseñar tácticas de combate reales, procedimientos coercitivos detallados ni rutas de explotación; simulación de asignación, cobertura y agenda. No confundir prevención, observación y conocimiento autoritativo.

El tamaño se deriva de ámbitos funcionales que deben recibir atención autónoma, carga de trabajo, tiempo de desplazamiento y concurrencia; no de población canónica ni presupuesto GPU. No existe mínimo o techo autoral. Un patrullero no vigila simultáneamente todo un anillo; una puerta no necesita guardia física por defecto; un sensor no sustituye atención humana. Las cifras son hipótesis justificadas por arquitectura y escenarios, no demanda medida. Recalcular cuando se conozcan geometría, número de personas y eventos; auditoría SEG-07 obligatoria.

## 2. Evidencias recuperadas y límites arquitectónicos

[Distribución interior de Enterprise-D](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md), consolidación 08/12: ocho cubiertas A(+4), B(+3), C(+2), D(+1), E(-1), F(-2), G(-3), H(-4), sin cubierta 0. Antecedentes, no planos definitivos. B/G anillo Ø143,80m, C/F Ø230,05m, D/E Ø287,54m; circunferencias matemáticas aproximadas 452/723/903m respectivamente, **no distancias navegables ni longitud de ronda**. D/E anillos mayores, concentración residencial/social y posibilidad de demandas concurrentes. A/H modelos propios, huecos multicubierta, tránsito radial y turboascensor; no inventar conexión directa H/puente batalla (S12 transición virtual válida). Ubicación precisa de enfermería, transportadores, supercomputadora, cartografía, holocubiertas e ingeniería/reactor pendiente en fuente; respetar continuidad hangar–ingeniería y reasignar ámbito de servicio al confirmar ubicación. Defiant tiene recinto exclusivo separado; PED no se cuenta como vigilancia ordinaria ni hangar GDO. Arquitectura J/A/L: cobertura lógica en zonas no materializadas, tránsito coherente y persistente.

Recuperados [turnos](./ORGANIZACION_TURNOS_Y_SERVICIO_GENERAL.md), [GDO-02](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md), [GDO-03](./GDO-03_MEGAHANGAR_OPERACIONES_TIERRA_CARGA_PASAJEROS.md), [GDO-04](./GDO-04_SERVICIO_TRANSPORTADORES.md), [ING-08](./ING-08_CONSOLIDACION_CIERRE_INGENIERIA.md), [auditoría puente](./PUENTE_AUDITORIA_COMPLEMENTARIA_COBERTURA.md), [norma transversal](./NORMA_AUDITORIA_SUFICIENCIA_TRIPULACION.md), [PED](./PENDIENTE_MANDO_DEFIANT_Y_MARINES.md), [S18 diseño](../../gameplay/access_control/S18_IDENTIDAD_CONTROL_ACCESOS_DISENO_v1.md), [S18 contrato](../../gameplay/access_control/s18_access_decision_contract_v0.1.json), [contrato guardia](../../gameplay/duty_system/shipboard_watch_generation_contract_v0.1.json), [autoridad](../../gameplay/chain_of_command/VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md). No introducir motores, IDs técnicos ni permisos nuevos. CoreRPG autoritativo, HOST/UE proyección.

## 3. Propuesta de estructura por guardia: 27 oficiales

```text
Brixon (comandante, SG/agenda; SEG-01)
 └─ Oficial al mando de Seguridad de guardia (1 TC)
      ├─ Segundo de Seguridad de guardia / coordinación de campo (1 T)
      │    ├─ 10 binomios territoriales (10 TJ + 10 A)
      │    └─ 2 binomios móviles transversales (2 TJ + 2 A)
      └─ Oficial de coordinación de avisos y seguimiento (1 TJ)
```

| Función | Por guardia | Seis turnos | Grado mínimo propuesto | Justificación |
|---|---:|---:|---|---|
| Oficial al mando de Seguridad de guardia (SGd-01, rótulo documental) | 1 | 6 | Teniente comandante | Dirección 24/7, prioridades, autorización dentro de ámbito, coordinación con MANDO y continuidad departamental |
| Segundo de guardia / coordinación de campo (SGd-02) | 1 | 6 | Teniente | Supervisa los doce binomios, reasigna según carga, mantiene contacto y prepara relevo; evita que jefe de guardia abandone dirección por cada aviso |
| Coordinación de avisos y seguimiento (SGd-03) | 1 | 6 | Teniente júnior | Recepción y seguimiento de avisos, estado de equipos, solicitudes y entregas; continuidad separada de dirección y coordinación de campo |
| Jefes de binomio territorial | 10 | 60 | Teniente júnior | Dirección local, juicio profesional, supervisión y verificación |
| Integrantes de binomio territorial | 10 | 60 | Alférez | Patrulla, asistencia, observación y comunicación, aprendizaje supervisado |
| Jefes de binomio móvil | 2 | 12 | Teniente júnior | Atención flexible de avisos, apoyos y relevos autorizados |
| Integrantes de binomio móvil | 2 | 12 | Alférez | Apoyo, atención y presencia temporal |
| **Total** | **27** | **162** | **6 TC / 6 T / 78 TJ / 72 A** | 3 dirección/coordinación + 24 patrulleros en 12 binomios |

Cada plaza rotatoria corresponde a una identidad persistente única futura, sin nombres inventados. Todos oficiales conforme modelo de carrera existente. Grados son mínimos, no ascensos automáticos. Jefe de binomio y segundo no son nuevo cargo institucional de catálogo. Los rótulos no son IDs runtime. Brixon +1 ya ratificado, no se suma a las 27 plazas. No se asigna jefe de cubierta ni jefe por sector; jerarquía corta. No exigir dos personas inmóviles ante un panel ni construir tres puestos físicos de control antes de SEG-06: funciones, no consolas; posible instalación compartida por autoridad y seguridad de información.

**Dirección de guardia:** SGd-01 ejerce dirección efectiva ordinaria, independiente de si Brixon está en despacho, descanso o mando de nave; no adquiere autoridad institucional de Segundo Oficial. SGd-02 puede asumir temporalmente dirección de guardia con habilitación, delegación válida y origen cubierto; no se convierte en interino titular departamental (mínimo TC ratificado). SGd-03 recibe/gestiona avisos dentro de permisos; no emite órdenes globales por operar interfaz. Si una persona asume otra función, no mantenerla ficticiamente en origen. Cualquier interinidad prolongada de Brixon exige TC cualificado distinto del titular de guardia o relevo efectivo de este; déficit a estudiar SEG-06/07, no usar automáticamente salientes/libres. Coordinar con jefe divisional y tres ayudantes ING-07 ya contados según agenda, no convertirlos en guardia. MANDO/OPS mantienen autoridad de nave y prioridades; seis TÁCTICA y reservas ajenas no son plantilla Seguridad.

## 4. Distribución funcional de 10 binomios territoriales + 2 móviles

| Ámbito de servicio | Binomios | Oficiales/guardia | Tareas y justificación |
|---|---:|---:|---|
| A, mando | 1 | 2 | Atención a circulación y personal, rondas de espacios comunes y avisos en entorno de mando; no vigilar permanentemente consola ni puerta del Capitán |
| B, control superior hangar | 1 | 2 | Presencia ordinaria en circulación/servicios y atención a avisos; coordinación GDO, sin controlar plazas/tráfico |
| C, megahangar | 1 | 2 | Atención y apoyo durante actividad operativa y recepción; protección especializada y accesos SEG-03 |
| D, residencial/social | 2 | 4 | Dos ámbitos de trabajo independientes D1/D2, atender actividad social, bienestar y avisos concurrentes en anillo mayor; sin división geométrica fijada |
| E, residencial/recreativo | 2 | 4 | Dos ámbitos E1/E2, rondas y atención a personal/visitantes en zonas residenciales y ocio; no vigilancia dentro de camarotes sin permiso |
| F, ciencia/técnica/alojamiento | 1 | 2 | Circulación y apoyo a personal, respuesta a avisos; no operar laboratorios ni acceso universal |
| G, logística/mantenimiento | 1 | 2 | Atención a circulación y actividad de almacén/servicios, coordinación GDO/ING sin duplicar custodios |
| H, servicios y puente de batalla | 1 | 2 | Cobertura de zonas accesibles asignadas y enlace por transición legítima cuando se requiere; no inventar pasillo ni presencia permanente dentro del puente de batalla |
| Móviles M1/M2, toda nave | 2 | 4 | Dos capacidades flexibles independientes para avisos, apoyos, pausas, traslados autorizados y picos; no asignarlas como dos puestos estáticos |
| **Total patrulla** | **12** | **24** | +3 coordinación =27 |

D1/D2 y E1/E2 son ámbitos funcionales provisionales (no mitades cardinales, rutas o fronteras reales). SEG-02 no establece trayectos detallados, puntos vulnerables, órdenes de intervención ni salas de acceso fijo. Los ámbitos territoriales son responsabilidad primaria, no ocupación ininterrumpida ni prohibición de salir. Si H no tiene trabajo ordinario suficiente, su equipo realiza actividad compatible en ámbito reasignado por dirección, manteniendo posibilidad de respuesta según transición, disponibilidad y tiempo; medir alternativa H compartida y revisar dotación si evidencia lo aconseja. A/H no exigen presencia de patrulla dentro de puente. M1/M2 tienen destino real dinámico, nunca ubicuos; no fijar base espacial sin SEG-06/S12. Al confirmar ubicación de instalaciones sensibles, revisar carga territorial sin crear automáticamente equipos dedicados. No contabilizar personal de acceso SEG-03, custodia SEG-04 o intervención SEG-05 anticipadamente. Si un binomio es reasignado fuera de zona, registrar hueco/servicio diferido y límite; no fingir cobertura.

## 5. Alternativas y capacidad de trabajo ilustrativa

| Variante | Binomios territoriales/móviles | Coordinación | Guardia / 6 turnos | Dictamen |
|---|---|---:|---:|---|
| A0 | 8/0 | 3 | 19 / 114 | Una pareja por cubierta, ningún móvil; no soporta atención independiente concurrente D/E y apoyo sin desguarnecer |
| A1 | 8/1 | 3 | 21 / 126 | Un móvil, aún D/E comparten carga en anillos mayores; dos avisos simultáneos consumen capacidad |
| A2 | 10/1 | 3 | 25 / 150 | D/E doble, un móvil; segunda solicitud requiere reordenar una territorial o esperar |
| A3 | 10/2 | 3 | **27 / 162** | Recomendada: dos ámbitos D/E, dos capacidades de apoyo independientes, dirección y seguimiento separados |
| A4 | 10/3 | 3 | 29 / 174 | Tercera capacidad si datos muestran picos frecuentes/pausas incompatibles; no aprobar ahora |
| A5 | 9/2 (H compartida) | 3 | 25 / 150 | Evaluar tras conocer uso/ubicación H y transición; no suponer que un binomio cubre a la vez dos zonas |

La composición de tres funciones de coordinación se justifica por concurrencia: 01 conserva dirección, 02 gestiona asignaciones de campo y 03 recibe/actualiza avisos; una sola autoridad efectiva. 2 funciones obligaría al director o coordinador de campo a acumular recepción simultánea durante picos; medir carga antes de reducir o aumentar. No predimensionar secretaría, analistas ni centro de vigilancia masiva.

Fixture de capacidad por binomio: 480 min de guardia, 20 min supuestos de coordinación/preparación/entrega dentro de jornada (10 al inicio/10 al final; relevo continuo requiere solape adicional medido), 35 min pausas por persona (10 aseo+20 comida+5 hidratación), descontar conservadoramente 70 min de capacidad conjunta si los dos hacen pausas separadas y tarea exige dos. **390 min de capacidad conjunta teórica por binomio**, antes de incidencias adicionales, entrenamiento, licencias, rutas bloqueadas; no horas de vigilancia medida ni presencia continua. En una pareja, cuando falta uno, no ejecutar actividad que exige dos. Durante pausa de uno, el otro puede hacer actividad individual compatible, no doble trabajo. Pausas escalonadas entre equipos, móviles solo si disponibles; no privar descanso por rutina. Para dirección/seguimiento descontar 20+35=55 min por persona, queda 425 min de actividad propia ilustrativa; cobertura de funciones continuas depende de relevo habilitado y no de este saldo. No SLA.

| Ámbito | Alpha min-pareja planificados | Beta | Gamma |
|---|---:|---:|---:|
| A Mando y circulación | 225 | 240 | 170 |
| B Control superior hangar y servicios | 280 | 270 | 190 |
| C Megahangar y circulación operativa | 310 | 300 | 210 |
| D1 Residencial/social, ámbito 1 | 300 | 320 | 200 |
| D2 Residencial/social, ámbito 2 | 290 | 310 | 190 |
| E1 Residencial/recreativo, ámbito 1 | 270 | 315 | 185 |
| E2 Residencial/recreativo, ámbito 2 | 260 | 300 | 180 |
| F Ciencia/técnica/alojamiento auxiliar | 270 | 245 | 170 |
| G Logística y mantenimiento | 300 | 260 | 180 |
| H Servicios H y conexión válida al puente de batalla | 180 | 180 | 150 |
| **Total 10 territoriales** | **2685** | **2740** | **1825** |
| Capacidad territorial teórica (10×390) | 3900 | 3900 | 3900 |
| Saldo agregado antes de avisos imprevistos | 1215 | 1160 | 2075 |

Los valores son cargas ficticias incluyendo desplazamiento y tareas ordinarias; se construyen como ronda/observación de áreas comunes, consultas/atención, comprobaciones y registro, no frecuencia real ni itinerario. Ejemplo D1 Beta 320=160 rondas y tránsito+100 atención prevista+60 registro/coordinación; A Gamma 170=90+40+40. Resto de filas se parametrizan como carga total y deben sustituirse por inventario de tareas y tiempos al validar. Dos D ámbitos suman 590/630/390 y dos E suman 530/615/365, por encima de 390 en Alpha/Beta para una sola pareja; bajo este supuesto, dividir ambas cubiertas evita cola estructural. En Gamma D=390 y E=365, margen 0/25 con pareja única y sin imprevistos; conservar misma dotación rotatoria por continuidad y picos, no usar noche para reducir población arbitrariamente. H 150–180 y saldo alto: hipótesis explícita de menor actividad, reevaluar A5 tras medición, no dejar equipo ocioso sin función. Saldo global no transferible instantáneamente: competencia, ubicación, pausas, tarea y tiempo cuentan.

Móviles: 2×390=780 min-pareja teóricos por guardia, no dos pares libres permanentemente. Escenario dos avisos concurrentes independientes de 90 min cada uno (15 tránsito+60 gestión ficticia+15 entrega/registro), más una pausa territorial y un aviso en otro ámbito. Un móvil no puede resolver ambos a la vez; con dos, primero y segundo se asignan si disponibles, tercera demanda puede esperar o desplazar prioridad legítimamente. Si caso requiere apoyo especializado, SEG-05 futuro; no simular capacidad inexistente. Formación no se añade gratis a los 390; reprogramar o cubrir origen. [Anexo](./SEG-02_ANEXO_CUADRANTE_Y_CARGA.md) calcula calendario y casos. No asumir tasas de incidentes o probabilidades sin datos.

## 6. Turnos, relevos y continuidad

Aplicar seis turnos transversales estables, 3×3 M→T→N→S→L→L. Alpha 08–16, Beta 16–00, Gamma 00–08 día civil siguiente. Misma estructura 27 nominales por guardia (sin Brixon), 81 jornadas-persona por día, no 81 simultáneos. Cada turno 27 identidades diferentes, 21 guardias/168h por persona/42 días, 126 guardias y **27216 h-persona nominales** del bloque (162×168). Tres turnos de servicio por día, tres en saliente/libre, nunca reserva ordinaria automática. Brixon SG separado, agenda propia ilustrativa. El anexo explicita el calendario y carga, descansos y déficits; SEG-07 audita toda Seguridad, no declara suficiencia ahora.

Relevo: receptor identificado y habilitado, estado de cada aviso/caso, personas/medios, asignaciones, cambios de ubicación, prioridad, limitaciones, pendientes y responsabilidad efectiva; entregar y confirmar autoridad. No reiniciar casos con cambio de turno. Suponer 10 min solape adicional por persona cuando se requiera entrega continua (126×27×10/60=567 h en 42 días si universal, no incluidas, medir por función). Pausas SGd-01/02/03 requieren relevos compatibles: 02 con habilitación puede sustituir dirección de guardia temporalmente; 03 mantiene avisos si su función no queda incompatible, solo otra persona habilitada y disponible cubre 02/03. No prometer que las tres funciones quedan cubiertas ante toda pausa con solo tres personas; registrar déficit y necesidad en SEG-07. Relevo preventivo antes de ausencia voluntaria, si incapacidad súbita registrar hueco y contingencia autorizada, no aceptar tránsito como SLA. Traslado entre cubiertas por ruta válida o tránsito lógico persistente; no teleportación, no duplicación.

## 7. Funciones cotidianas y actividad autónoma

| Actividad | Quién / proceso | Evidencia y límites |
|---|---|---|
| Inicio de guardia | 01 acepta dirección, 02 confirma dotación/ámbitos, 03 recibe pendientes; binomios verifican destino y disponibilidad | Autoridad, agenda y estado real; no asumir presencia por horario |
| Ronda dinámica | Binomio territorial selecciona tareas pendientes y zonas comunes accesibles conforme demanda, autorización y ruta | Observación de lo efectivamente percibido; no guion de vueltas idénticas ni cobertura total |
| Atención cotidiana | Escuchar consulta, orientar, asistir en tránsito o gestionar solicitud profesional dentro de competencia | Interacción natural, relación S06; no registrar toda conversación privada |
| Aviso | 03 registra fuente, lugar, hechos conocidos y urgencia; 01/02 asignan actor disponible, confirman recepción | Distinguir aviso de hecho verificado y de decisión; sin omnisciencia |
| Apoyo móvil | M1/M2 reciben solicitud compatible, se desplazan, atienden y entregan | Estado/tiempo real; al finalizar vuelven a disponibilidad si aptos |
| Evento médico/técnico | Coordinar Medicina/ING/GDO y proteger personas según orden | No diagnóstico, reparación, maniobra o permiso universal |
| Hallazgo/incidente | Informar, preservar evidencia disponible, atención inicial y transferencia competente | SEG-04 define investigación/custodia; no culpabilidad automática |
| Actividad no urgente | Formación autorizada, inspecciones, preparación y actualización de informes si carga permite | SEG-06 regula medios/formación; no ocupar cobertura crítica ficticiamente |
| Pausa y retorno | Escalonar descanso, comida e hidratación con función protegida y ruta real | No inmovilidad forzada 8 h; restaurar disponibilidad solo al regresar |
| Entrega final | Relevo de equipo, responsable, estado y pendientes; devolución de medios según disponibilidad | Core persiste, no duplicar objetos, casos o ubicación |

Ciclo conceptual reutilizable: tarea/aviso con fuente → comprobar autoridad y conocimiento → priorizar según riesgo conocido y ámbito → elegir actor/pareja disponible → aceptar y transitar → realizar actividad permitida → verificar resultado/limitación → informe/entrega → replanificar y descansar. Estados conceptuales (no enums nuevos): programado, disponible, asignado, en tránsito, atendiendo, esperando medio/decisión, entregando, pausa, no apto, fuera de servicio. No generar NPC por aparición del jugador. Jugador puede ver patrullas, recibir ayuda o informar, saludar y conversar de forma natural; su rango, identidad, permisos y acciones tienen mismas reglas que NPC. Una falta de saludo o discusión no genera infracción automática. Sin animaciones o secuencias de combate implementadas.

## 8. Prioridades, autoridad y conocimiento

Priorizar conceptualmente riesgo inmediato para personas y continuidad segura, avisos urgentes verificables, atención ordinaria, actividad diferible. No convertir categoría en protocolo coercitivo ni umbrales universales; 01 decide dentro de competencia, MANDO/OPS coordinación de nave, Medicina e Ingeniería autoridad profesional propia. Si dos eventos se solapan: comprobar cada persona, pareja, recurso, localización, permisos, tiempo y consecuencia; registrar espera o servicio degradado, comunicar alternativa y recuperar pendientes. Un equipo no puede atender dos sucesos incompatibles. Reasignación no equivale a nueva plaza, ni señal de sensor a visión directa. Si no hay fuente o permiso, conocimiento parcial; S18 evalúa identidad/derecho, S12 puerta/ruta física, S02 interfaz; no abrir camarote por rango ni registrar datos privados sin autorización. S15/Core objetos y custodia, no duplicar evidencia. No usar Marines o reservas Mando/GDO/ING como cobertura ordinaria; si apoyo legítimo, exclusividad y adscripción persistentes. No atribuir mando de nave al 01 de Seguridad. Brixon puede asumir sucesión institucional; 01 sigue en su autoridad de guardia, interinidad profesional independiente si procede.

## 9. Censo incremental y pendientes

| Concepto | Ratificado tras SEG-01 | Condicionado SEG-02 |
|---|---:|---:|
| Jefe de Seguridad Brixon SG/agenda | 1 | 1 |
| Seguridad ordinaria rotatoria | 0 | 162 |
| Seguridad identificada | **1** | **163** |
| Rangos mínimos C/TC/T/TJ/A | 1/0/0/0/0 | 1/6/6/78/72 |
| Unión parcial | **554** | **716** |

716 = 48 puente +342 ING fuera +145 GDO fuera +18 reserva Mando +1 Brixon +162 rotatorios Seguridad. 27 por guardia, 28 si Brixon programado y disponible en su función propia, no 163 simultáneos. Seis TÁCTICA ya dentro de 48; no sumar Riker/Data, PED, prestados, futuras reservas, accesos, custodia o intervención hasta sus expedientes. Censo vigente 554 hasta dictamen, no plantilla final. Todos uniformes reglamentarios mostaza #BF952F, negro #242424 y PIP según rango; protección por actividad, activos/colocación/QA pendientes, sin uniforme Marine. 

**Pendientes explícitos:** geometría y uso H, tiempos de tránsito/entrega, carga real por cubierta y franja, ocupación y demanda, cobertura de dirección ante pausas/bajas, formación/vacaciones, doble ausencia y contingencia prolongada, capacidad de relevo profesional cuando Brixon asume mando, medios y canales, protección de instalaciones, registro/privacidad, permisos S18 runtime, compatibilidad de atuendo, pruebas CoreRPG/HOST/UE. Auditar toda Seguridad en SEG-07, no garantizar suficiencia ni N-2. SEG-03 solo después de ratificación/autorización expresa. No implementar ni modificar contratos, workflows, #274, CoreRPG, Codex/MSI ni fusionar.


### Ratificación del propietario y autorización SEG-03 — 11/12/2026
El propietario en conversación S05 recomienda aprobar SEG-02 y autorizar SEG-03 y ordena desarrollar. Se registra aprobación de diseño SEG-02: **+162 rotatorios**, 27 por guardia, 3 coordinación+10 binomios territoriales+2 móviles, 6 TC/6 T/78 TJ/72 A. Seguridad 163 incluyendo Brixon, unión parcial **716**. No certifica suficiencia, conservar pendientes SEG-07. [SEG-03](./SEG-03_CONTROL_ACCESOS_PROTECCION_INSTALACIONES.md) entregado para evaluación, sin iniciar SEG-04.
