<!-- R-SDD — Log 020 — Nivel 2 -->

# LOG — 020-secretos-lint-y-alerta-wip

Estado final del cambio: MERGED

## Decisiones menores y supuestos

- 2026-12-02 [T01–T02]: `SECRET_LEAK_RE` omite el valor detectado en `detail` para evitar fugas en logs de CI, y `--max-wip` toma valor `3` por defecto manteniendo compatibilidad con `1.x`.

## Desviaciones y incidencias

- Ninguna.

## Evidencia de cierre

- Expediente: [`evidence.md`](evidence.md).
- Fusión y archivo: completado el 2026-12-02 vía `rsdd change archive` en `spec/archive/020-secretos-lint-y-alerta-wip/`.
