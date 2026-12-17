# Enterprise-D Valhalla A2 en F04

La composición A2 amplía el puente ABI1 en la misma campaña Core. El proyecto CMake de esta carpeta ofrece una compilación nativa del perfil con los pines existentes de F04. Los proyectos `f05/a2`, `host/a2` y `f11/a2` integran la variante con los productos nativos existentes. El proyecto F06 la incorpora después de su overlay. Las entradas de compilación congeladas de F05, HOST y F11 conservan su compatibilidad histórica autorizada. Los proyectos, fuentes y campañas del oráculo histórico de F04 conservan sus rutas congeladas. La capa A2 se aplica después de las composiciones certificadas de F06 y navegación de HOST.

```sh
cmake -S desarrollo/integration/f04/a2 -B "$build_dir" -DCORERPG_SOURCE_DIR="$pinned_core" -DCMAKE_BUILD_TYPE=Release
cmake --build "$build_dir"
ctest --test-dir "$build_dir" -R '^f04.a2.' --output-on-failure
```

`f04_a2_create` recibe la identidad `uss_enterprise_ncc_1701_d`, la configuración `galaxy_refit_a2` y la declaración de estado operativo de la fuente de comisionamiento. Instala el censo nominal y crea a Guinan dentro de la misma transacción de alta. Una selección por clase o a través de la entrada ABI1 de población conserva el comportamiento anterior. Se usa `TEMPLATE=6` como discriminante del perfil en el grafo persistente. El guardado almacena los IDs de plaza y de persona; los nombres de las plazas se recuperan del catálogo AG-02 congelado. La prueba de corrupción cambia el discriminante con un checksum válido de Core y comprueba el rechazo sin mutación.

El censo conserva las divisiones, departamentos, servicios y perfiles objetivo de AG-02. El equipo rotatorio tiene seis turnos de ocho estaciones. Los mínimos de rango y los objetivos profesionales son datos nominales. Las identidades de Flota que entregue HOST entran sin puesto, credencial ni mando. La consulta de guardia informa las cuatro estaciones críticas sin cobertura efectiva. Guinan tiene identidad singular y una reserva civil diaria opcional. El servicio lógico de Ten Forward la identifica como responsable civil. La provisión de su equipo requiere destinos autorizados a plazas de Flota identificadas.

Los clientes ABI1 pueden leer estadísticas, puestos y residentes de A2 usando las referencias de sesión que devuelven los handles. Cuando el cargo de capitán está vacante, la referencia de la nave o la referencia vacante con scope válido sirven sólo para estas consultas. Las órdenes y permisos conservan su propia autenticación. La población temporal se proyecta como pasajeros. La API aditiva declara el contrato en [f04_enterprise_d_a2.h](../include/f04_enterprise_d_a2.h).

Para el laboratorio Unreal, `run_f04.ps1 -EnterpriseDA2` selecciona la biblioteca A2 y añade la prueba `F04.Core.EnterpriseDA2Population`. La carga dinámica de la nueva entrada permite usar los binarios ABI1 históricos en las pruebas anteriores. Los tests headless acreditan el proveedor ABI1 por separado de Unreal.

El mapeo efectivo de guardias y autoridad, las asignaciones del equipo de Ten Forward y las transiciones de despliegue, separación y reunión requieren cerrar las reservas en el expediente de entrega. La apertura de campaña A2 no certifica instalaciones, dotación efectiva ni suficiencia de guardia.
