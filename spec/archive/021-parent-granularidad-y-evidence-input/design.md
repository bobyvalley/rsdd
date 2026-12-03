<!-- R-SDD — Diseño 021 — Nivel 2 -->

# DESIGN — 021-parent-granularidad-y-evidence-input

## 1. Enfoque de diseño

- **Jerarquía `parent:`**: `parse_proposal_parent` extrae `Padre:`/`Parent:`/`parent:` ignorando placeholders; `check_changes` valida existencia en `changes/` o `product/epics/`, ausencia en `archive/`, ausencia de auto-referencia y aciclicidad; `close_check` bloquea cerrar padres con hijos activos; `sync_state` ordena y formatea `↳ <hijo> (padre: <padre>)` manteniendo las 6 columnas.
- **Granularidad en `rsdd lint`**: inspecciona únicamente `spec/changes/` activos (>15 tareas → `CHANGE-TOO-MANY-TASKS` `MEDIUM`; >8 requisitos delta o >3 dominios → `CHANGE-OVERSIZED-DELTA` `LOW`).
- **Contrato `evidence-input.v1`**: `validate_evidence_input` valida `schema_version` (`"1.0"` por defecto, admite `"evidence-input.v1"`) y tipos de los bloques antes de construir `evidence.md`.
