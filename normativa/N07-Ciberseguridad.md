# N07 · Seguridad de la pasarela e incidentes

**Aplica por los datos y por los requisitos de pago.** La exigibilidad del régimen adicional de servicios esenciales e infraestructura crítica depende de la clasificación y de las funciones concretas de la pasarela.

## Controles exigibles en el escenario

- El art. 37 de la [Ley Orgánica de Protección de Datos Personales (LOPDP), RO 459, quinto suplemento, 26 de mayo de 2021](https://www.spdp.gob.ec/wp-content/uploads/2026/10/02-Ley-Organica-de-Proteccion-de-Datos-Personales-2021_compressed.pdf) exige al responsable o encargado seleccionar medidas según los riesgos, evaluar su eficacia continuamente y demostrar la mitigación. En [[P02-Datos]] importa qué puede leer el soporte extranjero y si queda registro.
- Al solicitar autorización para [[P01-Pasarela]], la [Resolución BCE-GG-024-2024, arts. 3.16–17 y 4.1](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf), vigente desde el 7 de noviembre de 2024 (RO 678, tercer suplemento), admite alternativas documentales a las certificaciones ISO 27001 y 22301 según anexos 12 y 13. Si procesa datos de tarjetas, exige certificado **e informe PCI-DSS** a nombre de la solicitante que cubran toda la infraestructura de soporte. Una certificación de la matriz por sí sola no lo acredita. Contrastar el perímetro con [[V01-Permiso]].

## La reforma de 2026

La [Ley Orgánica para el Fortalecimiento de la Ciberseguridad, arts. 4, 6 y 14](https://www.asambleanacional.gob.ec/es/system/files/ro_29.pdf) rige desde el 22 de mayo de 2026 (RO 290, quinto suplemento, disposición final). En las pp. 34–44 reforma la Ley Orgánica para la Transformación Digital y Audiovisual.

**Calificación.** El art. 5.q incluye expresamente las pasarelas como prestadores de servicios digitales. El art. 20-A.b restringe el alcance a lo que controlan. Su inciso final condiciona la exigibilidad a la clasificación previa de la actividad como crítica o esencial, con la salvedad del literal c para privados responsables de infraestructura crítica digital o con incidencia directa en la continuidad de servicios esenciales según criterios técnicos. Pedir a Cumplimiento el catálogo, acto o criterio técnico vigente y la evaluación de dependencia del adquirente. Falta acreditar ese extremo en EC-1.

**Si entra en el ámbito**, aplicar el art. 20-I sobre gestión de riesgos, políticas de seguridad, privacidad, sistema de gestión basado en certificaciones internacionales, información oportuna al contratante por incidentes o vulnerabilidades que afecten sus recursos, cooperación y contacto técnico permanente pactado. Documentar qué controla cada parte en [[N06-Contratos]]. El art. 20-K añade obligaciones para proveedores esenciales y operadores críticos.

**Transición.** Las transitorias primera a tercera prevén seis meses para las primeras normas técnicas y doce para el catálogo inicial. En sectores con control especializado y regulación previa de seguridad, el régimen sancionador rige desde la vigencia de la ley. Para sectores sin ambos, rige tras al menos 24 meses desde la expedición de la norma técnica básica. Hasta la emisión de la normativa técnica, la fiscalización del art. 20-M es preventiva, salvo incumplimientos graves o deliberados que afecten directamente la continuidad de servicios esenciales. Verificar la clasificación y normas efectivamente expedidas antes de atribuir sanciones o períodos de adaptación a EC-1.

## Un incidente puede activar varios avisos

| Hecho y fuente | Destino y límite |
|---|---|
| Una autoridad competente o la ciudadanía detecta una vulnerabilidad o incidente de la plataforma (Ley Fintech, art. 6.8) | Reportar al propietario. Este gestiona directamente el caso, asume los costes y documenta públicamente el inicio, evolución y resolución en sus redes y web, con las reservas legales. |
| Un hecho puede impedir o retrasar transacciones del partícipe (BCE-GG-024-2024, art. 23) | Avisar al BCE el mismo día y remitir informe causal en término máximo de dos días. |
| Vulneración de datos personales (LOPDP, arts. 43 reformado y 46) | El encargado avisa al responsable cuanto antes, máximo dos días. Salvo riesgo improbable, el responsable avisa cuanto antes a la SPDP, órgano de regulación y control competente y CSIRT correspondiente, en término máximo de cinco días desde constancia. Ante riesgo para derechos y libertades, aviso sin dilación al titular en término de tres días desde conocer el riesgo, salvo excepciones legales. |
| Incidente relevante en un servicio esencial o infraestructura crítica (arts. 20-G y 20-K) | Notificación inmediata al ente rector, máximo 72 horas desde detección. En sectores con supervisión especializada, por conducto del órgano correspondiente. Verificar primero la categoría aplicable. |

**Qué puede publicarse.** La [Ley Fintech, arts. 5.i y 6, numerales 6–8](https://www.asambleanacional.gob.ec/es/system/files/ro-215-2do-supl-22-12-2022.pdf#page=7) exige ocultar la información confidencial, reservada y personal identificable. El art. 18 al que remite el numeral 8 trata de fondos de capital en el texto publicado. Para identificar datos protegidos, acudir a [[N02-Datos]]. Mantener separados el aviso público, el intercambio confidencial del art. 20-G y la información de supervisión del BCE sujeta a reserva por el art. 109 del COMF en [[N08-Pagos]].

Para la SPDP, conservar el acuse del SISPDP conforme a la [Resolución SPDP-SPD-2026-0040-R, arts. 8 y 11–13](https://www.spdp.gob.ec/wp-content/uploads/2026/10/SPDP-SPD-2026-0040-r.pdf) y revisar excepciones en [[N02-Datos]]. Un plazo no sustituye a los otros.

**Prueba propuesta.** Seguridad simula en pruebas una indisponibilidad y un acceso internacional bloqueado, con datos ficticios. Auditaría hora de detección, alcance, responsables, destinatarios, proyectos de aviso y recuperación. Sin enviar avisos reales, exigiría que cada evento tenga decisión de notificar o excluir motivada, registro de tiempos y trazas verificables en [[V02-Trazas]]. Aplicar los límites de [[N01-COIP]].

[[H01-Habilitacion]] · [[H02-Transferencia]] · [[README]] · [[Fuentes]]
