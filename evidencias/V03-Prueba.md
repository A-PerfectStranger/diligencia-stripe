# V03 · Reconstruir una aceptación anterior

**Sin verificar.** Auditoría debe recuperar la versión aceptada sin ayuda del desarrollador. Jurídico custodia mensajes, anexos y poderes. Ingeniería aporta los registros de [[A03-Versiones]] y el historial de integridad.

## Ensayo con dos versiones

Para cada canal de alta de [[P03-Alta]], crear un comercio ficticio, un representante habilitado y un técnico sin poder. Publicar internamente una versión A y otra B con tarifas distintas. Probar los siguientes casos en el entorno aislado y anotar fecha, versión del sistema, resultados y soportes.

| Acción | Resultado exigido |
|---|---|
| Enviar solo un enlace a las condiciones generales. Intentar contratar como técnico. | Cada supuesto por separado bloquea el alta. |
| Solo abrir, solo confirmar recepción o aceptar sin el acuse pactado. | Cero activaciones. Los registros distinguen las tres acciones. |
| Recibir, acusar y aceptar A con facultades acreditadas. | Una única alta simulada. El mensaje contiene el texto completo, la tarifa A y los datos del servicio autorizado de prueba. |
| Publicar B, cambiar un anexo y recuperar A. | Se destacan cambios y se mantiene enlace visible al original. Sigue aplicándose A hasta aceptar B. El representante recupera ambas copias siguiendo instrucciones aparte. |
| Alterar un byte de la copia de prueba. | El cotejo de la huella detecta la alteración y la copia se rechaza. |

## Qué cotejar

Contrastar razón social, facultades en la fecha del acto, versión, anexos accesibles, aceptación expresa y acuse diferenciado. Verificar origen, destino, fechas y horas de creación, generación, procesamiento, envío, recepción y archivo. Confirmar niveles de servicio, responsabilidades y, cuando se invoque la calidad de partícipe, servicio y fecha del permiso según [[N08-Pagos]], art. 182 de la codificación monetaria.

**Umbral.** Todas las pruebas conformes y recuperación exacta del original. Aplicar [[N03-Comercio]], arts. 243–246 del Código de Comercio, art. 8 de la Ley de Comercio Electrónico y arts. 1–2 de su Reglamento. Si falla, Producto bloquea el alta o cambio afectado, Jurídico revisa el alcance y Auditoría repite el conjunto tras corregir. En la bóveda solo se referenciaría el expediente protegido.

[[H03-Aceptacion]] · [[N06-Contratos]] · [[D01-Prioridad]] · [[README]] · [[Fuentes]]
