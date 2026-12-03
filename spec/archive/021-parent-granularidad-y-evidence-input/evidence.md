<!-- R-SDD — Evidencia 021 — Nivel 2 -->

# EVIDENCE — [021-parent-granularidad-y-evidence-input] Encadenamiento parent:, lint de granularidad y contrato evidence-input.v1

## 1. Identidad del cambio

- Cambio: `021-parent-granularidad-y-evidence-input`.
- Nivel declarado: 2.
- Specs afectadas: `artefactos` (`ART-R05`), `verificacion` (`VER-R11`, `VER-R12`).
- Referencia de spec: `spec/changes/021-parent-granularidad-y-evidence-input/specs/`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-12-03.

## 2. Candidato congelado

- Base: `4e1d83d` (`v1.10.0`).
- Cabeza revisada: `HEAD` tras `T01`–`T05`.
- Hash del diff: `git diff 4e1d83d` (verificado en cierre).
- Referencia de spec: `spec/specs/artefactos/spec.md` y `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK (`exit=0`) — `rsdd 1.11.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo ejecutable | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Sincronización `STATE.md` | `python packs/toolkit/cli/rsdd.py state sync --spec-dir spec --check` | OK (`exit=0`) |
| Auditoría estática `lint` | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`) — `HIGH=0, MEDIUM=0, LOW=0` |
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK (`exit=0`) |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK (`exit=0`) |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK (`exit=0`) |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK (`exit=0`) |
| Tests ejemplo ejecutable | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK (`exit=0`) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v1110" -Profile full -Force` + `rsdd_check.py` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| ART-R05 (`parent:` en `STATE.md`, `change new --parent`, `change export`) | `test_parent_export_state_sync_grouping_and_close_check_blocks_parent_with_active_child`, `test_change_new_with_parent_option_writes_padre_field` | `unittest`: ambos `ok` (`exit=0`) |
| VER-R11 (validación `parent:` y contrato `evidence-input.v1`) | `test_parent_valid_active_change_and_epic_passes`, `test_parent_missing_archived_self_or_cycle_errors`, `test_build_evidence_validates_evidence_input_schema_version_and_types` | `unittest`: todos `ok` (`exit=0`) |
| VER-R12 (lint de granularidad `CHANGE-TOO-MANY-TASKS` / `CHANGE-OVERSIZED-DELTA`) | `test_lint_quality_warns_on_oversized_tasks_and_delta_granularity` | `unittest`: `ok` (`exit=0`) |

## 5. Revisión independiente

- Revisor: auditoría independiente de contexto limpio contra `spec/specs/artefactos/spec.md`, `spec/specs/verificacion/spec.md`, deltas y `CONSTITUTION.md`.
- Alcance: `scripts/rsdd_check.py`, `packs/toolkit/cli/`, `templates/proposal.md`, `contracts/change-manifest.v1.md`, `docs/`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README*.md`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener 6 columnas en `STATE.md` agrupando hijos como `↳ <hijo> (padre: <padre>)` | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |
| D02 | `validate_evidence_input` asume `schema_version: "1.0"` si se omite por retrocompatibilidad `1.x` | Bajo | `contracts/change-manifest.v1.md` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 1 | 1 | Validador, CLI/motor, plantilla, contrato y docs |
| B. Reversibilidad | 1 | 1 | Aditivo y retrocompatible con `1.x` |
| C. Incertidumbre | 1 | 1 | Validación de ciclos y contrato Esquema B |
| D. Personas | 1 | 1 | Soporte a equipos y orquestadores externos |
| E. Exposición | 1 | 1 | Integridad de jerarquía y entrada de evidencia |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/artefactos/spec.md`, `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-12-03 (021-parent-granularidad-y-evidence-input).
- Cambio archivado en: `spec/archive/021-parent-granularidad-y-evidence-input/`.
- Versión / changelog: según corresponda.
