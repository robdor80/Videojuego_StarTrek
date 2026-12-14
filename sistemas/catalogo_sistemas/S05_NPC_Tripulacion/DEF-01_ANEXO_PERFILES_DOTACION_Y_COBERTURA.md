# S05 — DEF-01 anexo: perfiles, dotación provisional y cobertura

> **DIRECTRIZ VINCULANTE VIGENTE — 14/12/2026.** [Orden expresa del propietario](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7692040162). Defiant y su Sala de Control de Misiones son destino de élite: mínimo absoluto **Teniente**, experiencia y competencia acreditadas, selección favorable previa. No alféreces, tenientes júnior, cadetes ni recién egresados en dotación asignada. Se conservan mínimos superiores y 48 plazas (43 embarcables+5 sala; mínimos 1 C/3 TC/44 T). Prevalece sobre mínimos anteriores de actas históricas preservadas. Sin ascensos automáticos, cambio de función ni cuadrante. No se extiende automáticamente a Infantería Estelar ni personal ordinario de apoyo. PED-03 aplicará mínimos vigentes al CSV.


14/12/2026 | [Expediente](./DEF-01_MANDO_ORGANIZACION_PLANTILLA_NAVAL.md), [PED-01 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7689294868) | base `5bf0f4a55c53a722e01668d9a6aed714ddad748c`. Etiquetas de trabajo locales, no CSV/IDs runtime, identidad Por asignar, grado e historial reales desconocidos. No dar de alta personajes ni puestos antes del cierre.

## A. Perfiles de referencia B

| Departamento | Etiqueta | Nº | Rango mínimo propuesto | Función | Cualificación objetivo | Actividad | Régimen funcional provisional |
|---|---|---:|---|---|---|---|---|
| Mando | MD-CO | 1 | Comandante | Comandante naval | Mando naval y Defiant | Dirección, preparación y ejecución de mandato | Propia; no contar como guardia fija |
| Mando | MD-XO | 1 | Teniente comandante | Segundo al mando naval | Mando naval, organización y relevo | Agenda, continuidad y sustitución legítima | Propia; no autoridad CO Enterprise |
| Mando | MD-G | 3 | Teniente | Oficial de guardia naval | Mando de guardia naval, Defiant y límites | Dirección de guardia y coordinación | 1 por franja de referencia |
| Mando | MD-MED | 1 | Teniente | Médico de a bordo | Medicina, habilitación clínica efectiva | Atención, aptitud y derivación | Según necesidad; autoridad clínica independiente |
| Mando | MD-AS | 1 | Teniente | Asistencia sanitaria | Competencia sanitaria específica vigente | Apoyo asistencial y preparación | No médico por rango |
| CONN | NV-P | 3 | Teniente | Piloto naval | Pilotaje y navegación Defiant | Navegación autorizada y preparación | 1 por franja de referencia |
| CONN | NV-N | 3 | Teniente | Oficial de navegación y apoyo CONN | Navegación; pilotaje solo si habilitado | Plan de navegación, comprobación y apoyo | 1 por franja en postura alta |
| Planificación y Control de Misiones | PM-E | 2 | Teniente | Oficial de coordinación embarcado | Planificación, conocimiento y registro | Preparación, seguimiento e informes | 2 en bolsa embarcable; no sala simultánea |
| Ingeniería | IN-J | 1 | Teniente comandante | Jefe de Ingeniería naval | Ingeniería Defiant y dirección | Preparación, disponibilidad, coordinación | Agenda propia |
| Ingeniería | IN-G | 3 | Teniente | Oficial de guardia de Ingeniería | Operación de sistemas y supervisión | Disponibilidad, incidencias y relevo | 1 por franja de referencia |
| Ingeniería | IN-T | 6 | Teniente | Oficial técnico naval | Cualificación técnica concreta | Operación, mantenimiento y apoyo | 2 por franja en postura alta |
| Ingeniería | IN-E | 1 | Teniente | Especialista energía | Energía y distribución instaladas | Diagnóstico, preparación y mantenimiento | Agenda según necesidad |
| Ingeniería | IN-P | 1 | Teniente | Especialista propulsión | Propulsión y auxiliares instalados | Diagnóstico, preparación y mantenimiento | Agenda según necesidad |
| Ingeniería | IN-S | 1 | Teniente | Especialista sistemas auxiliares | Sistemas instalados, soporte y reparación | Diagnóstico y coordinación | Agenda según necesidad |
| Táctica | TA-J | 1 | Teniente | Responsable táctico naval | Táctica y sistemas Defiant | Disponibilidad, supervisión y asesoramiento | Agenda propia; relevo solo habilitado |
| Táctica | TA-O | 3 | Teniente | Oficial táctico naval | Táctica y permisos efectivos | Supervisión y acción abstracta autorizada | 1 por franja en postura alta |
| Táctica | TA-S | 3 | Teniente | Oficial de sensores | Sensores, identificación y conocimiento | Análisis y avisos pertinentes | 1 por franja en postura alta |
| Comunicaciones | CO-O | 3 | Teniente | Oficial de comunicaciones naval | Comunicaciones vigente y Defiant | Supervisión y excepciones pertinentes | 1 por franja nominal si se programa; no manual permanente |

**Recuento JS:** 18 familias, 38 claves de trabajo únicas, Mando:7; CONN:6; Planificación y Control de Misiones:2; Ingeniería:13; Táctica:7; Comunicaciones:3. Rangos: Comandante:1; Teniente comandante:2; Teniente:35. Dependencia orgánica: todos al comandante naval mediante responsable designado de su función; jefe Ingeniería y responsable Táctica supervisan su personal, segundo coordina bajo mandato, guardia tiene autoridad efectiva solo por asignación; responsabilidad clínica independiente. Planificación incluye sala futura pero no sus plazas en este testigo. No asignar superiores nominales, nombres o IDs técnicos; referencias de trabajo sirven a auditoría, no nuevo catálogo. Especialistas no son universales, perfil objetivo no licencia. Mando no adscripción ordinaria. No confundir mando naval de Defiant con MANDO Enterprise. 

## B. Cobertura de contraste y supuestos

Tres franjas abstractas 8h/día repetidas 3 días (72h), no calendario real, ni Alfa/Beta/Gamma de Enterprise, ni duración normativa. Inicio relativo0/8/16, repetir cada24h; tres equipos funcionales hipotéticos sin equipo orgánico fijo. Postura alta: ocho funciones exclusivas, 1 mando guardia, 1 piloto, 1 apoyo CONN, 1 oficial ingeniería, 2 técnicos, 1 táctico, 1 sensores. Postura ordinaria: cuatro críticas hipotéticas (mando, piloto, ingeniería guardia, 1 técnico) y las restantes activadas por necesidad/estado/autoridad; no abandono crítico sin sustitución. Ni COM ni coordinación se cuentan como tarea exclusiva continua por defecto; no afirmar que otras configuraciones requieran estas funciones exactas. Si COM se eleva a crítica, exige atención efectiva propia; un especialista de guardia COM nominal por franja solo en testigo adicional.

| Franja | Mando | Piloto | Apoyo CONN | Guardia ING | Técnicos | Táctico | Sensores | COM opcional |
|---|---|---|---|---|---|---|---|---|
|1|MD-G-1|NV-P-1|NV-N-1|IN-G-1|IN-T-1, IN-T-2|TA-O-1|TA-S-1|CO-O-1|
|2|MD-G-2|NV-P-2|NV-N-2|IN-G-2|IN-T-3, IN-T-4|TA-O-2|TA-S-2|CO-O-2|
|3|MD-G-3|NV-P-3|NV-N-3|IN-G-3|IN-T-5, IN-T-6|TA-O-3|TA-S-3|CO-O-3|

JS comprobó24 plazas distintas en grupos, tres COM fuera,11 restantes sin asignación en grupo: MD-CO-1, MD-XO-1, MD-MED-1, MD-AS-1, PM-E-1, PM-E-2, IN-J-1, IN-E-1, IN-P-1, IN-S-1, TA-J-1. No asumir disponibilidad de las once, ni sumar capacidad de CO/segundo/mentor/médico a guardia por rango. Cada titular de grupo trabaja tres jornadas nominales8h=24h, descanso nominal16h entre jornadas, sin solapes dentro de 72h; esto no acredita pausas, frontera ni descanso acumulado antes/después. Ocho tareas simultáneas×72h=576h, 24×24h=576h; cuatro funciones×72=288h, no convertir restantes288 en tiempo libre automáticamente ni exigir alta postura permanente. Con COM programado 3×24h=72h nominales adicionales; carga manual ordinaria por mensaje cero según COM, no disponibilidad técnica ilimitada. Médicos 2 perfiles no equivalentes, no guardia clínica continua acreditada. Apoyo y especialistas trabajan según agenda real, no toda la misión ni doble guardia.

Sensibilidad: una pausa hipotética de 30min por cada una de8 funciones en cada guardia (9 guardias en72h) exige 2160min=36h de atención de sustituto si todas críticas y no liberables; +10min de frontera por cada una de8 funciones y9 guardias =720min=12h de agenda adicional si realmente distinta; no duplicar ni fijar norma. B no prueba que exista cobertura para esas 36h ni esas 12h; incluso con capacidad agregada no se resuelve la ventana sin candidato y tránsito. Si se autoriza liberación no crítica, no computar como hueco crítico; jamás inmovilizar a NPC por sistema. DEF-03 valida agenda/pausas/tránsito, descanso y simultaneidad. 7 días al mismo patrón producirían56h nominales por titular; no extrapolar ni aprobar esa jornada, requiere patrón sostenible y misión permitida.

| Inyección independiente | Resultado de contraste |
|---|---|
| Falta MD-G-1 una franja crítica | Un mando ausente, segundo/CO solo si competente y realmente disponible, asunción legítima, origen y agenda protegidos; si no, déficit. |
| Falta NV-P-2 | NV-N-2 solo si pilotaje habilitado, tarea de apoyo liberable o cubierta; si ambos necesarios, falta actor, no doble cobertura. |
| Falta IN-T-3 y reparación exclusiva concurrente | Postura alta pierde un técnico; especialista compatible solo si disponible/competente, no resolver por saldo de otro dominio. |
| Sensores y Táctica necesitan atención simultánea | Dos perfiles necesarios en esa ventana, un actor no cubre ambas; responsable táctico solo si competencia/agenda. |
| COM ausente y enlace ordinario viable | Sigue automatismo; atención crítica faltante se registra aparte. |
| Médico ocupado y segunda necesidad clínica | Asistencia según habilitación, no médico equivalente automático; posible déficit y decisión legítima sobre misión/recuperación. |
| Ambos coordinadores embarcados, sala activa | Sala necesita personas distintas por definir; no contar2 como sala. |
| Postura alta 72h sostenida, pausa/frontera | 576h nominales exactas sin margen en grupos; relevo real condicionado, no N-1/N-2. |

A32 elimina NV-N 3 e IN-T 3, 18 personas en grupos de6, 18×24=432h frente576h si las ocho funciones son requeridas (déficit144h hipotético agregado); una nave que solo requiere seis funciones en esa postura podría ser viable si requisitos restantes validados. B38 preserva funciones, no reserva garantizada. C44 añade seis perfiles (mando1, piloto1, técnico2, táctico/sensores dual1, sanitario1); no afirmar que cubran todos los huecos ni que un especialista sea universal; evaluar con agendas DEF-03. No sumar A/B/C ni convertir escenarios en frecuencia observada. Elevar cualquier necesidad sostenida al Maestro; no techo arbitrario.

## C. Ubicación y exclusividad

| Estado conceptual (no enum runtime) | Base naval | Sala | Infantería Estelar |
|---|---|---|---|
| Alojada/preparación | En Defiant o Enterprise según agenda, acceso y misión; mantenimiento propio/apoyo legítimo | Personal propio pendiente, preparación/seguimiento según necesidad | Plantilla independiente |
| Despliegue naval | Solo asignados, aptos y físicamente embarcados; no asumir38 por defecto | En Enterprise, distinta identidad | Puede permanecer en Enterprise |
| Misión conjunta | Naval según requerimiento, personal y capacidad reales | Distinto personal y conocimiento recibido | Subconjunto autorizado; pasajero/especialista no piloto |
| Regreso/recuperación | Ubicación y aptitud reales; descanso, salud, reparación y debrief | Informes legítimos | Retorno real, no disponibilidad instantánea |

Plantilla es destino, no presencia ni número de camas. No tripulantes en Enterprise y Defiant simultáneamente; apoyo prestado conserva identidad/adscripción y origen protegido. Censo ordinario verificado seis CSV 1080−24=1056, sin edición. Total naval definitivo pendiente de sala y auditoría; no calcular total combinado como definitivo. Dos referencias de asset Defiant son inventario sin validación; eslora y geometría, instalación sanitaria, capacidad de alojamiento, equipos, suministros, accesos, formación y vestuario a validar. No imponer perfiles de Ingeniería Enterprise ni materiales por canon.

## D. 28 casos de diseño

| Caso | Inyección abstracta | Criterio esperado |
|---|---|---|
| C01 | Seis departamentos | PASS recuento38/18 familias; ningún séptimo ni jefe por simetría. |
| C02 | Referencia antigua40 | Hipótesis no ratificada, no mínimo. |
| C03 | Censo previo | PASS1056 únicas ordinarias, no alta PED. |
| C04 | Comandante naval propone salida | CO Enterprise autoriza; no permiso propio. |
| C05 | Segundo naval asume por designación | Ámbito naval válido, no mando Enterprise. |
| C06 | Mando guardia T sin competencia | No puesto por grado. |
| C07 | CO embarcado dirige sala | Dirección orgánica por enlace viable; no presencia doble. |
| C08 | Piloto ausente | Relevo habilitado y asignado o déficit. |
| C09 | Apoyo CONN requerido a la vez | No cubrir dos tareas exclusivas. |
| C10 | Infantería embarcada | No tripulación naval ni piloto por adscripción. |
| C11 | Dos coordinadores embarcados | No sala simultánea. |
| C12 | Enlace perdido | Incertidumbre, mandato vigente y contingencia legítima. |
| C13 | Necesidad de cambiar objetivo | Reserva CO, no mandato inventado. |
| C14 | Reparación y operación simultáneas | Actores y recursos distintos si incompatibles. |
| C15 | Especialista sin sistema instalado | No capacidad por perfil. |
| C16 | Técnico de Enterprise prestado | Origen protegido, identidad única, no alta. |
| C17 | Sensores y Táctica simultáneos | No compartir actor incompatible. |
| C18 | COM ausente | Automático si viable, déficit profesional separado. |
| C19 | Médico único ocupado | No continuidad garantizada; derivación/limitación legítima. |
| C20 | Asistencia sin habilitación médica | No licencia por rango. |
| C21 | A32 frente ocho tareas | Déficit2/franja bajo hipótesis. |
| C22 | B38 alta72h | PASS nominal, sin margen pausa/frontera. |
| C23 | C44 más personal | Condicionado, no reserva universal. |
| C24 | Misión prolongada | Recalcular descansos/medios; no extrapolar 72h. |
| C25 | Holocubierta y formación | Agenda/mentor/acceso, evidencia S14/F11. |
| C26 | Recinto/asset no validado | No aforo, instalación o escala supuestos. |
| C27 | NPC observado o salida cinemática | Estado Core, no efecto por animación ni doble persona. |
| C28 | Nombre Hijos de Odín | Apodo informal exclusivamente; Infantería Estelar oficial. |

## E. 16 criterios futuros de aceptación — todos NOT_RUN

1. Censo por perfiles, ubicación y adscripción, ausencia de duplicados, sala incluida una vez en naval.
2. Cargos, rangos, competencias, permiso, asunción y suplencia legítimos.
3. Reserva CO Enterprise para despliegue/asignación/cambio de misión; continuidad dentro de mandato.
4. CONN autónomo, navegación y pilotaje según habilitación, estado y orden.
5. Planificación embarcada/sala con personas distintas y coordinación no omnisciente.
6. Ingeniería operación/mantenimiento, capacidades y recursos reales, apoyos con origen protegido.
7. Táctica/sensores con estado, conocimiento y autoridad, sin acción por narrativa.
8. Comunicaciones automáticas y atención humana diferenciadas, privacidad y recepción.
9. Medicina y aptitud, límites de competencia, confidencialidad y contingencia.
10. Agenda, relevos, descansos, ventanas exclusivas, tránsito, frontera y ausencias.
11. Comparación de alternativas, duración y disponibilidad efectiva en DEF-03/PED-03.
12. Formación S14/F11 y evidencia, no licencia automática.
13. Medios, inventario, acceso, geometría, vestuario y capacidad acreditada.
14. NPC persistentes dentro/fuera de cámara, voz/informes, cinemática sin doble efecto, Core autoritativo.
15. Separación Infantería Estelar y servicios ordinarios, sin duplicar prestados ni autoridad.
16. Dictamen independiente DEF-01 y siguientes; dos CSV al cierre PED-03, no implementación anticipada.

PASS únicamente de recuento, claves y aritmética documental. Sin prueba runtime, agenda definitiva, cobertura efectiva, mínima segura, N-1/N-2, plantilla definitiva ni sala dimensionada. DEF-02 pendiente de dictamen y autorización.


### Ratificación formal DEF-01 — 14/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7690087572). **DEF-01 RATIFICADA Y CERRADA EN DISEÑO, sin subsanaciones obligatorias; 2/9 fases ratificadas.** HEAD auditado `cc46cc947cefd5e606dd3ea98246890f4f058cd1`, [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49226128314). B ratificada como base provisional de38 plazas navales embarcables, no total naval definitivo, mínimo seguro, manifiesto, alta CSV ni aforo. Mando7, CONN6, Planificación embarcable2, Ingeniería13, Táctica7, COM3. 18 familias,38 claves únicas; mínimos1 C/2 TC/10 T/3 TJ/22 A contrastados con catálogo existente; no grados personales ni oficiales técnicos definitivos. Médico y asistencia bajo Mando administrativo con independencia clínica; no continuidad médica garantizada. CO Enterprise reserva despliegue y misión; segundo y guardia naval con competencias/asunción legítimas no mando Enterprise; sala DEF-02 pendiente, sin doble ubicación o censo. Auditoría independiente A32/B38/C44: testigo72h,24 titulares distintos en tres grupos de8 funciones altas,3 COM opcionales,11 otros no reserva universal; 576h nominales exactas frente432h de A si requiere ocho funciones, déficit144h; sensibilidad36h de relevos de pausa y12h frontera, sin cobertura efectiva ni extrapolación a misión prolongada. COM automático sin trabajo por mensaje ni obligación de tres operadores continuos; revisar polivalencia, criticidad y necesidad de los tres en DEF-02/03, igual que coordinación embarcada y apoyo sanitario, sin recorte ni refuerzo automático. DEF-03 debe resolver o explicitar límites de duración, pausas, frontera, competencia, bajas, recursos y cobertura antes del cierre; no suficiencia efectiva/N-1/N-2. 1056 ordinarias intactas, +0, seis CSV1080−24 exactas, mismos blobs. Infantería Estelar separada, Hijos de Odín apodo informal. NPC autónomos, seguimiento exterior voz, recinto exclusivo, cinemáticas, Core autoritativo; no activos/aforo certificados. 28 casos/16 criterios NOT_RUN. DEF-02 pendiente autorización específica, MUY ALTA: sala en Enterprise, personal propio justificado, conciliación con dos coordinadores embarcables, voz e informes autorizados sin micromanejo. Sin Codex/MSI, runtime, contratos, workflows, portal, fusión #288 ni otros sistemas. Prevalece sobre estados históricos de propuesta; preservar evidencias.
