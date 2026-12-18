# H01 · ¿Quién puede ofrecer la pasarela?

**Nuestra primera prioridad · 9/9.** En EC-1, Stripe EC ofrecería una pasarela propia. No tenemos una resolución del Banco Central del Ecuador (BCE) que habilite a esa sociedad para ese servicio. Por eso proponemos mantener cerrada la oferta hasta verificar el título.

## Del hecho al riesgo

- **Diseño.** En [[P01-Pasarela]] Stripe EC contrata con el comercio y transmite la solicitud de autorización de la tarjeta. El adquirente afilia al comercio y le liquida directamente. Para corroborarlo pediríamos contratos, el diagrama del flujo y una conciliación.
- **Obligación.** En [[N08-Pagos]], los arts. 90.25, 165, 166.2 y 180 de la codificación JPRM-2025-006-M vinculan la intermediación tecnológica con la calificación y autorización expresa previa del BCE. La custodia de fondos no figura entre los elementos de la pasarela.
- **Riesgo.** Si Comercial publica el servicio creyendo suficiente el permiso del adquirente, la sociedad se expone a suspensión inmediata y multa actualizable por el art. 113 del COMF. El cierre afectaría a todos los comercios integrados. Asignamos 3 al impacto por la suspensión de la línea y 3 al alcance porque afecta a toda la operación en [[D01-Prioridad]].

## Qué cambiaría el análisis

Si Stripe EC vincula comercios por cuenta del adquirente y recibe la liquidación para luego acreditarla, revisaríamos la categoría de **agregación** (arts. 90.4 y 166.1). Recomendaríamos detener ese cambio hasta acreditar la cobertura pertinente. Si se limita a licenciar código, comprobaríamos quién controla la operación antes de reclasificar. La falta de documentos en esta simulación no demuestra una infracción de Stripe.

**Responsable y cierre.** El representante legal dirige [[A01-Acceso]]. Cumplimiento contrasta resolución, catastro y despliegue en [[V01-Permiso]]. Una solicitud pendiente mantiene la oferta cerrada.

[[C01-Caso]] · [[N07-Ciberseguridad]] · [[README]] · [[Fuentes]]
