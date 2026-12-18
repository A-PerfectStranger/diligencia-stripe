# Guion · Una compra de USD 40

**Pregunta de apertura** — Si se liquida la compra, el adquirente abonará directamente a la tienda. ¿Puede Stripe ofrecer ya la pasarela? La respuesta depende de qué hace con la orden y de qué servicio le han autorizado.

**Preparación.** Una persona controla el [[Mapa-de-debida-diligencia.canvas|Canvas]]. Encuadrar, contraer paneles y ensayar la selección de la primera fila. Dejar solo tres fuentes listas en pestañas. Abrir la [[Codificacion-BCE.pdf#page=62|codificación local, pp. 62–63]], el [COMF, art. 113, p. 63](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf#page=63) y el [catastro, p. 2](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf#page=2). Si cambia la página buscar «Pasarela de pago», «ofrezcan u operen» y «Kushki». Sin conexión, abrir también [[COMF-Libro-I.pdf#page=63|COMF local]] y [[Catastro-BCE.pdf#page=2|catastro local]].

## Exposición · 16 minutos

Distribución sugerida. El relevo se hace al final de cada tramo. Solo la primera fila requiere abrir todas las notas.

| Reloj e integrante | Qué mostrar | Argumento y pregunta de enlace |
|---|---|---|
| 00:00–02:00 · E. E. A. C. | [[E01-Stripe]] y [[P01-Pasarela]] | La lista de países de Payments no muestra alta ordinaria local. Modelamos una sociedad hipotética. Transmite la orden por USD 40 y el adquirente abona al comercio. ¿La falta de custodia la exime? |
| 02:00–05:00 · D. E. B. G. | Abrir [[N08-Pagos]] desde la fila 01 y su PDF. Mostrar art. 166.2, p. 62, y continuación en p. 63. | El art. 90.25 define la función y el 166 incluye la pasarela. Leer «ofrezcan u operen» en el art. 113 del COMF. ¿Se podría anunciar antes del primer cobro? |
| 05:00–07:00 · R. D. C. T. | [[H01-Habilitacion]] → [[A01-Acceso]] | Riesgo de suspensión y multa desde la oferta. Jurídico valida el acto propio. Ingeniería bloquea publicación, alta y cobro mientras falte. Preguntar qué pasaría con una solicitud en trámite. |
| 07:00–10:00 · E. D. G. R. | [[V01-Permiso]] y catastro. Señalar los dos servicios de Kushki. | Contrastar titular y servicio en el registro, medio y canal en el acto. Si solo consta el permiso del adquirente, mantener el cierre. Incluso con acto propio falta probar los demás controles. Mostrar el rechazo del canal presencial en [[Ensayo]]. |
| 10:00–13:00 · C. O. P. L. | Señalar las filas 02 y 03 en el mapa, 90 segundos cada una. | En [[H02-Transferencia]] detener un envío a destino desconocido y pedir contrato y traza. En [[H03-Aceptacion]] reconstruir qué texto aceptó el representante el lunes si el martes cambió la tarifa. Un acuse no prueba aceptación. |
| 13:00–15:30 · M. S. T. L. | [[C01-Caso]] y [[D01-Prioridad]] | La orden de la FTC inspira pruebas de mensajes y privacidad. Una autorización bancaria no prueba abono. Comparar A y B. La licencia solo sirve si el socio controla la operación y el grupo acepta cambiar el producto. Defender el desempate por la primera actuación externa. |
| 15:30–16:00 | Margen de navegación y cierre | Si hay demora, omitir el ejemplo de canal y pasar al cierre. Conservar la lectura del artículo y la prueba de rechazo. |

> Atendemos H01 primero porque la propia oferta puede activar la sanción. Antes de abrir, comprobaríamos la resolución del BCE y ensayaríamos que un permiso ajeno o incompleto deja bloqueadas las tres vías.

## Defensa · 4 minutos

Responder en el primer minuto con el hecho nuevo, la regla, el responsable y la prueba que cambiaría la decisión. Reservar hasta dos minutos para mostrar la evidencia y un minuto para repreguntas. Elegir la variante pertinente.

| Cambio planteado | Respuesta y evidencia decisiva |
|---|---|
| Stripe afilia por cuenta del adquirente, recauda y luego acredita a los comercios. | Reabrir [[N08-Pagos]], arts. 90.4 y 166.1. Exigir el título de agregación, contratos, capital pagado y cuentas segregadas. Conciliar la liquidación recibida y el abono. Rechazar una cuenta mezclada con gastos propios (norma de tarjetas, arts. 58–59). |
| El socio aloja y opera todo. | Revisar alternativa B en [[D01-Prioridad]]. Comprobar quién contrata, tiene las claves y transmite órdenes. Si Stripe conserva el mando, cambiar la etiqueta contractual no soluciona H01. |
| El proveedor en EE. UU. empieza a reutilizar datos. | Suspender el nuevo uso. Recalificar el rol y comprobar en [[V02-Trazas]] fundamento, información, mecanismo internacional, registro y destino observado. |
| La tienda alega que solo recibió un correo. | Aplicar [[N03-Comercio]], arts. 243–246 del código. Sin aceptación atribuible, bloquear el alta y repetir el proceso con texto íntegro. |
| Un municipio encarga el servicio. | Verificar objeto, fondos, información pública y posibles delegaciones en [[N04-Transparencia]]. Si se recaudan recursos públicos, comprobar el título del art. 166.6 en [[N08-Pagos]], el manual de prevención, la calificación como corresponsal y los convenios. Sin ellos, bloquear la recaudación. |
| Ya hay una filtración. | Contener primero, preservar registros y documentar cuándo se detectó. Aplicar [[N07-Ciberseguridad]] y [[N02-Datos]] según sujetos y efectos. Pedir acuses de las notificaciones exigibles. |

**Variantes adicionales para ensayar**

- **Sucursal o S.A.S.** Jurídico coteja registro de sucursal y titular. La S.A.S. no consta en la lista del art. 90.3. Pedir fundamento antes de aceptar esa forma. [[N08-Pagos]]
- **Adquirencia no financiera.** Exigir autorización específica (art. 166.8), licencia de marca y capital del art. 8 de la norma de tarjetas. Comprobar el recálculo anual y la segregación. [[N08-Pagos]]
- **Ataque de denegación de servicio sin extracción.** Operaciones contiene y recupera. Verificar duración, condición de servicio esencial y pérdida de disponibilidad de datos. Documentar por separado la decisión sobre cada aviso. [[N07-Ciberseguridad]] y [[N02-Datos]]
- **Grupo internacional con normas corporativas vinculantes.** Pedir aprobación, partes y flujos cubiertos. Sin cobertura, suspender y buscar otra vía. Una multa se calcula según sujeto, infracción y metodología, sin multiplicar automáticamente el máximo por el volumen global. [[N02-Datos]]
- **La red autentica por sí sola.** Pedir prueba de la vinculación y del uso, criterios del emisor y prueba de no discriminación por marca. Separar el deber propio de interoperabilidad de la pasarela (art. 17) y la responsabilidad del emisor por los mecanismos de autenticación (art. 28). [[V01-Permiso]]

**Repregunta sobre la prioridad.** ¿Qué ocurre si ya se recopilan datos de representantes antes del lanzamiento? Privacidad debe validar la base y restringir los accesos antes del primer dato real. Si ya se produjo una exposición, primero se contiene, sin levantar el bloqueo comercial. La matriz ordena la preparación bajo EC-1 y admite el cambio de prioridad de [[D01-Prioridad]].

[[README]] · [[Difusion]] · [[Fuentes]]
