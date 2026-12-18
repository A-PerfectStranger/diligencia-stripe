# Guion · Una compra de USD 40

**Abrimos con una pregunta.** Si el adquirente entrega los USD 40 directamente a la tienda y Stripe nunca recibe el dinero, ¿puede ofrecer ya la pasarela? Para responder seguimos la orden, identificamos al operador y revisamos su autorización.

**Preparación.** Una persona del equipo maneja el [[Mapa-de-debida-diligencia.canvas|Canvas]]. Contraemos los paneles, encuadramos el mapa y seleccionamos la primera fila. Abrimos en tres pestañas la [[Codificacion-BCE.pdf#page=62|codificación local, pp. 62–63]], el [COMF, art. 113, p. 63](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf#page=63) y el [catastro, p. 2](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf#page=2). Si cambia la paginación, buscamos «Pasarela de pago», «ofrezcan u operen» y «Kushki». Sin conexión, usamos también [[COMF-Libro-I.pdf#page=63|COMF local]] y [[Catastro-BCE.pdf#page=2|catastro local]].

## Exposición · 16 minutos

Proponemos estos turnos. Abrimos todas las notas de la fila 01 y usamos el mapa para resumir las otras dos. En [[Notas de análisis]] reunimos el argumento completo.

| Tiempo e integrante | Qué mostramos | Qué explicamos |
|---|---|---|
| 00:00–02:00 · E. E. A. C. | [[E01-Stripe]] y [[P01-Pasarela]] | La lista de países de Payments no muestra alta ordinaria local. Modelamos una sociedad hipotética. Transmite la orden por USD 40 y el adquirente abona al comercio. ¿La falta de custodia la exime? |
| 02:00–05:00 · D. E. B. G. | Abrimos [[N08-Pagos]] y su PDF en el art. 166.2, pp. 62–63. | El art. 90.25 define la función y el 166 incluye la pasarela. Destacamos «ofrezcan u operen» en el art. 113 del COMF. ¿Se podría anunciar antes del primer cobro? |
| 05:00–07:00 · R. D. C. T. | [[H01-Habilitacion]] → [[A01-Acceso]] | La oferta ya expone a suspensión y multa. Proponemos que Jurídico valide la resolución y que Ingeniería bloquee publicación, alta y cobro mientras falte. ¿Qué pasaría si solo tuviéramos una solicitud en trámite? |
| 07:00–10:00 · E. D. G. R. | [[V01-Permiso]] y catastro. Señalamos los dos servicios de Kushki. | Contrastamos titular y servicio en el registro, medio y canal en el acto. El permiso del adquirente no basta. Incluso con acto propio quedan otros controles. Mostramos el rechazo del canal presencial en [[Ensayo]]. |
| 10:00–13:00 · C. O. P. L. | Señalamos las filas 02 y 03 en el mapa, 90 segundos cada una. | En [[H02-Transferencia]] bloquearíamos el envío a un destino desconocido y pediríamos el contrato y la traza. En [[H03-Aceptacion]] reconstruiríamos qué texto aceptó el representante el lunes si el martes cambió la tarifa. Un acuse no prueba aceptación. |
| 13:00–15:30 · M. S. T. L. | [[C01-Caso]] y [[D01-Prioridad]] | La orden de la FTC inspira pruebas de mensajes y privacidad. Una autorización bancaria no prueba abono. Comparamos A y B. La licencia requiere ceder la operación al socio. Priorizamos H01 porque podemos exponernos desde la oferta. |
| 15:30–16:00 | Margen de navegación y cierre | Si nos retrasamos, abreviamos la comparación de alternativas. Mantenemos la lectura del artículo y la prueba de rechazo. |

> Atendemos H01 primero porque la propia oferta puede activar la sanción. Antes de abrir, comprobaríamos la resolución del BCE y ensayaríamos que un permiso ajeno o incompleto deja bloqueadas las tres vías.

## Defensa · 4 minutos

En el primer minuto identificamos qué hecho cambió, qué regla se aplica y quién tendría que actuar. Reservamos dos minutos para mostrar qué evidencia cambiaría nuestra decisión y un minuto para repreguntas. Elegimos la variante que plantee el docente.

| Cambio planteado | Respuesta y evidencia decisiva |
|---|---|
| Stripe afilia por cuenta del adquirente, recauda y luego acredita a los comercios. | Volveríamos a [[N08-Pagos]], arts. 90.4 y 166.1. Exigiríamos el título de agregación, contratos, capital pagado y cuentas segregadas. Conciliaríamos la liquidación recibida y el abono. Rechazaríamos una cuenta mezclada con gastos propios (norma de tarjetas, arts. 58–59). |
| El socio aloja y opera todo. | Revisaríamos la alternativa B en [[D01-Prioridad]]. Comprobaríamos quién contrata, tiene las claves y transmite órdenes. Si Stripe conserva el mando, cambiar la etiqueta contractual no soluciona H01. |
| El proveedor en EE. UU. empieza a reutilizar datos. | Recomendaríamos suspender el nuevo uso. Revisaríamos el rol y comprobaríamos en [[V02-Trazas]] fundamento, información, mecanismo internacional, registro y destino observado. |
| La tienda alega que solo recibió un correo. | Aplicaríamos [[N03-Comercio]], arts. 243–246 del código. Sin aceptación atribuible, propondríamos bloquear el alta y repetir el proceso con texto íntegro. |
| Un municipio encarga el servicio. | Revisaríamos objeto, fondos, información pública y posibles delegaciones en [[N04-Transparencia]]. Si se recaudan recursos públicos, exigiríamos el título del art. 166.6 en [[N08-Pagos]], el manual de prevención, la calificación como corresponsal y los convenios. Sin ellos, recomendaríamos bloquear la recaudación. |
| Ya hay una filtración. | Nuestra primera medida sería contenerla, preservar los registros y documentar cuándo se detectó. Aplicaríamos [[N07-Ciberseguridad]] y [[N02-Datos]] según sujetos y efectos. Pediríamos acuses de las notificaciones exigibles. |

**Variantes adicionales para ensayar**

- **Sucursal o S.A.S.** Jurídico coteja registro de sucursal y titular. La S.A.S. no consta en la lista del art. 90.3. Pediríamos fundamento antes de aceptar esa forma. [[N08-Pagos]]
- **Adquirencia no financiera.** Exigiríamos autorización específica (art. 166.8), licencia de marca y capital del art. 8 de la norma de tarjetas. Comprobaríamos el recálculo anual y la segregación. [[N08-Pagos]]
- **Ataque de denegación de servicio sin extracción.** Operaciones contiene y recupera. Verificaríamos duración, condición de servicio esencial y pérdida de disponibilidad de datos. Documentaríamos por separado la decisión sobre cada aviso. [[N07-Ciberseguridad]] y [[N02-Datos]]
- **Grupo internacional con normas corporativas vinculantes.** Pediríamos la aprobación y la lista de partes y flujos cubiertos. Sin cobertura, suspenderíamos el envío hasta encontrar otra vía. Una multa se calcula según sujeto, infracción y metodología, sin multiplicar automáticamente el máximo por el volumen global. [[N02-Datos]]
- **La red autentica por sí sola.** Pediríamos prueba de la vinculación y del uso, criterios del emisor y prueba de no discriminación por marca. Distinguimos el deber propio de interoperabilidad de la pasarela (art. 17) y la responsabilidad del emisor por los mecanismos de autenticación (art. 28). [[V01-Permiso]]

**Repregunta sobre la prioridad.** ¿Qué ocurre si ya se recopilan datos de representantes antes del lanzamiento? Privacidad debe validar la base y restringir los accesos antes del primer dato real. Si ya se produjo una exposición, primero se contiene, sin levantar el bloqueo comercial. La matriz ordena la preparación bajo EC-1 y admite el cambio de prioridad de [[D01-Prioridad]].

[[README]] · [[Difusion]] · [[Fuentes]]
