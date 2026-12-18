# IA03 · Astra y el momento de la autorización

**Objetivo.** Comprobar si una pasarela que transmite la orden sin custodiar el dinero podría ofrecer el servicio mientras solicita autorización.

**Herramienta, modelo y fecha.** Conversación exportada de ChatGPT con trabajo en Codex. El nombre de archivo identifica «Astra 6.3 Extra High». No se ve el selector de modelo ni un identificador de API. La exportación marca 17 de diciembre de 2026, 21:50:30. Los registros de trabajo [[IA01-Fuente]] y [[IA02-Decision]] sitúan la consulta el día 17. La hora de exportación no fecha cada mensaje.

**Configuración y contexto.** Se observan análisis de archivos, terminal, consulta de fuentes públicas, delegación y pruebas de Obsidian. El encargo y la consigna con rúbrica están abajo. El estado de los ajustes personalizados y los parámetros de API no figuran en la exportación.

Archivo de origen «Conversacion_Astra_6.3_Extra_High.md». SHA-256 de los bytes adjuntos, antes de normalizar los saltos de línea, `686c7581328ef0df1b02b8961631d0a10b98b786d5ef7bb0fec0baaa74e116cf`.

## Mensajes en orden y fragmentos de respuesta

Se conserva la sintaxis de exportación, incluidas barras y secuencias de escape. Los bloques son citas históricas. Se omiten las partes de las respuestas que no se transcriben expresamente.

### 1 · Encargo inicial

~~~~text
\# MODO DE EJECUCIÓN MULTIAGENTE\
\
Utiliza explícitamente subagentes especializados para desarrollar\
esta tarea. Actúa como director del proyecto, arquitecto de la\
solución y responsable final de calidad.\
\
Aprovecha el máximo paralelismo que permita el entorno, evitando\
conflictos entre agentes y modificaciones simultáneas de los\
mismos archivos.\
\
No te limites a planificar la tarea. Ejecuta todas las fases\
hasta completar la entrega.\
\
\## FASE 1 — ANÁLISIS Y ARQUITECTURA\
\
Antes de delegar:\
\
\- Lee completamente la consigna y la rúbrica.\
\- Inspecciona el repositorio.\
\- Define una arquitectura común para la bóveda.\
\- Establece convenciones de nombres, identificadores, enlaces,\
&#x20; referencias y formato de notas.\
\- Define un escenario operativo inicial de Stripe que todos\
&#x20; los agentes deberán utilizar y verificar.\
\- Construye una matriz de requisitos.\
\- Asigna responsabilidades y archivos independientes.\
\
\## FASE 2 — INVESTIGACIÓN PARALELA\
\
Crea los siguientes seis subagentes especializados si el entorno\
lo permite. Si existen menos espacios disponibles, organiza su\
ejecución por rondas.\
\
\### SUBAGENTE 1 — Investigación empresarial\
\
Investiga Stripe mediante documentación oficial.\
\
Analiza su modelo de negocio, arquitectura tecnológica pública,\
procesos, productos, personal, terceros, activos de software,\
flujos de datos y disponibilidad real en Ecuador.\
\
Diferencia hechos documentados, inferencias y supuestos.\
\
\### SUBAGENTE 2 — Derecho tecnológico ecuatoriano\
\
Investiga y verifica:\
\
\- Código Orgánico Integral Penal.\
\- Protección de datos personales.\
\- Comercio electrónico, firmas electrónicas y mensajes de datos.\
\
Consulta las fuentes oficiales vigentes y comprueba cada artículo,\
obligación, responsabilidad y sanción citada.\
\
\### SUBAGENTE 3 — Derecho del software y ciberseguridad\
\
Investiga y verifica:\
\
\- Transparencia y acceso a la información pública.\
\- Propiedad intelectual.\
\- Registro y derechos sobre software.\
\- Contratos de software desde ambas perspectivas.\
\- Ciberseguridad y normativa ecuatoriana aplicable.\
\
Justifica especialmente los casos de aplicación condicionada\
o exclusión del ámbito regulatorio.\
\
\### SUBAGENTE 4 — Regulación financiera y fintech\
\
Investiga el régimen ecuatoriano aplicable a los servicios\
que Stripe prestaría bajo el escenario definido.\
\
Analiza las autorizaciones, organismos competentes, sistemas\
de pago, regulación fintech, prevención de lavado de activos\
y posibles modelos de entrada al mercado.\
\
Evita asumir que toda empresa tecnológica de pagos está\
sometida automáticamente al mismo régimen financiero.\
\
\### SUBAGENTE 5 — Riesgos y caso comparable\
\
Investiga un caso legal real comparable mediante documentación\
oficial.\
\
Diseña una metodología de evaluación de riesgos.\
\
Cuando estén disponibles las investigaciones regulatorias,\
desarrolla los hallazgos, responsables, acciones, evidencias,\
criterios de aceptación y matriz de priorización.\
\
Compara alternativas de mitigación y justifica la decisión\
prioritaria.\
\
\### SUBAGENTE 6 — Arquitectura de Obsidian\
\
Diseña la estructura técnica de la bóveda.\
\
Desarrolla el sistema de navegación, plantillas, scripts de\
validación y arquitectura visual del Canvas.\
\
Una vez integradas las investigaciones, genera el Canvas\
definitivo con tarjetas vinculadas a archivos reales.\
\
Comprueba la integridad del JSON, conexiones, rutas,\
legibilidad y distribución espacial.\
\
\## FASE 3 — INTEGRACIÓN\
\
Como agente principal:\
\
\- Revisa personalmente los resultados de cada subagente.\
\- Resuelve contradicciones entre investigaciones.\
\- Comprueba que todos utilicen el mismo escenario empresarial.\
\- Unifica terminología jurídica y técnica.\
\- Elimina redundancias.\
\- Verifica que las conclusiones estén respaldadas por fuentes.\
\- Integra los hallazgos con las notas y el Canvas.\
\- Completa el README, Fuentes.md y Uso-de-IA.md.\
\- Prepara los materiales de exposición y difusión.\
\
Los subagentes no deben ejecutar commits ni push por separado.\
Centraliza las operaciones Git en el agente principal.\
\
\## FASE 4 — AUDITORÍA INDEPENDIENTE MULTIAGENTE\
\
Una vez completado el expediente, utiliza nuevos subagentes\
con contexto independiente para auditar el resultado.\
\
AUDITOR 1 — Auditoría jurídica:\
Comprueba directamente las fuentes oficiales, vigencia,\
artículos, sanciones y conclusiones de aplicabilidad.\
\
AUDITOR 2 — Auditoría técnica:\
Comprueba el Canvas, enlaces internos, archivos Markdown,\
integridad del ZIP y reproducibilidad de la bóveda.\
\
AUDITOR 3 — Auditoría académica:\
Evalúa estrictamente cada apartado de la rúbrica sobre 100.\
Busca motivos concretos por los que un docente descontaría puntos.\
\
AUDITOR 4 — Defensa oral:\
Formula preguntas difíciles, identifica debilidades argumentales\
y modifica las condiciones del escenario para comprobar\
la solidez de las conclusiones.\
\
AUDITOR 5 — Auditoría de evidencias:\
Comprueba que las evidencias de cumplimiento sean verificables\
y que los registros de uso de IA correspondan a interacciones\
reales, sin datos inventados.\
\
Los auditores deben trabajar de forma independiente y emitir\
sus informes antes de conocer las conclusiones de los demás.\
\
\## FASE 5 — CORRECCIÓN ITERATIVA\
\
Consolida las observaciones de los auditores.\
\
Clasifica los problemas como críticos, altos, medios o bajos.\
\
Verifica cada observación y corrige los defectos confirmados.\
Repite las comprobaciones afectadas después de cada corrección.\
\
Continúa hasta resolver todos los problemas subsanables.\
\
No utilices una calificación autogenerada de 100/100 como\
único criterio de finalización.\
\
\## FASE 6 — ENTREGA DEFINITIVA\
\
\- Ejecuta las validaciones automatizadas.\
\- Inspecciona visualmente el Canvas si es posible.\
\- Genera el ZIP definitivo.\
\- Descomprime y valida la copia extraída.\
\- Revisa los archivos que serán versionados.\
\- Realiza el commit y push autorizados.\
\- Comprueba la sincronización con el repositorio remoto.\
\- Presenta el informe final de cumplimiento.\
\
\## REGLAS DE COORDINACIÓN\
\
\- Cada subagente debe conocer la consigna y la rúbrica.\
\- Cada investigador debe consultar fuentes originales.\
\- Evita que varios agentes escriban sobre el mismo archivo.\
\- Respeta las dependencias entre tareas.\
\- No confundas consenso entre agentes con verificación factual.\
\- No inventes resultados de herramientas ni investigaciones.\
\- No simules el uso de subagentes si no están disponibles.\
\- Documenta las limitaciones reales de ejecución.\
\- Mantén separados los informes internos de auditoría y los\
&#x20; archivos destinados a la entrega académica.
~~~~

### 2 · Consigna aportada por el usuario

~~~~text
<send_user_message_question_reply>
[{"questionItemId":"0","question":"¿Puedes adjuntar o pegar la consigna académica y la rúbrica con sus ponderaciones? Solo encontré las instrucciones de ejecución en el chat y un README de una línea en el repositorio. Mientras tanto usaré los requisitos de tu mensaje y una matriz provisional de 100 puntos, identificada como propia.","answer":"Tarea grupal: Investigue, sintetice y exponga\nDebida diligencia en la industria del software\nObjetivo\nEn grupos, investiguen una empresa nacional o internacional de software que quiere operar en Ecuador. Construyan en Obsidian un expediente de debida diligencia con notas en Markdown y un mapa en Canvas. El expediente debe permitir que otro grupo siga el análisis desde un proceso de la empresa hasta la norma aplicable, el riesgo identificado, la acción propuesta y la evidencia con la que se verificaría su implementación. (De preferencia, busque una empresa de servicios o producto que no exista aún - aunque pueden haber excepciones).\n\nLa pregunta que deberán responder en la exposición es ¿qué debería hacer primero la empresa, por qué y cómo comprobarían que lo hizo?\n\nActividades\nCaractericen la empresa y su operación. Describan el sector, los procesos relevantes, el personal y los terceros que intervienen, y los tipos de datos y activos de software que maneja. Distingan los hechos documentados, las inferencias del grupo y la información que requeriría confirmación de la empresa.\nAnalicen la aplicabilidad del marco regulatorio. Revisen los siete temas indicados abajo. Para cada tema, indiquen si aplica, si su aplicación depende de un hecho pendiente de confirmar o si queda fuera del alcance del caso. Justifiquen su conclusión con fuentes oficiales y citen la disposición pertinente.\nDesarrollen al menos tres hallazgos. Para cada uno, vinculen un proceso de la empresa con una obligación, un riesgo, una acción y una evidencia de cumplimiento. Indiquen quién debería ejecutar la acción y qué revisarían para comprobar que se implementó. Elijan el hallazgo que atenderían primero, comparen dos acciones posibles y justifiquen su elección.\nAnalicen un caso real comparable. Investiguen un problema legal documentado de una empresa similar, nacional o internacional. Expliquen qué hace comparable el caso, qué diferencia limita la comparación y qué decisión de su expediente cambia o se refuerza a partir de ese caso.\nConstruyan el mapa en Obsidian Canvas. Utilicen tarjetas vinculadas a las notas del expediente y etiqueten las conexiones con expresiones que expliquen la relación, como genera un riesgo de, se sustenta en, reduce el riesgo de o se verifica mediante. El mapa debe permitir abrir las notas que sustentan cada hallazgo.\nMarco regulatorio que deben revisar\nCódigo Orgánico Integral Penal y delitos informáticos tipificados.\nProtección de datos personales. Ámbito de aplicación, tipos de datos, roles y sanciones.\nComercio electrónico, firmas electrónicas y mensajes de datos. Responsabilidades y sanciones.\nTransparencia y acceso a la información pública. Ámbito de aplicación, responsabilidades y sanciones.\nPropiedad intelectual. Protección de los derechos de los desarrolladores y registro de software.\nContratos de software desde la perspectiva del proveedor y del contratante.\nCiberseguridad y normativa ecuatoriana aplicable.\nVerifiquen en fuentes oficiales la denominación y vigencia de los instrumentos que citan. En cada nota, incluyan el artículo o apartado que sustenta la conclusión y expliquen cómo se relaciona con la operación de la empresa.\n\nEvidencia técnica del uso de IA\nSi utilizan IA, documenten dos interacciones relevantes. Una debe estar vinculada con la verificación de una fuente o una afirmación regulatoria. La otra debe estar vinculada con el mapa, la comparación de acciones o la priorización de un riesgo.\n\nRegistren cada interacción en un archivo Markdown dentro de la carpeta evidencias-ia/ e incluyan los siguientes elementos.\n\nElemento\tQué deben registrar\nObjetivo\tLa pregunta, el problema o la decisión que motivó la consulta.\nHerramienta, modelo y fecha\tLa aplicación o interfaz utilizada, el nombre del modelo tal como aparece en ella y la fecha de la consulta. Si la interfaz indica selección automática u omite el modelo, registren lo que muestra.\nConfiguración y contexto\tLas funciones habilitadas, como búsqueda web o análisis de archivos, y los documentos, fragmentos o enlaces proporcionados. Si usaron una API, incluyan el identificador del modelo y los parámetros que configuraron explícitamente.\nPrompts ejecutados\tEl prompt inicial y los mensajes de seguimiento que influyeron en el resultado, copiados literalmente y en orden. Incluyan las instrucciones personalizadas que hayan configurado para la interacción, si las hubo.\nRespuesta obtenida\tLa salida relevante tal como la generó el modelo. Si incluyen un fragmento, indiquen dónde omitieron contenido.\nVerificación\tQué afirmación o propuesta revisaron, con qué fuente o criterio la contrastaron y cuál fue el resultado. Para una afirmación jurídica, citen la disposición consultada.\nDecisión del grupo\tQué aceptaron, corrigieron o descartaron, por qué y en qué nota del expediente se refleja la decisión. Incluyan el enlace interno.\nSi el grupo prescinde de IA, documenten dos verificaciones equivalentes. En cada una, registren la pregunta, el método, el material consultado, el resultado y la decisión, con un enlace a la nota correspondiente.\n\nEntrega en Moodle y difusión\nCarguen en Moodle un archivo comprimido (<grupo>_<integrante_n>) con la carpeta completa del expediente, lista para abrirse como bóveda de Obsidian.\n\nArchivo o contenido\tRequisito\nREADME.md\tNombre de la empresa, integrantes, alcance del análisis y enlaces al Canvas y a las notas principales. Incluyan el enlace a la publicación en la red social.\nMapa-de-debida-diligencia.canvas\tMapa principal con tarjetas vinculadas a notas y relaciones etiquetadas.\nNotas de análisis .md\tCaracterización de la empresa, revisión del marco regulatorio, hallazgos, decisión prioritaria y análisis del caso real.\nFuentes.md\tReferencias y enlaces a las normas, los documentos sobre la empresa, las fuentes del caso real y la bibliografía utilizada.\nUso-de-IA.md y evidencias-ia/\tÍndice y archivos Markdown con las dos interacciones documentadas o las dos verificaciones equivalentes.\nAdjuntos utilizados\tImágenes y demás archivos locales necesarios para abrir y recorrer el expediente.\nAntes de entregar, descompriman el archivo en otra ubicación y ábranlo en Obsidian. Comprueben que el README.md, el Canvas y los enlaces internos funcionen.\n\nTeams. Compartan el expediente o un enlace accesible para los demás grupos. El material servirá para preparar la evaluación del apartado regulatorio.\nRed social. Publiquen un resumen visual de un hallazgo sustentado en fuentes públicas. Distingan los hechos documentados de las recomendaciones del grupo.\nExposición y defensa\nCada grupo tendrá 20 minutos como máximo, distribuidos en 16 minutos de exposición y 4 minutos de defensa. Usen el Canvas para recorrer al menos un hallazgo completo, abrir la fuente que lo sustenta y defender la acción prioritaria.\n\nDurante la defensa, el docente podrá cambiar una condición del caso y pedirles que expliquen cómo afecta las obligaciones identificadas, el riesgo, el control propuesto o la evidencia que solicitarían.\n\nRúbrica de evaluación\nCriterio\tPuntos\tLogro completo\tLogro parcial\tLogro insuficiente\nEmpresa, aplicabilidad y fuentes\t25\tCaracteriza la operación con evidencia. Justifica la aplicabilidad de los siete temas con disposiciones pertinentes y distingue hechos, inferencias e información pendiente.\tCaracteriza la empresa y revisa el marco, con conclusiones cuyo sustento es incompleto o con supuestos que requieren explicación.\tEnumera normas con escasa conexión con la operación o con fuentes insuficientes para verificar las conclusiones.\nRelaciones y trazabilidad en Obsidian\t25\tEl expediente se puede recorrer desde el README.md. El Canvas permite seguir tres hallazgos completos y abrir las notas que sustentan sus relaciones.\tEl expediente se puede recorrer, con relaciones ambiguas, enlaces rotos o cadenas incompletas.\tEl mapa presenta temas aislados o impide seguir los hallazgos hasta sus fuentes y evidencias.\nDecisión técnica y evidencia de cumplimiento\t25\tPropone acciones específicas, identifica responsables y evidencias verificables, compara dos acciones y justifica la prioridad según el riesgo y la operación.\tPropone acciones pertinentes, con vacíos en la asignación de responsables, la verificación, la comparación o la justificación de la prioridad.\tPropone acciones genéricas o deja sin justificar la prioridad y la forma de verificar la implementación.\nCaso real comparable\t10\tDocumenta el caso, justifica la comparación, identifica un límite y aplica la lección a una decisión concreta.\tDocumenta el caso, con una comparación o una aplicación poco desarrollada.\tLa evidencia del caso o su relación con la decisión del grupo es insuficiente.\nEvidencia técnica de IA y verificación\t5\tPresenta el registro técnico y los prompts y respuestas, o el registro equivalente. Sustenta ambas verificaciones y enlaza las decisiones con las notas del expediente.\tPresenta evidencia parcial de las interacciones, las verificaciones o su efecto en el expediente.\tEl registro es insuficiente para reconstruir qué se consultó, qué se verificó o qué decidió el grupo.\nExposición y defensa\t10\tRecorre el hallazgo dentro del tiempo y explica, con apoyo del expediente, cómo cambia su análisis ante una condición nueva.\tExplica el hallazgo y responde al cambio con una justificación general o con sustento incompleto.\tLa exposición o la defensa aportan evidencia insuficiente para seguir el razonamiento del grupo.\nTotal\t100\t\t\t\nLos 5 puntos de evidencia técnica de IA y verificación se distribuyen así.\n\n1 punto por el registro de herramienta, modelo, fecha, configuración y contexto.\n1 punto por los prompts ejecutados, sus iteraciones relevantes y las respuestas.\n2 puntos por el contraste con fuentes o criterios explícitos y el resultado de la verificación.\n1 punto por la justificación de la decisión y su enlace con la nota correspondiente."}]
</send_user_message_question_reply>
~~~~

### 3 · Datos administrativos y respuesta jurídica

Se omite el mensaje administrativo de identificación del grupo y elección del nombre del ZIP por contener datos personales ajenos al análisis jurídico. Del tercer bloque de respuesta se omite lo anterior y lo posterior al siguiente párrafo.

~~~~text
Comprobé en el artículo 113 del Código Monetario que la sanción alcanza a quien ofrece el servicio sin autorización. Eso cambia la primera medida del expediente. El bloqueo debe cubrir también la oferta comercial y el alta de comercios. Además, ya pude abrir una bóveda de prueba en Obsidian 1.15.1 con un perfil aislado.
~~~~

### 4 · Preferencia sobre las dos versiones

~~~~text
<send_user_message_question_reply>
[{"questionItemId":"0","question":"GitHub indica que el repositorio es público. El ZIP académico incluirá los seis nombres completos. ¿Cómo prefieres que aparezcan en la copia pública de GitHub?","answer":"Solo GP 2 e iniciales en GitHub"}]
</send_user_message_question_reply>
~~~~

Fragmento de la respuesta 4, con omisiones antes y después.

~~~~text
Separé las versiones para respetar tu indicación de privacidad. GitHub llevará «GP 2» e iniciales, y el ZIP académico incluirá los nombres completos. También verifiqué que el artículo 246 del Código de Comercio exige incluir las condiciones generales íntegras en el mensaje contractual. La prueba de alta rechazará un expediente que solo conserve un enlace.
~~~~

### 5 a 7 · Reanudación y comprobaciones

~~~~text
Continúa donde se quedó el trabajo
~~~~

~~~~text
Centrate en subir los cambios a git también, despues continuas con las revisiones
~~~~

~~~~text
Reintenta el push, termina la verificación y vuelve a hacer push si hay cambios. Enfócate en terminar la consigna
~~~~

Se omiten las respuestas de seguimiento operativo.

## Contraste y resultado

La [codificación del BCE, arts. 90.25 y 166.2](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf#page=62) incluye la pasarela entre los servicios sujetos a autorización. La [norma sancionadora, COMF, art. 113](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf#page=63) emplea «ofrezcan u operen». Se confirma el riesgo previo al primer cobro. Bloquear el alta es una medida preventiva inferida y el acto del BCE determina el alcance del permiso (art. 180). En el segundo fragmento se cotejó el art. 246 del [Código de Comercio](https://www.aduana.gob.ec/gacnorm/data/CODIGO-DE-COMERCIO.pdf) con [[N03-Comercio]]. Una URL aislada no permite reconstruir las condiciones íntegras incluidas en el mensaje.

## Decisión y alcance

Al revisar la auditoría se recibió la respuesta humana «priorizar H01». [[D01-Prioridad]] justifica atenderlo desde la oferta. El expediente adopta el bloqueo propuesto en [[A01-Acceso]] y el cotejo de [[V01-Permiso]]. La respuesta no recoge una aprobación separada del diseño de bloqueo ni una revisión personal de los artículos. Esas distinciones permiten defender la decisión sin atribuir al grupo acciones no acreditadas.

[[Uso-de-IA]] · [[N08-Pagos]] · [[IA04-Neon]]
