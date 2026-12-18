# Stripe en Ecuador · GP 2

**Antes de ofrecer la pasarela, verificar la autorización del Banco Central del Ecuador (BCE).** Sin ella, mantendríamos bloqueadas la oferta, el alta de comercios y la operación real. El artículo 113 del Código Orgánico Monetario y Financiero alcanza incluso la oferta sin autorización. [[N08-Pagos]] fundamenta la decisión.

**[[Mapa-de-debida-diligencia.canvas|Abrir el Canvas]]** · [[E01-Stripe]] · [[D01-Prioridad]] · [[C01-Caso]] · [[Guion]] · [[Fuentes]] · [[Uso-de-IA]]

## El caso en un minuto

Un comercio ecuatoriano quiere cobrar **USD 40** por internet. En nuestro supuesto EC-1, una sociedad privada local de Stripe transmitiría la solicitud de pago. El adquirente afiliaría al comercio y le pagaría directamente. Stripe EC no recibiría los fondos. La autorización bancaria de esa compra y la habilitación regulatoria de la empresa son decisiones diferentes.

[Disponibilidad global de Stripe](https://stripe.com/global) no incluye Ecuador para el alta ordinaria de comercios de Payments. No inferimos de esa lista que ningún producto pueda usarse desde Ecuador. EC-1 es un proyecto académico. No presupone una filial operativa ni atribuye incumplimientos a Stripe. Las evidencias de la empresa quedan por solicitar. Las demostraciones usan datos ficticios.

## Tres recorridos

En Obsidian, abre [[Mapa-de-debida-diligencia.canvas]]. Pulsa **Mayús + 1** para encuadrar el mapa y **Mayús + 2** para ampliar la selección. Si falta espacio, contrae las barras laterales. Empieza en la columna **Proceso** y sigue las flechas hacia la derecha hasta la evidencia. A los lados se consultan normas adicionales y el caso comparable. Las tarjetas repetidas abren una misma nota. Para abrir una tarjeta, haz clic derecho y elige **Abrir en una pestaña nueva**. También puedes abrir la nota desde la tabla siguiente y pulsar su cita para consultar la fuente original con conexión a internet.

| Proceso | Norma | Riesgo | Acción | Cómo verificar |
|---|---|---|---|---|
| [[P01-Pasarela]] | [[N08-Pagos]] | [[H01-Habilitacion]] | [[A01-Acceso]] | [[V01-Permiso]] |
| [[P02-Datos]] | [[N02-Datos]] | [[H02-Transferencia]] | [[A02-Destinos]] | [[V02-Trazas]] |
| [[P03-Alta]] | [[N03-Comercio]] | [[H03-Aceptacion]] | [[A03-Versiones]] | [[V03-Prueba]] |

El primer recorrido exige cotejar la resolución, el catastro y la configuración. El segundo contrasta contratos con salidas de datos. El tercero reconstruye un alta y la versión aceptada. En [[Responsables]] figura quién ejecuta y quién revisa cada prueba. [[Ensayo]] permite repetir los controles sintéticos. Desde [[N08-Pagos]] se abre la [[Codificacion-BCE.pdf#page=62|copia local de la norma de pagos]] incluso sin red.

## Marco jurídico

| Tema | Conclusión para EC-1 |
|---|---|
| [[N01-COIP]] | Aplica el marco penal. La responsabilidad requiere acreditar la conducta y los elementos del tipo. |
| [[N02-Datos]] | Aplica al tratamiento de datos personales. La función de cada receptor determina si hay transferencia. |
| [[N03-Comercio]] | Aplica al alta por mensajes de datos. Examinar por separado la firma y los servicios de certificación. |
| [[N04-Transparencia]] | Fuera del supuesto privado descrito. Revisar si se reciben recursos públicos, funciones públicas o información pública. |
| [[N05-Software]] | Aplican los derechos sobre el código y sus licencias. Revisar la titularidad antes de distribuir. |
| [[N06-Contratos]] | Aplica al proveedor y al comercio contratante. Distinguir las condiciones pactadas de los mínimos legales. |
| [[N07-Ciberseguridad]] | Aplican deberes de seguridad. La clasificación del servicio y el tipo de incidente cambian los reportes. |
| [[N08-Pagos]] | Se añade el régimen sectorial por la función de pasarela, incluso sin custodia. |

## Equipo y difusión

**GP 2** · Debida diligencia en la industria del software · Revisión documental del 17 y 18 de diciembre de 2026, UTC · [[Informe-de-cumplimiento]]

Integrantes de GP 2: 
- EDUARDO EMMANUEL ARCOS CONSTANTE
- DAYANNA ELIZABETH BRAVO GRANDA
- RONNY DAMIAN CARTAGENA TOAQUIZA
- ESTEBAN DAVID GOMEZ ROCHA
- CLAUDIO OMAR PEÑAHERRERA LLULLUNA
- MARCELO SEBASTIAN TORRES LOOR

[Publicación de GP 2 en X](https://x.com/43s1r1000/status/2133761914152878442). [[Difusion]] incluye la pieza visual, el texto y las instrucciones para compartir el expediente por Teams. [[Guion]] distribuye los 16 minutos de exposición y los 4 de defensa.

## Abrir y comprobar la copia

1. Extraer el ZIP y elegir **Abrir carpeta como bóveda** en Obsidian. Seleccionar la carpeta que contiene este README y el Canvas. Basta con los complementos integrados. La carpeta oculta .obsidian incluye el estilo de lectura del mapa.
2. Las herramientas son opcionales. Para comprobar la integridad sin modificar notas, ejecutar `python3 herramientas/valida.py` en la raíz con Python 3.9 o posterior. `python3 herramientas/vista.py ../vista.html` dibuja una vista aproximada fuera de la bóveda.
3. Para ampliar el caso, usar [[Modelo-Hallazgo]] y [[Modelo-Verificacion]]. Guardar primero los cambios manuales al mapa. `python3 herramientas/mapa.py --reemplazar` reemplaza el Canvas por el diseño definido en el script.

En GitHub se puede iniciar la lectura en la [empresa](empresa/E01-Stripe.md), la [decisión](hallazgos/D01-Prioridad.md) o las [fuentes](Fuentes.md). Los enlaces entre corchetes dobles están pensados para Obsidian.

Para generar una copia nueva desde la raíz, ejecutar `python3 herramientas/empaqueta.py ../GP2.zip`. Al preparar la entrega privada desde la versión de GitHub se puede añadir `--integrantes ../integrantes.txt` con seis líneas en UTF-8, una por persona. El listado y el ZIP deben quedar fuera de la carpeta pública.
