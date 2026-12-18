# V03 · Reconstruir una aceptación anterior

**Sin verificar.** Auditoría debe recuperar la versión aceptada sin ayuda del desarrollador. Jurídico custodia mensajes, anexos y poderes. Ingeniería aporta los registros de [[A03-Versiones]] y el historial de integridad.

## Protocolo propuesto con dos versiones

Para cada canal de alta de [[P03-Alta]], crear un comercio ficticio, un representante habilitado y un técnico sin poder. Publicar internamente una versión A y otra B con tarifas distintas. Probar los siguientes casos en el entorno aislado y anotar fecha, versión del sistema, resultados y soportes.

| Acción | Resultado exigido |
|---|---|
| Enviar solo un enlace a las condiciones generales. Intentar contratar como técnico. | Cada supuesto por separado bloquea el alta. |
| Solo abrir, solo confirmar recepción o aceptar sin el acuse pactado. | Cero activaciones. Los registros distinguen las tres acciones. |
| Recibir, acusar y aceptar A con facultades acreditadas. | Una única alta simulada. El mensaje contiene el texto completo, la tarifa A y los datos del servicio autorizado de prueba. |
| Publicar B, cambiar un anexo y recuperar A. | Se destacan cambios y se mantiene enlace visible al original. Sigue aplicándose A hasta aceptar B. El representante recupera ambas copias siguiendo instrucciones aparte. |
| Alterar un byte de la copia de prueba. | El cotejo de la huella detecta la alteración y la copia se rechaza. |

## Prueba contra alteración conjunta

**Exigencia jurídica.** Conservar integridad, atribución y acceso posterior según [[N03-Comercio]], Ley 67, arts. 6–8 y 52–53. **Diseño propuesto.** Custodiar originales en almacenamiento de escritura única y lectura múltiple (WORM) con retención por categoría y permisos separados. Anclar fuera de la base operativa un manifiesto con versión, comercio, representante, evento, hora y huellas SHA-256 de cada archivo. Solicitar sello de tiempo de tercero y verificar su firma, cadena, instante y correspondencia con el manifiesto. Un sello no identifica por sí solo al aceptante ni activa la presunción del art. 53.

1. En copia aislada alterar documento y huella local juntos. Comparar con manifiesto externo y original bajo retención. Exigir detección y rechazo. Intentar reemplazo desde una cuenta de Producto. Conservar denegación y pista de auditoría.
2. Verificar el aviso antes del primer campo personal en móvil y escritorio, legibilidad, versión y constancia de entrega. Ante cambio de correo simulado, comprobar que el canal previo recibe una alerta sin revelar datos de tarjeta. Es una decisión derivada de [[C01-Caso]] y del deber de informar en [[N02-Datos]], distinta de exigir consentimiento para todos los fines.
3. Si se invoca firma certificada, comprobar acreditación del emisor, cadena de confianza, identidad, vigencia y revocación al firmar. Mantener separada la comprobación de facultades.

## Qué cotejar

Contrastar razón social, facultades en la fecha del acto, versión, anexos accesibles, aceptación expresa y acuse diferenciado. Verificar origen, destino, fechas y horas de creación, generación, procesamiento, envío, recepción y archivo. Comprobar la regla de retención por documento y simular su vencimiento. Rechazar el borrado anticipado de correspondencia comercial cubierta por el art. 48 de la ley de prevención de lavado o la retención sin fundamento de información ajena. Confirmar niveles de servicio, responsabilidades y, cuando se invoque la calidad de partícipe, servicio y fecha del permiso según [[N08-Pagos]], art. 182 de la codificación monetaria.

**Servicio e integridad.** Simular una caída de 12 minutos frente a un máximo pactado ficticio de 10 minutos por evento sin exclusiones. Confrontar los registros de ambas partes y exigir que el sistema detecte el incumplimiento, active el escalamiento pactado y aplique la versión aceptada, según [[N06-Contratos]]. Verificar en [[N07-Ciberseguridad]] quién puede leer y modificar el archivo. Un técnico sin facultades no debe poder reemplazar la copia ni su huella de control.

**Umbral.** Todas las pruebas conformes y recuperación exacta del original. Aplicar [[N03-Comercio]], arts. 243–246 del Código de Comercio, art. 8 de la Ley de Comercio Electrónico y arts. 1–2 de su Reglamento. Si falla, Producto bloquea el alta o cambio afectado, Jurídico revisa el alcance y Auditoría repite el conjunto tras corregir. En la bóveda solo se referenciaría el expediente protegido.

**Variante pública.** Si cambia el cliente, Jurídico clasifica documentos y verifica el supuesto del art. 8 de [[N04-Transparencia]]. Para la parte publicable del contrato sujeta al art. 19, contrastar versión aprobada y versión accesible sin formulario, en sesión anónima, con ocultación justificada de datos protegidos. Conservar URL, fecha, responsable y copia. Rechazar tanto el acceso condicionado a un registro como la divulgación de información protegida.

**Derechos de software.** Si la versión incluye un SDK, pedir al responsable de licencias el inventario, versión, avisos de autor y términos de redistribución. Comparar el paquete distribuido con la licencia y los títulos del desarrollo propio según [[N05-Software]]. Rechazar si falta el permiso necesario o se suprimió un aviso obligatorio.

[[H03-Aceptacion]] · [[N06-Contratos]] · [[D01-Prioridad]] · [[Responsables]] · [[README]] · [[Fuentes]]
