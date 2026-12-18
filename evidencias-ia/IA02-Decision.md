# IA02 · Qué cambia la decisión de lanzamiento

**Objetivo.** Elegir una primera acción y comprobar si el caso comparable aporta una prueba que pueda cambiar la decisión de apertura de la pasarela.

**Herramienta, modelo y fecha.** Codex, basado en GPT-6 según la identificación de la sesión de origen, 17 de diciembre de 2026 (UTC). La interfaz de delegación mostró el nombre del agente `riesgo` sin una selección explícita de modelo. Heredó el modelo de Codex. No se usó una API configurada por el grupo ni se ajustaron parámetros de generación.

**Configuración y contexto.** Consulta independiente sin historial de la conversación principal. Archivos de trabajo, ejecución de comandos, descarga de documentos públicos por HTTPS y lectura de PDF. Se suministró [[Contexto-IA]]. Durante el intercambio se recibieron precisiones jurídicas, transcritas en [[Aportes-IA]]. No se añadieron instrucciones personalizadas fuera del material y los mensajes consignados.

## Prompts y respuestas relevantes en orden

**1 · Consulta inicial**

```text
Lee /workspace/scratch/encargo.md. Eres el investigador de riesgos y caso real. ¿Qué debería hacer primero Stripe en EC-1, por qué y cómo se comprueba? Investiga un caso real en fuente original, define método y matriz razonada, contrasta dos alternativas y desarrolla los tres recorridos con responsables, evidencias y pruebas de aceptación. Escribe solo los archivos previstos en hallazgos/, acciones/ y evidencias/. Coordina citas con /root/finanzas y /root/derecho y revisa sus notas al estar disponibles. Guarda consultas en /workspace/scratch/riesgo. No hagas operaciones Git. Devuelve una síntesis breve de la prioridad, alternativa descartada y prueba decisiva.
```

**Respuesta de avance literal**

```text
Caso C01 confirmado en Ecuador. El catastro BCE actualizado 10-12-2026 p. 2 fila 27 registra para Kushki S.A., RUC 1792574218001, las resoluciones BCE-GSIMP-2025-076 (pasarela) y -077 (agregación), 28-02-2025. Fuente https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf y testimonio corporativo 26-07-2022 que distingue las funciones. D01 prioriza inmovilizar producción, tramitar autorización propia y comprobar coincidencia de titular, servicio, medio y canal. Alternativa viable si cambia producto, licenciar solo software y ceder la operación efectiva a una pasarela habilitada. V01 rechaza la sola solicitud, permiso de otro titular y agregación con permiso de pasarela.
```

**Siguiente precisión del agente**

```text
Precisión importante a aplicar también en Guion, README y resumen visual. Según /root/finanzas, el art. 113 COMF comprende incluso ofrecer sin autorización, así que se cerrarán oferta comercial, alta y producción reales, con pruebas internas sintéticas aisladas.
```

**2 · Corrección solicitada**

```text
El catastro de Kushki prueba diferenciación pero no un problema legal. Conserva esa comprobación como ejemplo local en V01. Para C01 documenta además un problema jurídico real con resolución, restricción o sanción oficial y efecto concreto. Considera reparación de Paypal por cookies/datos o restricciones oficiales a un proveedor de pagos por el regulador. Vincula esa lección con una prueba que antes no se habría hecho.
```

**Respuesta de avance literal**

```text
C01 será PayPal/Venmo, FTC C-4651 (orden de 23-05-2018). Alegó que dos ajustes de privacidad permitían que la contraparte expusiera una transacción marcada privada y que los avisos de disponibilidad omitían revisiones posteriores. La orden pactada I.B, II y III exigió transparencia sin admisión general de cargos. Cambios medibles en V01 y V02, simular autorización sin liquidación y comprobar que ni interfaz ni webhook anuncian dinero acreditado y verificar que el comercio no pueda ampliar vía webhook lo informado al comprador, ni en reintentos. V01 también contiene contraste local de permisos de Kushki.
```

**3 · Registro solicitado**

```text
Para el registro académico de IA, guarda en /workspace/scratch/riesgo/mensajes.txt copia literal de los mensajes de coordinación recibidos de finanzas y derecho en orden. No incluyas razonamientos privados ni instrucciones del sistema. Indica si alguno no se conserva. Pon en tu respuesta final la prioridad, alternativa y prueba decisiva.
```

**Respuesta de avance literal**

```text
Conservaré en mensajes.txt los mensajes que lleguen. Ya hay seis, recibí un séptimo de finanzas y otro de software que añado ahora. D01 matriz impacto × exposición ordinal (sin estimación estadística), H01 9, H02 6, H03 4. Todas las rutas son condiciones acumulativas para lanzar, las puntuaciones ordenan trabajo.
```

**4 · Reanudación tras la interrupción**

```text
Continúa tras la interrupción. Ya están C01, D01, H01, A01, V01. Completa ahora H02, A02, V02 y H03, A03, V03 siguiendo /workspace/scratch/encargo.md y tus investigaciones previas en /workspace/scratch/riesgo. No hagas Git. Devuelve síntesis breve de la prioridad, alternativa descartada y prueba decisiva.
```

**Respuesta final literal del agente**

```text
**Prioridad.** Cerrar la oferta, el alta y los cobros reales hasta acreditar la autorización expresa del BCE. El art. 113 del COMF alcanza incluso la oferta sin permiso.

**Alternativa descartada.** Licenciar solo el software obligaría a ceder la operación y la relación comercial de pagos a otro proveedor, cambiando el objetivo de EC-1.

**Prueba decisiva.** Contrastar titular, servicio, medio y canal del acto con el catastro y la configuración. Ensayar que una solicitud pendiente, un permiso ajeno o un servicio distinto bloqueen la apertura. Las tres rutas siguen sin verificar porque faltan evidencias internas.
```

Se omiten las consultas de terminal y los avisos de progreso sobre archivos pendientes entre la reanudación y el cierre. Los mensajes anteriores reproducen los avances seleccionados y el cierre. Las notas incorporan las revisiones posteriores.

## Contraste y decisión documentada

- **Caso.** En el [catastro del BCE, fila 27](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf) se confirmaron dos permisos distintos de la misma empresa. Eso ilustra la verificación documental, pero no prueba un conflicto. Se conserva en [[V01-Permiso]]. Para [[C01-Caso]] se comprobaron la [queja de la FTC, párrs. 10–15 y 24–27](https://www.ftc.gov/system/files/documents/cases/1623102_c-4651_paypal_venmo_complaint_final.pdf) y la [orden C-4651, I–III](https://www.ftc.gov/system/files/documents/cases/1623102-c4651_paypal_venmo_decision_and_order_final_5-24-18.pdf). La orden trata de disponibilidad y de divulgación de datos. Se descartó la sugerencia de buscar un caso de cookies.
- **Prioridad.** La revisión de [[D01-Prioridad]] sustituye el cálculo inicial por 9, 6 y 9. Se reconoce la exposición sistémica de una plantilla común defectuosa. GP 2 confirmó «priorizar H01» en la revisión posterior, recogida en [[IA04-Neon]]. El criterio determinante es que la oferta ya puede generar exposición (art. 113 del COMF, [[IA01-Fuente]]). La licencia de código solo soluciona la intermediación propia si cambia la operación efectiva. Por eso se conserva la vía de autorización propia para EC-1.
- **Prueba.** En [[Ensayo]], una ficha ajena bloquea la revisión y una autorización bancaria sin abono devuelve «PENDIENTE DE LIQUIDACIÓN». El ensayo mostró el resultado esperado en ambos casos. Para aceptar una implantación real todavía habría que contrastar interfaz y avisos en [[V01-Permiso]] y examinar los reintentos en [[V02-Trazas]].

[[Uso-de-IA]] · [[README]]
