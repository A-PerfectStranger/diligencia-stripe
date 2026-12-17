# N08 · Autorización de la pasarela

**Aplica.** En [[P01-Pasarela]], Stripe EC intermediaría entre el comercio y el adquirente al transmitir datos y solicitudes de autorización. Esa función exige calificación y autorización expresa previa del Banco Central del Ecuador (BCE), aunque el adquirente liquide directamente al comercio. Mantener cerradas la oferta, las altas comerciales y la operación real hasta verificarla.

## Por qué alcanza a EC-1

La [codificación JPRM-2025-006-M · arts. 90 nums. 3, 24 y 25, 165 e), 166 núm. 2 y 180](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf) define la pasarela por la transmisión segura, gestión de la comunicación, cifrado y prevención del fraude. No exige custodiar dinero. Stripe EC encajaría como administradora del Sistema Auxiliar de Pagos (ASAP). Verificar que la sociedad local proyectada sea anónima o limitada y que el permiso corresponda a esa persona jurídica.

La [Ley Orgánica para el Desarrollo, Regulación y Control de los Servicios Financieros Tecnológicos · arts. 3–5 y 7–8](https://www.asambleanacional.gob.ec/es/system/files/ro-215-2do-supl-22-12-2022.pdf), vigente desde el 22 de diciembre de 2022, incluye la infraestructura que canaliza medios de pago. Exige sociedad nacional o sucursal autorizada, objeto específico y exclusivo para actividades fintech y autorización según la actividad.

La Junta de Política y Regulación Financiera y Monetaria regula el sistema. El BCE autoriza, vigila y supervisa. El sistema nacional incluye el central y los auxiliares, incluso privados. Véase [Código Orgánico Monetario y Financiero (COMF) · libro I, arts. 13, 19.9, 36.14, 103, 105 y 109](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf).

## Qué comprobar antes de abrir

La [resolución BCE-GG-024-2024 · arts. 3, 4 y 11–14 y disposición general tercera](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf) rige desde su [publicación · Registro Oficial 678, tercer suplemento, 7 de noviembre de 2024](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMzNmM2M5NWQtOTg3Ny00YzIxLWE2N2ItNzJmMjJiYmZmODViLnBkZiJ9). Derogó BCE-GG-018-2023. Entre los requisitos destacan los siguientes.

1. **Expediente.** Solicitud por servicio, RUC, estados financieros, flujos de datos y dinero, infraestructura, contratos críticos de nube, riesgos, continuidad, protección de datos, certificado vigente de cumplimiento de la UAFE y habilitaciones extranjeras del grupo cuando proceda. Una omisión requiere justificación juramentada ante notario y validación del BCE.
2. **Tarjetas.** Como la página alojada procesaría datos de tarjeta, exigir certificado e informe PCI-DSS a nombre de la solicitante que cubran toda la infraestructura de soporte. Verificar el contrato de adhesión vigente con el adquirente y anexos, servicio, niveles de servicio, obligaciones, medios y canales.
3. **Resultado.** Tras evaluación y visita técnica, comprobar la resolución que identifica servicios, medios y canales. Cotejar RUC, razón social, número, fecha y servicio con el [BCE · catastro de partícipes, sección 1](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf). El listado consultado lleva fecha 10 de diciembre de 2026. La solicitud y el permiso del adquirente son insuficientes.

En [[P03-Alta]], identificar servicio autorizado y fecha en contratos que invoquen la calidad de partícipe, niveles de servicio y responsabilidades. Antes de cada transacción informar tarifas, momento del cobro, plazos de acreditación y confirmación ([codificación · arts. 167 y 182](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf)). Probar que la pasarela evita restricciones técnicas injustificadas por marca o emisor. La afiliación y liquidación siguen a cargo del adquirente ([JPRFM-2026-048-T · art. 3, norma de tarjetas, arts. 5 y 17](https://www.bce.fin.ec/wp-content/uploads/JPRFM/resoluciones/JPRFM-2026-048-T.pdf)).

## Prevención de lavado

**Aplica por participar en el sistema nacional.** La Superintendencia de Bancos supervisa esta materia. La [Ley Orgánica de Prevención, Detección y Combate del Delito de Lavado de Activos y de la Financiación de Otros Delitos · arts. 27.5, 43–45, 48, 56–59, 65.1.d y 81–82](https://www.asambleanacional.gob.ec/es/system/files/regist1_1.pdf), vigente desde julio de 2025 según su disposición final, exige diligencia, registro y reportes. Conservar los registros de diligencia y transacciones diez años desde el fin de la relación, última transacción u operación ocasional, según corresponda. Delimitar ese archivo en [[P02-Datos]].

La [Superintendencia · libro I, título IX, cap. VI, art. 37](https://www.superbancos.gob.ec/bancos/descargas/43434/) incluye expresamente las pasarelas. Revisar matriz de riesgos, manual, capacitación, identificación de clientes, ordenantes y beneficiarios finales y trazabilidad de alertas. Contrastar el programa con [JPRFM-2026-023-T · artículo único, arts. 2, 5, 32, 36 y 40](https://www.bce.fin.ec/wp-content/uploads/JPRFM/resoluciones/JPRFM-2026-023-T.pdf).

Obtener el código de la Unidad de Análisis Financiero y Económico (UAFE) en el término de 30 días desde el supuesto aplicable, como la apertura o actualización del RUC con la actividad sujeta. Confirmar formatos de reportes de sospechas, umbral y ausencia de reportes ([Decreto 298 · arts. 56 y 60–66](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMmYxYTdkZDctYTY4Ny00NDk2LTk4OTQtNDc2MTJiZjlkN2NjLnBkZiJ9)). Operar sin código u omitir el reporte de sospechas son infracciones muy graves sancionables por la UAFE.

## Exposición y cambios de modelo

**Ofrecer u operar sin permiso** expone a suspensión inmediata y multa del BCE. El [COMF · arts. 109.1 y 111–114, texto al 13 de octubre de 2025](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf) fija en el art. 113 una base máxima de USD 800.000 actualizable por IPC. La [codificación · disposición general duodécima](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf) conserva USD 841.106,72 y actualización anual. Confirmar con la Junta el importe aplicable tras la reforma legal. El art. 114 impide sumar automáticamente sanciones por un mismo hecho.

- **Agregación, condicionada.** Si vincula comercios por el adquirente y recauda la liquidación para acreditarla, reevaluar el servicio y obtener cobertura específica. Abrir cuentas de pago electrónico exigiría revisar otro régimen ([codificación · arts. 90.4, 166.1 y 168–172](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf)).
- **Licencia de código, condicionada.** Si un tercero controla y presta íntegramente la pasarela, documentar quién contrata, enruta y opera. Revisar igualmente el desarrollo de infraestructura bajo el art. 5 de la Ley Fintech. Si presta servicios auxiliares a un banco, verificar calificación previa adicional ([COMF · arts. 433 y 436](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf) y [Superintendencia · libro I, título II, cap. III, arts. 1–2](https://www.superbancos.gob.ec/bancos/descargas/20979/)).

**Corte.** Consulta el 17 de diciembre de 2026. La codificación monetaria incorpora la reforma JPRFM-2026-048-T al 9 de noviembre de 2026. No consta habilitación ni evidencia interna de EC-1. Los ensayos sintéticos propuestos son internos. Un entorno regulatorio de prueba para un modelo nuevo requiere acto temporal del BCE (arts. 215–217).

[[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]

[[N07-Ciberseguridad]] · [[N02-Datos]] · [[README]] · [[Fuentes]]
