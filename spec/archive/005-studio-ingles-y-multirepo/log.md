# LOG — [005-studio-ingles-y-multirepo]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-27 [T01]: `packs/studio/` usa exclusivamente biblioteca estándar de
  Python 3 + HTML/CSS/JS vanilla para mantener cero dependencias externas en todo
  el repositorio (`ADR-0004`, `ADR-0008`).
- 2026-11-27 [T01]: la Fase 2 del `spec/ROADMAP.md` (*Validación en proyecto
  real*) permanece en `PENDING` hasta completarse en proyectos externos reales.
- 2026-11-27 [T05]: se corrigió `REPO_ROOT = STUDIO_DIR.parents[1]` en
  `packs/studio/server.py` y `test_studio.py` al detectar `ModuleNotFoundError`
  en la primera ejecución de `unittest`.

## Desviaciones respecto al plan original

- Ninguna relevante. Todas las tareas `T01`–`T09` se ejecutaron según el plan.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- Fase 2 (*Validación en proyecto real*) sigue pendiente antes de `v1.0.0`.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md) (Nivel 2+).
- Puertas Capa 1: 12 tests de validador (`0.424s`), 5 tests de CLI (`0.626s`),
  5 tests de Studio (`3.070s`), `rsdd_check.py --spec-dir spec --strict --check-links`
  (`0 error(es), 0 aviso(s)`), `examples/minimal/spec` (`0 error(es), 0 aviso(s)`)
  e `init-rsdd.ps1` (`0 error(es)`).
- Fusión y archivo: deltas fusionados en `spec/specs/artefactos/spec.md` y
  `spec/specs/verificacion/spec.md`; carpeta movida a
  `spec/archive/005-studio-ingles-y-multirepo/`.
