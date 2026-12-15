# S05 — MED-07: consolidación, CSV y cierre de Medicina

**15/12/2026 | ALTA | Entrega a Control Maestro.** Autorización «Luz verde a Med7 completa». [MED-06 ratificada](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725351272), base `db98f56521cd4559251c434896b8bd3555dd7da5`. [CSV definitivo](./MED-07_CATALOGO_PLAZAS_MEDICINA.csv); [catálogo, jerarquía, cuadrante y QA](./MED-07_ANEXO_CATALOGO_JERARQUIA_Y_QA.md). Propuesta de cierre de diseño, no auto-ratificación ni inicio DC-01.

## 1. Decisiones ratificadas
| Fase | Acta | Consolidación |
|---|---|---|
| MED-01 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7724221325) |1 C exacto, Jefe Médico y Jefe Rama, tres agrupaciones, autoridad clínica y privacidad |
| MED-02 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7724370558) |+9 médicos asistenciales, base continua |
| MED-03 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7724517302) |+4 médicos,13 servicio, una baja conserva dos nominales |
| MED-04 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7724947729) |+2 psicología clínica, no Consejería independiente |
| MED-05 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725168986) |+17 EN y9 DG, instalaciones funcionales y formación |
| MED-06 | [Ratificación](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7725351272) |+4 DG,13 DG, calendario optimizado, suficiencia crítica condicionada |
| MED-07 | Pendiente |46 plazas individuales, sin nuevas decisiones de plantilla |

14 médicos incl jefe,2 psicólogos no médicos,17 enfermería y13 diagnóstico, total46. Una sola jefatura dual; no adjunto exclusivo, consejero, servicio de urgencias independiente, jefatura adicional o plazas administrativas. Rangos mínimos:1 C exacto,1 TC,17 T,17 TJ,10 A; ningún grado personal inferido. Profesionales de guardia plenamente cualificados, perfiles avanzados sólo si acreditados; no licencias por etiqueta.

## 2. Censo y conciliación
| Catálogo | Filas |
|---|---:|
|PUENTE_CATALOGO_PLAZAS_Y_RESERVAS.csv|66|
|ING_CATALOGO_PLAZAS_INGENIERIA.csv|348|
|GDO_CATALOGO_PLAZAS_GESTION_OPERACIONES.csv|151|
|SEG-08_CATALOGO_PLAZAS_SEGURIDAD.csv|484|
|TAC-07_CATALOGO_PLAZAS_TACTICA.csv|22|
|COM-07_CATALOGO_PLAZAS_COMUNICACIONES.csv|9|
|PED-03_CATALOGO_PLAZAS_DEFIANT.csv|48|
|PED-03_CATALOGO_PLAZAS_INFANTERIA_ESTELAR.csv|42|
|CIE-07_CATALOGO_PLAZAS_CIENCIA.csv|51|
| Medicina |46|
| Filas totales |1267|
| Duplicados exactos compartidos |−36|
| **Unión única** |**1231**|

36 coincidencias exactas BR-T1..6-02/04/05/06/07/08, ninguna otra colisión; las46 MED son altas netas de exportación, no nuevas plazas sobre MED-06. 1141 ordinarias+90 PED; 51 Ciencia+46 Medicina=97 Rama. Cinco sanitarios PED ya contabilizados, sin traslado ni doble reserva. No sumar Riker/Data por cargos institucionales a este subtotal ni confundirlo con población final. Ocho catálogos históricos intactos, Ciencia sólo cambia responsable_ref de CIE-JEFE (autorización explícita de acta MED-06). Base1185 únicas; nuevo total1231. 46 nombres Por asignar, grado real e historial vacíos; preservar nombres, grados, retratos, historiales e IDs web confirmados por conciliación plaza_id, no generar identidades.

## 3. Jerarquía
Capitán efectivo → MED-JEFE (Comandante exacto, chief_medical_officer, Jefe de Medicina y Rama Ciencias) → CIE-JEFE (Comandante, chief_science_officer) y los45 profesionales Medicina. MED-JEFE raíz local con vínculo institucional al Capitán efectivo (cargo existente; no sustituir por BR-MANDO ni inventar plaza del CO). Se materializa el enlace antes pendiente: CIE-JEFE.responsable_ref=MED-JEFE. Exactamente una celda de una fila de Ciencia modificada; otras50 filas y12 BR intactas, sin alterar nombre/rango/ID. 1172 referencias explícitas/59 raíces, sin ciclos ni huérfanos en unión. Las12 BR sensores/ciencia mantienen su fila literal y equivalencia orgánica de vista a CIE-JEFE, no sumar otra persona; departamento histórico Ciencias→Ciencia sólo vista. Primer Oficial coordina transversalmente, mando efectivo por autoridad real, no CSV. Responsables funcionales de cuidados, diagnóstico o guardia por competencia, mandato y agenda, no jefe ficticio. Interinidad médica TC sólo elegible y nombrado, proteger origen; aptitud y autoridad profesional separadas de grado. No crear IDs runtime ni nuevas reglas legales.

## 4. Horarios, instalaciones y condiciones de suficiencia
Reconstrucción desde CSV MED-07 vs126 celdas MED-06 exactas,46 agendas/1380 jornadas/11040h nominales; jefe240h sólo fixture de agenda propia, no franja fijada. 4 MC fijos/franja+1 flex,5 EN fijos/franja+2 flex,4 DG fijos/franja+1 flex,2 SM fijos A L–V/B X–D. Cuatro flex condicionados a aptitud y elegibilidad. Gamma corresponde al día civil siguiente. 108 guardias3/4/3,12 guardias4/4/4,6 guardias3/5/3; tras una baja de cada perfil mínimo2/3/2 nominales. No garantía N-1/N-2 integral, fronteras, tiempos de tránsito, especialidad avanzada, atención crítica, intervención ni capacidad real. 84h hipotéticas de transferencia adicionales no gratuitas. Carga ordinaria hipotética sin déficit nominal, tras baja EN78/126 (7590min si no diferible); punta tras baja por perfil MC72/EN120/DG72 y126 con algún déficit; dos bajas bajo mínimo114/120/114. Carga crítica acotada sólo hipótesis, no límite de demanda. Aplazar sólo tareas realmente diferibles, elevar carencia/refuerzo o derivar conforme autoridad. 21 EN alternativa si se exige toda carga ordinaria no diferible después de una baja, no aprobada. 15 MC/18 EN/15 DG fijos alternativas separadas si flex no aptos, no altas automáticas. No existe franja con excedentes conjuntos4/5/4; si misión requiere concurrencia de tres perfiles manteniendo margen, replanificar primero, no préstamo PED por defecto. Salud mental diaria programada, no especialista24h, ausencias dejan huecos. Formación46/46 ventanas en17 sesiones,207h alumno/76h30 medio/85h mentor hipotéticos; 9 sesiones EN déficit885min si no diferible; mentor/medios, competencia, carga y reserva global pendientes; no formación ejecutada.
Enfermería J,6 posiciones ordinarias+2 críticas+2 aislables,2 consultas generales+1 privada,1 intervención compleja, zona DG con2 posiciones; objetivo funcional, no aforo, cubierta, geometría, equipos o capacidad simultánea certificados. Rutas puente/alojamiento/hangar, acceso y privacidad, GDO recursos, ING mantenimiento, SEG apoyo autorizado; no duplicar Ciencia o PED. Vestuario azul y variantes sanitarias blanco/azul vigentes, PIP efectivo. CoreRPG autoridad única en estado, identidad, salud, memoria, agenda, recurso, permiso, consecuencias y persistencia; HOST/UE proyección, sin LOD causal ni IA autoritativa.

## 5. Puerta
Catálogo listo para dictamen y orden posterior de incorporación al portal; no mutar portal, código, runtime, contratos, workflows, otros sistemas, Codex/MSI ni fusionar. 30 oráculos futuros NOT_RUN; validación documental de catálogo, identidad, jerarquía y calendario ejecutada. MED-07 pendiente ratificación; después únicamente DC-01 auditoría transversal Rama Ciencias, con autorización expresa. No declarar cierre efectivo ni avanzar al complemento Mando antes de Control Maestro.

### Ratificación formal MED-07 y cierre de Medicina — 15/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7726071312). **MED-07 RATIFICADA; Medicina7/7 cerradas en diseño; Rama Ciencias14/15 ratificadas.** [CI PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49476942129). Catálogo Medicina46/18 campos, blob `af2b697919749ad4a949540e41a0f26899e0031b`; 14 médicos incl jefe,2 SM,17 EN,13 DG, mínimos1 C exacto/1 TC/17 T/17 TJ/10 A. Ciencia51,97 Rama; diez CSV1267−36=1231 (1141 ordinarias+48 Defiant+42 INF), ocho históricos intactos; única celda Ciencia CIE-JEFE.responsable_ref=MED-JEFE, nuevo blob `946917047e8135194472945a8beb4b3b288081c7`, restantes50 filas y12 BR exactas. 1172 refs/59 raíces acíclicas y sin huérfanos; equivalencia BR de vista validada. Jefatura dual una plaza/agenda bajo CO; CIE y45 MED subordinados. 46 agendas/1380 jornadas/11040h,126 celdas iguales,4 flex por día civil, no importador certificado. Preservar datos personales/IDs web. Suficiencia nominal crítica condicionada, déficits MED-06, competencias, medios, fronteras, formación no ejecutada e integración pendientes;30 oráculos NOT_RUN. Autorización propietario habilita DC-01 ALTA; no portal, runtime, otros sistemas, workflows ni fusión.
