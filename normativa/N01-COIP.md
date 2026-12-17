# N01 · Delitos informáticos en la pasarela

**Aplica el Código Orgánico Integral Penal (COIP).** La comisión de un delito y su atribución requieren prueba. Una caída de la pasarela, una brecha o un permiso pendiente no bastan para imputar un delito a Stripe EC.

## Qué conducta investigar

El [COIP · arts. 14, 229 y 231](https://www.defensa.gob.ec/wp-content/uploads/downloads/2021/03/COIP_act_feb-2021.pdf) comprende infracciones cometidas en Ecuador y, entre otros supuestos, hechos en el exterior con efectos en el país. Para los tipos reformados se usa el [Registro Oficial 526, cuarto suplemento · arts. 12–15 de la reforma de 30 de agosto de 2021, pp. 12–14](https://www.asambleanacional.gob.ec/es/system/files/ro-4s-526-de-30-08-2021.pdf). Las penas de la tabla son las de privación de libertad de la persona natural en los supuestos descritos.

| Tipo y artículo del COIP | Hipótesis que exigiría prueba en EC-1 | Pena |
|---|---|---|
| Revelación ilegal de base de datos, 229 | Divulgar registros de compradores para provecho propio o ajeno, vulnerando voluntaria e intencionalmente su secreto, intimidad y privacidad. | 1 a 3 años en el tipo básico. El inciso segundo prevé 3 a 5 para los sujetos allí enumerados, incluidos contratistas. |
| Interceptación ilegal de datos, 230.2 | Enviar ilegítimamente un enlace que induzca al comprador a entrar a una página de pago distinta de la deseada. | 3 a 5 años |
| Transferencia electrónica de activo patrimonial, 231 | Alterar con ánimo de lucro el mensaje de pago para obtener una transferencia patrimonial no consentida en perjuicio del titular o de un tercero. | 3 a 5 años |
| Ataque a la integridad, 232 | Suprimir contenido digital para obstaculizar de modo grave, deliberado e ilegítimo el sistema de cobro. | 3 a 5 años en el tipo básico |
| Acceso no consentido, 234, numeral 1 | Entrar sin autorización al panel de operaciones o permanecer contra la voluntad de quien tiene el derecho legítimo sobre él. | 3 a 5 años |
| Falsificación informática, 234.1, numeral 1 | Modificar un registro de aceptación para producir un documento no genuino con intención de engañar en relaciones jurídicas. | 3 a 5 años |

No se presupone que la pasarela preste un servicio público ni que sostenga una función social crítica. El art. 232 contempla 5 a 7 años para bienes informáticos destinados a un servicio público o vinculados con seguridad ciudadana. El art. 234.2 agrava en un tercio de la pena máxima los hechos de los arts. 232, 234 y 234.1 si causan perturbación grave o duradera de un sistema que apoye una función social crítica. Habría que acreditar el destino, la dependencia y el efecto reales antes de invocar estas reglas.

## Atribución y control

El art. 234.3 remite a los arts. 49 y 71 para los delitos de esta sección. La [reforma anticorrupción · art. 3, RO 392, segundo suplemento, 17 de febrero de 2021, pp. 6–7](https://www.asambleanacional.gob.ec/es/system/files/2sro392_20210217.pdf) exige examinar quién actuó u omitió actuar, su relación con la entidad privada y el beneficio buscado para esta o sus asociados. El beneficio de un tercero ajeno queda excluido en los términos del art. 49. La responsabilidad de la sociedad es independiente de la individual. El [COIP · art. 71](https://www.defensa.gob.ec/wp-content/uploads/downloads/2021/03/COIP_act_feb-2021.pdf) incluye multa, comiso y clausura entre las penas posibles. Ser víctima de una intrusión no satisface esos requisitos.

**Prueba recomendada.** Seguridad delimitaría los permisos de soporte y conservaría la autorización, su vencimiento y las trazas de acceso vinculadas al evento. Un revisor contrastaría el intervalo autorizado con las acciones efectivas y comprobaría la integridad de la copia sin exponer tarjetas. Para evaluar seguridad, el último inciso del art. 232 exige consentimiento expreso del titular o responsable del sistema, fin de verificación o fortalecimiento y cumplimiento de procedimientos y registros aplicables. La excepción proviene de la [Ley Orgánica para el Fortalecimiento de la Ciberseguridad · art. 11 y disposición final, RO 290, quinto suplemento, 22 de mayo de 2026, pp. 57 y 66](https://www.asambleanacional.gob.ec/es/system/files/ro_29.pdf). La autorización de Stripe EC por sí sola no cubre sistemas ajenos del adquirente.

Si se evaluara infraestructura crítica digital, el art. 20-L incorporado por el art. 6 de la ley de 2026 exige autorización escrita con alcance, duración y objetivos técnicos, además de registro y cualificación del evaluador. Verificar la normativa técnica aplicable en [[N07-Ciberseguridad]]. Los ejercicios con registros sintéticos de [[Ensayo]] se limitan a reglas de decisión.

**Vigencia comprobada por reformas.** El texto de base publicado por Defensa tiene corte al 17 de febrero de 2021, sobre el RO 180, suplemento, de 10 de febrero de 2014. Se han aplicado las reformas específicas citadas, en particular la de 2026 sobre pruebas autorizadas. Antes de calificar un hecho real debe verificarse el texto vigente en la fecha del hecho.

**Recorrido** · [[P01-Pasarela]] · [[P02-Datos]] · [[H02-Transferencia]] · [[H03-Aceptacion]] · [[N07-Ciberseguridad]] · [[Fuentes]] · [[README]]
