# V02 · Del contrato al dato recibido

**Sin verificar.** El delegado de protección de datos revisaría [[A02-Destinos]] con Auditoría. Exigir coincidencia entre aviso, contrato, permiso técnico y entrega efectiva en todos los destinos de [[P02-Datos]], incluidos soporte y copias.

## Dónde se aplica el permiso

Los arts. 10, 12, 33–37 y 55–60 de la LOPDP sustentan finalidad, transparencia, seguridad y transferencia. **Implementación propuesta.** El administrador de red solo permite salidas por un intermediario controlado. Este resuelve la identidad autenticada del receptor y la lista de campos de una política versionada por entidad, país, finalidad y vigencia. Exige referencia a la aprobación jurídica, incluido el mecanismo internacional cuando corresponda. Sin política vigente o ante error de consulta se deniega. Filtrar campos de diagnóstico y datos de tarjeta antes de transmitir. Aplicar permisos equivalentes a lectura remota, colas, réplicas y copias.

Auditoría coteja regla exportada, rutas que podrían evitar el intermediario, decisión, registro independiente de red y acuse del receptor mediante un mismo ID sintético en el sistema de eventos de seguridad (SIEM). Conservar trazas sin contenido financiero en un archivo de solo adición separado. Probar primero la entrega permitida para demostrar que el receptor y el registro funcionan. La mera falta de eventos es inconcluyente.

## Protocolo de ensayo propuesto

Seguridad crea un pedido sintético de USD 40 con referencia única y un campo opcional de diagnóstico marcado como excluido. Usa receptores simulados y registra versión, hora, finalidad, identidad de servicio, país, campos y resultado. Comparar los registros de origen, red, acceso remoto y receptor. La dirección IP por sí sola no identifica al destinatario jurídico.

| Prueba | Condición de aceptación |
|---|---|
| Nube por instrucciones | Solo aparecen los campos autorizados. El acceso de soporte sin permiso falla. Tras vencer el plazo simulado, la copia se elimina o devuelve según contrato y se verifica el ciclo de respaldo. |
| Antifraude con uso propio | Quitar la garantía en el supuesto que depende de ella. Debe haber cero entregas. Con la documentación simulada completa, solo llega el conjunto mínimo previsto. |
| Preferencias contrapuestas | El titular excluye diagnóstico opcional. El panel comercial intenta habilitarlo. Ni primer envío ni reintento incluyen ese dato. Cambiar el permiso mientras el mensaje está en cola y comprobar la reevaluación. |
| Reenvío al comercio | Forzar un fallo de entrega y cambiar el destino o añadir el campo excluido. El reintento manipulado se bloquea. Al restaurar los permisos, solo llega el aviso previsto al comercio correcto. |

Las pruebas de preferencias y reenvío aplican [[C01-Caso]]. Conservar el aviso presentado al comprador y comparar sus afirmaciones con los campos efectivamente entregados.

## Comprobación jurídica independiente

Privacidad custodia el inventario y los contratos reales que se exigirían. Revisar las instrucciones del encargo y la evidencia de devolución o supresión. Para el grupo, cotejar vínculo y, si se usan NCV, aprobación SPDP vigente para esta entidad y finalidad. Simular caducidad de esa única garantía y exigir denegación. Si se invoca interés legítimo para antifraude, verificar la ponderación documentada y ensayar una solicitud de revisión humana. Para comunicaciones, comprobar finalidad, base, consentimiento o excepción, mecanismo internacional, actuaciones previas y acceso efectivo a derechos. Ver [[N02-Datos]], LOPDP, art. 59 y Resolución SPDP-SPD-2026-0004-R, arts. 4, 23, 64.3 y 65.

Para transferencias por adecuación o garantías, cotejar el calendario y borrador del reporte consolidado anual a la SPDP para el primer trimestre. Una vez exigible, verificar el acuse y conciliarlo con las operaciones. Conservar el respaldo de legalidad y legitimidad al menos tres años. Este mínimo se refiere a documentos justificativos. Separar el archivo de diligencia y transacciones sujeto a diez años por prevención de lavado según [[N08-Pagos]], art. 48 de la ley sectorial.

**Gobernanza.** Cotejar la designación e inscripción del delegado, su independencia y la decisión motivada sobre la evaluación de impacto. Si existe probable alto riesgo, requerimiento de la autoridad o evaluación automatizada en los términos del art. 42.a, comprobar que la evaluación y las mitigaciones precedan al uso de datos reales (LOPDP, arts. 42 y 47–49).

**Simulacro.** Ensayar una caída que retrase cobros y, por separado, un acceso no autorizado a datos. Según [[N07-Ciberseguridad]], comparar hora de detección, momento de constancia, riesgo, clasificación del servicio y decisiones. Exigir por cada vía el destinatario correcto, borrador y hora dentro del límite o fundamento de la exclusión. Un aviso tardío o sin justificación impide cerrar la prueba. Si una persona reporta el incidente, preparar también un borrador público de apertura, evolución y cierre sin datos identificables ni información reservada (Ley Fintech, art. 6.8). No publicar ni enviar comunicaciones simuladas.

**Umbral.** Cero accesos o campos fuera de lo aprobado y expediente completo por flujo. Si falla, Seguridad corta el acceso, Privacidad evalúa el alcance y se repite toda la prueba tras corregir. Registrar en acta la fecha, versión, resultado y referencia protegida de los soportes.

**Si hay indicios de delito**, preservar una copia verificable de trazas, autorizaciones, versión y secuencia de accesos. Registrar quién recogió, custodió y entregó cada soporte. Jurídico debe contrastar los hechos con [[N01-COIP]], arts. 190, 231 o 234 según corresponda. El rechazo de un intento por el control de salida no acredita por sí mismo un delito.

[[H02-Transferencia]] · [[D01-Prioridad]] · [[Responsables]] · [[README]] · [[Fuentes]]
