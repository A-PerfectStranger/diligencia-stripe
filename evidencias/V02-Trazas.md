# V02 · Del contrato al dato recibido

**Evidencia empresarial pendiente.** El delegado de protección de datos revisaría [[A02-Destinos]] con Auditoría. Para aceptar el control exigiríamos coincidencia entre aviso, contrato, permiso técnico y entrega efectiva en todos los destinos de [[P02-Datos]], incluidos soporte y copias.

## Dónde se aplica el permiso

Los arts. 10, 12, 33–37 y 55–60 de la LOPDP sustentan finalidad, transparencia, seguridad y transferencia.

**Cómo limitaríamos las salidas.** Proponemos que el administrador de red permita salidas únicamente por un intermediario controlado. Este resuelve la identidad autenticada del receptor y la lista de campos de una política versionada por entidad, país, finalidad y vigencia. Exige referencia a la aprobación jurídica, incluido el mecanismo internacional cuando corresponda. Si falta una política vigente o falla la consulta, se bloquea la salida. El intermediario filtra los campos de diagnóstico y los datos de tarjeta antes de transmitir. Exigiríamos permisos equivalentes para lectura remota, colas, réplicas y copias.

Auditoría coteja regla exportada, rutas que podrían evitar el intermediario, decisión, registro independiente de red y acuse del receptor mediante un mismo ID sintético en el sistema de eventos de seguridad (SIEM). Pediríamos que las trazas, sin contenido financiero, se conserven en un archivo separado que solo admita nuevas entradas. Probaríamos primero una entrega permitida para demostrar que funcionan el receptor y el registro. La mera falta de eventos es inconcluyente.

## Protocolo de ensayo propuesto

Seguridad crea un pedido sintético de USD 40 con referencia única y un campo opcional de diagnóstico marcado como excluido. Usa receptores simulados y registra versión, hora, finalidad, identidad de servicio, país, campos y resultado. Compararíamos los registros de origen, red, acceso remoto y receptor. La dirección IP por sí sola no identifica al destinatario jurídico.

| Prueba | Condición de aceptación |
|---|---|
| Nube por instrucciones | Solo aparecen los campos autorizados. El acceso de soporte sin permiso falla. Tras vencer el plazo simulado, la copia se elimina o devuelve según contrato y se verifica el ciclo de respaldo. |
| Antifraude con uso propio | Quitar la garantía en el supuesto que depende de ella. Debe haber cero entregas. Con la documentación simulada completa, solo llega el conjunto mínimo previsto. |
| Preferencias contrapuestas | El titular excluye diagnóstico opcional. El panel comercial intenta habilitarlo. Ni primer envío ni reintento incluyen ese dato. Cambiar el permiso mientras el mensaje está en cola y comprobar la reevaluación. |
| Reenvío al comercio | Forzar un fallo de entrega y cambiar el destino o añadir el campo excluido. El reintento manipulado se bloquea. Al restaurar los permisos, solo llega el aviso previsto al comercio correcto. |

Las pruebas de preferencias y reenvío aplican [[C01-Caso]]. Conservaríamos el aviso presentado al comprador y compararíamos sus afirmaciones con los campos efectivamente entregados.

## Comprobación jurídica independiente

Pediríamos a Privacidad el inventario, los contratos, las instrucciones del encargo y la evidencia de devolución o supresión. En las comunicaciones intragrupo comprobaríamos el vínculo y, si se usan normas corporativas vinculantes (NCV), la aprobación de la SPDP para esa entidad y finalidad. Si esa es la única garantía, simularíamos su vencimiento. El sistema debe denegar el envío. Si se invoca interés legítimo para antifraude, revisaríamos la ponderación documentada y ensayaríamos una solicitud de revisión humana. Para las comunicaciones comprobaríamos finalidad, base, consentimiento o excepción, mecanismo internacional, actuaciones previas y acceso efectivo a derechos. Ver [[N02-Datos]], LOPDP, art. 59 y Resolución SPDP-SPD-2026-0004-R, arts. 4, 23, 64.3 y 65.

Para transferencias por adecuación o garantías, cotejaríamos el calendario y el borrador del reporte consolidado anual a la SPDP para el primer trimestre. Una vez exigible, verificaríamos el acuse y lo conciliaríamos con las operaciones. El responsable debe conservar el respaldo de legalidad y legitimidad al menos tres años. Este mínimo se refiere a documentos justificativos. Distinguimos el archivo de diligencia y transacciones sujeto a diez años por prevención de lavado según [[N08-Pagos]], art. 48 de la ley sectorial.

**Supervisión.** Cotejaríamos la designación e inscripción del delegado, su independencia y la decisión motivada sobre la evaluación de impacto. Si existe probable alto riesgo, requerimiento de la autoridad o evaluación automatizada en los términos del art. 42.a, comprobaríamos que la evaluación y las mitigaciones precedan al uso de datos reales (LOPDP, arts. 42 y 47–49).

**Simulacro.** Ensayaríamos una caída que retrase cobros y, por separado, un acceso no autorizado a datos. Según [[N07-Ciberseguridad]], compararíamos la hora de detección, momento de constancia, riesgo, clasificación del servicio y decisiones. Pediríamos para cada vía el destinatario correcto, borrador y hora dentro del límite o fundamento de la exclusión. Un aviso tardío o sin justificación impide cerrar la prueba. Si una persona reporta el incidente, prepararíamos también un borrador público de apertura, evolución y cierre sin datos identificables ni información reservada (Ley Fintech, art. 6.8). No publicar ni enviar comunicaciones simuladas.

**Umbral.** Cero accesos o campos fuera de lo aprobado y expediente completo por flujo. Si falla, Seguridad corta el acceso, Privacidad evalúa el alcance y se repite toda la prueba tras corregir. Registraríamos en acta la fecha, versión, resultado y referencia protegida de los soportes.

**Si hay indicios de delito**, preservaríamos una copia verificable de trazas, autorizaciones, versión y secuencia de accesos. Documentaríamos quién recogió, custodió y entregó cada soporte. Jurídico debe contrastar los hechos con [[N01-COIP]], arts. 190, 231 o 234 según corresponda. El rechazo de un intento por el control de salida no acredita por sí mismo un delito.

[[H02-Transferencia]] · [[D01-Prioridad]] · [[Responsables]] · [[README]] · [[Fuentes]]
