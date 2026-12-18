# Stripe en Ecuador · GP 2

**Nuestra prioridad es comprobar la autorización de la pasarela antes de ofrecerla.** En el escenario que analizamos, Stripe EC transmitiría la orden de pago sin recibir el dinero. Aun así, ofrecer el servicio sin autorización la expondría a la suspensión y la multa previstas en el art. 113 del Código Orgánico Monetario y Financiero.

**[[Notas de análisis|Leer nuestro análisis]]** · **[[Mapa-de-debida-diligencia.canvas|Abrir el Canvas]]** · [[D01-Prioridad|Cómo decidimos]] · [[Fuentes]]

## El caso en un minuto

Un comercio ecuatoriano quiere cobrar **USD 40** por internet. Llamamos **EC-1** al escenario en el que una sociedad local hipotética de Stripe contrata con el comercio y transmite la orden. El adquirente afilia al comercio y le paga directamente. Distinguimos la autorización bancaria de esa compra del permiso que necesita la empresa para ofrecer la pasarela.

Elegimos Stripe porque publica documentación sobre sus productos, contratos e integraciones. Al consultar la [lista de países de Stripe](https://stripe.com/global), Ecuador no figuraba para el alta ordinaria de comercios de Payments. En [[E01-Stripe]] explicamos qué sabemos de otros productos, qué inferimos para Ecuador y qué pediríamos a la empresa. El ejercicio no presupone una filial operativa ni atribuye infracciones a Stripe.

## Cómo seguimos cada hallazgo

En el [[Mapa-de-debida-diligencia.canvas|mapa]] recorremos cada fila desde **Proceso** hasta **Evidencia**. Las tarjetas de los extremos conectan las normas complementarias y el caso de [[C01-Caso|PayPal y Venmo]] con las comprobaciones que proponemos.

| Proceso | Norma | Riesgo | Acción | Cómo verificar |
|---|---|---|---|---|
| [[P01-Pasarela]] | [[N08-Pagos]] | [[H01-Habilitacion]] | [[A01-Acceso]] | [[V01-Permiso]] |
| [[P02-Datos]] | [[N02-Datos]] | [[H02-Transferencia]] | [[A02-Destinos]] | [[V02-Trazas]] |
| [[P03-Alta]] | [[N03-Comercio]] | [[H03-Aceptacion]] | [[A03-Versiones]] | [[V03-Prueba]] |

- **H01.** Contrastaríamos el titular y el servicio con el catastro del BCE. Para comprobar el medio y el canal pediríamos la resolución individual. La [[Codificacion-BCE.pdf#page=62|norma de pagos]] se abre sin conexión.
- **H02.** Comparamos los usos pactados con los campos y destinatarios que deberían aparecer en las trazas.
- **H03.** Reconstruimos qué condiciones recibió y aceptó quien podía representar al comercio.

En [[Responsables]] distribuimos la ejecución y la revisión de los controles. En [[Ensayo]] explicamos las pruebas con datos ficticios y sus límites. La empresa tendría que aportar sus propias evidencias.

## Qué otras normas revisamos

Además de las tres normas centrales de la tabla, revisamos [[N01-COIP|delitos informáticos]], [[N04-Transparencia|transparencia]], [[N05-Software|propiedad intelectual]], [[N06-Contratos|contratos de software]] y [[N07-Ciberseguridad|ciberseguridad]]. En [[Notas de análisis]] indicamos qué disposiciones aplican y qué hechos podrían cambiar nuestra conclusión.

## Cómo abrir la bóveda

1. Extraemos el ZIP y elegimos **Abrir carpeta como bóveda** en Obsidian. Seleccionamos la carpeta que contiene este README. Usamos los complementos integrados y el estilo de lectura incluido en `.obsidian`.
2. En el Canvas, **Mayús + 1** encuadra el mapa y **Mayús + 2** amplía la selección. Para ver más espacio, contraemos los paneles laterales.
3. Con el botón derecho sobre una tarjeta elegimos **Abrir en una pestaña nueva**. Las tarjetas repetidas llevan al mismo archivo. También podemos seguir los enlaces de la tabla.

En GitHub, estos enlaces abren la [síntesis](Notas%20de%20an%C3%A1lisis.md), la [empresa](empresa/E01-Stripe.md), la [decisión](hallazgos/D01-Prioridad.md) y las [fuentes](Fuentes.md). Los enlaces entre corchetes dobles funcionan dentro de Obsidian.

## Nuestro equipo y la entrega

**GP 2 · Debida diligencia en la industria del software**

Revisamos las fuentes el 17 y el 18 de diciembre de 2026 (UTC).

### Integrantes de GP 2

- EDUARDO EMMANUEL ARCOS CONSTANTE
- DAYANNA ELIZABETH BRAVO GRANDA
- RONNY DAMIAN CARTAGENA TOAQUIZA
- ESTEBAN DAVID GOMEZ ROCHA
- CLAUDIO OMAR PEÑAHERRERA LLULLUNA
- MARCELO SEBASTIAN TORRES LOOR

En nuestra [publicación en X](https://x.com/43s1r1000/status/2133761914152878442) presentamos H01. En [[Difusion]] conservamos el cartel revisado. Preparamos el [[Guion]] para 16 minutos de exposición y 4 de defensa.

[[Uso-de-IA|Cómo usamos y verificamos la IA]] · [[Informe-de-cumplimiento|Matriz de cumplimiento]] · [[Modelo-Hallazgo]] · [[Modelo-Verificacion]]

## Comprobaciones opcionales

Desde la raíz de la bóveda usamos Python 3.9 o posterior. Para leer las notas y abrir el mapa basta con Obsidian.

| Qué comprobamos | Comando |
|---|---|
| Notas, enlaces, adjuntos y mapa | `python3 herramientas/valida.py` |
| Autorización y abono | `python3 herramientas/ensayo.py` |
| Salida de datos e integridad | `python3 herramientas/controles.py` |
| Vista aproximada del mapa | `python3 herramientas/vista.py ../vista.html` |
| Nueva copia para Moodle | `python3 herramientas/empaqueta.py ../GP2_Arcos_Constante.zip` |

El ZIP se crea fuera de la bóveda con un nombre disponible. Antes de regenerar el mapa guardamos una copia de las ediciones manuales. El comando `python3 herramientas/mapa.py --reemplazar` sobrescribe el diseño.
