# S05 — INF-03 anexo B: recursos ficticios, instalaciones, vida cotidiana y QA

14/12/2026 | [Expediente](./INF-03_PREPARACION_EQUIPAMIENTO_INSTALACIONES_VIDA_COTIDIANA.md) | base `eba11ad343c8880a1a7c78735339b1235cc70a72`. Requisitos de juego, no plano constructivo, catálogo de armas reales, procedimiento clínico ni ejecución.

## A. Requisitos de espacios

| Función | Propuesta y dependencia | Límite |
|---|---|---|
| Mando y coordinación INF | Despacho compacto y zona común de reunión/preparación, accesible según permisos | No segundo puente, no Sala Control Misiones naval duplicada, no jefe PED. |
| Recursos propios de juego | Zona restringida de custodia y revisión de disponibilidad; S15/S18, apoyo GDO/ING | No planta, detalle de seguridad física real, cantidad, medios o activos acreditados. |
| Preparación/formación | Zona común y recursos S14/gimnasios existentes por agenda | No holocubierta exclusiva sin demanda, no técnicas reales, no aforo. |
| Sanitaria | Apoyo clínico en instalaciones autorizadas Enterprise o de misión | No clínica nueva acreditada, recursos y privacidad reales. |
| Camarotes y ocio | Camarotes habituales Enterprise según rango real y capacidad; comedor, ocio, deporte, jardines D/E candidatos | No barracón obligatorio, no reservar espacio por organigrama, no asignar cubierta exacta. |
| Acceso al recinto PED | Tránsito hacia Defiant exclusiva bajo deflector, no megahangar | Visita compatible según S18, no mapa de acceso ni cambio de arquitectura. |
| Alojamiento exterior | Personas realmente asignadas, recursos/descanso/higiene/atención según capacidad | No camas por plantilla, 51/59 sólo aritmética condicionada con43 navales. |

Inventario histórico holodeck Galaxy6,08×10,76×4,90m envolvente (65,4208m²), no área útil, altura superior a4m nominal de cubierta: requiere encaje multicubierta/QA; Voyager sin escala validada. Enfermería D 24,64×38,70×3,04m envolvente rectangular 953,568 m² (aprox. 953,6 m²), no capacidad ni clínica INF. Reutilizar derivados compatibles con Galaxy Refit A2; no alterar originales, no tomar Centro Táctico o megahangar por nombre. Ubicación candidata próxima a recinto PED frente a servicios/Mando: comparar tiempo real de tránsito, accesibilidad, privacidad, convivencia, carga de recursos y recorridos con S12; sin planos, cotas o activos. No definir número de habitaciones, consolas o camas sin ocupación real. Revisión holocubiertas global S05 al cierre, no declarar espacio libre por agenda aislada.

## B. Matriz de vestuario y actividad cotidiana

| Actividad | Vestuario / recurso | Condición |
|---|---|---|
| Servicio INF y reuniones | Uniforme específico táctico UE5 indicado | Paquete no inspeccionado; distinto de naval/SEG, colores exactos pendientes. |
| Revisión y trabajo | Uniforme/ropa de trabajo o protección compatible según actividad | No prenda o protección inventada, no equipar por animación. |
| Formación lógica | Ropa adecuada a actividad y medio autorizado | No confundir simulación con estado real. |
| Clínica | Vestuario y protección conforme función y medio | Autoridad clínica, no acreditar medio. |
| Descanso/ocio/deporte | Ropa personal/deportiva según reglas y recursos | No uniforme permanente, identidad persistente. |

PIP según grado real, estándar existente, sin parche oficial Hijos de Odín. Inspección pendiente de licencia, versiones, materiales, compatibilidad MetaHuman, anclajes, colisiones/cloth, LOD y persistencia. No nuevos assets ni MSI en fase. Rutina de referencia SG: camarote → comida/servicio y pausas → formación o revisión según agenda → descanso/ocio; itinerario y horarios reales en Core, no actividad fija. NPC se relacionan, entrenan y descansan aunque no sean visibles, no actor 3D permanente, no fabricar incidentes para llenar sala. Jugador puede observar o conversar según permiso y agenda; no control directo ni acceso universal; misión fuera de cámara, voz/informes autorizados. 
## C. Interfaces y recursos

S15/contrato objeto persistente: tipo, instancia, propietario, ubicación, estado e historial distintos; reserva y transferencia en Core, no inventario duplicado. Acceso S18 propone decisión, apertura física S12 separada, no identidad por uniforme, alias o voz. S14/F11: simulación, evidencia, evaluación y cualificación según reglas; no licencia automática. Medicina: aptitud, personal, camas/medios reales, diagnóstico conocido vs condición, datos privados. ING/GDO conservan mantenimiento y logística, apoyo autorizado con origen protegido, no reposición por replicador ilimitado. CO reserva misión y despliegue, comandante INF dirige personal, comandante naval su nave, sala informa, SEG conserva servicio. S02/S19/HOST/UE proyectan, Core único autoritativo, persistencia de objeto/persona/orden/resultado, no evento o estado nuevo. LEG/S22 disciplina y garantías, no sanción por indisponibilidad no culpable. 
## D. 34 casos de diseño
| Caso | Inyección abstracta | Criterio |
|---|---|---|
|C01|Base37 +5|42 claves, 1 C/2 TC/10 T/29 TJ, no altas CSV.|
|C02|Censos previos|1056 y48 intactos.|
|C03|Responsables E/F|Incluidos una vez.|
|C04|Selección TJ|Experiencia y competencia acreditadas, no novatos.|
|C05|Médico T|Grado no licencia; independencia clínica.|
|C06|Asistencia TJ|No equivale a médico.|
|C07|Recurso solicitado|Autoridad, reserva, condición y existencia reales.|
|C08|Tipo vs instancia|Identidad y agregado no duplicados.|
|C09|Transferencia|Mismo objeto y ubicación/propietario actualizados.|
|C10|Reserva concurrente|Stock disponible real, no doble asignación.|
|C11|Daño/pérdida|Estado/historial, no copia automática.|
|C12|Reparación|Dominio competente, no licencia por perfil.|
|C13|Acceso zona|Permiso no entrega de recurso ni apertura física.|
|C14|Visitante|No acceso universal a clínica o depósito.|
|C15|Dos ventanas E|Separación nominal condicionada, no promedio.|
|C16|Ausencia E-A1|Déficit/cola legítima, origen protegido.|
|C17|Punta formación|Retirar agenda o reprogramar.|
|C18|Mentor alumno|No autoevaluación; sesión distinta.|
|C19|S14 REAL/HOLÓGRAFO|Efecto de juego simulado no estado real.|
|C20|Curso superado|No licencia o ascenso automático.|
|C21|Capacidad holocubierta|No aforo por envolvente; agenda global pendiente.|
|C22|D8 8 INF|Manifiesto hipotético, no aforo.|
|C23|D29 16 INF|Manifiesto hipotético, no aforo.|
|C24|Médico fuera|No disponibilidad Enterprise por identidad.|
|C25|Médico ausente|Asistencia no equivalente, apoyo legítimo o déficit.|
|C26|Clínica nocturna|No cobertura testigo.|
|C27|Privacidad sanitaria|Sólo restricciones pertinentes autorizadas.|
|C28|Retorno tardío|No recuperación por fecha o escena.|
|C29|Vida cotidiana|Agenda real, no actor 3D causante.|
|C30|Uniforme especial|Paquete pendiente inspección, PIP grado real.|
|C31|Hijos de Odín|Apodo no identificación institucional.|
|C32|Jugador ausente|Misión autónoma, voz autorizada, sin vídeo.|
|C33|SAVE/LOAD|No repetir objeto, persona, misión o evidencia.|
|C34|Puerta de control|Dictamen INF-03, PED-02 no iniciada.|
## E. 18 criterios futuros — NOT_RUN
1. Censo42 provisional, 37 preservadas+5 nuevas, responsables únicos, 1056/48 intactos.
2. Autoridad, selección, mínimo/grado real, competencias y designación.
3. Objetos/recursos con contabilidad e identidad persistente, sin duplicación.
4. Reserva, disponibilidad, transferencia y condición reales, reparación competente.
5. Acceso y custodia según S18/S15, permiso no apertura física ni entrega automática.
6. Carga, ventanas, pausas, ausencias, origen protegido y déficits explícitos.
7. Formación de 42, mentor distinto, medio/agenda y cualificación verificables.
8. S14 REAL/HOLÓGRAFO, evidencia individual F11, no efectos ficticios reales.
9. Aptitud clínica, asistencia dentro de competencia, privacidad y garantías.
10. Manifiesto real, ubicación única, capacidad/recursos clínicos y habitables.
11. Vida cotidiana, preparación, descanso, recuperación y actividad persistente.
12. Instalaciones propias proporcionadas y recursos compartidos sin duplicar; aforo validado.
13. Uniforme, PIP real, protección y activos compatibles.
14. Autonomía, voz autorizada, sin control remoto, vídeo exterior o hechos inventados.
15. Separación de ámbitos CO/DEF/INF/SEG/sala, sin préstamos duplicados.
16. Core autoritativo, HOST/UE consumidores, SAVE/LOAD sin doble consecuencia.
17. Ratificación independiente INF-03 y coordinación PED-02, sin avance automático.
18. Auditoría PED-03, dos CSV, recursos y concurrencia global, sin suficiencia efectiva anticipada.

PASS documental sólo recuento, reconstrucción de agendas y asignación nominal de grupos bajo hipótesis; no ejecución, credenciales, aforo, medios, N-1/N-2 ni integración. PED-02 no iniciada.

[Acta INF-03 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7696529099): corrección editorial de envolvente rectangular, no área útil; sin cambio de conclusiones. PED-02 [entregada](./PED-02_COORDINACION_CONJUNTA_MISIONES_AUTONOMAS.md).
