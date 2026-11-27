# LOG — [008-fricciones-fase2-speklay]

Estado final del cambio: MERGED

## Decisiones menores y supuestos durante la ejecución

- 2026-11-27 [T01]: cambio originado directamente por las 4 fricciones reales
  registradas tras migrar Speklay a R-SDD `v0.6.1` (Fase 2).
- 2026-11-27 [T03]: se incluyó higiene en `_clean_modified_block` para descartar
  líneas de continuación de `Motivo del cambio:` multilínea.

## Desviaciones respecto al plan original

- Ninguna.

## Avisos y deuda técnica (DONE_WITH_CONCERNS)

- Fase 2 (*Validación en proyecto real*) pendiente; nuevas features congeladas
  hasta completarla.

## Bloqueos / motivo de abandono (si aplica)

- Ninguno.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md) (Nivel 2+).
- Puertas Capa 1: 16 tests de validador (`1.280s`), 15 tests de CLI/motor
  (`5.090s`), suite de Studio en verde, `rsdd_check.py --spec-dir spec --strict --check-links`
  (`0 error(es), 0 aviso(s)`), `examples/minimal/spec` (`0 error(es), 0 aviso(s)`),
  `init-rsdd.ps1` (`0 error(es)`) y `rsdd conformance` (`RUNTIME-COMPLIANT`).
- Fusión y archivo: `VER-R11` actualizado en `spec/specs/verificacion/spec.md`
  vía `rsdd change archive`; fila en `## 1. Cambios activos` de `spec/STATE.md`
  limpiada automáticamente; carpeta movida a
  `spec/archive/008-fricciones-fase2-speklay/`.
