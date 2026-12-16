# MDO-00 — Anexo de apertura: censo existente, límites y criterios de aceptación
[Hoja de ruta](./HOJA_RUTA_RAMA_MANDO_MDO01_MDO06.md) | Base documental `d80cd8d819bec6d992a7a066f0780733e9b071da`. No fase de dimensionamiento ni alta de plazas.
## 1. Conciliación de partida
Relectura de las filas de diez catálogos ratificados en HEAD DC-01, deduplicación por plaza_id y comparación literal de coincidencias:1267 filas,1231 únicas,36 coincidencias exactas, cero conflictos. Separar PED por catálogos propios antes de agrupar división.
| Rama o unidad | Plazas únicas |
|---|---:|
| Mando ordinario |30|
| Operaciones |1014|
| Ciencias |97|
| PED (48 Defiant+42 INF) |90|
| Total |1231|
Corrección del desglose gráfico anterior de DC-01 mostrado en conversación (48 Mando/996 Operaciones): los CSV dan 30/1014. Total1231 y Rama Ciencias97 no cambian; no es una decisión nueva ni rectificación de catálogos. Operaciones151 GDO+348 ING+484 SEG+22 TAC+9 COM=1014; Ciencia12 BR con departamento histórico Ciencias y39 CIE adicionales+46 MED=97. 1141 ordinarias y90 PED. 
| Mando existente | Cantidad | Mínimo | Claves |
|---|---:|---|---|
| MANDO titular |6|Teniente comandante|BR-T1..6-01|
| Reserva plena MANDO |9|Teniente comandante|BR-RM-Alpha/Beta/Gamma-1..3|
| CONN titular |6|Alférez|BR-T1..6-03|
| Reserva plena CONN |9|Alférez|BR-RC-Alpha/Beta/Gamma-1..3|
12 R×21 jornadas y18 SG×30 jornadas=792 jornadas/6336h nominales por42d; sin jefes institucionales, no nueva auditoría de disponibilidad. 15 TC/15 A mínimos, no rango real. RM/RC descansos civiles L/M,X/J,V/S, 2–3 candidatos por perfil/franja nominales, no excedente libre. En la auditoría puente los turnos rotatorios se comparten transversalmente y cada titular es una identidad; no sumar los otros36 titulares ni RO de OPS a Mando. 
## 2. Institucional: comprobar en MDO-01, no alta actual
- [CO](./CARGO_ESPECIAL_CAPITAN.md): Riker vicealmirante por decisión autoral, rango conservado y cargo capitán, ficha integral general en revisión. Valhalla en reconstrucción al inicio2383; no afirmar cargo efectivo ni fecha entrada servicio. Relevo legítimo por jugador conserva una sola plaza CO. 
- [XO](./CARGO_ESPECIAL_PRIMER_OFICIAL.md): Data comandante de Mando por traslado aprobado en diseño, nombramiento efectivo pendiente. No titular OPS ni reemplaza automáticamente MANDO. Jefe Rama según organización aprobada, no plaza adicional por esa función.
- [SEG-08](./SEG-08_CONSOLIDACION_CIERRE_SEGURIDAD.md): clave literal `JEFE`, Charles Brixon C, Jefe Seguridad y Segundo Oficial institucional, ya una de484 SEG. Sucesión y funciones separadas de adscripción, relevo profesional requiere origen protegido. No segunda fila.
- [Consejero](./CARGO_ESPECIAL_CONSEJERO.md): asesor personal no clínico ni XO, opcional (0/1), sin sucesión automática. No confundir con Psicología Clínica, no crear departamento, no contar una vacante como persona. Evaluar origen del nombrado si se ocupa. 
CO/XO no individualizados en diez CSV; dos cargos distintos candidatos a plazas institucionales propias, no sumados en base, no duplicar nombres/rangos/identidades ya existentes en portal. Resolver si ya existe registro externo válido antes de exportar, no crear otra persona. 
## 3. Matriz de competencias y fuentes
| Función | Responsable | Límite |
|---|---|---|
| Mando estratégico e institucional | CO efectivo / sucesión F04 | No confundir MANDO guardia ni OPS segundo de guardia |
| Coordinación ejecutiva y Rama | XO | No asumir CO/autorizar Defiant por cargo, no duplicar jefes |
| Pilotaje Enterprise | CONN [PUESTO_03](./PUESTO_03_CONN.md) | Crítico, seis titulares+9 RC; automatismo no libera; no controlador tráfico habitual |
| Control profesional tráfico y maniobras | Mando, [GDO-02](./GDO-02_MEGAHANGAR_DIRECCION_CONTROL_PLAZAS_TRAFICO.md) | Necesidad de disponibilidad24h a dimensionar; plaza/servicio y autorización de misión son distintos |
| Pilotaje de lanzaderas y otros auxiliares compatibles | Mando, MDO-03 | No capacidad universal por CONN, nave/actividad/cualificación real; no piloto por vehículo visual |
| Megahangar dirección, plazas y tierra | GDO | 19 (jefe+18 control)+54 tierra=73 ya censados. H01 dirección local, H02 plaza, H03 preparación, no autorización profesional de maniobra |
| Mantenimiento y viabilidad | ING | Sistemas, puertas, campos y lanzaderas; no nueva plantilla duplicada |
| Acceso/protección | SEG | Brixon y484 existentes, no nuevo cuerpo de guardia |
| Enlace y comunicación | COM | Transmisión autorizada, no operador adicional obligatorio; suplencia técnica CONN sólo competencia y origen liberable |
| Traslado sanitario y aptitud | MED/CONN | Necesidad/aptitud clínica, transporte por piloto apto, no préstamo médico sin agenda |
| PED | CO efectivo, comandantes propios |90 ya censados fuera Rama; Defiant no entra megahangar ni se presta su CONN como reserva |
No igualar llegada autorizada, plaza asignada, disponibilidad técnica, acceso, preparación de tierra, permiso profesional de maniobra y ejecución física; cada hecho/permiso tiene autoridad y vigencia. Mantener el requisito de GDO-02 de un controlador habilitado durante operación que lo exija, capacidad de relevo y disponibilidad24h a estudiar. No forzar operación simultánea si ruta/medio/visibilidad no permiten. H01/H02/H03 no son controladores por puesto. GDO-02 recuperó activos históricos y distribución PR265, escala y aforo no certificados, revisar en MDO-03/04, no inferir flota ni plazas desde envolvente. Fichas y contratos existentes no prueba de ejecución.
## 4. Puertas futuras (diseño, no pruebas runtime)
| Fase | Criterio mínimo |
|---|---|
| MDO-01 | Inventario de cargos/plazas sin duplicación; CO/XO resueltos, Brixon único y consejero opcional; competencias y jerarquía clara, no nuevos mandos por rango |
| MDO-02 | Comparación de alternativas, controlador y relevos aptos; cobertura y déficit por franja/tarea, tráfico/permiso/recursos separados |
| MDO-03 | Demanda por misión real y perfiles de vehículo, concurrencia/retorno/urgencia y origen; sin flota imaginada ni doble agenda |
| MDO-04 | Medios compartidos, rutas, vestuario y formación; no certificar activos/aforo/mentor sin evidencia |
| MDO-05 | 42d, ventanas/pausas/fronteras, bajas, vacaciones, cursos, picos y simulaciones conjuntas, alternativas y déficit explícito |
| MDO-06 | CSV18 campos, claves únicas, preservar datos, referencias y agendas, conciliación global y ratificación independiente |
Sin cambios en catálogos ni autorizar MDO-01 automáticamente; alcance actual sólo hoja de ruta y delimitación.