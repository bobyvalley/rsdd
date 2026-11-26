# LOG — [002-pulido-v021-y-licencia]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-26 [T01]: se deja inmutable `spec/archive/001-evidencia-ejecutable/`
  respetando `ART-R06` (archivo de solo lectura), registrando como lección que
  las puertas deterministas en `evidence.md` deben reflejar el resultado real
  ejecutado antes de archivar.
- 2026-11-26 [T01]: se generaliza la referencia de validación en `STATE.md` para
  que el repositorio sea autocontenido para cualquier lector externo.

## Desviaciones respecto al plan original

- Ninguna relevante. Todas las tareas `T01`–`T07` se ejecutaron según el plan.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- Traducción al inglés sigue pendiente (`P02` en `STATE.md`).

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md) (Nivel 2+).
- Puertas Capa 1: 9 tests unitarios (`unittest`) en verde (`0.890s`),
  `rsdd_check.py --spec-dir spec --strict` (`0 error(es), 0 aviso(s)`),
  `rsdd_check.py --spec-dir examples/minimal/spec` (`0 error(es), 0 aviso(s)`) e
  `init-rsdd.ps1` + validación en directorio temporal (`0 error(es)`).
- Fusión y archivo: deltas fusionados en `spec/specs/artefactos/spec.md` y
  `spec/specs/verificacion/spec.md`; carpeta movida a
  `spec/archive/002-pulido-v021-y-licencia/`.
