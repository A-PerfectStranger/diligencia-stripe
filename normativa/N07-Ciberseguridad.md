# N07 · Seguridad de la pasarela e incidentes

**Aplica por los datos y por los requisitos de pago.** La exigibilidad del régimen adicional de servicios esenciales e infraestructura crítica depende de la clasificación y de las funciones concretas de la pasarela.

## Controles exigibles en el escenario

- El art. 37 de la [Ley Orgánica de Protección de Datos Personales (LOPDP), RO 459, quinto suplemento, 26 de mayo de 2021](https://www.spdp.gob.ec/wp-content/uploads/2026/10/02-Ley-Organica-de-Proteccion-de-Datos-Personales-2021_compressed.pdf) exige al responsable o encargado seleccionar medidas según los riesgos, evaluar su eficacia continuamente y demostrar la mitigación. En [[P02-Datos]] importa qué puede leer el soporte extranjero y si queda registro.
- Al solicitar autorización para [[P01-Pasarela]], la [Resolución BCE-GG-024-2024, arts. 3.16–17 y 4.1](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf), vigente desde el 7 de noviembre de 2024 (RO 678, tercer suplemento), admite alternativas documentales a las certificaciones ISO 27001 y 22301 según anexos 12 y 13. Si procesa datos de tarjetas, exige certificado **e informe PCI-DSS** a nombre de la solicitante que cubran toda la infraestructura de soporte. Una certificación de la matriz por sí sola no lo acredita. Contrastar el perímetro con [[V01-Permiso]].

## La reforma de 2026

La [Ley Orgánica para el Fortalecimiento de la Ciberseguridad, arts. 4, 6 y 14](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiYTU2YzBiOTQtNzU3ZC00YzQ3LTk2NTItMTJiNjFkZGZiMDQzLnBkZiJ9) rige desde el 22 de mayo de 2026 (RO 290, quinto suplemento, disposición final). En las pp. 34–44 reforma la Ley Orgánica para la Transformación Digital y Audiovisual.

**Calificación.** El art. 5.q incluye expresamente las pasarelas como prestadores de servicios digitales. El art. 20-A.b restringe el alcance a lo que controlan. Su inciso final condiciona la exigibilidad a la clasificación previa de la actividad como crítica o esencial, con la salvedad del literal c para privados responsables de infraestructura crítica digital o con incidencia directa en la continuidad de servicios esenciales según criterios técnicos. Pedir a Cumplimiento el catálogo, acto o criterio técnico vigente y la evaluación de dependencia del adquirente. Falta acreditar ese extremo en EC-1.

**Si entra en el ámbito**, aplicar el art. 20-I sobre gestión de riesgos, políticas de seguridad, privacidad, sistema de gestión basado en certificaciones internacionales, información oportuna al contratante por incidentes o vulnerabilidades que afecten sus recursos, cooperación y contacto técnico permanente pactado. Documentar qué controla cada parte en [[N06-Contratos]]. El art. 20-K añade obligaciones para proveedores esenciales y operadores críticos.

### Plazos y sanciones

El [RO 290, transitorias primera a tercera, pp. 62–63](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiYTU2YzBiOTQtNzU3ZC00YzQ3LTk2NTItMTJiNjFkZGZiMDQzLnBkZiJ9#page=62) fijó seis meses desde la publicación para estándares mínimos, gestión y notificación de incidentes, clasificación y protección de servicios esenciales e infraestructura crítica y evaluación de vulnerabilidades del art. 20-L. El hito del **22 de noviembre de 2026** ya pasó. Para el catálogo inicial y el segundo bloque el hito es el 22 de mayo de 2027. En la consulta del 18-12-2026 al [Registro Oficial](https://www.registroficial.gob.ec/?s=ciberseguridad) y al [MINTEL](https://www.telecomunicaciones.gob.ec/reglamentos/) no se identificó la expedición de ninguno de los cuatro primeros instrumentos bajo los términos de [[Fuentes]]. El resultado no prueba mora. Jurídico debe obtener número, fecha, vigencia y alcance de cada acto y la clasificación antes de resolver el caso.

**Posición para EC-1.** Si entra por el art. 20-A, tratar preventivamente a la ASAP bajo la segunda, letra a, desde el 22-05-2026. El BCE ejerce supervisión específica y ya exigía gestión de riesgos, seguridad, continuidad y reporte (BCE-GG-024-2024, arts. 3, 4 y 23). El fundamento son esos dos requisitos, aunque el art. 90.3 la sitúa fuera del sistema financiero. Pedir confirmación sectorial. Solo si faltan órgano especializado y regulación previa corresponde la letra b, con adecuación mínima de 24 meses desde la norma técnica básica. **Separar vigencia de imposición.** Mientras falte normativa técnica, la tercera mantiene preventiva la fiscalización del art. 20-M y excluye correcciones y sanciones en ese marco, salvo incumplimientos graves o deliberados con afectación directa a la continuidad de servicios esenciales.

Si se cumplen esos presupuestos, aplicar [arts. 20-P a 20-Z, pp. 48–54](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiYTU2YzBiOTQtNzU3ZC00YzQ3LTk2NTItMTJiNjFkZGZiMDQzLnBkZiJ9#page=48). Para una entidad privada el art. 20-Q limita la responsabilidad del prestador a lo que controla. El 20-R tipifica las conductas. Sobre ventas y servicios del ejercicio inmediatamente anterior a la imposición, deducidos IVA e impuestos directamente vinculados (20-V), rigen estos rangos.

| Conducta de ejemplo | Grado y multa |
|---|---|
| Demorar la actualización del protocolo sin impacto operativo | Leve, 0,1–0,7 % (20-S) |
| Ocultar un incidente significativo que afecte disponibilidad o integridad | Grave, 0,7–1 % (20-T) |
| Ocultar un incidente crítico, destruir registros digitales u omitir aviso a la autoridad de ciberataques o brechas causadas por ellos que afecten derechos de terceros | Muy grave, 1–1,5 % (20-U) |

La autoridad puede añadir planes de adecuación, auditoría independiente, publicación protegida de la resolución o restricción temporal de contratación estatal en los términos del 20-W. Graduar por daño, prevención, cooperación, capacidad y criticidad. El órgano especializado actúa dentro de su competencia, el rector en sectores sin él, con coordinación, procedimiento administrativo y sin duplicar sanciones por los mismos hechos y fundamento (20-X a Z).

### Autenticación y aceptación de tarjetas

Los [arts. 17 y 28 de la norma incorporada por JPRFM-2026-048-T, art. 3](https://www.bce.fin.ec/wp-content/uploads/JPRFM/resoluciones/JPRFM-2026-048-T.pdf#page=20) exigen interoperabilidad y autenticación multifactor adaptativa. El proceso prevé al menos dos factores diferentes e independientes, uno en activación y otro en uso. La concurrencia en el uso depende del riesgo según el emisor. Autenticar siempre la vinculación, y en pagos web sin vinculación el emisor autentica antes de ejecutar. El emisor garantiza los esquemas del art. 28 sin trasladar el coste al titular. La pasarela debe poder integrarse con esos mecanismos. Comprobar metodología aprobada e integración en [[P01-Pasarela]] y [[V01-Permiso]]. EMV 3-D Secure puede servir de soporte. La norma no impone esa marca ni equipara su mera presencia al cumplimiento.

## Un incidente puede activar varios avisos

| Hecho y fuente | Destino y límite |
|---|---|
| Una autoridad competente o la ciudadanía detecta una vulnerabilidad o incidente de la plataforma (Ley Fintech, art. 6.8) | Reportar al propietario. Este gestiona directamente el caso, asume los costes y documenta públicamente el inicio, evolución y resolución en sus redes y web, con las reservas legales. |
| Un hecho puede impedir o retrasar transacciones del partícipe (BCE-GG-024-2024, art. 23) | Avisar al BCE el mismo día y remitir informe causal en término máximo de dos días. |
| Vulneración de datos personales (LOPDP, arts. 43 reformado y 46) | El encargado avisa al responsable cuanto antes, máximo dos días. Salvo riesgo improbable, el responsable avisa cuanto antes a la SPDP, órgano de regulación y control competente y CSIRT correspondiente, en término máximo de cinco días desde constancia. Ante riesgo para derechos y libertades, aviso sin dilación al titular en término de tres días desde conocer el riesgo, salvo excepciones legales. |
| Incidente relevante del proveedor esencial u operador de infraestructura crítica, incluida afectación de disponibilidad o posibilidad de propagación (arts. 20-G y 20-K) | Notificación inmediata al ente rector, máximo 72 horas desde detección. En sectores con supervisión especializada, por conducto del órgano correspondiente. Verificar primero la categoría aplicable. |

**Qué puede publicarse.** La [Ley Fintech, art. 5.i, p. 6](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMDc1ZWQ3MzQtZjNkNi00MmZmLTgwNGYtYjU3N2VlMjE4ZmU1LnBkZiJ9#page=6) cubre la infraestructura. Su [art. 6.6–8, pp. 7–8](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMDc1ZWQ3MzQtZjNkNi00MmZmLTgwNGYtYjU3N2VlMjE4ZmU1LnBkZiJ9#page=7) exige [ocultar en la publicación, p. 8](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMDc1ZWQ3MzQtZjNkNi00MmZmLTgwNGYtYjU3N2VlMjE4ZmU1LnBkZiJ9#page=8) la información confidencial, reservada y personal identificable. El art. 18 al que remite el numeral 8 trata de fondos de capital en el texto publicado. Para identificar datos protegidos, acudir a [[N02-Datos]]. Mantener separados el aviso público, el intercambio confidencial del art. 20-G y la información de supervisión del BCE sujeta a reserva por el art. 109 del COMF en [[N08-Pagos]].

Para la SPDP, conservar el acuse del SISPDP conforme a la [Resolución SPDP-SPD-2026-0040-R, arts. 8 y 11–13](https://www.spdp.gob.ec/wp-content/uploads/2026/10/SPDP-SPD-2026-0040-r.pdf) y revisar excepciones en [[N02-Datos]]. Un plazo no sustituye a los otros.

**Caída sin fuga.** Aplicar el art. 23 del BCE si puede retrasar el procesamiento. Revisar separadamente los arts. 20-G y 20-K. La [SPDP-SPD-2026-0040-R, arts. 4–5](https://www.spdp.gob.ec/wp-content/uploads/2026/10/SPDP-SPD-2026-0040-r.pdf) incluye la pérdida temporal de disponibilidad de datos personales. Evaluar integridad, disponibilidad y riesgo incluso sin exfiltración. Una caída sin vulneración de datos no activa por sí sola el art. 43. Tampoco es por sí misma la conducta muy grave de ocultar un incidente.

**Prueba propuesta.** Seguridad simula en pruebas una indisponibilidad y un acceso internacional bloqueado, con datos ficticios. Auditaría hora de detección, alcance, responsables, destinatarios, proyectos de aviso y recuperación. Sin enviar avisos reales, exigiría que cada evento tenga decisión de notificar o excluir motivada, registro de tiempos y trazas verificables en [[V02-Trazas]]. Aplicar los límites de [[N01-COIP]].

[[H01-Habilitacion]] · [[H02-Transferencia]] · [[README]] · [[Fuentes]]
