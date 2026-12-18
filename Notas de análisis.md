# Notas de análisis · Stripe en Ecuador

**¿Qué debería hacer primero Stripe?** Como GP 2, priorizamos [[H01-Habilitacion|H01]]. Antes de ofrecer la pasarela en Ecuador, recomendamos que la sociedad que vaya a operarla acredite que cuenta con la autorización del Banco Central del Ecuador (BCE). Para comprobarlo pediríamos la resolución individual, consultaríamos el catastro y probaríamos qué ocurre cuando el permiso no cubre la operación.

[[README|Inicio]] · [[Mapa-de-debida-diligencia.canvas|Mapa de los tres hallazgos]] · [[Fuentes|Documentos consultados]]

## 1. La empresa y la operación que analizamos

**Hechos documentados.** Stripe ofrece infraestructura de pagos, páginas de cobro, interfaces de programación y herramientas de prevención de fraude. El 18 de diciembre de 2026, Ecuador no figuraba en su [lista de países para el alta ordinaria de comercios de Payments](https://stripe.com/global). Un comprador ubicado en Ecuador puede intervenir en una operación con un comercio extranjero. La disponibilidad de otros productos se comprueba por separado. En [[E01-Stripe]] comparamos los contratos publicados para México y Brasil y explicamos por qué el papel de Stripe puede cambiar entre mercados.

**Nuestro supuesto EC-1.** Partimos de un comercio que quiere cobrar USD 40 por internet. Planteamos una sociedad privada local, Stripe EC, que contrataría con el comercio y transmitiría la solicitud de autorización de la tarjeta. El adquirente afiliaría al comercio y le abonaría directamente el dinero. Inferimos que debemos analizar la función de pasarela incluso si Stripe EC nunca custodia fondos.

**Qué falta confirmar.** Pediríamos a Jurídico el título y los contratos, a Ingeniería el diagrama de la página de cobro, la API y los avisos automáticos, y a Operaciones una conciliación con el adquirente. Con Privacidad revisaríamos quién accede a identificadores, datos de tarjeta, direcciones IP, señales de fraude y poderes de los representantes. Incluiríamos a proveedores de nube y soporte. No hemos recibido evidencia interna de una operación local.

## 2. Marco regulatorio y aplicabilidad

Revisamos los siete temas de la consigna y añadimos el régimen de pagos porque determina si se puede ofrecer el servicio.

| Tema y disposición | Nuestra conclusión para EC-1 |
|---|---|
| [[N01-COIP\|Delitos informáticos]] · COIP, arts. 190, 231 y 234 | **Aplica el marco penal.** Ante un desvío del abono o acceso no autorizado, preservaríamos las trazas para distinguir las conductas. Una alerta por sí sola no acredita delito. |
| [[N02-Datos\|Datos personales]] · LOPDP, arts. 2–4, 7, 33–37, 55–60 y 71–72 | **Aplica.** Identificamos al responsable o encargado por cada finalidad. El papel del receptor define las garantías que pediríamos y el régimen de infracciones depende de la conducta. |
| [[N03-Comercio\|Comercio electrónico]] · Ley 67, arts. 2, 6–8 y 44–46, y Código de Comercio, arts. 243–246 | **Aplica.** Pediríamos el mensaje completo, la aceptación atribuible y la versión conservada. La intervención de una entidad de certificación exige un análisis adicional. |
| [[N04-Transparencia\|Información pública]] · LOTAIP, arts. 8, 19 y 41–43 | **Fuera del supuesto privado.** Reabriríamos el análisis si cambian los recursos, las funciones, la participación estatal o la información que maneja la sociedad. |
| [[N05-Software\|Propiedad intelectual]] · COESCCI, arts. 102, 131, 133, 140 y 142, y Decisión 351, arts. 52–53 | **Aplica.** Verificaríamos autoría, titularidad y licencias del código y de las bibliotecas. El registro facilita la prueba y la protección nace con la creación. |
| [[N06-Contratos\|Contratos de software]] · Código de Comercio, arts. 74–76, 243–246 y 673–677 | **Aplica.** Como proveedor, Stripe EC debe poder conceder los derechos pactados. Como contratante, el comercio necesita condiciones claras de continuidad, soporte y salida. Los arts. 673–677 se refieren a prestaciones de resultado. |
| [[N07-Ciberseguridad\|Ciberseguridad]] · LOPDP, arts. 37 y 43, BCE-GG-024-2024, art. 23, y Ley Orgánica para la Transformación Digital y Audiovisual, arts. 20-A y 20-K | **Aplica con condiciones.** Revisamos seguridad y notificaciones. Para exigir los deberes adicionales comprobaríamos clasificación, dependencia y normativa técnica aplicable. |
| [[N08-Pagos\|Pagos y prevención de lavado]] · codificación monetaria, arts. 90.25, 166.2 y 180, COMF, art. 113, y ley de prevención de lavado, arts. 27.5 y 34 | **Aplica bajo EC-1.** Exigiríamos el título de la operadora y revisaríamos el programa de prevención. Si también recauda y acredita fondos, reevaluaríamos la agregación. |

## 3. Tres hallazgos y cómo los comprobaríamos

### H01 · Ofrecer la pasarela sin acreditar la autorización

En [[P01-Pasarela]], la operadora podría confundir el permiso del adquirente con el suyo. La [[Codificacion-BCE.pdf#page=62|codificación del BCE, art. 166.2]] incluye la pasarela y el [[COMF-Libro-I.pdf#page=63|art. 113 del COMF]] alcanza a quien ofrezca u opere el servicio sin autorización. Identificamos riesgo de suspensión y multa en [[H01-Habilitacion]].

Proponemos que el representante legal gestione la habilitación y que Comercial e Ingeniería mantengan cerradas la oferta, el alta y la operación real ([[A01-Acceso]]). En [[V01-Permiso]] contrastaríamos titular y servicio con el [[Catastro-BCE.pdf#page=2|catastro]] y medio y canal con el acto. Un permiso ajeno, un canal distinto o una solicitud pendiente deben impedir las tres acciones.

### H02 · Permitir que otro destinatario reutilice los datos

En [[P02-Datos]] distinguimos al proveedor que aloja el pedido bajo instrucciones de quien reutiliza los datos para su propio modelo antifraude. Clasificar mal al segundo podría permitir perfiles sin respaldo jurídico ([[N02-Datos]] y [[H02-Transferencia]]).

Proponemos que Privacidad documente cada uso y que Ingeniería limite las salidas por entidad, país, finalidad y campos ([[A02-Destinos]]). En [[V02-Trazas]] compararíamos el contrato, la regla activa y lo recibido en destino. Si la entrega depende de una garantía que ya venció, el receptor debe registrar cero entregas, incluso tras reintentos.

### H03 · Aplicar una tarifa sin poder probar su aceptación

En [[P03-Alta]], si el representante aceptó la tarifa A el lunes y el proveedor publicó B el martes, un enlace al texto actual deja sin resolver qué se pactó. Según [[N03-Comercio]], abrir el mensaje o acusar recibo tampoco demuestra la aceptación. Esa incertidumbre origina [[H03-Aceptacion]].

Proponemos que Jurídico valide las facultades y el texto, y que Producto e Ingeniería conserven la aceptación y la versión íntegra ([[A03-Versiones]]). En [[V03-Prueba]] pediríamos recuperar A y detectar una alteración conjunta del documento y su huella mediante una referencia custodiada por separado.

## 4. Por qué atendemos H01 primero

En [[D01-Prioridad]] asignamos 9 de 9 a H01 y a un defecto común de la plantilla de H03. H02 obtiene 6 de 9 si solo afecta a una vía de tratamiento y subiría a 9 si afectara a todos los pedidos. Desempatamos por el primer acto externo. En EC-1 todavía no hay comercios ni datos reales y la oferta puede preceder tanto al alta como al cobro.

Comparamos **operar con autorización propia** y **licenciar el software a un tercero habilitado que asuma toda la operación**. Preferimos la primera opción porque conserva la relación directa con el comercio. La segunda gana si damos más peso al plazo, pero exige ceder el control efectivo. Mientras se tramita el título, proponemos avanzar en paralelo con los demás controles. Si ya se recopilan datos, debemos protegerlos desde ese momento.

## 5. Qué aprendimos del caso PayPal y Venmo

En la [[FTC-Queja.pdf|queja de la FTC]] se alegó que los avisos de Venmo podían llevar a entregar bienes antes de que los fondos estuvieran disponibles. La [[FTC-Orden.pdf|orden acordada C-4651 de 2018]] exigió aclarar las restricciones y cómo se compartía la información. En [[C01-Caso]] distinguimos esas alegaciones de las obligaciones de la orden.

Nos interesa el efecto que produce un aviso en quien lo recibe. Venmo gestionaba saldos entre personas y funciones sociales en EE. UU. En EC-1 el adquirente abona al comercio en Ecuador. Esta diferencia limita la comparación en materia de licencias. A partir del caso cambiamos la prueba del aviso. Ante un pago de USD 40 autorizado y todavía sin liquidación, exigiríamos que ni la pantalla ni el aviso anuncien un abono. También comprobaríamos que un segundo ajuste de privacidad no amplíe los datos enviados.

En [[Ensayo]] mostramos qué pudimos probar con datos ficticios. En [[Responsables]] identificamos quién debería ejecutar y revisar cada medida antes de abrir el servicio.
