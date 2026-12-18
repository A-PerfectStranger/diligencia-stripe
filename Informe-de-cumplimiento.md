# Matriz de cumplimiento · Stripe en Ecuador

**Corte documental del 18 de diciembre de 2026.** Seguimos la rúbrica para identificar qué sustentamos en la bóveda y qué queda pendiente. Los puntos indican el máximo por criterio. Nuestro caso EC-1 es hipotético y las pruebas no certifican la operación de Stripe.

## Cómo sustentamos cada criterio

| Criterio y máximo | Evidencia local | Qué demostramos y qué falta comprobar |
|---|---|---|
| Empresa, aplicabilidad y fuentes · 25 | [[Notas de análisis]], [[E01-Stripe]], [[P01-Pasarela]], [[P02-Datos]], [[P03-Alta]], [[Fuentes]] | Distinguimos hechos, inferencias y datos por solicitar. Revisamos los siete temas y el régimen de pagos. En [[N07-Ciberseguridad]] delimitamos la búsqueda de normativa secundaria y en [[N08-Pagos]] analizamos quién necesitaría autorización. |
| Relaciones en Obsidian · 25 | [[Mapa-de-debida-diligencia.canvas]], [[README]] | Conectamos cada proceso con la norma, el riesgo, la acción y su evidencia. Las tarjetas repetidas abren la misma nota. Podemos recorrer H01 sin red. |
| Decisión y evidencia · 25 | [[D01-Prioridad]], [[Responsables]], [[V01-Permiso]], [[V02-Trazas]], [[V03-Prueba]] | Comparamos dos opciones, justificamos el desempate y variamos los pesos. En [[Ensayo]] probamos reglas con datos ficticios. Pediríamos a la empresa la resolución, los contratos y las trazas reales. |
| Caso comparable · 10 | [[C01-Caso]], [[FTC-Queja.pdf]], [[FTC-Orden.pdf]] | Distinguimos las alegaciones de la orden acordada. Explicamos por qué añadimos pruebas sobre avisos de pago y privacidad y por qué la autorización depende de la legislación ecuatoriana. |
| Uso de IA · 5 | [[Uso-de-IA]], [[IA03-Astra]], [[IA04-Neon]] | Registramos las dos consultas y explicamos las decisiones que cambiaron tras la verificación. |
| Exposición y defensa · 10 | [[Guion]], [[Difusion]] | Preparamos una ruta completa, dos recorridos breves y variantes de defensa. Nos falta comprobar el tiempo con todo el equipo y realizar la defensa. |

## Cómo seguir las normas complementarias

| Condición que investigar | Ruta hacia el control y la evidencia |
|---|---|
| Acceso o alteración sospechosa | [[P02-Datos]] → [[N01-COIP]] → [[H02-Transferencia]] → [[A02-Destinos]] → [[V02-Trazas]]. Preservamos las trazas antes de atribuir responsabilidad penal. |
| Incidente o uso de tarjetas | [[P01-Pasarela]] → [[N07-Ciberseguridad]] → [[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]. Distinguimos autenticación, seguridad y aviso al supervisor. |
| Nexo con el sector público | [[P03-Alta]] → [[N04-Transparencia]] → [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]. Fuera de EC-1, comprobaríamos la variante antes de publicar. |
| Licencia o nivel de servicio discutidos | [[P03-Alta]] → [[N06-Contratos]] y [[N05-Software]] → [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]. Distinguimos aceptación, titularidad y ejecución. |

Estas rutas explican cómo varían los tres hallazgos. Los tipos penales orientan la investigación posterior y la LOTAIP depende de los hechos. Ninguno se presume aplicable por el mero uso del software.

## Cómo documentamos las consultas de IA

| Máximo | Qué aportamos | Alcance |
|---|---|---|
| 1 · Herramienta, fecha, modelo y contexto | [[IA03-Astra]] y [[IA04-Neon]] | Registramos GPT-6.3 Astra con esfuerzo Extra High en ChatGPT y Codex, y Gemini Neon con esfuerzo High en Antigravity. Distinguimos los datos de la sesión de las horas de exportación. |
| 1 · Mensajes y respuestas | Prompts en orden y fragmentos literales identificados | Omitimos un mensaje administrativo con nombres. Conservamos los intercambios delegados en [[IA01-Fuente]] y [[IA02-Decision]]. |
| 2 · Verificación | [[N08-Pagos]] y [[COMF-Libro-I.pdf#page=63]] para la oferta. [[D01-Prioridad]] y las rutas del Canvas para la segunda consulta. | Distinguimos la norma del control propuesto y mostramos cuándo cambiaría la prioridad. |
| 1 · Decisión | «priorizar H01» en IA03 e IA04, con efecto en [[A01-Acceso]] y [[D01-Prioridad]] | Justificamos la prioridad por la exposición desde la oferta. El bloqueo es nuestra propuesta de implementación. |

## Entrega y difusión

- **Bóveda.** Incluimos los seis nombres en [[README]] y la síntesis en [[Notas de análisis]]. El validador coteja las huellas de los cinco documentos oficiales comprimidos y del cartel PDF.
- **Red social.** En [[README]] enlazamos la publicación de X. En [[Difusion]] distinguimos el cartel publicado de la edición revisada.
- **Pendientes.** Nos corresponde entregar el ZIP en Moodle, compartir el material en Teams y comprobar el acceso de otro grupo. También debemos ensayar la exposición de 16 minutos y la defensa de 4 minutos.

[[README]] · [[Guion]] · [[Fuentes]]
