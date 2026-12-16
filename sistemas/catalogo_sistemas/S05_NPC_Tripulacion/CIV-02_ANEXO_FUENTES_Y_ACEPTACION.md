# CIV-02 — Trazabilidad y aceptación
PR #330 · Diseño documental · Sin pruebas funcionales. [Modelo](./CIV-02_FAMILIAS_HOGARES_RELACIONES.md).
## Fuentes consultadas
| Fuente | Aporte | Estado |
|---|---|---|
| [Acta Maestro](https://github.com/robdor80/Videojuego_StarTrek/pull/330#issuecomment-7783442417) | Alcance, reservas y autorización | Vinculante |
| [CIV-01](./CIV-01_MODELO_POBLACION_CIVIL_RESIDENCIA.md) | Identidad, residencia, censo, competencia | Ratificado diseño con reservas |
| [Hoja de ruta](./HOJA_RUTA_POBLACION_CIVIL_CIV01_CIV06.md) | Puertas y plantilla congelada | Aprobada |
| [F12 IDEA-0017](../../../proyecto/docs/roadmap/master/fases/F12/ANEXO_IDEA-0017_VIDA_PERSONAL_Y_FAMILIAR.md) | LIFE-01–09, opcionalidad, brechas | Reserva sin implementar |
| [Parentesco](../../gameplay/relationships/kinship_family_network_contract.json) | Grafo independiente | Candidato Core |
| [Procedencia](../../gameplay/relationships/relationship_change_provenance_contract.json) | Causa, dirección, visibilidad | Candidato Core |
| [Filiación](../../gameplay/species/reproduction_parentage_framework.json) | Biología/legal/social separados | Candidato Core |
| [Ciclo vital](../../gameplay/species/character_lifecycle_contract.json) | Identidad continua y etapas | Candidato Core |
| [Agenda](../../gameplay/characters/activity_schedule_model.json) | Exclusividad temporal, tránsito, descanso | Foundation fixed documental |
| [Canon adulto](../../gameplay/social/adult_heterosexual_relationship_canon_v0.1.json) | Compatibilidad y consentimiento | Bloqueado por autor |
| [Vida a bordo](../../gameplay/ship_operations/shipboard_life_state_contract.json) | Rutinas y capacidad | Contrato documental |
| [Habitabilidad](../../gameplay/ship_operations/shipboard_habitability_profile_contract_v0.1.json) | Perfil no equivale a aforo | Foundation fixed documental |
| [Persistencia](../../gameplay/persistence/persistent_state_roundtrip_contract.json) | Roundtrip, LOD, migración | Foundation fixed documental |
| [Distribución](../../../proyecto/docs/valhalla/DISTRIBUCION_INTERIOR_ENTERPRISE_D.md) | D/E y niveles J/A/L | Antecedente, no plano certificado |
CoreRPG UD-03.04–07: dependencias identificadas por acta y F12; código, interfaces y SHA de implementación no inspeccionados en esta entrega, por tanto no se acredita soporte funcional. S22/S18: reutilización según CIV-01 ratificada; competencia civil específica pendiente. No se modifican contratos.
## Oráculos futuros (todos NOT_RUN)
| ID | Escenario | Resultado esperado |
|---|---|---|
| 01 | Civil docente y cónyuge | Un ID, un residente, roles independientes |
| 02 | Dos oficiales casados | Dos asignados, cero civiles por vínculo |
| 03 | Pareja civil sin familiar Flota | Admitir modelo, residencia por acto válido |
| 04 | Familiar externo | Sin alta automática |
| 05 | Hogar compartido sin parentesco | No crear parentesco |
| 06 | Pareja a distancia | No teletransporte ni afecto automático |
| 07 | Rechazo de invitación | Sin compromiso ni represalia automática |
| 08 | Jugador sin respuesta | Sin consentimiento inferido |
| 09 | Orden de superior | No consentimiento ni ventaja profesional |
| 10 | Menor o madurez desconocida | Bloquear mecánica adulta |
| 11 | Cita aceptada sin tiempo | Replanificar, no completar |
| 12 | Guardia y actividad familiar incompatibles | No doble ocupación |
| 13 | Descanso protegido | No ocupar sin excepción válida |
| 14 | Llamada urgente | Interrupción trazable y cuidado seguro |
| 15 | Cuidador indisponible | Relevo válido o incidencia, no abandono |
| 16 | PED desplegado | Ubicación única, hogar persiste |
| 17 | Sin camarote libre | Pendiente/alternativa, no sala ficticia |
| 18 | Ausencia temporal | No liberar alojamiento automáticamente |
| 19 | Invitación a vivienda | No heredar acceso restringido |
| 20 | Convivencia | No embarazo, filiación ni matrimonio |
| 21 | Especie reproductiva desconocida | No generar evento biológico |
| 22 | Nacimiento repetido | Un ID, un origen |
| 23 | Nacimiento sin acto residencial | Presencia separada de R |
| 24 | Adopción | ID y origen conservados |
| 25 | Tutor fallecido | Protección y remisión, no tutor inventado |
| 26 | Custodia compartida | Calendario sin duplicar ubicación |
| 27 | Maduración | Mismo ID, etapa según especie |
| 28 | Separación | No expulsión ni borrado de historia |
| 29 | Traslado oficial | Familia decide/autoriza por separado |
| 30 | Fallecimiento | Cese activo, legado y parentesco conservados |
| 31 | Evacuación temporal | Preservar residencia vigente |
| 32 | Paciente/detenido residente | No baja por condición de presencia |
| 33 | Observador no autorizado | No revelar filiación/domicilio/clínica |
| 34 | LOD descarga/recarga | Mismos hechos y relaciones |
| 35 | Restore durante evento | Sin duplicado ni efecto parcial incoherente |
| 36 | Catch-up meses | Solo sucesos fechados válidos |
| 37 | Falta autoridad civil | Pendiente/remisión, no efecto jurídico |
| 38 | IA inventa hijo | Rechazar mutación sin evento |
| 39 | 10k NPC con familias | Medir coste incremental, sin prometer umbral |
| 40 | Censo militar | 1282 plazas y blob congelado intactos |
## Evidencia y límites
Ejemplo manual del modelo: R=3, asignados=2, presentes=5, vinculados=5; salida C P=4, retorno E P=5; separación no cambia conjuntos; nacimiento incrementa presencia solo si confirmado, residencia independiente. Ventana común 18–20 menos 15 minutos por extremo = 90 minutos hipotéticos. No son pruebas ejecutadas. CI documental se comprobará por HEAD en PR; no acredita runtime. Reservas: competencia civil, recursos y capacidad, interfaces Core, F12/UD-03.07, pruebas físicas y funcionales. Propuestas de hogar principal y arbitraje de cuidado sujetas a Maestro. No abrir CIV-03 ni fusionar.