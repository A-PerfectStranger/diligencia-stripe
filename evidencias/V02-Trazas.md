# V02 · Del contrato al dato recibido

**Sin verificar.** El delegado de protección de datos revisaría [[A02-Destinos]] con Auditoría. Exigir coincidencia entre aviso, contrato, permiso técnico y entrega efectiva en todos los destinos de [[P02-Datos]], incluidos soporte y copias.

## Ensayo reproducible

Seguridad crea un pedido sintético de USD 40 con referencia única y un campo opcional de diagnóstico marcado como excluido. Usa receptores simulados y registra versión, hora, finalidad, identidad de servicio, país, campos y resultado. Comparar los registros de origen, red, acceso remoto y receptor. La dirección IP por sí sola no identifica al destinatario jurídico.

| Prueba | Condición de aceptación |
|---|---|
| Nube por instrucciones | Solo aparecen los campos autorizados. El acceso de soporte sin permiso falla. Tras vencer el plazo simulado, la copia se elimina o devuelve según contrato y se verifica el ciclo de respaldo. |
| Antifraude con uso propio | Quitar la garantía en el supuesto que depende de ella. Debe haber cero entregas. Con la documentación simulada completa, solo llega el conjunto mínimo previsto. |
| Reenvío al comercio | Forzar un fallo de entrega y cambiar el destino o añadir el campo excluido. El reintento manipulado se bloquea. Al restaurar los permisos, solo llega el aviso previsto al comercio correcto. |

Esta última prueba aplica [[C01-Caso]]. Conservar el aviso presentado al comprador y comparar sus afirmaciones con los campos efectivamente entregados.

## Comprobación jurídica independiente

Privacidad custodia el inventario y los contratos reales que se exigirían. Revisar las instrucciones del encargo y la evidencia de devolución o supresión. Si se invoca interés legítimo para antifraude, verificar la ponderación documentada y ensayar una solicitud de revisión humana. Para comunicaciones, comprobar finalidad, base, consentimiento o excepción, mecanismo internacional, actuaciones previas y acceso efectivo a derechos. Ver [[N02-Datos]], LOPDP, art. 59 y Resolución SPDP-SPD-2026-0004-R, arts. 4, 23, 64.3 y 65.

Para transferencias por adecuación o garantías, cotejar el calendario y borrador del reporte consolidado anual a la SPDP para el primer trimestre. Una vez exigible, verificar el acuse y conciliarlo con las operaciones. Conservar el respaldo de legalidad y legitimidad al menos tres años. Este mínimo se refiere a documentos justificativos. Separar el archivo de diligencia y transacciones sujeto a diez años por prevención de lavado según [[N08-Pagos]], art. 48 de la ley sectorial.

**Umbral.** Cero accesos o campos fuera de lo aprobado y expediente completo por flujo. Si falla, Seguridad corta el acceso, Privacidad evalúa el alcance y se repite toda la prueba tras corregir. Registrar en acta la fecha, versión, resultado y referencia protegida de los soportes.

[[H02-Transferencia]] · [[D01-Prioridad]] · [[README]] · [[Fuentes]]
