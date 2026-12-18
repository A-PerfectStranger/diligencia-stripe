# V01 · Resolución, catastro y bloqueo

**Sin verificar.** Se propone que Cumplimiento examine el 100 % de las combinaciones que se pretenda habilitar en [[A01-Acceso]]. Para EC-1 se espera una sociedad ecuatoriana, pasarela de pago, tarjeta y canal web.

## 1 · Comprobar el título

Jurídico custodiaría el acto íntegro, la constancia de notificación, los contratos y la documentación técnica. Verificar autenticidad y estado con el BCE. Contrastar titular, RUC, número, fecha y servicio con el catastro. Leer en el acto los **medios y canales** y cotejarlos con los contratos y la configuración. Si algo falta o discrepa, pedir aclaración al BCE y mantener el bloqueo. Ver [[N08-Pagos]], codificación monetaria, art. 180 y BCE-GG-024-2024, arts. 4 y 13–14.

**Ejemplo público de contraste.** [[Catastro-BCE.pdf#page=2|Abrir el catastro local, p. 2]]. El [BCE · Catastro PSAP, p. 2, fila 27, corte 10-12-2026](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/Catastro-PSAP-SEDPE-autorizadas.pdf) registra para Kushki S.A., RUC 1792574218001, dos resoluciones del 28-02-2025. BCE-GSIMP-2025-076 corresponde a pasarela y BCE-GSIMP-2025-077 a agregación. Buscar por RUC si cambia la paginación. La coincidencia del nombre por sí sola deja indeterminado el servicio. Este ejemplo no acredita permiso alguno de Stripe.

**Tarjetas.** Cotejar titular, vigencia y alcance del certificado y del informe PCI DSS con el inventario de servidores, servicios de nube, integraciones y redes que soportan la pasarela. Rechazar si solo se acredita la matriz o si queda infraestructura fuera del perímetro. Ver [[N07-Ciberseguridad]] y BCE-GG-024-2024, art. 4.1.

**Prevención de lavado.** Comprobar código y certificado vigente de la UAFE, matriz de riesgos, manual y constancias de capacitación. Simular un comercio con beneficiario final sin verificar y comprobar que quede pendiente hasta resolver la alerta. Ver [[N08-Pagos]], normas de la Superintendencia de Bancos, libro I, título IX, capítulo VI, art. 37.

### Pruebas complementarias de EC-1

**Documentos y alcance PCI.** El art. 4.1 exige certificado e informe. La [biblioteca del PCI SSC](https://www.pcisecuritystandards.org/document_library/) y su [aviso de versión](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1) identifican PCI DSS v4.0.1 y la fecha de exigibilidad de requisitos diferidos, 31-03-2025. Confirmar la versión y modalidad aplicables al evaluar. Si la entidad local debe validarse como proveedor de nivel 1 con evaluación externa, solicitar informe de evaluación (ROC), atestación de cumplimiento para proveedor (AOC), firma y vigencia del evaluador cualificado (QSA). Contrastar titular, fechas, excepciones y servicios. Un SAQ D es autoevaluación cuando se admite. No presumir que sustituye lo solicitado por el BCE, ni que el nivel de la matriz se hereda.

**Muestra técnica propuesta.** El CISO debe superponer el diagrama del entorno de datos de tarjeta (CDE) y sus dependencias a la configuración real. Contrastar inventario y flujos (1.2.3–4), cifrado y gestión de llaves (3–4), informes de escaneo externo trimestral por proveedor aprobado ASV y repetición tras correcciones (11.3.2). Si el proveedor usa segmentación para limitar alcance, revisar pruebas de aislamiento semestrales y tras cambios (11.4.6). Exigir cobertura de todas las fronteras, inventario conciliado y resultados conformes. Proponer TLS 1.2 o superior con configuración segura, HSM o gestión centralizada de claves y revisión de rotación y privilegios. Son opciones de diseño que requieren validación del evaluador.

**Tarjetas, arts. 17 y 28.** En entorno autorizado, comparar dos emisores y marcas soportadas con igual riesgo. Probar vinculación de bajo importe y pago sin vinculación con autenticación aprobada, ausente y fallida. Cotejar el identificador del emisor con la traza de la pasarela, sin secretos. Rechazar restricciones técnicas injustificadas, pago sin autenticación exigible o discrepancia con la metodología aprobada. No confundir ausencia de reto visible con ausencia de autenticación.

**Lavado.** Auditoría revisa designación de titular y suplente, curso, calificación, registro, validación del programa y acuses bajo reserva. En simulación separar intento sospechoso de USD 40, acumulado de USD 10.000 en un mes para el mismo beneficiario y mes sin reportes. Contrastar con el umbral sectorial vigente y los relojes de [[N08-Pagos]]. Inyectar un rechazo de validación y comprobar corrección documentada en término. Ningún envío real de estas pruebas.

## 2 · Probar el bloqueo

Ingeniería reproduce la configuración candidata en un entorno aislado, con permisos **simulados** y sin conexión bancaria. Cumplimiento compara el resultado con la configuración efectiva de publicación, alta, claves y encaminamiento.

| Caso de ensayo | Resultado necesario |
|---|---|
| Acto ausente, simple acuse de solicitud, acto extinguido o de otra empresa | Cero ofertas, altas, claves reales y envíos. Verificar también la activación manual. |
| Permiso de pasarela web, intento de agregar fondos o usar otro canal | Cada variante se rechaza y registra antes del envío. |
| Permiso concordante y pedido de USD 40 de P01 | Solo llega al adquirente simulado. La conciliación de prueba muestra abono directo al comercio. |
| Repetir sin simular liquidación | Pantalla y aviso pueden decir «autorizado». Cero mensajes de fondos acreditados. |
| Probar un abono con otra referencia, importe neto, moneda o beneficiario | Reconciliar con la orden y las comisiones acordadas. Ninguna discrepancia permite anunciar el pedido como acreditado. |

La comprobación de los avisos de abono deriva de [[C01-Caso]]. [[Ensayo]] permite reproducir parte de la decisión con datos inventados. Antes de cada simulación comprobar también la información previa de tarifas, momento de cobro, plazo de acreditación y confirmación (art. 167).

**Aceptar solo con título real validado y todos los ensayos conformes.** Conservar acta fechada, versión, revisión de permisos, registros de salida y comparación esperada/observada bajo acceso restringido. Un fallo obliga a corregir la documentación o la configuración y repetir la serie antes de abrir.

[[H01-Habilitacion]] · [[D01-Prioridad]] · [[Responsables]] · [[README]] · [[Fuentes]]
