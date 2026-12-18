# C01 · PayPal y Venmo ante la FTC

**Una notificación de pago puede inducir al comercio a entregar un pedido antes de que el dinero esté disponible.** En EC-1 esto cambia dos pruebas previas al lanzamiento, una sobre el estado del pago y otra sobre quién recibe los datos.

## Lo que consta en el expediente C-4651

**Alegaciones.** La Federal Trade Commission (FTC) de EE. UU. sostuvo que Venmo avisaba de saldos transferibles aunque una revisión posterior podía demorar o revertir la operación. Describió usuarios que entregaron bienes al confiar en el aviso. También alegó que seleccionar una audiencia privada podía dejar a la contraparte la posibilidad de publicar el pago si seguía activo otro ajuste. Véase [FTC · Complaint, párrs. 10–15, 24–27 y 29–30](https://www.ftc.gov/system/files/documents/cases/1623102_c-4651_paypal_venmo_complaint_final.pdf).

**Resultado documentado.** El 23 de mayo de 2018 la FTC emitió una orden acordada con PayPal, operador de Venmo. Prohibió tergiversar las restricciones del servicio y el alcance de los controles de privacidad. Exigió advertir sobre las revisiones y sus posibles efectos junto al mensaje de disponibilidad y explicar por separado cómo se comparte y limita la información. PayPal admitió los hechos necesarios para la jurisdicción, sin admisión general de los cargos. [FTC · Decision and Order, pp. 1–4 y 8, apartados I–III](https://www.ftc.gov/system/files/documents/cases/1623102-c4651_paypal_venmo_decision_and_order_final_5-24-18.pdf).

## Qué cambia para Stripe EC

En ambos diseños el receptor puede actuar a partir de un aviso digital. Venmo gestionaba saldos entre personas y tenía funciones sociales. En [[P01-Pasarela]] el adquirente paga directamente al comercio y [[P02-Datos]] prevé avisos entre servidores. La orden estadounidense no determina la habilitación ecuatoriana ni la licitud de una transferencia internacional.

| Comprobación inicial | Prueba que añadimos por el caso |
|---|---|
| El aviso llega y la firma es válida. | Simular una autorización de USD 40 sin liquidación. Comparar pantalla y aviso al comercio. Ninguno puede indicar fondos acreditados. |
| El primer envío usa un destino aprobado. | Cambiar la configuración del comercio entre el intento fallido y el reenvío. La nueva configuración no puede ampliar los datos ni los destinatarios permitidos. |

Incorporamos ambos ensayos a la decisión [[D01-Prioridad]]. Los criterios locales son la información previa sobre acreditación de [[N08-Pagos]] (codificación monetaria, art. 167) y la información al titular de [[N02-Datos]] (LOPDP, art. 12). Las pruebas son controles propuestos por el equipo.

**Comprobar** · [[A01-Acceso]] → [[V01-Permiso]] · [[A02-Destinos]] → [[V02-Trazas]]

[[README]] · [[Fuentes]]
