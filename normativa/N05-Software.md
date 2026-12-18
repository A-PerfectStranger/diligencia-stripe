# N05 · Autoría, licencias y registro del software

**Aplicamos las reglas de propiedad intelectual al código de la pasarela.** Antes del despliegue comprobaríamos quién puede explotarlo en Ecuador. El registro es voluntario y deja a salvo derechos de terceros.

## Qué se protege

En [[P01-Pasarela]] interesa separar la biblioteca de integración, el código de la página alojada, el conector al adquirente y sus manuales. El [Código Orgánico de la Economía Social de los Conocimientos, Creatividad e Innovación, arts. 101, 102, 104.12 y 131](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiNmNkYWQ4ZGQtYjRlYS00MTdlLThkMzMtZmVhMGYzYjY1NmY4LnBkZiJ9) protege desde la creación la expresión original del programa como obra literaria, en código fuente u objeto. Una idea de negocio, un método de operación en abstracto y las formas estándar de desarrollo quedan fuera de esa protección. Rige desde su publicación en el suplemento del RO 899, 9 de diciembre de 2016, según su disposición final.

## Qué preguntaríamos a los desarrolladores

1. **Autoría y origen.** Solo una persona natural puede ser autora. Una sociedad puede tener derechos patrimoniales. El art. 108 remite para la titularidad a la ley del país de origen de la obra. Distinguimos los módulos extranjeros ya existentes de las adaptaciones ecuatorianas. Desconocemos la cadena interna de titularidad de Stripe.
2. **Desarrollo local.** El art. 115 deja a salvo reglas especiales. Para software, el art. 133 atribuye la titularidad al productor que toma la iniciativa y responsabilidad de realizarlo, con presunción refutable por el nombre que figura en la obra. Permite acuerdo modificatorio entre autores y productor. Pediríamos documentar quién dirigió y asumió la realización, incluso si el código se encargó a un tercero.
3. **Derechos distintos.** El art. 118 reconoce al autor derechos morales irrenunciables, entre ellos reivindicar su autoría y oponerse a alteraciones lesivas en los términos del numeral 3. El art. 133 permite al titular ejercer en nombre propio derechos morales sobre el software. Para reproducir, distribuir o adaptar, revisaríamos derechos de explotación, excepciones y autorizaciones escritas, con modalidades, plazo y territorio (arts. 120, 133–134 y 165–167).

El [Stripe Services Agreement, §§ 2.1–2.3](https://stripe.com/legal/ssa) ilustra una licencia de uso limitada y contempla componentes de terceros con licencias propias. El contrato del proyecto ecuatoriano sigue por elaborar en [[N06-Contratos]].

## Datos y componentes reutilizados

El [COESCCI, arts. 140–142, p. 30](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiNmNkYWQ4ZGQtYjRlYS00MTdlLThkMzMtZmVhMGYzYjY1NmY4LnBkZiJ9#page=30) protege la selección o disposición original de una base, sin extender esa protección a los datos ni al motor. Incluso con derechos sobre la compilación, el uso de registros de [[P02-Datos]] debe superar [[N02-Datos]]. El art. 142 describe las libertades de acceso al código, ejecución, estudio, modificación y redistribución. En una distribución de [stripe-node, licencia MIT](https://raw.githubusercontent.com/stripe/stripe-node/master/LICENSE), pediríamos conservar los avisos de autor y permiso en copias o partes sustanciales y verificar la versión exacta. No extendemos esa licencia a Checkout ni al código alojado. La contratación pública de software exigiría revisar además los arts. 144 y 148.

Si hubiera un uso sin licencia, preservaríamos las versiones y los acuerdos y evaluaríamos la tutela administrativa ante SENADI ([arts. 559–563](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiNmNkYWQ4ZGQtYjRlYS00MTdlLThkMzMtZmVhMGYzYjY1NmY4LnBkZiJ9#page=90), tarifario 2026, fila 126, R3.2). Es un trámite distinto del registro. La [reforma RO 63, tercer suplemento, 19-06-2025, arts. 1–4](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMGU4ODFiZGYtNmI5Yy00YmNkLWIzNjUtNGU2NGE2ZDU2Mjc3LnBkZiJ9#page=8) trata facilidades de pago de créditos educativos y becas. No cambia estos artículos. En el [índice oficial](https://www.registroficial.gob.ec/?s=reformatoria+al+c%C3%B3digo+org%C3%A1nico+de+la+econom%C3%ADa) no localizamos una reforma de octubre de 2026 que cambiara las reglas de software examinadas. El contraste es por disposiciones, sin certificar una consolidación exhaustiva.

## Registro y decisión de entrega

La [Decisión 351 de la Comisión del Acuerdo de Cartagena, arts. 23, 52 y 53](https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf), publicada en la [Gaceta 145 del 21 de diciembre de 1993, p. 5](https://www.comunidadandina.org/DocOficialesFiles/Gacetas/gace145.pdf), protege los programas y declara el carácter probatorio del registro. Los hechos inscritos se presumen ciertos salvo prueba en contrario.

Para un conector local original, Jurídico debería evaluar su inscripción ante el Servicio Nacional de Derechos Intelectuales (SENADI). El [tarifario 2026, filas 114 y 120](https://www.derechosintelectuales.gob.ec/wp-content/uploads/2026/03/TASAS-SENADI-2026.pdf) distingue la solicitud de registro del programa con certificado (R1.1) y la inscripción de contratos sobre programas (R1.7).

**Prueba propuesta.** Ingeniería relacionaría cada componente de la versión a publicar con su autor, productor, procedencia y licencia o cesión. Jurídico contrastaría la versión identificada por su huella digital, los acuerdos y, si existe, el certificado. Recomendamos bloquear la distribución de una biblioteca si falta permiso suficiente. Conservaríamos los términos entregados al comercio con [[V03-Prueba]] frente al riesgo de [[H03-Aceptacion]].

[[README]] · [[Fuentes]]
