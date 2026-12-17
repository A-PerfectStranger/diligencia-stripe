# Guion · Una compra de USD 40

**Pregunta de apertura** — El banco pagará directamente a la tienda. ¿Puede Stripe ofrecer ya la pasarela? La respuesta depende de qué hace con la orden y de qué servicio le han autorizado.

Preparar el [[Mapa-de-debida-diligencia.canvas]] y abrir en otra pestaña la [Codificación del BCE, art. 166 en la página impresa 62](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf#page=62). Tener a mano el [Código Orgánico Monetario y Financiero, art. 113](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf). Si cambia la paginación, buscar «Pasarela de pago» y «que ofrezcan u operen». Ensayar el acercamiento de la fila 01. Las intervenciones por iniciales son una distribución sugerida.

## Exposición · 16 minutos

### 00:00–02:00 · E. E. A. C. · Plantear la operación

Abrir [[E01-Stripe]] y [Global availability](https://stripe.com/global). Mostrar el listado por países. Distinguir alta de un comercio ecuatoriano, compra desde Ecuador y disponibilidad de otros productos. Presentar la sociedad propuesta como hipótesis. En [[P01-Pasarela]] seguir el pedido sintético de USD 40. Explicar las dos rutas a la audiencia.

- **Mensajes.** El comercio crea la sesión. La pasarela comunica el pago al adquirente. El emisor responde. Un aviso devuelve el estado al comercio.
- **Dinero.** El adquirente liquida directamente al comercio. Esa diferencia ayuda a descartar agregación en el supuesto inicial.

### 02:00–05:00 · D. E. B. G. · Abrir la disposición

Desde la primera fila, recorrer [[P01-Pasarela]] → [[N08-Pagos]] → [[H01-Habilitacion]]. Abrir la codificación desde la nota. Leer el numeral 2 del art. 166 y señalar el requisito de autorización. Volver al art. 90.25 para comparar la función con la definición. El adquirente puede tener su propio título. ¿Dónde consta el de la sociedad que se presenta como pasarela?

Mostrar el art. 113 del código. Subrayar **«ofrezcan u operen»**. Un piloto comercial sin cobros aún puede exponer a la entidad. El problema no empieza con la primera liquidación. Diferenciar la supervisión de pagos del BCE y los controles de prevención de lavado.

### 05:00–08:00 · R. D. C. T. · Probar la decisión

Seguir [[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]. Abrir el [catastro del BCE](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf). Buscar «Kushki» y mostrar los servicios separados. Volver a la resolución individual que se pediría a Stripe EC. El registro público ayuda a contrastar el titular y servicio. El detalle de medios y canales se comprueba en el acto.

Presentar dos expedientes hipotéticos. Primero, solo una solicitud y el permiso del adquirente. La oferta sigue bloqueada. Segundo, acto propio que cubre tarjeta y web. Aún faltan las pruebas de datos y alta. Abrir [[Ensayo]] para enseñar qué cambia al sustituir solo el canal. Explicar quién decide y qué constancias dejaría.

### 08:00–10:30 · E. D. G. R. · Seguir los datos

En la fila 02, abrir [[P02-Datos]] → [[N02-Datos]] → [[H02-Transferencia]] → [[A02-Destinos]] → [[V02-Trazas]]. Comparar el soporte en nube bajo instrucciones con una empresa que reutiliza las señales del pedido para un modelo propio. Leer el [art. 23 de la norma de transferencias](https://www.spdp.gob.ec/wp-content/uploads/2026/12/SPDP-SPD-2026-0004-R.pdf#page=13).

Mostrar cómo cotejar destino, finalidad y campos reales con el inventario autorizado. Si aparece un destino desconocido, interrumpir la salida y conservar la traza. Distinguir esa alerta de una imputación penal en [[N01-COIP]] y de los avisos por incidentes de [[N07-Ciberseguridad]].

### 10:30–13:00 · C. O. P. L. · Reconstruir el alta

Recorrer [[P03-Alta]] → [[N03-Comercio]] → [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]. El representante recibe el mensaje el lunes y acepta la versión 1. El martes cambia la tarifa. ¿Qué puede probar el proveedor el viernes? Mostrar el [Código de Comercio, arts. 243 y 246](https://www.asambleanacional.gob.ec/es/system/files/ro_codigo_de_comercio.pdf). Pedir la versión íntegra y la aceptación atribuible, separada del acuse. Explicar por qué quien configura la API podría carecer de facultades para contratar.

Conectar [[N06-Contratos]] con [[N05-Software]]. El comercio necesita continuidad y licencia suficiente, y el proveedor debe demostrar que puede concederla. En [[N04-Transparencia]] identificar qué cambia si interviene una entidad pública.

### 13:00–16:00 · M. S. T. L. · Comparar y cerrar

En [[C01-Caso]], distinguir alegaciones y orden acordada de la FTC. Volver al pedido autorizado en el que aún no hay liquidación. La firma del aviso puede ser válida aunque el texto sugiera erróneamente que el dinero ya está disponible. Explicar la prueba adicional sobre reenvíos.

En [[D01-Prioridad]], contrastar operar con título propio y licenciar únicamente el software. Defender el orden por exposición desde la oferta y alcance de la suspensión. Las otras dos acciones avanzan en paralelo. Terminar antes del minuto 16.

> Primero mantendríamos cerrada la oferta hasta acreditar la habilitación. Pediríamos el acto del BCE, lo contrastaríamos con el catastro y probaríamos que un permiso ajeno o incompleto no permite publicar, dar de alta ni cobrar.

## Defensa · 4 minutos

Dedicar 30 segundos a delimitar el nuevo hecho, 60 a citar la regla que cambia, 90 a replantear el riesgo y el control, y 60 a mostrar qué evidencia permitiría aceptar o rechazar la variante. Elegir la fila pertinente.

| Cambio planteado | Respuesta y evidencia decisiva |
|---|---|
| Stripe recauda y luego acredita a los comercios. | Reabrir [[N08-Pagos]], arts. 90.4 y 166.1. Contrastar la función con agregación. Cerrar el nuevo flujo hasta revisar el título, los contratos y la conciliación de las cuentas. |
| El socio aloja y opera todo. | Revisar alternativa B en [[D01-Prioridad]]. Comprobar quién contrata, tiene las claves y transmite órdenes. Si Stripe conserva el mando, cambiar la etiqueta contractual no soluciona H01. |
| El proveedor en EE. UU. empieza a reutilizar datos. | Suspender el nuevo uso. Recalificar el rol y comprobar en [[V02-Trazas]] fundamento, información, mecanismo internacional, registro y destino observado. |
| La tienda alega que solo recibió un correo. | Aplicar [[N03-Comercio]], arts. 243–246 del código. Sin aceptación atribuible, bloquear el alta y repetir el proceso con texto íntegro. |
| Un municipio encarga el servicio. | Verificar objeto, fondos, información pública y posibles delegaciones en [[N04-Transparencia]]. Si hay recaudación pública, revisar además art. 166.6 en [[N08-Pagos]]. Pedir contrato y autorización específica. |
| Ya hay una filtración. | Contener primero, preservar registros y documentar cuándo se detectó. Aplicar [[N07-Ciberseguridad]] y [[N02-Datos]] según sujetos y efectos. Pedir acuses de las notificaciones exigibles. |

[[README]] · [[Difusion]] · [[Fuentes]]
