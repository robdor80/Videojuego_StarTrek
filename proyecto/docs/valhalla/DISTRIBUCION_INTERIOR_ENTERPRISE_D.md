# VALHALLA — Distribución interior funcional de la Enterprise-D modernizada
**Fecha:** 08/12/2026 · **Estado:** propuesta de consolidación; los destinos no aprobados expresamente siguen pendientes de decisión del propietario.
**Marco:** USS Enterprise NCC-1701-D, Proyecto Galaxia (históricamente Valhalla). Complementa [Biblia Galaxy Refit A2](BIBLIA_ESTILOS_GALAXY_REFIT_A2.md). No sustituye planos ni archivos 3D originales.

## 1. Decisiones arquitectónicas recuperadas
- Ocho cubiertas **A (+4), B (+3), C (+2), D (+1), E (−1), F (−2), G (−3), H (−4)**; **no existe cubierta 0**.
- Anillos: **B/G 4° y Ø143,80 m**; **C/F 2,5° y Ø230,05 m**; **D/E 2° y Ø287,54 m**. Estas cifras son referencias del trazado, no áreas útiles definitivas; A/H usan modelos específicos.
- D/E: corredores y cruces existentes intactos. Suelo independiente al ras, altura libre de 4,00 m, techo de 15 cm hacia arriba. La geometría fina aprobada de D usa centro X/Y=0 y suelo Z=0; preservar tolerancias y modelos maestros, sin reconstruirlos por aproximación.
- Anillo 4°: 90 posiciones (82 módulos + 8 intersecciones); accesos N/S/E/O hacia fuera y diagonales NE/SE/SO/NO hacia dentro, según diseño anterior. Mantener continuidad interior y prioridad de encuentros sobre la silueta exterior.
- Cubiertas no son discos estancos: huecos multicubierta para hangar, ingeniería/reactor y holocubierta. Aprovechar derivados de Enterprise-A, nunca alterar originales.
- Se prioriza continuidad **megahangar–ingeniería/reactor en el platillo** para recorridos a pie; es licencia autoral deliberada frente al plano televisivo.
- Camarote Picard como base modular de habitaciones en planta trapezoidal de anillo, con variantes capitán/oficiales/alféreces; requiere adaptación y validación posterior.
- No declarar definitivos modelos de puente que fueron candidatos: «Enterprise A New Bridge» quedó candidato condicionado; preservar despacho y sala de reuniones. Puente de batalla «USS Valkyrie Bridge 3» es referencia aprobada.

## 2. Zonificación por cubierta
La siguiente tabla **separa antecedentes recuperados de asignaciones de trabajo**. La localización exacta de cada puerta, sala, ascensor y sector no queda aprobada automáticamente.

| Cubierta | Función predominante / antecedentes | Nivel de decisión |
|---|---|---|
| A | Puente principal, despacho del capitán, sala de reuniones/observación; conexiones de mando | Antecedente consolidado; geometría puente pendiente |
| B | Control superior del hangar, servicios y circulación alrededor del vacío central | Antecedente de distribución |
| C | Hangar principal y acceso operativo; volumen multicubierta | Antecedente de distribución |
| D | Camarotes, bar, comedor y espacios sociales; circulación anular | Antecedente de distribución; asignación exacta pendiente |
| E | Camarotes, jardines/invernadero, esparcimiento | Antecedente de distribución; asignación exacta pendiente |
| F | Laboratorios, dependencias técnicas/científicas y alojamiento auxiliar | Antecedente de distribución |
| G | Mantenimiento, almacenes y logística | Antecedente de distribución |
| H | Puente de batalla con referencia Valkyrie Bridge 3 | Antecedente de distribución |

**Por decidir antes de fijar planos:** enfermería, transportadores, supercomputadora, cartografía, holocubiertas, ingeniería/reactor y servicios logísticos concretos. Sus ubicaciones de trabajo deben optimizar trayectos y volúmenes, pero no se declaran aprobadas sin consulta.

## 3. Niveles de representación
- **J — Jugable prioritario:** puente, despacho, reuniones, camarote protagonista, espacios sociales principales, enfermería, ingeniería, hangar, una sala científica y accesos de tránsito que los unan. El orden de construcción se validará.
- **A — Accesible después:** camarotes adicionales, laboratorios especializados, cartografía, holocubiertas, transportadores secundarios, jardines y espacios técnicos.
- **L — Lógico:** resto de alojamientos, almacenes, talleres, personal y dependencias sin geometría individual. Mantener identificadores y vínculos de tránsito lógico.
Una misma dependencia puede evolucionar de L a A/J sin cambiar su identidad persistente.

## 4. Circulación, rutinas y juego
- Diseñar recorridos habituales **camarote ↔ puesto ↔ comedor/bar ↔ ocio**, además de **puente ↔ ingeniería ↔ hangar**, **puente ↔ enfermería** y **laboratorios ↔ transportadores**.
- Turboascensores y pasillos radiales conectan zonas funcionales; trayectos breves para tareas frecuentes y recorridos largos solo cuando aporten exploración o narrativa.
- NPC persistentes importantes tienen turnos, puestos, descansos y destinos; NPC secundarios pueden usar tránsito simplificado o simulación fuera de pantalla.
- Señalética de cubierta, sector y sala; evitar pasillos interminables vacíos y puertas sin propósito. Los huecos multicubierta necesitan rutas accesibles y seguras.
- No simular físicamente cada trayecto de cada NPC cuando esté lejos del jugador: conservar continuidad de estado y aparecer en destinos coherentes.

## 5. Recursos y reutilización
| Recurso conocido | Uso posible | Cautela |
|---|---|---|
| Galaxy Command Deck | Mando / referencia de interiores | Verificar encaje real |
| Enterprise A New Bridge | Candidato puente principal | No convertir candidato en aprobado |
| USS Valkyrie Bridge 3 | Puente de batalla H | Referencia específica |
| Corredores Voyager curvos, Sovereign recto | Anillos, conexiones | Derivar copias, conservar originales |
| Enterprise-A cubiertas B–G | Soporte multicubierta, huecos | Sustituir acabados/ventanas incompatibles en futuras copias |
| Camarote Picard | Módulo maestro residencial | Ajuste trapezoidal pendiente |
| Supercomputadora V04E/V06/V07 | Dependencia técnica | PR #79/#80 Draft; aceptación visual pendiente |

**Construcción nueva o adaptación sustancial probable:** uniones radiales, turboascensores jugables, transiciones multicubierta, salas sin modelo compatible, acabados A2 y señalización; confirmar inventario antes de modelar.

## 6. Plan mínimo de construcción posterior
1. Plano funcional de ocho cubiertas: sectores, rutas y salas J/A/L, sin inventar cotas.
2. Elegir circuito jugable corto (mando–vida cotidiana–trabajo) y revisar compatibilidad de recursos.
3. Probar una cubierta/anillo y una conexión vertical con geometría derivada, cuando se autorice trabajo UE.
4. Ampliar por dependencias útiles, no por porcentaje de volumen construido.

## 7. Decisiones que requieren al propietario
1. Ubicación por cubierta de ingeniería/reactor y relación exacta con hangar.
2. Cubierta y sector de enfermería, transportadores, cartografía, holocubiertas y supercomputadora.
3. Selección definitiva de puente principal entre candidatos existentes.
4. Prioridad y trazado del primer circuito jugable.
No bloquear documentación por estas cuestiones; **ninguna de ellas se aprueba por silencio**.

## 8. Alcance y protección histórica
Solo documento. Sin Codex, MSI, cambios 3D/UE ni certificación visual. Las PR #79/#80 contienen trabajo funcional y no se fusionan por esta regularización. Conservar decisiones anteriores y el historial de recursos; evitar reinterpretar el antiguo «Ten Forward» de clase Valhalla como una aprobación automática para esta Enterprise-D.


### Decisión autoral vigente — Proyecto Especial Defiant (11/12/2026)

[Expediente pendiente](../../../sistemas/catalogo_sistemas/S05_NPC_Tripulacion/PENDIENTE_MANDO_DEFIANT_Y_MARINES.md). **Defiant, su tripulación naval, equipo de coordinación/Sala de Control de Misiones y Marines quedan fuera de las tres divisiones ordinarias y de la plantilla ordinaria de Enterprise; dependencia directa del titular efectivo del mando institucional de Enterprise, sin subordinación al Primer Oficial por cargo.** Dos comandantes propios; propuesta de estructura especial independiente con componentes hermanos, nomenclatura formal pendiente. Solo titular del mando institucional (Capitán o sucesor legítimo tras asumir mando; no mero mando de guardia) autoriza despliegue. Defiant NO pertenece ni entra al megahangar; recinto visitable exclusivo en grandes cubiertas longitudinales del casco secundario, bajo zona del deflector, modelo a escala real del orden de 100–110 m, medida final y geometría pendientes. Licencia autoral, no restricción canónica; salida y recuperación mediante cinemáticas, estado lógico persistente. Marines y tripulación naval separables: Defiant puede desplegar sin Marines, Marines presentes pueden colaborar en defensa ante abordaje, o embarcar para misiones de abordaje/descenso planetario y retornar. No duplicar efectivos ni confundir Marines con Seguridad. Esta decisión sustituye la hipótesis previa de adscribir a Mando u otra división y cualquier vinculación física con megahangar. No iniciar desarrollo paralelo ni modificar plantilla ordinaria/puente/sucesión; pendientes fichas, estados, sala, arquitectura, misión y protocolos. Sin implementación ni fusión.
