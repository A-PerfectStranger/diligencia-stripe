# Ensayo · Dos autorizaciones distintas

**¿Qué se comprueba antes de ofrecer y qué se comprueba antes de anunciar un abono?** Reproducimos dos reglas de decisión con datos ficticios. Las pruebas se ejecutan en nuestro equipo, sin consultar al BCE ni conectarse a Stripe.

Desde la carpeta de la bóveda, con Python 3.9 o posterior, ejecutamos `python3 herramientas/ensayo.py`. El archivo también puede leerse en un editor. Cada prueba cambia un dato y compara el resultado con el esperado. Un fallo imprime el nombre del caso y ambos resultados.

| Condición simulada | Resultado esperado | Fundamento |
|---|---|---|
| Solo hay solicitud, el acto perdió vigencia o pertenece al adquirente | BLOQUEAR | [[N08-Pagos]], art. 180 de la codificación y art. 113 del código |
| Se cambia el servicio, medio o canal, uno por vez | BLOQUEAR | El acto delimita el servicio, medio y canal |
| El catastro discrepa del acto | BLOQUEAR | Nuestro criterio de prudencia hasta aclararlo con el BCE |
| Coinciden la ficha y el diseño | CONTINUAR REVISIÓN | Aún faltan los demás controles de [[V01-Permiso]], [[V02-Trazas]] y [[V03-Prueba]] |
| El emisor autorizó el pedido de USD 40, sin constancia de abono | PENDIENTE DE LIQUIDACIÓN | [[P01-Pasarela]] y lección de [[C01-Caso]] |
| Existe abono confirmado para el mismo pedido autorizado | ACREDITADA | Se exige un segundo hecho verificable |
| No se ha recibido autorización ni abono | SIN AUTORIZAR | Evitar que la ausencia de registros se interprete como éxito |
| Cambia referencia, importe neto, moneda o comercio | REVISAR | El abono debe corresponder al mismo pedido |
| Aparece un abono sin autorización conocida | REVISAR | Conciliar antes de afirmar el resultado |

**Alcance.** Los dieciséis casos de `ensayo.py` comprueban reglas didácticas. Se simula un solo pago completo sin comisiones, por lo que el abono esperado es de 4.000 centavos de USD. Si se pactaran comisiones, habría que calcular el neto y conciliarlo con el adquirente. La ficha presupone una lectura correcta del acto. En la operación habría que autenticarlo, comprobar los registros de publicación, alta y pago, contrastar el abono con el adquirente y probar los canales de comunicación. Las pruebas locales no certifican que esas tareas se hayan ejecutado.

[[README]] · [[A01-Acceso]] · [[Guion]]

## Dos controles adicionales

Para repetir las siete pruebas adicionales ejecutamos `python3 herramientas/controles.py`. Usamos un receptor HTTP de prueba en el propio equipo (127.0.0.1, puerto efímero) y archivos temporales. Los cuatro casos de [[V02-Trazas]] confirman primero un envío permitido y después contrastan el contenido realmente recibido con el esperado. Se rechazan ruta incorrecta, garantía vencida o ausente, diagnóstico opcional excluido y reintento con permiso reducido. Se comprueba además el reenvío del conjunto reducido.

Los tres casos de [[V03-Prueba]] recuperan la tarifa A tras publicar B, alteran un byte y sustituyen mensaje y huella a la vez. La última prueba muestra que el cotejo local acepta el par alterado y el testigo separado detecta la diferencia. El testigo reside en la memoria de la prueba. No acredita custodia independiente, sello, firma, identidad, infraestructura WORM ni configuración de red de Stripe. Los protocolos de las notas V siguen pendientes de evidencia empresarial.
