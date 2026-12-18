# P02 · Destinos de los datos

**Distinguimos dos usos de los datos del pedido.** Uno permite ejecutar el pago por instrucciones del comercio. El otro permite prevenir el fraude en toda la plataforma. En cada caso preguntamos quién decide la finalidad y desde qué país se accede a los datos.

## Lo que declara Stripe

El [acuerdo de tratamiento de datos · apartados 2, 3.1, 3.2 y 6](https://stripe.com/legal/dpa) contempla al comercio como responsable y a Stripe como encargado en servicios por instrucciones. También describe a Stripe como responsable cuando decide fines y medios propios, entre ellos prevenir fraude en su plataforma. Menciona transferencias a Stripe, LLC en EE. UU. y posibles destinatarios en otras jurisdicciones.

La [lista de subencargados · List of Sub-processors](https://stripe.com/legal/service-providers) identifica, por ejemplo, a Amazon Web Services, Inc. como proveedor de nube de EE. UU. para datos de usuarios empresariales, representantes y clientes finales. El país de la entidad no determina dónde está cada copia ni quién accede a ella. [Stripe Radar · Get started y Transaction risk prevention](https://docs.stripe.com/radar) documenta evaluación de riesgo en tiempo real y revisión humana de pagos sospechosos.

## Inventario preliminar de EC-1

Planteamos estas hipótesis para contrastarlas con los contratos y la configuración real. El identificador de pedido puede seguir vinculado a una persona aunque se retire su nombre.

| Trayecto y finalidad | Campos que habría que rastrear | Función que debe comprobarse |
|---|---|---|
| Representante → alta del comercio | Nombre, contacto, identificador y facultades | Stripe EC sería responsable de su propia relación comercial. |
| Comprador → página → adquirente | Datos de tarjeta, importe, referencia de pedido | Si solo sigue instrucciones del comercio, Stripe EC actuaría como encargado en esa tarea. Examinar los fines propios del adquirente. |
| Pasarela → antifraude con acceso desde EE. UU. | IP, dispositivo, importe, identificador y resultado de riesgo | Stripe EC sería responsable si define el análisis para proteger su plataforma. Identificar quién decide sobre bloqueos y revisiones. |
| Pasarela → comercio y soporte en nube | Referencia, estado, hora y registros de entrega | Distinguir el aviso al comercio del posible acceso de proveedores a copias de soporte. |

**Por qué importa el papel del receptor.** Si el proveedor de nube en EE. UU. solo trata datos por instrucciones documentadas y sin fines propios, el encargo queda fuera del concepto de transferencia según la [Resolución SPDP-SPD-2026-0004-R · art. 23](https://www.spdp.gob.ec/wp-content/uploads/2026/12/SPDP-SPD-2026-0004-R.pdf). Si, como hipótesis, Stripe EC envía datos a Stripe, LLC en EE. UU. y esta última reutiliza información personal para su propio sistema antifraude, examinaríamos la comunicación internacional entre responsables en [[N02-Datos]]. El DPA distingue funciones de Stripe y menciona el destino estadounidense, pero no acredita esa combinación concreta de entidades y fines en Ecuador. Pediríamos el convenio intragrupo, el control societario y la configuración. Una empresa antifraude ajena al grupo no puede acogerse al supuesto intragrupo.

## Prueba que pediríamos

Para el pedido sintético de [[P01-Pasarela]], Privacidad e Ingeniería deben cotejar el esquema de campos con las salidas de red y los accesos remotos, incluidas copias, diagnósticos y respaldos. Por cada destino pediríamos el nombre de la entidad receptora, país, propósito, instrucciones, mecanismo jurídico y fecha de supresión. Un contrato global o una lista pública de proveedores no resuelven por sí solos esta revisión.

**Seguir el hallazgo** · [[N02-Datos]] → [[H02-Transferencia]] → [[A02-Destinos]] → [[V02-Trazas]]

**Otros controles** · [[N07-Ciberseguridad]] · [[N06-Contratos]] · [[P03-Alta]]

[[E01-Stripe]] · [[README]] · [[Fuentes]]
