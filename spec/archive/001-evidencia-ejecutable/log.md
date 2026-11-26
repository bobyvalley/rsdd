# LOG — [001-evidencia-ejecutable]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-26: la evidencia es un artefacto separado (`evidence.md`) para no
  mezclar prueba verificable con narrativa de ejecución.
- 2026-11-26: el nivel solo puede subir al observar el diff; nunca bajar.
- 2026-11-26: los hashes son recomendados, no obligatorios; se aceptan referencias
  inmutables o reproducibles.

## Desviaciones respecto al plan original

- Ninguna relevante. La versión se publica como `0.2.0` porque añade requisitos
  compatibles sin romper los artefactos de v0.1.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- El validador comprueba estructura de la evidencia, no la calidad semántica de
  las pruebas o de la revisión.
- La licencia sigue pendiente (P01 de `STATE.md`).
- La traducción al inglés sigue pendiente (P02 de `STATE.md`).

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Puertas Capa 1: `python scripts/rsdd_check.py --spec-dir spec --strict` y
  `python scripts/rsdd_check.py --spec-dir examples/minimal/spec`.
- Capa 2: escenarios de `evidence.md`, matriz de aceptación, riesgo observado y
  sincronización de specs.
- Capa 3: revisión de coherencia entre specs, docs, plantillas, ejemplo,
  validador y changelog.
- Fusión y archivo: deltas fusionados y carpeta movida a
  `spec/archive/001-evidencia-ejecutable/`.
- Expediente: `evidence.md` en este mismo cambio.
