# H02 · ¿El proveedor usa los datos para sí?

**Prioridad 2 · 6/9.** Mantener cerrados los accesos desde EE. UU. hasta comprobar qué hace cada receptor. El país de acceso por sí solo no determina si existe transferencia internacional.

## Dos funciones posibles

En [[P02-Datos]] la nube podría alojar una copia del pedido siguiendo instrucciones. Una empresa antifraude distinta podría querer entrenar su propio modelo con la IP, el dispositivo y el historial de compras. Son hipótesis. Faltan los contratos locales, la configuración y las trazas que acrediten los usos reales.

- **Encargo.** Si la nube trata datos exclusivamente por cuenta del responsable, documentar finalidad, instrucciones, seguridad y devolución o eliminación. [[N02-Datos]] explica la exclusión de transferencia para el encargo genuino (LOPDP, arts. 34–35 y Resolución SPDP-SPD-2026-0004-R, art. 23).
- **Comunicación.** Si Stripe EC decide el tratamiento antifraude y otra entidad estadounidense reutiliza datos identificables con finalidad propia, evaluar la comunicación entre responsables. Justificar finalidad, base, información y consentimiento o excepción aplicable, además de la vía internacional (LOPDP, arts. 7, 12, 33, 36 y 55–60).

**Riesgo.** Tratar al segundo receptor como simple encargado podría permitirle perfilar a muchos compradores sin sustento y dificultar la supresión de copias, con exposición a medidas correctivas y sanciones. Impacto 3 por el alcance potencial. Exposición 2 porque faltan confirmar la reutilización y las garantías. Si se acredita un encargo exclusivo, se mantiene la revisión contractual y de seguridad.

**Responsable y cierre.** Privacidad dirige [[A02-Destinos]]. El delegado de protección de datos revisa de manera independiente el inventario y los ensayos de [[V02-Trazas]]. Si el destino o la finalidad siguen sin aclararse, no se abre ese acceso.

[[D01-Prioridad]] · [[C01-Caso]] · [[N07-Ciberseguridad]] · [[README]] · [[Fuentes]]
