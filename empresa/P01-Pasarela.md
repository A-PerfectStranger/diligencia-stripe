# P01 · Del pedido al adquirente

**Stripe EC transmitiría la solicitud de autorización.** El adquirente afiliaría y pagaría directamente al comercio. Para decidir si se puede lanzar la pasarela hay que verificar por separado quién mueve los mensajes y quién mueve el dinero.

## Tecnología documentada

En [Stripe · How Checkout works, Checkout lifecycle](https://docs.stripe.com/payments/checkout/how-checkout-works), la aplicación crea una sesión, redirige al comprador a una página alojada y recibe un evento como `checkout.session.completed`. Un *webhook* es el aviso que un servidor envía a otro cuando ocurre ese evento. El [flujo de tarjetas · Authorization y Capture](https://docs.stripe.com/payments/cards/overview) distingue la autorización bancaria de la captura posterior.

La [API de Stripe · The Checkout Session object](https://docs.stripe.com/api/checkout/sessions/object) separa la referencia al intento de pago (`payment_intent`) del estado del pago (`payment_status`). Para el comercio, la consecuencia práctica es comprobar el estado antes de despachar, incluso cuando ya llegó el aviso de sesión completada.

## Recorrido propuesto en EC-1

Ejemplo de diseño con un pedido ficticio de **USD 40**. Solo se permitirían ensayos con datos sintéticos mientras se resuelve la habilitación.

1. **Comercio → pasarela.** Tras el alta, el servidor del comercio solicita por API una sesión para el pedido y su importe. El navegador abre la página alojada.
2. **Comprador → pasarela.** El comprador introduce los datos de tarjeta allí. Proponemos mantener el número completo fuera del servidor del comercio. La [guía de seguridad de Stripe · Use low risk integrations](https://docs.stripe.com/security/guide) explica cómo reducir esa exposición.
3. **Pasarela → adquirente → red → emisor.** Stripe EC transmite la solicitud al adquirente. La respuesta del emisor vuelve por el circuito. El detalle contractual de captura y reversos queda por confirmar.
4. **Pasarela → comercio.** Además de consultar el estado, el comercio verifica la autenticidad del aviso y descarta entregas duplicadas según [Stripe · Handle duplicate events y Verify events are sent from Stripe](https://docs.stripe.com/webhooks).
5. **Adquirente → comercio.** El adquirente liquida directamente al comercio. El aviso técnico y la liquidación bancaria dejan rastros distintos.

**Autenticación.** En la variante con tarjeta vinculada, comprobar la autenticación del alta de tarjeta aunque el importe sea mínimo. Sin vinculación, el emisor debe autenticar antes del pago web. Preservar el resultado y la referencia del emisor, sin guardar secretos. La autenticación del titular, la autorización del cargo y el abono son hechos distintos. Véanse [[N07-Ciberseguridad]] y [[V01-Permiso]], norma de tarjetas, arts. 17 y 28.

## Qué falta demostrar

Solicitar a Operaciones el convenio de afiliación, las cuentas de destino y una conciliación simulada que conecte pedido, autorización y liquidación. Si el dinero pasa por una cuenta concentradora de Stripe EC, hay que reclasificar el modelo. Para controlar el lanzamiento, Ingeniería separaría claves y entornos, como documenta [Stripe · Sandbox versus live mode](https://docs.stripe.com/keys). Esta posibilidad técnica no demuestra que el bloqueo exista.

**Seguir el hallazgo** · [[N08-Pagos]] → [[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]

**Otros controles** · [[N01-COIP]] · [[N07-Ciberseguridad]] · [[P02-Datos]]

[[E01-Stripe]] · [[README]] · [[Fuentes]]
