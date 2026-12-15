# MED-05 — Anexo B: instalaciones, medios, formación, vida cotidiana y QA
[Expediente](./MED-05_ENFERMERIA_DIAGNOSTICO_INSTALACIONES_MEDIOS_FORMACION.md) | [Cuadrante](./MED-05_ANEXO_DOTACION_CUADRANTE_Y_CARGA.md). Diseño de RPG, no medicina real.
## 1. Capacidad funcional propuesta, no plano
[Distribución Valhalla](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md): enfermería J prioritaria, ubicación concreta por decidir. No imponer cubierta F de Ciencia a Medicina. Proponer circuito central accesible desde puente, puestos, alojamiento y transporte/hangar; entrada asistencial y circuito de aislamiento diferenciados si arquitectura permite, consulta con privacidad acústica y visual, acceso clínico autorizado; rutas/transporte real, no teletransporte. 
| Espacio/capacidad candidata | Cantidad funcional | Límite |
|---|---:|---|
| Posiciones de ingreso ordinario |6| No todas utilizables sin personal y medio |
| Posiciones críticas |2| Competencia, cuidados, recursos y tiempo específicos |
| Posiciones aislables independientes |2| No compartir casos incompatibles; verificar segregación |
| Consultas generales |2| No camas de ingreso, agenda y privacidad |
| Consulta privada (SM/medicina) |1| Uso compartible, no simultáneo; no acceso por rango |
| Espacio de intervención compleja |1| No sumar como cama; uso exclusivo y cualificación |
| Diagnóstico clínico |1 zona,2 posiciones| No dos pruebas por cada operador; muestras y custodia segregadas |
| Recepción, apoyo y almacén |1 circuito funcional| GDO inventario, accesos; no nuevas plazas |
| Expansión auxiliar | Sin número | Sólo espacio autorizado con medios y personal trasladados, no holocubierta clínica automática |

Diez posiciones de atención/ingreso (6+2+2) es objetivo preliminar de distribución, no canon ni capacidad existente. Comparar testigo tranquilo2 ordinarios, ordinario4 ordinarios+1 crítico+1 aislado, punta8 ordinarios+3 críticos+3 aislados: 14 solicitudes incompatibles con10 posiciones (2 ordinarios/1 crítico/1 aislamiento sin posición aun antes de personal). Alternativa 8 (4+2+2) no margen ordinario en testigo; 12 (8+2+2) mejora ordinario pero deja déficits críticos/aislamiento en punta; no predeterminar tasas ni tamaño real. Si dos críticos requieren dos profesionales de cuidados exclusivos cada uno, cuatro EN quedarían ocupados y faltarían relevo y respuesta: camas no implican capacidad. Si dos solicitudes precisan el único espacio de intervención, una espera/deriva según riesgo; dos pruebas y un medio compatible no se duplican; recurso averiado reduce capacidad. Consulta privada SM/medicina: no ceder información al entorno, reservar tiempo y tránsito; A/B sucesivos no garantizan sala disponible. No fijar equipamiento clínico real ni técnicas. 
## 2. Medios y dependencias
[Modelo médico](../../gameplay/medical/medical_state_model.json) facility_fields sickbay_capacity,medical_staff_available,beds_available,critical_care_capacity,supplies,isolation_capacity,overflow_locations; separación condición real/diagnóstico conocido. [Inventario](../../gameplay/logistics/resource_inventory_state.json): Core posee disponibilidad/condición/cantidad fuente/ubicación/reservas, medical_supplies y energía/insumos finitos. Instrumental ficticio (tricorder médico, biocamas, diagnóstico, instrumental de intervención y protección) según configuración real y autorización; no cantidades canónicas, reposición ilimitada ni simulación de curación. Médico indica/interpreta; DG opera prueba autorizada/custodia, EN cuidados; Ingeniería mantiene/calibra/repara medios técnicos, GDO aprovisiona y reserva, Seguridad accesos y apoyo permitido, MANDO recursos y coordinación, no diagnóstico por rango. No duplicar laboratorio Ciencia ni medio de Defiant/INF; clínica a bordo y apoyo exterior sólo con origen protegido. CoreRPG estado, agenda, autoridad, recursos, resultados y persistencia; HOST/UE proyección, voz e interacción; no motor/contrato nuevo. 
## 3. Formación testigo coordinada
Un refresco hipotético 4h +30min tránsito por persona, no periodicidad ni habilitación. Leer calendario CIE-06 y PED-03 y excluir sus días de curso (1, 2, 3, 4, 5, 6, 7, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 31, 32, 33, 38, 39, 40), Gamma civil siguiente también excluido. No reconciliación global SEG/TAC/COM/ING/GDO/ocio. Selección voraz por menor nº de ventanas, preferencia a misma sesión y mayor cobertura, máximo un alumno por familia (MC/EN/DG/SM/jefe), no dos sesiones simultáneas, no afirmar óptimo. Ventana alumno y medio100–370, mentor85–385, relativo a franja, tránsito de alumno incluido, no mentor asignado. Sólo retirar DG cuando hay3; MC≥2 y EN≥3 restantes, no preservan necesariamente redundancia ante baja adicional o carga no diferible. Jefe y SM curso sólo si citas/autoridad/tareas realmente reordenables. 
| Día | Franja | Alumnos | MC restantes | EN restantes | DG restantes |
|---:|---|---|---:|---:|---:|
|8|A|EN-A5, SM-1, MED-J, MC-A2|2|3|2|
|8|B|MC-B4, EN-B2|2|3|2|
|8|G|MC-G4, EN-G5|2|3|2|
|9|A|MC-F1, EN-F1|3|3|2|
|9|B|EN-B3|3|3|2|
|9|G|MC-G3, EN-G4|2|3|2|
|10|A|EN-A4|3|3|2|
|11|A|EN-F2, MC-A3|2|3|2|
|11|G|EN-G3|3|3|2|
|12|A|EN-A3|3|3|2|
|12|B|EN-B5, MC-B2|2|4|2|
|34|G|DG-G2, MC-G1, EN-G1|2|3|2|
|35|A|DG-A2, EN-A1, MC-A4|2|3|2|
|35|B|DG-B2, EN-B1, SM-2, MC-B1|2|3|2|
|41|G|DG-G3, EN-G2, MC-G2|2|3|2|
|42|A|DG-A3, EN-A2, MC-A1|2|3|2|
|42|B|DG-B3, MC-B3, EN-B4|2|3|2|
39/42 alumnos distintos programados, 175.5h agenda alumno, 76.5h medio, 85h mentor condicional. Pendientes de ventana protegida: DG-G1, DG-A1, DG-B1; no fingir cumplimiento total ni usar libres, replanificar en MED-06. Objetivo global42×270=189h alumnos. Todas las ventanas dentro de agenda, sin duplicar alumno. No certificar medio, mentor/competencia, aforo o disponibilidad real de pacientes. Si un médico sale con3, quedan2 y pierde redundancia; una baja adicional deja1. EN con4 queda3, su capacidad programable235 frente A360/B300, déficit125/65 si no diferible, con baja adicional no relevo de dos funciones; no aprobar curso si no cabe. DG con3 queda2, si otra baja queda1 sin relevo. SM único en curso deja145 min netos frente355, déficit210 si carga independiente; jefe neto145 frente340,195 déficit. Mentor300min consume agenda propia, no autoevaluación ni relevo gratuito; si sólo existe instructor imprescindible, reprogramar. MED-06 cruzará mentoría, tránsito, tiempos indivisibles, medios y carga y podrá usar horizonte distinto. 
## 4. Vestuario y vida cotidiana
[Política vestuario](./POLITICA_VESTUARIO_REGLAMENTARIO_Y_TRABAJO.md): Ciencias azul #297C9A, Medicina variantes sanitarias blanco/azul aprobadas; médico y psicología azul reglamentario o variante clínica según actividad, enfermería variante sanitaria, DG azul/protección conforme tarea, jefe azul de mando de rama, PIP grado real, comunicador según reglamento. No diseño nuevo ni activo validado. Protección/asepsia ficticia según actividad y recurso, no equipar instantáneamente; ropa de descanso/ocio, comidas, higiene, relaciones y aficiones con agenda real. D/E residencia según asignación, rutas seguras, privacidad clínica, no pacientes/actividad artificial por visibilidad. S14/F11 acreditación por evidencia válida, no asistencia sola. 

## 5. 42 oráculos futuros — NOT_RUN
| Caso | Resultado esperado |
|---|---|
|01|MED-04 ratificada,16 existentes +26 =42 Medicina,1227 diseño.|
|02|17 EN 3 T/14 TJ;9 DG 3 TJ/6 A, sin grado real inventado.|
|03|14 médicos y2 psicología intactos, jefe dual único.|
|04|Cinco PED ya censados, CSV1185 intacto.|
|05|42 agendas/1260 jornadas/10080h, jefe testigo.|
|06|EN cinco fijos/franja+dos flex,120 de4/6 de5.|
|07|Flex G/A/B, descansos16/48, fijos16/64; elegibilidad real.|
|08|17 mínimo 84 jornadas/semana,16 insuficiente;18 fijos alternativa.|
|09|Dos funciones EN con relevos y ventanas sin colisiones; no hueco oculto.|
|10|EN pérdida1≥3, pérdida2 déficit explícito.|
|11|EN carga ordinaria/punta y coausencias, no saldo promedio.|
|12|DG tres por franja,108 de2/18 de3.|
|13|DG pérdida1≥1, sin garantía relevo; revisar criterio.|
|14|No médico/EN como DG simultáneo, sólo habilitación/origen.|
|15|Pruebas no diferibles, resultados y permisos reales.|
|16|Interinidad/expedición consume agenda, origen protegido.|
|17|Fronteras y tránsito reales, no horas extra gratuitas.|
|18|Diez posiciones 6+2+2, no doble contar consulta/intervención.|
|19|Críticos/aislamiento limitados por competencia, medios y cuidado.|
|20|Consulta privada compartida por agenda y permiso.|
|21|Enfermería J, cubierta y geometría pendientes.|
|22|Medio exclusivo no se duplica, avería reduce capacidad.|
|23|Expansión auxiliar sólo autoridad/recursos reales.|
|24|No laboratorio clínico duplicado con Ciencia.|
|25|GDO inventario y reserva; ING reparación, no diagnóstico.|
|26|No replicación infinita ni cantidad inventada como canon.|
|27|Protección y acceso legítimos, SEG/LEG.|
|28|Formación alumnos únicos dentro de agenda, pendientes explícitos.|
|29|PED/CIE fechas contrastadas, no reserva global.|
|30|Mentor real competente, no alumno o recurso imprescindible.|
|31|Curso y baja simultánea, no declarar cobertura ficticia.|
|32|Vestuario azul/blanco aprobado, PIP real, sin nuevo activo.|
|33|Descanso/vida cotidiana real, no NPC inmóvil.|
|34|Aptitud y confidencialidad MED-01/04.|
|35|NPC y jugador paridad, fuera de cámara mismo estado.|
|36|Core autoridad y persistencia, no segundo motor.|
|37|HOST/UE proyección, no LOD causal ni cura por animación.|
|38|F11 evidencia permitida, no datos íntimos.|
|39|Ausencias/recursos y alternativas pendientes MED-06.|
|40|Sin suficiencia clínica, N-1/N-2 integral, aforo o integración certificada.|
|41|No CSV hasta MED-07, no portal ni datos inventados.|
|42|Dictamen independiente, MED-06 sólo autorización posterior.|
Ejecución documental de cuadrantes, alternativas, ausencias y ventanas; oráculos no ejecutados en runtime. No demanda medida, clínica efectiva, medios, geometría, credenciales, rendimiento o integración acreditados. 
