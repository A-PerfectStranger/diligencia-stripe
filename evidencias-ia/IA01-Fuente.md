# IA01 · ¿Hay que pedir permiso sin tocar fondos?

**Objetivo.** Determinar si la transmisión de solicitudes entre el comercio y el adquirente requiere autorización previa y decidir qué debe bloquearse.

**Herramienta, modelo y fecha.** Codex, basado en GPT-6 según la identificación de la sesión de origen, 17 de diciembre de 2026 (UTC). La interfaz de delegación mostró el nombre del agente `finanzas` sin un identificador de modelo seleccionado. Se utilizó el modelo heredado de Codex, sin elegir una variante ni fijar parámetros de API.

**Configuración y contexto.** Consulta independiente sin historial de la conversación principal. Se proporcionó el archivo reproducido en [[Contexto-IA]], con la hipótesis de [[P01-Pasarela]]. El agente tuvo acceso a archivos, terminal, descarga HTTPS de documentos públicos y lectura de PDF. No se añadieron instrucciones personalizadas para la consulta fuera del encargo y los textos que siguen.

## Mensajes de la dirección en orden literal

```text
Lee /workspace/scratch/encargo.md. Eres el investigador financiero. ¿Qué habilitación exigiría Ecuador a la pasarela EC-1 aunque no maneje fondos? Verifica en fuentes oficiales el articulado, vigencia, autoridades, sistemas de pagos, fintech, prevención de lavado, sanciones y modelos alternativos. Escribe únicamente normativa/N08-Pagos.md en el repositorio y guarda las consultas en /workspace/scratch/finanzas. Anticipa al agente /root/riesgo los artículos decisivos cuando los confirmes. No hagas operaciones Git. Devuelve una síntesis breve con la fuente decisiva, la conclusión y sus límites.
```

## Respuestas durante la verificación

Dos mensajes literales de avance anteriores a la reanudación. Se omiten las consultas de terminal, el mensaje posterior sobre lavado y el comienzo del cierre con sus enlaces.

```text
Confirmada autorización expresa del BCE aun sin custodia por Codificación JPRM-2025-006-M arts. 90.3, 90.25, 165 e) y 166 núm. 2, actualizada a JPRFM-2026-048-T. COMF arts. 109.1 y 113, reformado RO 142-6S 13/10/25, previene incluso ofrecer el servicio sin autorización, suspensión inmediata y multa de hasta USD 800.000 base actualizable por IPC. Cerrar oferta, altas y operación reales. Si concreta sociedad, usar S.A. o Ltda. para ASAP. Riesgo ya avisado. https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf y https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf
```

```text
Matiz importante al cuantificar la sanción. La disposición general 12.ª de la codificación JPRM-2025-006-M muestra USD 841.106,72 y actualización anual, pero el COMF art. 113 se sustituyó después de la expedición original y fija base de hasta USD 800.000 actualizable por IPC. Usar en resumen «multa actualizable y suspensión inmediata» sin afirmar un techo exacto para 2026. Prevención de lavado sí incluye participantes del sistema nacional art. 27.5 RO 610-4S de 29/07/24.
```

## Reanudación

Tras la interrupción se envió este seguimiento.

```text
Continúa tras la interrupción. Completa ahora normativa/N08-Pagos.md con la investigación que guardaste en /workspace/scratch/finanzas. No hagas Git. Devuelve una síntesis breve con la fuente decisiva, la conclusión y sus límites.
```

**Fragmento literal del cierre.** Se omiten el inicio y los enlaces anteriores a estas dos oraciones.

```text
Mantendría cerrada la oferta hasta comprobar el permiso de la sociedad local. Falta confirmar el importe actualizado de la multa y si el contrato con el adquirente exige calificación adicional como proveedor auxiliar.
```

## Verificación y resultado

1. En la [codificación publicada por el BCE, arts. 90.25, 165, 166.2 y 180](https://www.bce.fin.ec/wp-content/uploads/JPRM/resoluciones/CODIFICACION-JPRM-2025-006-M.pdf) se contrastaron la definición de pasarela (p. 44), la lista de servicios (pp. 62–63) y la formalización del permiso (p. 66). La transmisión segura encaja en el servicio incluso si liquida el adquirente. La resolución individual delimita los medios y canales.
2. La lectura del [Código Orgánico Monetario y Financiero, libro I, arts. 109.1 y 113](https://www.bce.fin.ec/wp-content/uploads/BCE/normativa/Codigo-Organico-Monetario-Financiero-Libro-1.pdf) confirmó la expresión «que ofrezcan u operen». El art. 113 prevé suspensión inmediata y multa con actualización. El dato base no acredita el máximo reajustado a la fecha de una futura infracción.
3. Los [arts. 4 y 13–14 de BCE-GG-024-2024](https://www.bce.fin.ec/wp-content/uploads/BCE/sistemas_auxiliares/BCE-GG-024-2024.pdf) separan requisitos, autorización y registro. Una solicitud, un certificado de seguridad o la habilitación del adquirente no suplen el acto para la operadora.

## Resultado incorporado al expediente

La propuesta inicial solo explicitaba el cierre de producción. La revisión extendió el bloqueo a la oferta y al alta en [[A01-Acceso]] y descartó publicar una cuantía máxima actual sin respaldo actualizado. En [[V01-Permiso]] se exige contrastar la resolución con el catastro y con el sistema efectivamente configurado.

El art. 90.3 también prevé la sucursal registrada. El supuesto local es una elección del caso. La confirmación humana se limita a priorizar H01, como se registra en [[IA03-Astra]].

[[N08-Pagos]] · [[Uso-de-IA]] · [[README]]
