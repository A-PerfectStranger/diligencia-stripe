# H01 · ¿Quién puede ofrecer la pasarela?

**Prioridad 1 · 9/9.** EC-1 prevé que Stripe EC ofrezca una pasarela propia. El expediente carece de una autorización del Banco Central del Ecuador (BCE) para esa sociedad y ese servicio. Hay que resolverlo antes de la oferta.

## Del hecho al riesgo

- **Diseño.** En [[P01-Pasarela]] Stripe EC contrata con el comercio y transmite la solicitud de autorización de la tarjeta. El adquirente afilia al comercio y le liquida directamente. Falta corroborarlo con contratos, diagrama y conciliación.
- **Obligación.** En [[N08-Pagos]], los arts. 90.25, 165, 166.2 y 180 de la codificación JPRM-2025-006-M vinculan la intermediación tecnológica con la calificación y autorización expresa previa del BCE. La custodia de fondos no figura entre los elementos de la pasarela.
- **Riesgo.** Si Comercial publica el servicio creyendo suficiente el permiso del adquirente, la sociedad se expone a suspensión inmediata y multa actualizable por el art. 113 del COMF. El cierre afectaría a todos los comercios integrados. Esa consecuencia justifica impacto 3 y la exposición desde la oferta justifica exposición 3 en [[D01-Prioridad]].

## Qué cambiaría el análisis

Si Stripe EC vincula comercios por cuenta del adquirente y recibe la liquidación para luego acreditarla, revisar **agregación** (arts. 90.4 y 166.1). Detener ese cambio hasta acreditar la cobertura pertinente. Si se limita a licenciar código, comprobar quién controla la operación antes de reclasificar. La falta de documentos en esta simulación no demuestra una infracción de Stripe.

**Responsable y cierre.** El representante legal dirige [[A01-Acceso]]. Cumplimiento contrasta resolución, catastro y despliegue en [[V01-Permiso]]. Una solicitud pendiente mantiene la oferta cerrada.

[[C01-Caso]] · [[N07-Ciberseguridad]] · [[README]] · [[Fuentes]]
