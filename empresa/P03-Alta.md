# P03 · Alta digital del comercio

**Antes de habilitar al comercio habría que reconstruir quién aceptó qué versión y con qué facultades.** El contrato entre empresas y el pago del comprador son actos distintos.

## Referencias públicas

En [Stripe · Set up your account](https://docs.stripe.com/get-started/account/set-up), el paso a producción exige verificar la empresa, el producto y la relación del solicitante con el negocio. El [Stripe Services Agreement · introducción y apartados 2.1, 2.3, 11.2 y 11.8](https://stripe.com/legal/ssa) vincula su eficacia al primer acceso o uso, exige autoridad para representar al usuario y contempla comunicaciones electrónicas, modificaciones y licencias de tecnología propia y de terceros.

La [declaración E-SIGN de Stripe · apartados 1, 3 y 4](https://stripe.com/legal/e-sign-disclosure) describe comunicaciones digitales y firmas electrónicas. Estos textos permiten identificar decisiones de diseño. El acuerdo aplicable en Ecuador y su eficacia probatoria siguen por comprobar.

## Cómo funcionaría el alta de EC-1

1. **Representación.** Comercial identifica al comercio privado y contrasta la identidad y las facultades de quien contrata con el documento que las acredita. El adquirente gestiona por separado la afiliación.
2. **Oferta.** Jurídico publica una versión descargable de condiciones, tarifas, licencia, soporte, reglas de tratamiento de datos y anexos. El mensaje que perfecciona el contrato incluiría las condiciones generales completas, según el [Código de Comercio, art. 246](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiYWNkMzY5YjMtYzIxNC00YWE2LWFlN2MtY2NmNzQ2ZjZlMjFmLnBkZiJ9). Se conservaría la copia exacta presentada y los anexos secundarios enlazados, con su versión.
3. **Aceptación.** El representante autenticado realiza una acción expresa y recibe una copia. Se registraría por separado el acuse de recibo. Se vinculan comercio, representante, versión, fecha y constancia de entrega. Una huella digital ayuda a comparar archivos, pero por sí sola no identifica al firmante.
4. **Integración.** El administrador del comercio autoriza al equipo técnico a configurar la conexión con la pasarela. [Stripe · Developer roles y Sandboxes roles](https://docs.stripe.com/get-started/account/teams/roles) distingue permisos sobre claves y pruebas. Poder configurar una integración no acredita poder para contratar.

## Activos y puntos por confirmar

Pedir a Producto la interfaz de alta, el historial de versiones, los permisos del panel y la política de conservación. Revisar con Desarrollo los derechos sobre el código de la página, el conector al adquirente, las bibliotecas y la documentación entregada al comercio. Deben identificarse titular, versión y licencia de cada componente. Ninguno de estos registros internos se ha aportado.

**Seguir el hallazgo** · [[N03-Comercio]] → [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]

**Otros controles** · [[N05-Software]] · [[N06-Contratos]] · [[N04-Transparencia]] si cambia el tipo de contratante.

[[E01-Stripe]] · [[README]] · [[Fuentes]]
