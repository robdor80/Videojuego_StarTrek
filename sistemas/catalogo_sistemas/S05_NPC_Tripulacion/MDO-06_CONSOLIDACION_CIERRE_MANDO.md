# MDO-06 — Consolidación, CSV y propuesta de cierre de la Rama de Mando
**15/12/2026 | ALTA | entrega a Control Maestro General.** [Acta MDO-05 y luz verde MDO-06](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7732170442); HEAD base `7bac478d34f191e45e1ea033c09a9e5d65e8594c`. [CSV 81 plazas](./MDO-06_CATALOGO_PLAZAS_MANDO.csv) · [Validación, jerarquía, identidad y QA](./MDO-06_ANEXO_CATALOGO_JERARQUIA_IDENTIDADES_Y_QA.md).
## 1. Censo consolidado
MDO-01..05 ratificadas, S0+0: 81 plazas Mando. Exportación de 30 filas BR/RM/RC existentes idénticas y 51 altas netas de diseño (no personas nuevas): CO/XO/JCV3, CV/RV27, PL/PA21. 18 campos comunes SEG-08, UTF-8. 42 R3×3,36 SG5×8 (12 por franja),3 agendas propias; 2052 jornadas/16416h nominales/42d/126 guardias reproducidas desde CSV. No nombramiento efectivo, habilitación o horario individual impuesto.
| Servicio | Plazas | Rango mínimo/referencia | Régimen |
|---|---:|---|---|
| CO |1|Capitán referencia ordinaria; Riker Vicealmirante real de diseño|Agenda propia|
| XO |1|Comandante; Data Comandante|Agenda propia|
| MANDO/RM |15|Teniente comandante|6 R/9 SG|
| JCV |1|Teniente comandante|Agenda propia|
| CONN/RC |15|Alférez|6 R/9 SG|
| CV/RV |27|15 Teniente/12 Teniente júnior|18 R/9 SG|
| PL/PA |21|6 Teniente/15 Teniente júnior|12 R/9 SG|
| Total |81|1 Capitán referencia/1 Comandante/16 TC/21 T/27 TJ/15 A|42 R/36 SG/3 agendas|
17 Mando institucional/censal y MANDO/RM,64 Control Vuelo (15+1+27+21); 2 nombres y grados reales confirmados en diseño,79 Por asignar, grado personal vacío; historial vacío de todos los81 (no sobrescribir historial web confirmado). Brixon JEFE en SEG, no alta. CO por encima de ramas, adscripción censal Mando; XO jefe Rama/departamento Mando, JCV bajo XO; CONN/RC y CV/PL bajo JCV, MANDO/RM bajo XO mediante equivalencias de filas históricas; no cargo de guardia por jerarquía CSV. Jefes Operaciones/Ciencias, Seguridad y PED con vínculo institucional al CO, sin transferir sus competencias, no reabrir expedientes. Consejero opcional vacante,0 plazas. 
## 2. Unión general
| División/unidad | Plazas únicas |
|---|---:|
| Operaciones |1014|
| Ciencias |97|
| Mando |81|
| Defiant |48|
| Infantería Estelar |42|
| Total |1282|
1192 ordinarias+90 PED, sin contar civiles históricos de F04 ni externos; no plantilla efectiva o actores UE. Once catálogos,1348 filas−66 coincidencias literales (36 anteriores y30 Mando)=1282; 51 netas sobre1231. Diez blobs anteriores intactos; cero conflictos, claves locales repetidas, huérfanos o ciclos. No añadir una duodécima fuente consolidada que vuelva a contar filas: unión lógica por plaza_id en integración, no base paralela. Validación literal 1222 referencias/60 raíces; vista de equivalencias 1281 referencias/1 raíz MDO-CO, sin ciclos/huérfanos. Ver anexo. No modificar portal/importador; incorporar mapa explícito antes de desplegar para no crear csv-MDO-CO/XO duplicados.
## 3. Cierre documental condicionado
MDO-01 organización, MDO-02 27 controladores, MDO-03 21 pilotos, MDO-04 instalaciones/rutinas y formación, MDO-05 auditoría integral S0+0. 1962 pérdidas operativas individuales sin romper criterio nominal;14418 pares,2376 bajo criterio, no N-1/N-2 efectivo. Vacaciones14d testigo, misiones largas, pausas, fronteras, autoridad, cargas PL3−45 ordinaria, PL4−10 punta/−170 prolongada, CV4−80/−140; no ocultar déficit, origen y descanso protegidos. P4+6 pilotos y +6 CV alternativas no autorizadas. Formación42 sesiones/81 candidatos en dos ciclos hipotéticos, no ejecutadas; mentor, medios y calendario global pendientes. Inventario operativo de naves, tripulación, prestaciones, autonomía, demanda, geometría, rutas, aforo, licencias, habilitaciones, integración y rendimiento pendientes; no obstaculizan CSV de diseño ratificado condicionado pero sí suficiencia efectiva. Reusar CoreRPG autoridad única, HOST/UE proyección, sin segundo motor. 
**MDO-06 ENTREGADA para dictamen independiente, 5/6 ratificadas.** Cierre de Rama sólo con ratificación de Maestro, auditoría global S05 sólo con orden posterior. Sin portal, código, runtime, contratos, workflows, activos, otros sistemas, Codex/MSI ni fusión.


### Ratificación MDO-06 y cierre de Rama Mando — 15/12/2026
[Acta oficial](https://github.com/robdor80/Videojuego_StarTrek/pull/288#issuecomment-7732582192). **MDO-06 RATIFICADA, Rama Mando6/6 CERRADA EN DISEÑO.** 81 plazas,51 altas netas,1282 unión,11 CSV1348−66,18 campos, blob Mando eda92c6a8a352dc62496726b55c7be07bd29d278, CI [PASS](https://github.com/robdor80/Videojuego_StarTrek/actions/runs/49522416263). Riker/Data/Brixon preservados,59 equivalencias; Brixon vínculo institucional CO no modifica adscripción SEG/Operaciones. Déficits y suficiencia condicionada preservados. Las tres ramas y PED censadas; S05 no cerrado. Autorización expresa del propietario habilita auditoría global MUY ALTA.

