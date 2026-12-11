# Protocolo de informes durante la guardia del puente v0.1

Estado: **FOUNDATION FIXED**

## Regla principal

Las estaciones del puente informan al **oficial que tenga el mando del puente en ese momento**, no automáticamente al capitán titular de la nave.

Flujo normal:

ESTACIÓN → OFICIAL AL MANDO DEL PUENTE / OFICIAL DE GUARDIA → CAPITÁN, si procede.

El capitán recibe el informe directamente cuando:

- está personalmente al mando del puente;
- una orden permanente exige notificación;
- el oficial al mando decide escalar;
- la gravedad activa un protocolo de llamada o emergencia.

Las novedades rutinarias pueden ser resueltas por el mando de guardia sin interrumpir al capitán.

## Propuesta en S05 pendiente de Control General: anuncio de presencia y relevo verbal

El propietario ha aprobado para Valhalla que el acceso **desde el exterior del área del puente** del capitán y Primer Oficial se anuncie ceremonialmente como **«¡Capitán en el puente!»** y **«¡Primer oficial en el puente!»**, respectivamente. **El despacho privado anexo forma parte del área funcional del puente: cruzar del despacho a la sala operativa no genera anuncio repetido**. Si el capitán trabaja en su despacho, la guardia queda operativamente bajo el oficial MANDO; si había asumido el mando personalmente debe devolverlo mediante relevo válido antes de retirarse, no por el simple cruce de puerta. **El anuncio no cambia al destinatario de informes**: se mantienen dirigidos al oficial que ejerce MANDO hasta que el capitán o XO **ordene expresamente la toma**, se compruebe su legitimación y se realice el relevo efectivo. Ejemplos: «Tomo el mando de la nave, señor Rodríguez» y «El puente es suyo, señor Rodríguez». La salida física por sí misma no devuelve autoridad. [Ver protocolo documental propuesto](../../catalogo_sistemas/S05_NPC_Tripulacion/PROTOCOLO_ENTRADA_Y_RELEVO_PUENTE.md). Sin modificar la regla vigente de autoridad; **pendiente de ratificación, no runtime**.

## Aplicación a Sensores

El oficial de Sensores comunica contactos, anomalías, degradaciones y otros hallazgos relevantes al mando operativo presente. Ese mando decide si mantener vigilancia, ordenar análisis adicional, cambiar prioridades o avisar al capitán.

El sistema no debe tratar al capitán como receptor obligatorio de todo informe.

## Interacción directa desde una estación

Las consolas que lo requieran pueden ofrecer un canal explícito **COMPUTADORA / OFICIAL AL MANDO** para distinguir entre dar una orden al sistema y hablar con una persona del puente.

- En modo **COMPUTADORA**, texto y voz se interpretan como órdenes o consultas al sistema de la nave.
- En modo **OFICIAL AL MANDO**, texto y voz se consideran diálogo pronunciado por el personaje al oficial que tenga realmente el mando del puente en ese momento.
- El destinatario se resuelve desde el estado vivo de la nave; no se asume que siempre sea el capitán.
- Hablar al oficial al mando no debe ejecutar automáticamente una acción de Sensores.
- La respuesta del oficial pertenece al sistema de diálogo/NPC del puente; la consola solo enruta el mensaje y aporta el contexto operativo necesario.

## Aclaración de autoridad de guardia verificada — 10/12/2026

El destinatario de informes es el **mando efectivo**, no el oficial de mayor rango que simplemente aparezca en el puente. Una cesión a un visitante/superior solo opera tras autorización o sucesión válida, identidad y legitimidad comprobadas, y relevo efectivo. La palabra del solicitante no acredita delegación. La presencia del capitán o primer oficial no implica por sí sola que hayan asumido la guardia; cuando la asumen efectivamente, el destinatario cambia y se comunica el relevo. [Procedimiento general aprobado](./VERIFICACION_Y_RELEVO_DE_AUTORIDAD_2026-12-10.md). Diseño, no implementación.
