# VAL-COR-03A — Diagnóstico y plan técnico
Base fija a843ee0b0ad4fa2b39eb031cb57c7ffa2a72d448. Orden [332](https://github.com/robdor80/Videojuego_StarTrek/pull/332#issuecomment-7811289409). VAL-COR-01/02 integrados; 03A exclusivamente documental. Propuesta técnica pendiente de ratificación, no contrato implementado.

## Inventario focal y clasificación
Rutas relativas a desarrollo/integration/f04 salvo indicación. Líneas del corte base. L = legado que debe conservarse; A = adaptación de instancia; V = verificar consumidor antes de editar. Lectura estática, no ejecución.
| Ruta | Evidencia y clasificación | Acción 03B |
|---|---|---|
| src/f04_valhalla.h:3 | L: template 5, 1800/400, 8191, civil_community | conservar exactamente; nuevo perfil explícito |
| generate_valhalla_profile.py:7,18,37,68-69 | L: fuente histórica, reparto 550/380/255/615, genera header y TSV | no modificar salida histórica; generador separado AG-02 |
| src/f04_templates.h:212,219 | A: registro de perfiles | registrar perfil distinto, sin renumerar |
| include/f04_bridge.h:46,73-75,151-160 | A/L: enum 1–5, config ship_identity/crew/residents/passengers/maximum, vocabulario civil | ABI1 intacta, extensión aditiva solo si necesaria |
| src/f04_bridge.cpp:305-311,336-351,456,888,955 | A: creación, esquema 1–4, proyección estadísticas y organización | validar identidad/perfil y persistencia; no cambiar presupuesto técnico por cifra de plazas |
| src/f04_organization.inc:25-39,60-80,84-103 | A: instalación, bootstrap, validación perfil/secciones; seed llamado genéricamente | separar reglas de perfil, conservar vacantes y autoridad |
| src/f04_valhalla_state.inc:2-27,31-69 | A/L: seed exclusivo template 5, 400 categorías, hogares, parentesco; schema exige auxiliares vacíos fuera de 5, civiles sin appointments/activities | preservar rama 5; nuevo perfil sin generación civil masiva, Guinan singular y agenda civil compatible, no mando militar |
| src/f04_valhalla_queries.inc | V: proyección residentes/áreas | verificar filtrado por perfil y no duplicación |
| src/f04_roster.inc:115-116,119,241 | A/V: schema4, guardias y validación | mapear AG-02 y política puente, no extrapolar reparto viejo |
| generate_catalog.py | V: catálogo genérico | comprobar definiciones y campos nuevos, no tocar sin necesidad |
| src/f04_host_snapshot.inc:17; src/f04_history.inc:73,80,94,109,121 | A/V: validación schema en snapshot/historia/restauración | persistir discriminante, no reinterpretar saves |
| tests/valhalla_tests.cpp:5,43-55,73,93 | L: oráculos 1800/400/2200, 90 secciones, 7 departamentos, vacantes | conservar, añadir suite nueva |
| tests/valhalla_contract_tests.py:13-20; fixtures/valhalla_approved.tsv; fixtures/valhalla_areas_contract.json | L: equivalencia generador, áreas y reparto | no regenerar con AG-02; fixtures nuevos |
| tests/population_tests.cpp:33-34 | L: clases y presupuesto 5000 | conservar headroom y otras clases |
| check_valhalla_compatibility.py | L: archivos DLL anterior | conservar y ampliar matriz de lectura |
| CMakeLists.txt:100,123,130,174-182 | L/A: campañas 730 días, población, suite Valhalla y process save | añadir pruebas focales, mantener las existentes |
| tests/fixtures/schema1.hex, schema2.hex, persistence_contract_vectors.json, history_reference_v1.json, history_reference_v2.json | V/L: inventario de fixtures históricos | no alterar bytes; comprobar lectores |
| tests/history_reference.py, history_campaign.cpp, history_compatibility.py, persistence_audit.cpp | V: oráculos/campañas inventariados por árbol | inspeccionar selección y añadir caso nuevo sin rebaselinar |
| unreal/F04CampaignSubsystem.cpp | V: consumidor UE inventariado | verificar selección y estadísticas |
| ../host/src/f04_session_bridge.cpp:59-67 | A/V: class_id y config transmitidos a create/nav | selección explícita de instancia, no por clase sola |
| ../host/src/navigation/compose_f04_bridge.py y f04_host_navigation.patch | V: composición HOST inventariada | verificar anclas y build |
| ../f06/assemble_f04_bridge.py:15,31-38; f04_bridge_overlay_patches.json | V: overlay exacto, falla si ancla cambia | comprobar composición y regresión F06 |
| desarrollo/tools/validation/f04_reference.py | V: referencia genérica | comprobar no dependencia de cifras viejas |
| mundo/lore/starships/individual_ships/project_valhalla_enterprise_d_v0.1.json:91-93,207- | A: identidad, legado no transferido, metadato autoral | lector explícito, no activar nave en obras |
| sistemas/catalogo_sistemas/S05_NPC_Tripulacion/exportaciones/S05_CATALOGO_GENERAL_PLAZAS.csv | A: fuente AG-02 congelada blob b3f49431fcc70bd3448cc2a700593a0bd0164d89 | importar 1282 IDs únicos sin editar fuente |
| sistemas/catalogo_sistemas/S05_NPC_Tripulacion/enterprise_d_valhalla_bridge_watch_policy.v0.1.json | A/V: política de puente | respetar guardias, comprobar mapeo |
| mundo/lore/starships/classes/class_catalogue_index_v0.1.json; desarrollo/integration/f06/build_ship_visual_catalog.py | V: catálogos inventariados | no cambiar clase Galaxy ni otras naves |
| .github/workflows/f04-{history-compatibility,history-persistence,native-integration,reference-contracts}.yml | V: workflows existentes | usar CI automática pertinente, sin despacho manual |

No se afirma búsqueda exhaustiva de contenido de todo el repo: los V son cierre obligatorio de inventario antes de editar. Revisar además lectores por class_id/template/SHIP_ID, 1800/400/2200, civil_community, áreas y guardados en HOST/F05/F06/F11/UE, esquemas y datos generados; distinguir números no poblacionales. Registrar ruta/línea, alcance y acción/no acción. No tocar binarios ni evidencia histórica. Inventario Data TOTAL REV-01 en COR-05-D es antecedente, no prueba de cobertura actual.

## Diseño mínimo propuesto
1. Mantener template 5 y class_id legado, bytes de fixtures, capacidad civil genérica, otras naves y presupuestos. Crear discriminante persistente aditivo para perfil Enterprise-D A2 activo, preferentemente ID nuevo sin renumerar, con selección explícita por identidad de instancia y estado operativo, nunca por nombre de clase, cifra o fecha sola. Si API actual no permite selección segura, extensión aditiva con versión/validación; no cambiar layout ABI1. No convertir automáticamente saves antiguos; conservar lector y semántica. Migración explícita de partidas antiguas fuera de alcance salvo autorización.
2. Generar perfil desde AG-02 con IDs estables, 1192 ordinarias + 90 PED (48 Defiant, 43 embarcables + 5 sala, 42 INF), sin sumar auxiliares dos veces. Mapeo departamento/sección/cualificación/guardia trazable, rechazar duplicados y faltantes; no inventar cualificaciones o plazas. Separar nominal, asignado, presente, vacante y desplegado. Si mapeo insuficiente, bloquear y elevar, no forzar cobertura.
3. Guinan identidad canónica única, residente no militar, fuera de plazas; no crear familiares/minores/servicios civiles permanentes. Equipo Ten Forward desde plazas Flota existentes, no inventar asignaciones. Agenda civil sin permisos de mando; si requiere nuevo campo, aditivo y validado. No generar NPC físico ni modelo 3D aquí. Rescate/custodia temporal no residente; no implementar flujos 05.
4. Áreas: conservar identificadores históricos y servicios comunes, no demoler ni renombrar globalmente; impedir que perfil nuevo active comunidad civil permanente. Separación/auxiliares sin clonar personas, mantener ocio militar. Diseño espacial 04 pendiente.
5. Persistencia: discriminante estable en estado Core, validar antes de commit, restaurar transaccionalmente, mantener identidad, RNG, tiempo, vacantes, despliegues y agenda. Rechazar perfil incoherente sin mutación. No inferir perfil de recuentos; no reescribir archivos antiguos. Si requiere cambio de schema, versión aditiva y lectores anteriores con política explícita, no cambiar CoreRPG sin autorización.
6. HOF-02: dividir verificación histórica 1800+400 (solo legado) de aceptación de instancia 1282+Guinan; 16 VAL-TEC, separación y Defiant siguen pendientes de compatibilidad/instalación real, no se certifican aquí. HOF-10 mantiene nave operativa, compartimento y 3D pendientes. Actualizar redacción HOF-02 en 03B, sin reabrir LORE.

## Oráculos de aceptación 03B (todos NOT_RUN)
| ID | Prueba | Resultado exigido |
|---|---|---|
| T01 | generador AG-02 repetido | 1282 IDs únicos, 1192+90, salida determinista, fuente intacta |
| T02 | selección clase/instancia activa/en obras/identidad errónea | solo instancia activa explícita usa nuevo perfil; rechazo sin mutación en incoherencia |
| T03 | bootstrap y vacantes | 1282 plazas, ocupación independiente; no sustitución automática ni duplicados |
| T04 | Guinan, repetición seed, intento segundo residente | única identidad, fuera de plazas, no mando, segundo permanente rechazado |
| T05 | equipo Ten Forward | solo plazas Flota existentes; sin alta adicional; agenda civil no militar |
| T06 | Defiant/INF y separación/reunión | 48/42, 43+5, conservación de identidades y recuentos |
| T07 | guardias/cualificación/ausencia | política AG-02, huecos reportados, no inventar suficiencia |
| T08 | áreas/visitantes | sin comunidad civil permanente; capacidades temporales y ocio conservados |
| T09 | save/load y proceso nuevo, determinismo | perfil/identidades/agenda/vacantes/RNG/tiempo iguales |
| T10 | saves históricos y corrupción | schema1/2 y 3/4 históricos conservados; rechazo atómico de discriminante inválido |
| T11 | legado template5 | 1800/400, 2200 únicos, 90 secciones, 7 departamentos, reparto y fixtures originales |
| T12 | otras clases y presupuesto | Miranda/Intrepid/Sovereign/Odyssey y 5000 headroom sin regresión |
| T13 | historia/compatibilidad | campañas y oráculos existentes sin rebaseline; caso nuevo de continuidad |
| T14 | HOST/F05/F06/UE | composición, ABI, selección, consultas y overlays sin regresión |
| T15 | diff y HOF-02 | sin cambios AG-02, Core genérico, evidencias, 04–06; deuda explícita |

Riesgos P1: colisión template/identidad, schema que rechaza auxiliares nuevos, duplicación PED, seed civil legado, reinterpretación de saves, mapeo insuficiente. P2: overlays exactos, agenda Guinan, áreas y consumidores secundarios. Mitigaciones T01–15. Puerta: revisión Data y ratificación 03A antes de 03B; 03B requiere evidencia de pruebas focales/regresión y CI automática pertinente, no MSI ni CI manual salvo nueva orden. No afirmar suficiencia física ni cierre 04–06.

## Prompt Codex Cloud — ALTO (preparado, NO ejecutar)
Tras ratificación explícita de 03A, consultar orden #332, PGAD y este expediente en main. Crear rama/PR 03B desde main vigente. Completar inventario V y búsqueda de consumidores antes de modificar; publicar matriz con rutas/líneas y clasificación. Implementar mínimo de pasos 1–6, preservar template5/ABI1/AG-02/fixtures y otras naves; si mapeo o identidad no resolubles sin decisión autoral, detener esa parte y documentar. Añadir pruebas T01–15 y ejecutar focales/regresión en Cloud según entorno disponible; conservar logs, comandos, SHA, resultados y NOT_RUN reales. No MSI, no CI manual, no cambios CoreRPG, no refactor amplio, no assets ni fases 04–06. Verificar diff, generadores, compatibilidad de guardados, overlays HOST/F06 y HOF-02. Publicar entrega y solicitar auditoría PGAD desde conversación responsable; no fusionar. No declarar PASS de pruebas no ejecutadas. 
