# LOG — [015-ejemplo-ejecutable-y-pypi]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-28 [T01]: Fase 10 (`v1.5.0`) incorporando `examples/todo-api/` y
  publicación OIDC en PyPI sin credenciales estáticas.

## Desviaciones respecto al plan original

- Ninguna.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- Ninguno.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md) (Nivel 2+).
- Puertas Capa 1: 19 tests de validador (`4.933s`), 35 tests de CLI/motor
  (`43.429s`), 5 tests de Studio (`4.719s`), 5 tests de conformidad (`7.614s`),
  6 tests de `examples/todo-api` (`0.002s`), `rsdd lint` (`HIGH=0, MEDIUM=0, LOW=0`),
  `rsdd --version` (`rsdd 1.5.0`), `rsdd_check.py --spec-dir spec --strict --check-links`
  (`0 error(es), 0 aviso(s)`), `examples/minimal/spec` (`0 error(es), 0 aviso(s)`),
  `examples/todo-api/spec` (`0 error(es), 0 aviso(s)`), `init-rsdd.ps1`
  (`0 error(es)`) y `rsdd conformance` (`RUNTIME-COMPLIANT`).
- Fusión y archivo: `VER-R10` actualizado en `spec/specs/verificacion/spec.md`
  vía `rsdd change archive`.
