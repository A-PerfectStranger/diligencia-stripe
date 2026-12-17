# D01 · Qué debe hacer primero Stripe EC

**Cerrar la oferta comercial, el alta y los cobros reales.** El representante legal debe tramitar la habilitación ecuatoriana de la pasarela antes de ofrecerla. Mientras tanto, solo se permiten ensayos internos aislados con datos sintéticos.

## Por qué en ese orden

Valoramos el escenario de [[E01-Stripe]] **si se lanzara sin cerrar las incógnitas**. La matriz ordena el trabajo. No estima la probabilidad de infracción, las pérdidas ni el estado de los sistemas de Stripe.

- **Impacto (I)**. 3 si puede detener el servicio o exponer datos de muchos titulares de forma difícil de revertir, 2 si compromete una relación comercial y 1 si cabe corrección interna sin efecto externo.
- **Exposición (E)**. 3 si el propio diseño activa la obligación desde la oferta, 2 si el daño requiere además una condición pendiente y 1 si requiere cambiar de modelo. Usamos I × E como guía ordinal. En empate priorizamos el hecho que ocurra primero.

| Orden | I × E | Razón para EC-1 |
|---|---|---|
| H01 · Habilitación | 3 × 3 = **9** | Ofrecer la pasarela ya expone a la sociedad a suspensión y multa si falta el permiso. Alcanza a toda la línea local. |
| H02 · Datos | 3 × 2 = **6** | El acceso extranjero está previsto. La reutilización autónoma por el receptor sigue por confirmar y podría afectar muchos pedidos. |
| H03 · Alta | 2 × 2 = **4** | Una versión sustituida o una aceptación no atribuible comprometería el cobro de una tarifa frente a ese comercio. |

El art. 113 del Código Orgánico Monetario y Financiero (COMF) alcanza la oferta aun antes de procesar la primera tarjeta. [[N08-Pagos]] explica por qué la calificación y autorización previa de los arts. 165–166 de la codificación monetaria alcanzan a la pasarela.

## Dos opciones antes de entrar

| Criterio | A · Operar la pasarela propia | B · Licenciar solo software |
|---|---|---|
| Quién presta el servicio | Stripe EC contrata, aloja y transmite las solicitudes. | Un operador autorizado contrata, aloja y transmite bajo su control. Stripe EC se limita a suministrar código. |
| Trabajo previo y coste | Preparar expediente, certificar el alcance técnico exigible y esperar la decisión del BCE. Mantiene el producto previsto. | Migrar infraestructura, credenciales, atención y contratos. Se pierde el control directo de la relación de pagos. |
| Qué probar y qué queda abierto | Acto aplicable a la sociedad, tarjetas y canal web. Vigilar cambios de alcance. | Verificar permiso del operador y ausencia efectiva de oferta e intermediación por Stripe EC. Revisar la nueva calificación y los deberes de datos y software. |

**Elegimos A.** Conserva la relación directa con el comercio que define EC-1. Solo consideraríamos B si cambia ese objetivo y se acredita la separación real de funciones. También habría que revisar el art. 5 de la Ley Fintech y las calificaciones aplicables al proveedor de infraestructura en [[N08-Pagos]]. Usar el permiso de un socio mientras Stripe EC sigue operando deja intacto el riesgo. Si el BCE deniega la solicitud, se mantiene el cierre y se reconsidera B con [[N06-Contratos]].

## Decisión de apertura

Gerencia exige las tres verificaciones antes del lanzamiento. H02 y H03 se trabajan en paralelo desde ahora. [[C01-Caso]] añade dos pruebas a las documentales para detectar avisos de acreditación prematuros y reenvíos que amplían la divulgación de datos.

1. [[H01-Habilitacion]] → [[A01-Acceso]] → [[V01-Permiso]]
2. [[H02-Transferencia]] → [[A02-Destinos]] → [[V02-Trazas]]
3. [[H03-Aceptacion]] → [[A03-Versiones]] → [[V03-Prueba]]

**Cuándo reordenar.** Si ya hubiera datos reales expuestos, contener el acceso sería inmediato aunque la oferta siguiera cerrada. Si el defecto contractual afectara a toda la plantilla, H03 subiría a impacto 3 y se revisarían todas las altas afectadas.

[[README]] · [[Fuentes]]
