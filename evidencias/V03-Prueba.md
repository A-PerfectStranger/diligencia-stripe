# V03 · Reconstruir una aceptación anterior

**Evidencia empresarial pendiente.** Proponemos que Auditoría recupere la versión aceptada sin ayuda del desarrollador. Jurídico custodia mensajes, anexos y poderes. Ingeniería aporta los registros de [[A03-Versiones]] y el historial de integridad.

## Protocolo propuesto con dos versiones

Para cada canal de alta de [[P03-Alta]], crearíamos un comercio ficticio, un representante habilitado y un técnico sin poder. Publicaríamos internamente las versiones A y B con tarifas distintas. En cada prueba registraríamos la fecha, la versión del sistema, los resultados y los soportes en un entorno aislado.

| Acción | Resultado exigido |
|---|---|
| Enviar solo un enlace a las condiciones generales. Intentar contratar como técnico. | Cada supuesto por separado bloquea el alta. |
| Solo abrir, solo confirmar recepción o aceptar sin el acuse pactado. | Cero activaciones. Los registros distinguen las tres acciones. |
| Recibir, acusar y aceptar A con facultades acreditadas. | Una única alta simulada. El mensaje contiene el texto completo, la tarifa A y los datos del servicio autorizado de prueba. |
| Publicar B, cambiar un anexo y recuperar A. | Se destacan cambios y se mantiene enlace visible al original. Sigue aplicándose A hasta aceptar B. El representante recupera ambas copias siguiendo instrucciones aparte. |
| Alterar un byte de la copia de prueba. | El cotejo de la huella detecta la alteración y la copia se rechaza. |

## Prueba contra alteración conjunta

**Exigencia jurídica.** Comprobaríamos la integridad, la atribución y el acceso posterior según [[N03-Comercio]], Ley 67, arts. 6–8 y 52–53. **Nuestro diseño.** Proponemos custodiar los originales en almacenamiento de escritura única y lectura múltiple (WORM) con retención por categoría y permisos separados. Fuera de la base operativa conservaríamos un manifiesto con versión, comercio, representante, evento, hora y huellas SHA-256 de cada archivo. Pediríamos a un tercero un sello de tiempo y comprobaríamos su firma, cadena, instante y correspondencia con el manifiesto. Un sello no identifica por sí solo al aceptante ni activa la presunción del art. 53.

1. En una copia aislada, alteraríamos a la vez el documento y su huella local. La comparación con el manifiesto externo y el original bajo retención debe detectar y rechazar el cambio. Intentaríamos también el reemplazo desde una cuenta de Producto. Exigiríamos constancia de la denegación y su registro de auditoría.
2. En móvil y escritorio comprobaríamos que el aviso aparece antes del primer campo personal, que se lee y que consta la entrega de la versión correcta. Ante cambio de correo simulado, comprobaríamos que el canal previo recibe una alerta sin revelar datos de tarjeta. Es una decisión derivada de [[C01-Caso]] y del deber de informar en [[N02-Datos]], distinta de exigir consentimiento para todos los fines.
3. Si se invoca firma certificada, revisaríamos la acreditación del emisor, cadena de confianza, identidad, vigencia y revocación al firmar. Comprobaríamos las facultades por separado.

## Qué cotejaríamos

Contrastaríamos la razón social, facultades en la fecha del acto, versión, anexos accesibles, aceptación expresa y acuse diferenciado. Revisaríamos origen, destino, fechas y horas de creación, generación, procesamiento, envío, recepción y archivo. Para comprobar la regla de retención de cada documento simularíamos su vencimiento. Rechazaríamos el borrado anticipado de correspondencia comercial cubierta por el art. 48 de la ley de prevención de lavado o la retención sin fundamento de información ajena. Verificaríamos niveles de servicio, responsabilidades y, cuando se invoque la calidad de partícipe, servicio y fecha del permiso según [[N08-Pagos]], art. 182 de la codificación monetaria.

**Servicio e integridad.** Simularíamos una caída de 12 minutos frente a un máximo pactado ficticio de 10 minutos por evento sin exclusiones. Compararíamos los registros de ambas partes y exigiríamos que el sistema detecte el incumplimiento, active el escalamiento pactado y aplique la versión aceptada, según [[N06-Contratos]]. Con los criterios de [[N07-Ciberseguridad]] revisaríamos quién puede leer y modificar el archivo. Un técnico sin facultades no debe poder reemplazar la copia ni su huella de control.

**Umbral.** Exigiríamos que todas las pruebas se superen y que se recupere una copia exacta del original. Aplicamos [[N03-Comercio]], arts. 243–246 del Código de Comercio, art. 8 de la Ley de Comercio Electrónico y arts. 1–2 de su Reglamento. Si falla, Producto bloquea el alta o cambio afectado, Jurídico revisa el alcance y Auditoría repite el conjunto tras corregir. En la bóveda solo se referenciaría el expediente protegido.

**Variante pública.** Si cambia el cliente, Jurídico clasifica documentos y verifica el supuesto del art. 8 de [[N04-Transparencia]]. Para la parte publicable del contrato sujeta al art. 19, contrastaríamos la versión aprobada y versión accesible sin formulario, en sesión anónima, con ocultación justificada de datos protegidos. Conservaríamos la URL, fecha, responsable y copia. Rechazaríamos tanto el acceso condicionado a un registro como la divulgación de información protegida.

**Derechos de software.** Si la versión incluye un SDK, pediríamos al responsable de licencias el inventario, versión, avisos de autor y términos de redistribución. Compararíamos el paquete distribuido con la licencia y los títulos del desarrollo propio según [[N05-Software]]. Rechazaríamos la entrega si falta el permiso necesario o se suprimió un aviso obligatorio.

[[H03-Aceptacion]] · [[N06-Contratos]] · [[D01-Prioridad]] · [[Responsables]] · [[README]] · [[Fuentes]]
