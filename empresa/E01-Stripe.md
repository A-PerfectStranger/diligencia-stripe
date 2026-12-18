# E01 · Stripe en Ecuador

**Analizamos una posible entrada de Stripe en Ecuador.** Llamamos EC-1 a un escenario hipotético en el que un comercio local quiere contratar una pasarela de Stripe. ¿Qué tendría que resolver la empresa antes de ofrecer ese servicio?

## Qué ofrece Stripe

Stripe se presenta como una empresa tecnológica que construye [infraestructura financiera programable](https://stripe.com/about). Sus clientes empresariales integran los servicios en sus sitios y aplicaciones. Su [tarifario de EE. UU. · Payments, Billing y Connect](https://stripe.com/pricing) ilustra tres fuentes de ingresos posibles según producto y plan. Cobra por pagos exitosos, puede cobrar según el volumen de suscripciones y ofrece planes para plataformas con cargos por cuentas activas y desembolsos. Las tarifas ecuatorianas siguen por definir.

Centramos el análisis en los cobros con tarjeta. Tomamos como referencias la página alojada de Checkout y la evaluación de fraude de Radar. Quedan fuera el negocio de suscripciones, las plataformas de múltiples vendedores, la emisión de tarjetas y las cuentas con saldo.

## Qué se puede afirmar sobre Ecuador

Consultamos los catálogos públicos el 18 de diciembre de 2026 (UTC).

- **Alta de un comercio local.** En [Stripe · Global availability](https://stripe.com/global) Ecuador no figura en la lista de países y regiones admitidos. Constituir una sociedad estadounidense mediante Atlas cambiaría la entidad analizada. La página comercial por sí sola tampoco resuelve si existe una autorización del Banco Central del Ecuador.
- **Compra desde Ecuador.** Esa misma página permite distinguir el país del comercio del país del comprador. Un negocio en un mercado admitido podría vender a alguien en Ecuador. La aprobación de cualquier tarjeta concreta depende del flujo de autorización descrito en [Stripe · How cards work, Payment flow](https://docs.stripe.com/payments/cards/overview).
- **Otro producto.** Ecuador sí figura entre los países elegibles para solicitar acceso a la prueba privada de saldos en monedas digitales estables en [Stripe Treasury · Availability, Other eligible countries](https://docs.stripe.com/treasury/stablecoins). Esta mención se limita a ese producto. No acredita acceso general, habilitación local ni licitud de una operación concreta.

## Qué cambia respecto de otros mercados

**Condiciones publicadas por Stripe.** En [México, entidad contratante](https://stripe.com/mx/legal/ssa), Stripe Payments México, S. de R.L. de C.V. se identifica en el acuerdo y los [términos regionales, § 5.1](https://stripe.com/mx/legal/ssa-services-terms) describen a Stripe como agregador o adquirente. En [Brasil](https://stripe.com/br/legal/ssa) figura Stripe Brasil Soluções de Pagamento – Instituição de Pagamento Ltda. Los [§§ 5.1–5.2](https://stripe.com/br/legal/ssa-services-terms) distinguen su condición de la posible subadquirencia del usuario. No hay un único modelo regional que se pueda trasladar sin revisar el contrato. EC-1 aísla la transmisión para evaluar si exige permiso por sí sola. Si se reciben las liquidaciones o se asume la adquirencia, cambian título y capital en [[N08-Pagos]].

**Activos y alcance.** [Elements](https://docs.stripe.com/payments/elements) ofrece componentes de interfaz con Stripe.js. El [SDK stripe-node](https://raw.githubusercontent.com/stripe/stripe-node/master/LICENSE) identifica a Stripe, Inc. entre los titulares del aviso de autor. En nuestro análisis distinguimos las bibliotecas redistribuidas de la infraestructura remota en [[N05-Software]]. [Stripe, Security at Stripe](https://docs.stripe.com/security) declara PCI Service Provider Level 1 y reportes SOC 1 y SOC 2 tipo II anuales. Pediríamos los informes para comprobar qué entidad y período cubren y qué excluyen. No se ha verificado un certificado ISO 27001 ni la cobertura de una entidad ecuatoriana. La arquitectura interna y la relación societaria con la eventual operadora requieren confirmación.

## Qué suponemos para EC-1

Una sociedad privada domiciliada en Ecuador, denominada aquí **Stripe EC**, contrataría con comercios privados locales. Gestionaría una página de pago propia para compras nacionales en USD de personas adultas. Transmitiría solicitudes de autorización a un adquirente local habilitado que afiliaría y liquidaría directamente a cada comercio. Stripe EC no custodiaría, agregaría ni liquidaría fondos. Tampoco abriría cuentas ni emitiría dinero. Prevé servicios de nube y prevención del fraude con acceso desde EE. UU. Se excluyen la contratación estatal, las delegaciones públicas y el manejo de recursos públicos.

**Nuestra interpretación.** La función de transmitir solicitudes determina qué régimen de pagos investigar. La separación de fondos ayuda a distinguir la pasarela de otras actividades. El acceso internacional a los datos y la contratación digital plantean preguntas distintas que subsisten incluso si cambia el adquirente.

## A quién pedir información

El [acuerdo de tratamiento de Stripe · anexo Stripe Data Security, Personnel Education and Controls](https://stripe.com/legal/dpa) describe empleados y contratistas con posible acceso a datos, formación y retirada de permisos. Es una declaración empresarial. Para EC-1 proponemos confirmar personas, contratos y privilegios concretos.

| Proceso | Intervinientes previstos | Documento por obtener |
|---|---|---|
| Pago | Ingeniería, operaciones, adquirente, red de tarjetas y banco emisor | Diagrama de mensajes y fondos, convenio y habilitaciones |
| Datos | Privacidad, seguridad, soporte, proveedores de nube y antifraude | Inventario de campos, finalidades, accesos, países y plazos de borrado |
| Alta | Comercial, jurídico, representante e integrador del comercio | Poderes, contrato local, licencia y registro de aceptación |

Para decidir entre operar con autorización propia y licenciar el programa a un tercero, comparamos las responsabilidades y el control del servicio en [[D01-Prioridad]].

## Por dónde continuar

1. [[P01-Pasarela]] sigue la orden de cobro hasta el adquirente.
2. [[P02-Datos]] sigue los datos del mismo pedido hasta los destinatarios previstos.
3. [[P03-Alta]] reconstruye el contrato que debería preceder al primer cobro.

[[README]] · [[Fuentes]]
