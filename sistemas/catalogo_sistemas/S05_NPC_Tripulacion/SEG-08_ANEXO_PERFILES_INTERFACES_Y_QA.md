# S05 — SEG-08: perfiles, exportación, interfaces y verificación de cierre

12/12/2026. [Expediente](./SEG-08_CONSOLIDACION_CIERRE_SEGURIDAD.md). [Dictamen previo](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653549255). Catálogo descriptivo de diseño, no motor de personal, nuevo contrato, licencias o implementación. Todos los rangos mínimos, nombres y plazas derivados de SEG-01–07 ratificados. 

## A. Perfiles de puesto y tareas autónomas

Los códigos son referencias locales para relacionar el CSV con esta tabla; no son identificadores oficiales de puesto, habilidad o personaje. Todos pertenecen a Seguridad/Operaciones. Común: competencia F11, aptitud y autoridad vigentes, LEG/S22, privacidad y conocimiento parcial, S18, entrega, agenda, descanso, evaluación y familiarización Valhalla cuando proceda. Los códigos SEC citan unidades existentes solo como base curricular, no credencial. No todos los perfiles requieren idéntica licencia. 
| Código | Servicio / puesto | Plazas | Actividad y límite | Cualificación objetivo |
|---|---|---:|---|---|
| JEFE | Jefatura de Seguridad — Jefe de Seguridad y Segundo Oficial institucional | 1 | Dirección departamental, supervisión y representación; sucesión legítima F04, sin duplicar identidad. | SEG-01; SEC-101-U01/U04; F11; mando institucional cuando proceda |
| D1 | Dirección de guardia — Oficial al mando de Seguridad de guardia | 6 | Asignación, dirección efectiva y continuidad; autoridad de guardia, no mando institucional. | SEG-02; dirección y relevo; F04/F11; LEG/S22 |
| D2 | Dirección de guardia — Segundo de guardia / coordinación de campo | 6 | Coordina servicio ordinario, relevos, carga y entregas; sustituye solo con habilitación. | SEG-02; coordinación de campo; F11 |
| D3 | Dirección de guardia — Coordinación de avisos y seguimiento | 6 | Atiende avisos, registra fuente y asignación, deriva y entrega responsabilidad. | SEG-02; atención y registro; F11/S18 |
| PTJ | Patrullas y vigilancia — Jefe de binomio territorial | 60 | Organiza atención ordinaria, observación y asistencia; entrega, descanso y evidencia. | SEG-02; atención, dirección de pareja, SEC-201-U03/SEC-202-U04 |
| PA | Patrullas y vigilancia — Integrante de binomio territorial | 60 | Atención y asistencia ordinaria, comunicación y tareas autorizadas. | SEG-02; SEC-201-U03; atención y entrega |
| PMJ | Patrullas y vigilancia — Jefe de binomio móvil | 12 | Coordina atención flexible, asistencia y apoyos autorizados; no reserva libre simultánea. | SEG-02; dirección de pareja, atención flexible |
| PMA | Patrullas y vigilancia — Integrante de binomio móvil | 12 | Asistencia y atención flexible según agenda y orden legítima. | SEG-02; atención y entrega |
| ACD | Accesos y protección — Responsable de accesos y protección | 6 | Prioriza solicitudes, coordina GDO/ING y escala decisiones dentro de competencia. | SEG-03; S18; dirección y F11 |
| ACS | Accesos y protección — Oficial de seguimiento de accesos | 6 | Atiende y registra solicitudes, excepciones autorizadas y entrega; no decide por operar consola. | SEG-03; S18; registro y privacidad |
| ACJ | Accesos y protección — Jefe de binomio de accesos | 18 | Coordina atención y acompañamiento legítimo; no opera sistemas ajenos. | SEG-03; S18; atención y dirección de pareja |
| ACA | Accesos y protección — Integrante de binomio de accesos | 18 | Atención a personas y solicitudes legítimas, asistencia y registro autorizado. | SEG-03; S18; atención y entrega |
| ID | Incidentes y custodia — Responsable de incidentes y custodia | 6 | Asignación, continuidad de responsabilidad y coordinación de casos; no sanciona. | SEG-04; LEG/S22; dirección; F11 |
| IS | Incidentes y custodia — Oficial de expedientes y seguimiento | 6 | Registra referencias, plazos y entregas; consulta limitada; no adjudica. | SEG-04; LEG/S22; F11; privacidad |
| IJ | Incidentes y custodia — Jefe de binomio de atención inicial | 6 | Atención especializada, protección, informe y entrega legítima. | SEG-04; LEG/S22; atención inicial y dirección |
| IA | Incidentes y custodia — Integrante de binomio de atención inicial | 6 | Asistencia, observaciones legítimas y entrega; no prejuzga. | SEG-04; LEG/S22; atención inicial |
| CJ | Incidentes y custodia — Jefe de binomio de custodia | 12 | Coordina continuidad de cuidado, responsabilidad y entrega legítima. | SEG-04; LEG-05/S22; cuidado, relevo y dirección |
| CA | Incidentes y custodia — Integrante de binomio de custodia | 12 | Cuidado y atención, registro y entrega conforme autoridad vigente. | SEG-04; LEG-05/S22; cuidado y entrega |
| ED | Intervención y emergencias — Responsable de respuesta especializada | 6 | Asigna y coordina respuesta protectora ficticia, recursos y recuperación. | SEG-05; LEG/S22; dirección de rama; F11 |
| ES | Intervención y emergencias — Oficial de coordinación y continuidad | 6 | Comprueba disponibilidad, seguimiento, comunicaciones y entregas. | SEG-05; coordinación; LEG/S22 |
| EJ | Intervención y emergencias — Jefe de equipo de respuesta especializada | 18 | Dirige servicio de asistencia y protección ficticia, verifica capacidad y entrega. | SEG-05; SEC-202-U03/U04; dirección de equipo |
| EA | Intervención y emergencias — Integrante de equipo de respuesta especializada | 54 | Asistencia y protección abstracta, comunicación y recuperación. | SEG-05; SEC-202-U03/U04; preparación y asistencia |
| INVT | Investigación especializada — Investigador responsable de binomio | 13 | Contrasta fuentes, coordina entrevistas e informes autorizados; no decide culpabilidad. | SEG-04/07; LEG/S22; investigación, juicio, F11 |
| INVJ | Investigación especializada — Investigador | 13 | Revisa evidencias y versiones, documenta hechos y entrega informes; acceso limitado. | SEG-04/07; LEG/S22; investigación y privacidad |
| APTC | Apoyo departamental — Segundo jefe profesional de Seguridad | 1 | Planificación y calidad; candidato a interinidad formal, no Segundo Oficial automático. | SEG-06; dirección profesional e interinidad F04/F11 |
| APMAT | Apoyo departamental — Oficial de medios y disponibilidad material | 1 | Concilia estado, solicitudes y disponibilidad; GDO/ING conservan competencias. | SEG-06; S15/GDO/ING; inventario y seguimiento |
| APPREP | Apoyo departamental — Responsable de preparación profesional | 1 | Programa formación, mentoría, evidencias y medios; no otorga licencia automáticamente. | SEG-06; F11/mentoría; S14 condicionado |
| APAG | Apoyo departamental — Ayudante de despacho y agenda | 1 | Agenda, solicitudes, documentación pertinente y seguimiento; sin autoridad por cargo. | SEG-06; agenda, privacidad y coordinación |
| RG | Reservas especializadas — Reserva de dirección de guardia | 9 | Relevo habilitado de dirección; candidato a interinidad solo por acto válido. | SEG-07; dirección SEGd-01; F04/F11 |
| RD | Reservas especializadas — Reserva de dirección de rama | 9 | Relevo de campo/accesos/incidentes/respuesta solo con habilitación de función. | SEG-07; matriz de cualificación RD por función |
| RC | Reservas especializadas — Reserva de coordinación y seguimiento | 9 | Relevo de avisos/seguimiento según competencia y acceso; no sustituye T/TC. | SEG-07; matriz RC y privacidad |
| RPJ | Reservas especializadas — Jefe de binomio de reserva ordinaria | 15 | Relevo y apoyo autorizado de patrullas/accesos con cobertura de origen. | SEG-07; doble competencia SEG-02/03 y dirección |
| RPA | Reservas especializadas — Integrante de binomio de reserva ordinaria | 15 | Relevo y asistencia compatible SEG-02/03. | SEG-07; doble competencia SEG-02/03 |
| RIJ | Reservas especializadas — Jefe de binomio de reserva de incidentes y custodia | 9 | Relevo de atención/cuidado y continuidad según autoridad legítima. | SEG-07; SEG-04; LEG-05/S22; dirección |
| RIA | Reservas especializadas — Integrante de binomio de reserva de incidentes y custodia | 9 | Apoyo y relevo de cuidado y atención inicial según competencia. | SEG-07; SEG-04; LEG-05/S22 |
| REJ | Reservas especializadas — Jefe de equipo de reserva de respuesta | 9 | Relevo de respuesta especializada ficticia y recuperación. | SEG-07; SEG-05; dirección de equipo |
| REA | Reservas especializadas — Integrante de equipo de reserva de respuesta | 27 | Relevo y asistencia especializada dentro de competencia. | SEG-07; SEG-05; preparación y asistencia |

### Agenda y responsabilidad

Brixon y cuatro apoyo: trabajo de dirección, planificación, agenda, preparación y seguimiento de recursos; nunca autoridad nueva por puesto de ayudante. Guardia: recepción, asignación, cuidado, seguimiento y entrega; no hacer constar actividad solo para llenar tiempo. Investigadores: fuentes autorizadas, versiones, hipótesis, informes, entrega; juicio independiente. Reservas: formación y preparación compatible, relevo con cualificación y disponibilidad real; si ya comprometidas, descontar origen. Cualquier NPC puede comunicar necesidad de ayuda, descanso o incapacidad sin que el sistema invente culpabilidad. La sesión de formación ocupa agenda, sala y mentor, con evidencia de resultado; también se forma el personal de reserva. Perfil no es persona ni actor UE.

## B. Exportación y reglas de lectura

[CSV UTF-8](./SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv), coma y comillas dobles; primera fila cabecera, 484 filas de datos. No es manifiesto vivo ni esquema contractual. Campos:

| Campo | Semántica |
|---|---|
| plaza_id | Etiqueta SEG-07 única, local a esta documentación. No exponer en ficha de usuario ni usar como character_id. |
| nombre / rango | Brixon confirmado; demás Por asignar y rango vacío. No asignar rango real por mínimo. |
| rango_minimo_para_su_puesto | Rango mínimo del diseño. |
| division / departamento / servicio / puesto / especialidad | Agrupación funcional y título descriptivo; especialidad no es ubicación, permiso o licencia. |
| regimen / turno / franja / descanso_referencia | Patrón de referencia, no turno efectivo ni disponibilidad. R rota; Gamma SG usa día civil siguiente en fixture. |
| equipo_ref / responsable_ref | Agrupación de equipo y supervisión habitual de plaza; relación orgánica, no cadena autoritativa runtime. Vacío cuando no procede. |
| perfil_objetivo / bloque_origen | Referencia local a tabla A y bloque que aprobó la plaza; no otorgar habilitación. |
| historial | Vacío por diseño, no afirmar ausencia de antecedentes; poblar solo desde historial autorizado. |

Origen: 342 filas R a partir de las 57 etiquetas A1 del cuadrante SEG-07 ×6, conservando nomenclatura, 141 SG con prefijos y rangos A2 (RG/RD/RC/RP/RI/RE, INV, AP) y JEFE. R jefe de binomio supervisado por responsable de servicio; integrante por jefe de su unidad; responsables R por SGd-01, SGd-01 por JEFE. SG equipo por jefe del mismo equipo y sus responsables por JEFE; coordinación efectiva con guardia cuando asignados. No crear supervisión orgánica nueva por exportación. Para evitar ambigüedad, RG/RD/RC llevan sufijo -1 conforme fixture; no confundirse con RM/RC del puente. Agrupación territorial y equipos solo etiquetas ya ratificadas, no planos ni rutas. Las fichas web deberán omitir los campos internos, no exponer nóminas de disponibilidad real ni expedientes privados, mostrar historial cuando exista acceso. Nombres de todos los no confirmados se resuelven en flujo posterior S21 y materialización Core; no auto-generar. 

## C. Interfaz y propietario de cada responsabilidad

| Dominio | Aporta / recibe | Frontera |
|---|---|---|
| CoreRPG / S05 | Identidad, agenda, estado, órdenes autorizadas, resultados y persistencia; requisitos por plaza | S05 no mantiene WorldState ni manifiesto paralelo. |
| F04/F11 / S04 | Autoridad, nombramiento, sucesión, grado, aptitud aplicable, evidencias/mentoría | Curso/puesto no concede cargo, grado o habilitación. |
| S18 / S12 / S02 | Identidad y permiso, tránsito físico/estado, interacción y consola | S18 ALLOW no es apertura física, no contraseña por texto, no segunda identidad. |
| SEG-04 / LEG / S22 | Caso único, evidencia, competencia, protección/custodia, revisión y decisión | Seguridad investiga y ejecuta; no condena ni crea sanción; Rourke no juez. |
| S06 / S16 / S07 | Relaciones, vida y necesidades, tareas/misiones y conocimiento | Opinión/rumor no hecho ni condena; no cortar descanso para simular escena. |
| S15 / GDO / ING | Estado y custodia única de objeto, aprovisionamiento y mantenimiento | No duplicar medios, ni generar stock, ni sustituir técnico. |
| Medicina / F04-P04 | Atención y aptitud, necesidad clínica y privacidad | No diagnóstico por Seguridad ni aislamiento como detención. |
| S14 / F11 | Formación compartida, reserva y resultado evaluado | No agenda de sala ficticia, ni mejora automática, ni fijar número global. |
| TÁCTICA / MANDO / Comunicaciones | Defensa de nave, órdenes y enlace; suplencia legítima con origen protegido | No usar seis TÁCTICA ni otros departamentos como reserva ordinaria; no iniciar Táctica. |
| PED | Unidad separada, apoyo si presente y autorizado | No contar Marines/Defiant en plantilla ordinaria, solo CO efectivo autoriza despliegue. |
| S21 | Nombre de NPC cuando se cree identidad legítima | No generar 483 identidades desde CSV. |
| HOST / UE / portal | Proyecciones autorizadas, relevancia, interacción, visualización | No ejecutar autoridad, mutar rango, duplicar actor o generar hechos por UI. |

## D. Comprobaciones ejecutadas

- Lectura de A1 del cuadrante SEG-07: 57 plazas por turno; multiplicación por seis =342. Generación explícita de 141 SG y JEFE, 484 filas únicas. Rango mínimo {"C":1,"TC":16,"T":47,"TJ":207,"A":213}; regímenes {"Agenda propia":1,"Rotatorio 3×3":342,"Servicio General 5×8":141}; origen {"SEG-01":1,"SEG-02":162,"SEG-03":48,"SEG-04":60,"SEG-05":84,"SEG-07":125,"SEG-06":4}. No referencias de supervisor huérfanas. Una identidad nominada, 483 Por asignar, una graduación personal, 484 historiales vacíos. 18 campos por fila, UTF-8, valores escapados.
- Conciliación con dictamen: 484=342+141+1; 141=111+26+4; 359+125=484; 553+484=1037; 342×168+141×240=91296h sin Brixon. Sin plazas nuevas. Cada turno 57. 126 guardias y patrones/descansos se recuperan de SEG-07, no se afirma nueva ejecución de pruebas de campaña.
- Verificación de referencias de perfil y de responsables dentro del propio catálogo, sin atribuirles autoridad real. CSV es exportación de diseño; el workflow documental vigente valida Markdown/JSON, no CSV; su contenido se comprueba por generación y lectura independiente, sin cambiar workflow. Sin inspección del portal, código CoreRPG, assets, ejecución de UE ni integración. 
- Las 48 situaciones y 15 oráculos SEG-07 siguen válidos con límites; no repetirlos ni declarar PASS funcional. Validación posterior de archivo publicado y enlaces en entrega.

## E. Pendientes y condiciones de aceptación futura (NOT_RUN)

| ID | Dependencia / prueba requerida | Resultado exigido |
|---|---|---|
| Q01 | Materialización Core/S21 de plazas y nombramientos | 484 referencias de diseño conciliables; una identidad por asignación, no NPC duplicado; nombramiento y mínimos verificados, nombre confirmado conservado. |
| Q02 | Autoridad F04 y sucesión | Brixon único, SGd-01 de guardia, TC interino solo acto válido; origen y mando institucional separados. |
| Q03 | Cualificaciones F11 y matriz reserva | Perfil real acreditado por función, RG/RD/RC/RP/RI/RE no comodines; verificar competencia antes de relevo. |
| Q04 | Agenda, pausas, vacaciones, bajas, recuperación | Cobertura y descanso reales, exclusividad de actor/medio, huecos/colas medidos; no certificación N-1/N-2 por censo. |
| Q05 | Tránsito y entrega de frontera | Ruta válida, tiempo y receptor efectivo; no teletransporte, distinguir entrega y asignación. |
| Q06 | Investigación A/B/G y custodia | Atención e investigación según autoridad, continuidad cuidado y entrega, recursos, privacidad y capacidad física/Medicina; carencia explícita. |
| Q07 | LEG/S22 | Protección/detención/sanción separadas; 2/8/24h y revisiones conforme norma, cese legítimo y reloj persistente; no justicia por rango. |
| Q08 | S18/S12 | Permiso vs apertura y tránsito, daño/medio/ocupación real, sin segunda identidad. |
| Q09 | S15/GDO/ING | Objeto único y custodia distinta de propiedad; estado real y mantenimiento, no stock inventado. |
| Q10 | S14/mentoría | Reserva real, sesión lógica, resultado/evidencia individual y colectiva, interrupción y cobertura origen, sin XP/licencia/ascenso automático. |
| Q11 | Capacidad compartida holocubierta | Demanda global S05, ocio, otras ramas, instructores y mantenimiento; calcular número tras completar S05. |
| Q12 | Integración Táctica | Seis titulares puente no duplicados; continuidad crítica y préstamo legítimo, no predimensionar ni iniciar aquí. |
| Q13 | PED, Ingeniería, Medicina y GDO | Autoridades, recursos y adscripciones separados; Marines ausentes cero apoyo; no personal duplicado. |
| Q14 | Activos/arquitectura | Validar complejo funcional, brig, capacidad, permisos y medios; sin geometría/compra aprobada aquí. |
| Q15 | Vestuario UE | Máscaras/materiales, PIP/comunicador, equipar/retirar/re-equipar, LOD/cloth cuando proceda, persistencia; no inspeccionado. |
| Q16 | HOST/UE/portal | Solo lectura/proyección autorizada, fichas sin ID interno visible, rango real vs mínimo, historial autorizado, sin datos ficticios. |
| Q17 | Persistencia Core | Save/load de agenda, autoridad, caso, custodia, sesión y evidencia sin reinicio/duplicación; proyección no autoritativa. |
| Q18 | Conciliación transversal S05 | 1037 parcial, PED separado, demás servicios y cargos pendientes; control global antes de integración. |

Resultado: entrega documental lista para revisión del Control General Maestro. Pendientes reales: no garantía de suficiencia, disponibilidad, licencia, instalaciones, integración ni runtime. SEG-08 no ratificado por quien desarrolla; Táctica no iniciada.

### Ratificación SEG-08 y cierre definitivo del Departamento de Seguridad — 12/12/2026
[Acta oficial de ratificación del propietario y Control Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7653745399). El propietario ratifica expresamente SEG-08 y ordena cerrar el Departamento de Seguridad tras auditoría favorable del HEAD `ab09fa398d8ff6798fb6655834abe192068cc63b` ([CI documental PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/48988023436)). **SEG-08 RATIFICADA EN DISEÑO. SEGURIDAD CERRADA DOCUMENTALMENTE, SEG-01–08 (8/8).** Incremento SEG-08 = 0. Se ratifican organigrama, cadena de autoridad e interinidad, 37 perfiles profesionales, tareas NPC, rangos mínimos, regímenes, formación y programa funcional de instalaciones, medios, vestuario, interfaces y catálogo exportable de 484 plazas. **484 efectivos de Seguridad: 342 R, 141 SG (111 reservas, 26 investigación y 4 apoyo), 1 Brixon agenda propia; mínimos 1 C/16 TC/47 T/207 TJ/213 A. Unión parcial Enterprise 1037 = 48 puente +342 ING fuera +145 GDO fuera +18 reserva Mando +484 Seguridad**, sin duplicar titulares de puente, prestados, interinos, PED ni actores UE. No es censo final. 57 R/guardia; A/B88–101 y Gamma85–98 programados nominalmente; 91.296 h-persona/42 días sin Brixon. Se conserva A3 SEG-07 exclusivamente; sin nuevos incrementos ni reapertura documental. CSV auditado: 484 filas únicas,18 campos,37 perfiles,1 Charles Brixon confirmado con rango comandante,483 Por asignar y rango real vacío,484 historiales vacíos,0 supervisores huérfanos,0 ciclos,0 discrepancias con los recuentos de perfiles,342 etiquetas R coincidentes con cuadrante. No generar identidades ni historias, ocultar IDs internos en ficha, separar rango real y mínimo. CSV de diseño no contrato ni manifiesto runtime, no modificación del portal. Formación lógica en holocubiertas según dictámenes SEG-06/07, fixture 364,5h sala/42 días, no número global ni agenda acreditada; dimensionado transversal al cierre S05. Se mantienen los 18 criterios futuros NOT_RUN y déficits/condicionantes SEG-07: cualificaciones, pausas, concurrencia, ausencias, interinidad, tiempos y entregas físicas, medios, brig, capacidad clínica, agenda formación y coordinación Táctica; no certificación suficiencia efectiva/N-1/N-2 ni implementación. Sin trabajos documentales adicionales de Seguridad salvo conciliación transversal S05 o evidencia futura que justifique revisión. **Siguiente departamento: Táctica**, conforme a orden de desarrollo, pendiente de autorización específica de inicio; preservar seis titulares de TÁCTICA ya incluidos en 48 puente, distinguir Seguridad/Táctica/Marines. PR #288 permanece abierta para desarrollo de S05; no cerrar ni fusionar PR. Sin Codex, MSI, implementación, contratos, workflows, fusión, ni modificación #274/#320/#321/S14/CoreRPG/portal.
Esta resolución prevalece sobre estados históricos de entrega, propuesta o espera de dictamen. Conserva el contenido auditado y las cifras históricas SEG-01–07.
