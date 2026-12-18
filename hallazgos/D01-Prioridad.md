# D01 · Qué debe hacer primero Stripe EC

**Priorizamos H01 porque el riesgo aparece desde la oferta.** Recomendamos mantener cerradas la oferta, el alta y la operación reales hasta que el representante legal acredite la habilitación y se superen los controles. En paralelo, proponemos preparar las pruebas de datos y contratación con información ficticia.

## Qué falla primero

En [[E01-Stripe]] partimos de un escenario sin comercios dados de alta ni datos reales. Estimamos el **impacto** de un fallo (3 si compromete el servicio o una población, 2 si afecta una relación, 1 si se corrige internamente) y su **alcance** (3 si atraviesa todo el diseño, 2 si depende de una rama o configuración, 1 si es un suceso aislado). El producto ordena escenarios, sin pretender medir probabilidad. En caso de empate atendemos primero el requisito previo a la primera actuación externa, luego el daño más difícil de revertir.

| Escenario de fallo | Impacto × alcance | Primer momento y posibilidad de detección |
|---|---|---|
| [[H01-Habilitacion]] · carecer de título | 3 × 3 = **9** | Afecta a la línea entera desde la oferta pública. Se detecta cotejando acto, catastro y configuración antes de publicar. |
| [[H02-Transferencia]] · reutilización por otro responsable sin garantía | 3 × 2 = **6** | El primer acceso de esa rama puede crear copias irrecuperables. Solo contrato y trazas permiten descubrir el destino efectivo. Si todos los pedidos pasan por ella, sube a 9. |
| [[H03-Aceptacion]] · plantilla común sin condiciones completas | 3 × 3 = **9** | Compromete todas las altas que usen esa versión. Se detecta reproduciendo el primer contrato. Un poder aislado vencido sería 2 × 1 = 2. |
| [[N07-Ciberseguridad]] · fallo común de autenticación | 3 × 3 = **9** | Afectaría al uso de tarjetas. Simular vinculaciones y pagos antes del primer uso. Si ya hay incidente, contener de inmediato. |
| [[N08-Pagos]] · falta del programa de prevención | 3 × 3 = **9** | El expediente de autorización puede quedar incompleto. Comprobar oficiales, certificado UAFE y calendario desde la constitución y el RUC. Es parte de A01. |

El art. 113 del COMF alcanza a quien **ofrezca** el servicio. Por eso proponemos detener la publicación. Bloquear únicamente el primer cobro dejaría abierta la oferta. El bloqueo no suspende obligaciones ya nacidas por el RUC. Si se recogen datos de representantes antes de anunciar la pasarela, daríamos prioridad a A02 antes de recogerlos. Una indisponibilidad o filtración real desplaza la respuesta a incidentes al primer lugar, sin abrir el servicio.

## Dos formas de tratar H01

Ambas parten del bloqueo. La condición indispensable es identificar al operador y acreditar su habilitación. Ponderamos la conveniencia para EC-1 **solo tras superar esa condición**. Escala de 1 (poco favorable) a 3 (muy favorable). Damos mayor peso a la relación directa que define el producto. Son estimaciones de diseño, sin ofertas económicas ni promesas sobre plazos.

| Criterio | Peso | A · Pasarela propia | B · Licencia y operación íntegra de un tercero |
|---|---:|---|---|
| Control del producto y del contrato | 40 % | 3 · Stripe EC aloja, enruta y contrata | 1 · El socio decide y contrata el pago |
| Tiempo hasta oferta válida | 20 % | 1 · Depende del expediente PCI, visita y acto BCE | 2 · Potencial ventaja si el título del socio cubre el canal y completa la migración |
| Coste directo de cumplimiento | 15 % | 1 · Gobierno, auditoría y operación propias | 2 · Integración, licencias y auditoría contractual sin operar |
| Autonomía frente a terceros | 10 % | 2 · Depende del adquirente y red | 1 · Se añade la dependencia del operador y su continuidad |
| Menor exposición residual de Stripe EC | 15 % | 1 · Responde como partícipe por infraestructura internacional que implemente | 2 · Responde por código, datos y contrato. Recalificar si conserva el control efectivo |

**Resultado ponderado** · A = (120 + 20 + 15 + 20 + 15) / 100 = **1,90**. B = (40 + 40 + 30 + 10 + 30) / 100 = **1,50**. Elegimos A. Si se desplazan 20 puntos de control a plazo, A baja a 1,50 y B sube a 1,70. B solo es defendible si se acepta cambiar el producto y se confirma el alcance del art. 5 de la Ley Fintech y de los arts. 433 y 436 COMF.

El art. 12 de BCE-GG-024-2024 da un término máximo de diez días para subsanar observaciones. No fija con ello la duración total. Pediríamos un cronograma de certificación, visita y respuesta para A, y una propuesta documentada de migración, salida y pruebas del socio para B. Una alianza temporal solo sirve si se verifica como B en contratos, claves, publicidad y trazas. El partícipe que implemente la infraestructura internacional conserva la responsabilidad de la disposición general décimo cuarta. Asumir adquirencia no financiera abre otra autorización (art. 166.8), con mayores requisitos de capital en [[N08-Pagos]]. No es un atajo.

## Decisión de apertura

Proponemos que Gerencia conserve un acta con tres resultados conformes. Ante denegación o evidencia incompleta se mantiene el cierre. [[C01-Caso]] añade pruebas de mensajes, permisos y avisos. [[Responsables]] identifica ejecutores y revisores.

1. [[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]
2. [[H02-Transferencia]] → [[A02-Destinos]] → [[V02-Trazas]]
3. [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]

[[README]] · [[Fuentes]] · [[Guion]]
