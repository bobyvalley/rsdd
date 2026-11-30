<!-- R-SDD — Log 018 — Nivel 2 -->

# LOG — 018-ratchet-detect-y-diff-hash

Estado final del cambio: MERGED

## Decisiones menores y supuestos

- 2026-11-30 [T01–T03]: Las huellas de `rsdd lint --baseline` omiten el número de línea (`code|file|detail`) y se comparan por multiplicidad (`Counter`) para tolerar refactors de líneas sin ocultar duplicaciones; `rsdd detect` opera en solo lectura sin ejecutar binarios externos ni red.

## Desviaciones y incidencias

- Ninguna.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md).
- Fusión y archivo: completado el 2026-11-30 vía `rsdd change archive` en `spec/archive/018-ratchet-detect-y-diff-hash/`.
