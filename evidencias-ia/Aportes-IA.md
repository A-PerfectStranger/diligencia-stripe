# Aportes jurídicos a la interacción de prioridad

Reunimos aquí el contexto adicional que recibió el agente de riesgos. Conservamos el orden y la numeración del registro de coordinación. Las afirmaciones preliminares se contrastan en [[N02-Datos]], [[N03-Comercio]] y [[N08-Pagos]]. En particular, el art. 246 del Código de Comercio llevó a exigir el texto íntegro de las condiciones en [[V03-Prueba]].

```text
1. /root/derecho
N03 verificado MINTEL, Ley de Comercio Electrónico, Firmas Electrónicas y Mensajes de Datos. Arts. 2 y 45 (valor / contratación), 3 (remisión mediante enlace directo accesible y contenido conocido y aceptado expresamente), 46 (recibir, confirmar recepción o abrir no implica aceptar salvo acuerdo), 8 a-d (si se conserva, acceso posterior, formato original o equivalente exacto, origen/destino, fechas y horas de creación, generación, proceso, envío, recepción y archivo, integridad). Control recomendado, no equiparar un clic a firma electrónica certificada.

2. /root/derecho
H02 clave confirmado. LOPDP arts. 34-35 y SPDP-SPD-2026-0004-R art. 23 excluyen el encargo genuino (sin fin propio, contrato, instrucciones, devolución/borrado) de transferencia aunque en EE. UU. Antifraude a tercero con fin propio sí exigiría arts. 33, 36 (finalidad, base y consentimiento informado salvo excepción documentada), 55-60 y resolución arts. 20-25 (garantía adecuada p. ej. cláusulas RIPD responsable-responsable Anexo I si no se acredita adecuación, revisar adaptación y cumplimiento), art. 4 conservar respaldo de transferencias mínimo 3 años, arts. 64.3 y 65 para garantías reporte consolidado anual primer trimestre. Ver /workspace/scratch/derecho/tr.txt, PDF https://www.spdp.gob.ec/wp-content/uploads/2026/12/SPDP-SPD-2026-0004-R.pdf. Evitar equiparar todo acceso a transferencia.

3. /root/finanzas
Confirmado. Codificación JPRM-2025-006-M actualizada a JPRFM-2026-048-T, arts. 90 nums. 3, 4, 25, 165 e), 166 num. 2 exige calificación y autorización expresa previa del BCE para pasarela, incluso sin fondos. Persona jurídica local ASAP (S.A. o Cía. Ltda.). COMF 105, 109, 109.1, 113 reformado RO 142-6S 13/10/2025 sanciona incluso ofrecer sin autorización, suspensión inmediata y multa hasta USD 800.000 base actualizable por IPC. Cerrar también oferta y alta comercial reales. BCE-GG-024-2024 arts. 3 y 4 exige certificado E informe PCI-DSS del solicitante si procesa datos de tarjeta, toda la infraestructura, contrato de adhesión vigente con adquirente y anexos (SLA, canales, medios, obligaciones), art. 12 visita y calificación, art. 13 acto administrativo expresa servicios, medios y canales, art. 14 contrastar catastro (RUC, razón social, resolución, fecha, servicio). El catastro no sustituye el acto. PDF oficial actualizado https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf y https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf

4. /root/derecho
Hallazgo más específico para H03. Reglamento General a Ley de Comercio Electrónico DE 3496, art. 1 exige mensaje inequívoco de aceptación de remisiones, enlace no dinámico ni variable (versión al recibir), comunicar cambios resaltando diferencias y usar enlace visible al texto anterior. Verificar esto en V03. Art. 2 acceso íntegro con instrucciones facilitadas aparte. Ver /workspace/scratch/derecho/re.txt.

5. /root/finanzas
Adicional H03 y V03 comprobar en contrato de partícipe tipo de servicio y fecha de autorización BCE, SLA y responsabilidades según Codificación JPRM-2025-006-M art. 182 y BCE-GG-024-2024 art. 24.5-6. H01 si no se aporta un documento la disp. general tercera de BCE-GG-024 exige declaración juramentada notarial motivada y validación del BCE, sin dar permiso automático. Art. 180 codificación para acto y registro.

6. /root/derecho
Precisión art. 59 LOPDP prevé registro previo y remite al procedimiento reglamentario. Art. 64.3 resolución distingue garantías con reporte consolidado anual, sin inscripción individual. Conviene exigir al responsable dictamen documentado y confirmación ante SPDP del trámite previo antes de abrir si hay duda (portal en transición DT 4ª). Además DPD obligatorio por TI art. 10.13 SPDP-SPD-2025-0028-R, revisar designación. V02 conservar acuse cuando venza o calendario / borrador antes del vencimiento.

7. /root/finanzas
La disposición general 12.ª de la codificación JPRM-2025-006-M muestra USD 841.106,72 y actualización anual. El COMF art. 113 se sustituyó después de expedición original, base de hasta USD 800.000 actualizable por IPC. Usar «multa actualizable y suspensión inmediata», sin afirmar techo exacto para 2026. Ley de prevención de lavado art. 27.5 incluye participantes del sistema nacional de pagos. BCE exige certificado de cumplimiento UAFE art. 3.23 y disp. general 3.ª contempla justificación juramentada notarial ante BCE si falta documento, sin aprobación automática.

8. /root/software
Importante H03, A03 y V03. Verifiqué Código de Comercio arts. 243 y 246 en RO S497, 29 mayo 2019, https://www.asambleanacional.gob.ec/es/system/files/ro_codigo_de_comercio.pdf . La recepción, acuse o apertura no implica aceptación. La comunicación electrónica dirigida a perfeccionar el contrato comercial debe incluir las condiciones generales en toda su extensión en el mensaje. Exigir texto íntegro incluido y accesible en el mensaje guardado (un URL, hash o resumen por sí solo no basta). Enlazo desde N06.

9. /root/derecho
IMPORTANTE. Complemento mercantil específico verificado. Código de Comercio arts. 243-246, en especial art. 246 exige incluir las condiciones generales íntegras en el mensaje que perfecciona el contrato, no solo remitir por URL. Art. 243 recibir, confirmar o abrir no es aceptar. 244-245 explicitar condición de acuse y archivarlo por separado. En H03-A03-V03 exigir mensaje con texto íntegro, rechazar solo URL, acuse separado de la aceptación. Art. 1 reglamento sobre remisión se reserva para anexos secundarios. Fuente https://www.asambleanacional.gob.ec/es/system/files/ro_codigo_de_comercio.pdf.

10. /root/finanzas
Control complementario confirmado. SB Libro I, título IX, cap. VI art. 37 reformado 29/07/2026 menciona expresamente pasarelas, matriz, manual, capacitación, diligencia y trazabilidad. Ley de prevención de lavado art. 48 fija retención decenal de registros determinados. Complementa H01 y la conservación en P02. En V01 verificar código UAFE, certificado y matriz. https://www.superbancos.gob.ec/bancos/descargas/43434/

```

[[IA02-Decision]] · [[Uso-de-IA]] · [[README]]
