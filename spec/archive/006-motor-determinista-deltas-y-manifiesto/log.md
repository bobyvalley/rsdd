# LOG — [006-motor-determinista-deltas-y-manifiesto]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-27 [T01]: al cerrar `v0.6.0` se establece congelación de nuevas
  features en R-SDD hasta completar la Fase 2 de `spec/ROADMAP.md` en proyectos
  reales externos (incluida la prueba de conformidad con runtime externo).
- 2026-11-27 [T06]: se corrigió `section()` en `scripts/rsdd_check.py` para
  detenerse en `^##(?!#)` y no truncar secciones ante subsecciones `###`, y
  `_field()` en `packs/toolkit/cli/rsdd_engine.py` para aceptar sangría en
  campos de `tasks.md`.

## Desviaciones respecto al plan original

- Ninguna relevante. El cierre y fusión de `VER-R11` se ejecuta directamente con
  `python packs/toolkit/cli/rsdd.py change archive 006-motor-determinista-deltas-y-manifiesto`.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- Fase 2 (*Validación en proyecto real*) pendiente; nuevas features congeladas
  hasta completarla.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md) (Nivel 2+).
- Puertas Capa 1: 16 tests de validador (`0.470s`), 11 tests de CLI/motor
  (`1.871s`), 5 tests de Studio (`2.956s`), `rsdd_check.py --spec-dir spec --strict --check-links`
  (`0 error(es), 0 aviso(s)`), `examples/minimal/spec` (`0 error(es), 0 aviso(s)`),
  `init-rsdd.ps1` (`0 error(es)`) y `rsdd conformance` (`RUNTIME-COMPLIANT`).
- Fusión y archivo: `VER-R11` fusionado en `spec/specs/verificacion/spec.md` vía
  `rsdd change archive`; carpeta movida a `spec/archive/006-motor-determinista-deltas-y-manifiesto/`.
