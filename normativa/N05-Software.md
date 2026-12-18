# N05 · Autoría, licencias y registro del software

**Aplica.** Para desplegar la pasarela hay que probar quién puede explotar su código en Ecuador. El registro es voluntario y deja a salvo derechos de terceros.

## Qué se protege

En [[P01-Pasarela]] interesa separar la biblioteca de integración, el código de la página alojada, el conector al adquirente y sus manuales. El [Código Orgánico de la Economía Social de los Conocimientos, Creatividad e Innovación, arts. 101, 102, 104.12 y 131](https://www.asambleanacional.gob.ec/es/system/files/ro-cod-econ-conoc-899-sup-09-12-2016.pdf) protege desde la creación la expresión original del programa como obra literaria, en código fuente u objeto. Una idea de negocio, un método de operación en abstracto y las formas estándar de desarrollo quedan fuera de esa protección. Rige desde su publicación en el suplemento del RO 899, 9 de diciembre de 2016, según su disposición final.

## Qué verificar con los desarrolladores

1. **Autoría y origen.** Solo una persona natural puede ser autora. Una sociedad puede tener derechos patrimoniales. El art. 108 remite para la titularidad a la ley del país de origen de la obra. Separar los módulos extranjeros ya existentes de las adaptaciones ecuatorianas. No se conoce la cadena interna de titularidad de Stripe.
2. **Desarrollo local.** El art. 115 deja a salvo reglas especiales. Para software, el art. 133 atribuye la titularidad al productor que toma la iniciativa y responsabilidad de realizarlo, con presunción refutable por el nombre que figura en la obra. Permite acuerdo modificatorio entre autores y productor. Conviene documentar quién dirigió y asumió la realización, incluso si el código se encargó a un tercero.
3. **Derechos distintos.** El art. 118 reconoce al autor derechos morales irrenunciables, entre ellos reivindicar su autoría y oponerse a alteraciones lesivas en los términos del numeral 3. El art. 133 permite al titular ejercer en nombre propio derechos morales sobre el software. Para reproducir, distribuir o adaptar, revisar derechos de explotación, excepciones y autorizaciones escritas, con modalidades, plazo y territorio (arts. 120, 133–134 y 165–167).

El [Stripe Services Agreement, §§ 2.1–2.3](https://stripe.com/legal/ssa) ilustra una licencia de uso limitada y contempla componentes de terceros con licencias propias. El contrato del proyecto ecuatoriano sigue por elaborar en [[N06-Contratos]].

## Registro y decisión de entrega

La [Decisión 351 de la Comisión del Acuerdo de Cartagena, arts. 23, 52 y 53](https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf), publicada en la [Gaceta 145 del 21 de diciembre de 1993, p. 5](https://www.comunidadandina.org/DocOficialesFiles/Gacetas/gace145.pdf), protege los programas y declara el carácter probatorio del registro. Los hechos inscritos se presumen ciertos salvo prueba en contrario.

Para un conector local original, Jurídico debería evaluar su inscripción ante el Servicio Nacional de Derechos Intelectuales (SENADI). El [tarifario 2026, filas 114 y 120](https://www.derechosintelectuales.gob.ec/wp-content/uploads/2026/03/TASAS-SENADI-2026.pdf) distingue la solicitud de registro del programa con certificado (R1.1) y la inscripción de contratos sobre programas (R1.7).

**Prueba propuesta.** Ingeniería relacionaría cada componente de la versión a publicar con su autor, productor, procedencia y licencia o cesión. Jurídico contrastaría la versión identificada por su huella digital, los acuerdos y, si existe, el certificado. Bloquear la distribución de una biblioteca si falta permiso suficiente. Archivar los términos entregados al comercio con [[V03-Prueba]] frente al riesgo de [[H03-Aceptacion]].

[[README]] · [[Fuentes]]
