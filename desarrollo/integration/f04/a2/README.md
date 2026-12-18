# Enterprise-D Valhalla A2 en F04

La composición A2 amplía el puente ABI1 en la misma campaña Core. El proyecto CMake de esta carpeta ofrece una compilación nativa del perfil con los pines existentes de F04. Los proyectos `f05/a2`, `host/a2` y `f11/a2` integran la variante con los productos nativos existentes. El proyecto F06 la incorpora después de su overlay. Las entradas de compilación congeladas de F05, HOST y F11 conservan su compatibilidad histórica autorizada. Los proyectos, fuentes y campañas del oráculo histórico de F04 conservan sus rutas congeladas. La capa A2 se aplica después de las composiciones certificadas de F06 y navegación de HOST.

```sh
cmake -S desarrollo/integration/f04/a2 -B "$build_dir" -DCORERPG_SOURCE_DIR="$pinned_core" -DCMAKE_BUILD_TYPE=Release
cmake --build "$build_dir"
ctest --test-dir "$build_dir" -R '^f04.a2.' --output-on-failure
```

`f04_a2_create` recibe la identidad `uss_enterprise_ncc_1701_d`, la configuración `galaxy_refit_a2` y la declaración de estado operativo de la fuente de comisionamiento. Instala el censo nominal y crea las 20 identidades civiles autorizadas dentro de la misma transacción de alta. Una selección por clase o a través de la entrada ABI1 de población conserva el comportamiento anterior. El alta vigente guarda `TEMPLATE=7`. Los archivos `TEMPLATE=6` se cargan con Guinan como única residente y conservan sus bytes y semántica. El guardado almacena los IDs de plaza y de persona; los nombres de las plazas se recuperan del catálogo AG-02 congelado. La prueba de corrupción cambia el discriminante con un checksum válido de Core y comprueba el rechazo sin mutación.

El censo conserva las divisiones, departamentos, servicios y perfiles objetivo de AG-02. El equipo rotatorio tiene seis turnos de ocho estaciones. Los mínimos de rango y los objetivos profesionales son datos nominales. Las identidades de Flota que entregue HOST entran sin puesto, credencial ni mando. La consulta productiva de guardia informa los déficits efectivos. Las jefaturas tienen agendas separadas de los seis equipos civiles. La cobertura consulta las ausencias, restricciones y relevos autorizados que persisten en Core. El equipo rotatorio atiende los dos servicios y el apoyo flotante sin ocupar plazas de Flota.

Los clientes ABI1 pueden leer estadísticas, puestos y residentes de A2 usando las referencias de sesión que devuelven los handles. Cuando el cargo de capitán está vacante, la referencia de la nave o la referencia vacante con scope válido sirven sólo para estas consultas. Las órdenes y permisos conservan su propia autenticación. La población temporal se proyecta como pasajeros. La API aditiva declara el contrato en [f04_enterprise_d_a2.h](../include/f04_enterprise_d_a2.h).

Para el laboratorio Unreal, `run_f04.ps1 -EnterpriseDA2` selecciona la biblioteca A2 y añade la prueba `F04.Core.EnterpriseDA2Population`. La carga dinámica de la nueva entrada permite usar los binarios ABI1 históricos en las pruebas anteriores. Los tests headless acreditan el proveedor ABI1 por separado de Unreal.

La [API de operaciones](../include/f04_enterprise_d_a2_operations.h) expone las agendas, permisos funcionales, presencias temporales, cobertura y déficits. Los emisores de ausencia, alta temporal y clearance son integraciones nativas de confianza. Sus evidencias quedan registradas y pueden auditarse. La automatización de restauración se proyecta como modo lógico para cada demanda humana sin cubrir.

Con `-DF04_A2_ENABLE_FIXTURES=ON`, el proyecto independiente F04 habilita emisores sintéticos para probar transiciones y relevos. Los bridges de producto rechazan esos registros en carga. Las rutas de navegación existentes no autorizan destinos militares A2; el puente de producto devuelve `F04_REVIEW` ante una orden de movimiento A2. Los contratos productivos de adscripción, órdenes, evidencia F11 y disponibilidad están detallados en la matriz. La aceptación física de los establecimientos, Defiant y módulos queda en sus puertas correspondientes.
