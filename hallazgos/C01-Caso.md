# C01 · PayPal y Venmo ante la FTC

**Una notificación de pago puede inducir al comercio a entregar un pedido antes de que el dinero esté disponible.** Esa lección nos llevó a revisar cómo probaríamos el abono, los permisos y los avisos antes del lanzamiento.

## Lo que consta en el expediente C-4651

Copias de la FTC para lectura sin conexión · [[FTC-Queja.pdf|Alegaciones]] · [[FTC-Orden.pdf|Orden acordada]]

**Alegaciones.** La Federal Trade Commission (FTC) de EE. UU. sostuvo que Venmo avisaba de saldos transferibles aunque una revisión posterior podía demorar o revertir la operación. Describió usuarios que entregaron bienes al confiar en el aviso. También alegó que seleccionar una audiencia privada podía dejar a la contraparte la posibilidad de publicar el pago si seguía activo otro ajuste. Véase [FTC · Complaint, párrs. 10–15, 24–27 y 29–30](https://www.ftc.gov/system/files/documents/cases/1623102_c-4651_paypal_venmo_complaint_final.pdf).

**Resultado documentado.** El 23 de mayo de 2018 la FTC emitió una orden acordada con PayPal, operador de Venmo. Prohibió tergiversar las restricciones del servicio y el alcance de los controles de privacidad. Exigió advertir sobre las revisiones y sus posibles efectos junto al mensaje de disponibilidad y explicar por separado cómo se comparte y limita la información. PayPal admitió los hechos necesarios para la jurisdicción, sin admisión general de los cargos. [FTC · Decision and Order, pp. 1–4 y 8, apartados I–III](https://www.ftc.gov/system/files/documents/cases/1623102-c4651_paypal_venmo_decision_and_order_final_5-24-18.pdf).

**Seguridad y avisos.** En los [cargos IV–VI, párrs. 32–40 y 50–62](https://www.ftc.gov/system/files/documents/cases/1623102_c-4651_paypal_venmo_complaint_final.pdf), la FTC también alegó promesas engañosas de seguridad bancaria, avisos poco visibles e inexactos, fallos de entrega del aviso, falta de un programa escrito suficiente y ausencia de alertas sobre cambios de credenciales o dispositivos. Distinguió la Privacy Rule y Regulation P de la Safeguards Rule de la ley Gramm-Leach-Bliley. Los [apartados IV–V de la orden](https://www.ftc.gov/system/files/documents/cases/1623102-c4651_paypal_venmo_decision_and_order_final_5-24-18.pdf#page=5) prohíben infringir las reglas allí citadas y exigen evaluaciones independientes inicial y bienales por diez años. Ver [expediente oficial 162 3102](https://www.ftc.gov/legal-library/browse/cases-proceedings/162-3102-paypal-inc-matter). Estas reglas estadounidenses no son fuente de obligaciones ecuatorianas.

## Qué cambia para Stripe EC

Comparamos ambos servicios porque el receptor puede decidir si entrega un pedido basándose en un aviso digital. Venmo gestionaba saldos entre personas y tenía funciones sociales. En [[P01-Pasarela]] el adquirente paga directamente al comercio y [[P02-Datos]] prevé avisos entre servidores. La orden estadounidense no determina la habilitación ecuatoriana ni la licitud de una transferencia internacional.

| Comprobación inicial | Qué comprobaríamos a partir del caso |
|---|---|
| El aviso llega y la firma es válida. | Simularíamos una autorización de USD 40 sin liquidación. Compararíamos la pantalla y el aviso al comercio. Ninguno puede indicar fondos acreditados. |
| El titular excluye el diagnóstico opcional. | Daríamos al comercio un permiso más amplio en otro ajuste. Comprobaríamos en el receptor que el campo sigue excluido, también al reintentar. |
| Existe un aviso de privacidad. | Probaríamos su visibilidad y entrega antes de recoger datos en [[P03-Alta]]. Al cambiar el correo, comprobaríamos que se alerta al canal anterior y conservaríamos constancia en [[V03-Prueba]]. |
| Se promete seguridad. | Contrastaríamos cada afirmación pública con alcance técnico, plan escrito y última evaluación en [[N07-Ciberseguridad]]. Pediríamos retirar las afirmaciones sin respaldo. |

Incorporamos estos criterios a la decisión [[D01-Prioridad]]. Los criterios locales son la información previa sobre acreditación de [[N08-Pagos]] (codificación monetaria, art. 167) y la información al titular de [[N02-Datos]] (LOPDP, art. 12). Las pruebas son controles propuestos por el equipo.

**Comprobar** · [[A01-Acceso]] → [[V01-Permiso]] · [[A02-Destinos]] → [[V02-Trazas]]

[[README]] · [[Fuentes]]
