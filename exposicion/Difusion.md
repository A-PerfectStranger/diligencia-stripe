# Una pasarela que nunca recibe el dinero

**En nuestra publicación presentamos el riesgo de ofrecer una pasarela sin acreditar su autorización.** Desarrollamos el análisis en [[H01-Habilitacion]]. La sociedad y el flujo de [[P01-Pasarela]] son hipotéticos. Los artículos citados pueden comprobarse en fuentes públicas.

[Publicación de GP 2 en X](https://x.com/43s1r1000/status/2133761914152878442) · [[Pasarela.pdf|Versión revisada con enlaces a las normas]]

En X compartimos la primera versión del gráfico. Aquí incluimos una versión revisada que precisa el carácter hipotético del caso y el alcance de la lista de países de Stripe. Preparamos el texto siguiente como apoyo para explicar la imagen.

![[Pasarela.png|540]]

## Texto para acompañar la imagen

¿Puede una pasarela ofrecer cobros en Ecuador si el dinero llega al comercio directamente desde el adquirente?

**Hecho documentado.** La pasarela figura entre los servicios que requieren autorización previa del Banco Central del Ecuador. La sanción por falta de autorización alcanza a la persona jurídica que lo ofrezca u opere. Véanse la [Codificación JPRM-2025-006-M, arts. 90.25, 166.2 y 180](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf) y el [Código Orgánico Monetario y Financiero, libro I, art. 113](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf).

**Nuestra recomendación.** En un proyecto hipotético de Stripe para comercios locales, comprobaríamos titular, servicio, medio y canal antes de ofrecerlo. Si el permiso corresponde a otra empresa, mantendríamos el lanzamiento bloqueado. Es un ejercicio académico sobre el diseño de un servicio.

## Publicación y distribución

Enlazamos la publicación desde [[README]] y comprobamos el contenido mediante la vista incrustada de X. La página directa puede exigir inicio de sesión. Al compartir el expediente en Teams, comprobaremos que otro grupo tenga acceso. Excluimos claves, transacciones y documentos internos reales.

[[N08-Pagos]] · [[V01-Permiso]] · [[Guion]] · [[Fuentes]]
