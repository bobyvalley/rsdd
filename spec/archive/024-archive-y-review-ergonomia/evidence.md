<!-- R-SDD · evidence.md · Nivel: 2 · 024-archive-y-review-ergonomia -->

# EVIDENCE — 024-archive-y-review-ergonomia (v1.14.0)

## 1. Identidad del cambio

- Cambio: `024-archive-y-review-ergonomia`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion`.
- Referencia de spec: `spec/changes/024-archive-y-review-ergonomia/specs/verificacion/spec.md`.
- Responsable: Agente Implementador (v1.14.0).
- Fecha de cierre: `2026-12-20`.

## 2. Candidato congelado

- Base: `c0ec5e5` (`main`).
- Cabeza revisada: working tree congelado sobre `c0ec5e5` aprobado en Ronda 2 (`ACCEPT`).
- Hash del diff: `sha256:e956f9a45668ba04633a5082f8524336428e5c450f2def80260db2239aa48a1b (working-tree over c0ec5e5)`.
- Referencia de spec: `spec/changes/024-archive-y-review-ergonomia/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests `scripts/` | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK (`exit=0`, 24/24) |
| Tests `packs/toolkit/cli/` (incl. smoke wheel 1.14.0) | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK (`exit=0`, 67/67) |
| Tests `contracts/conformance/` y `examples/todo-api/` | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v && python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK (`exit=0`, 5/5 + 6/6) |
| Validador R-SDD | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links && python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`, 0 errores, 0 avisos) |
| Lint R-SDD | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`, HIGH=0, MEDIUM=0, LOW=0) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R14 | `test_archive_change_new_domain_with_dom_r01_r02_has_no_placeholders_and_passes_lint_strict`, `test_check_diff_scope_expands_untracked_dirs_and_allows_synced_state`, `test_utf8_paths_prevent_readonly_bypass_and_are_hashed_in_working_tree`, `test_export_and_review_pack_respect_deliberate_level_escalation_and_working_tree_hash`, `test_review_check_scope_cli_strict_state_flag` | OK (5/5 nuevos tests de regresión + 97 existentes = 102/102 OK; smoke wheel 1.14.0 OK) |

## 5. Revisión independiente

- Revisor: Revisor Independiente R-SDD Capa 3 (`subagent:16a9b3c3-f7d9-4299-a204-0df751674efa`, contexto limpio solo lectura — identidad distinta de Responsable, `INV-05`).
- Alcance: `proposal.md`, `design.md`, delta `specs/verificacion/spec.md`, diff completo y puertas Capa 1.
- Hallazgos (Ronda 1 → `REVISE`, todos reparados para Ronda 2):
  - `[H01]` (`HIGH`, `fixed`): `-c core.quotepath=false`, `-z` y `encoding="utf-8"` en `check_diff_scope` y `_compute_working_tree_hash` (elimina bypass `CONTRACT-READONLY` y omisión de untracked en rutas UTF-8/español).
  - `[H02]` (`MEDIUM`, `fixed`): `_is_state_only_sync_change` verifica contra `HEAD:spec/STATE.md` que ninguna sección humana (`## 2`..`## 6`) fue alterada fuera de alcance.
  - `[H03]` (`LOW`, `fixed`): `_scaffold_new_living_spec` usa `change_id`, `Equipo del repositorio` y reemplaza placeholders `[...]` de ejemplo en `## 1`/`## 3`/`## 4`/`## 5`.
  - `[H04]` (`LOW`, `fixed`): `_compute_working_tree_hash` maneja `files=[]`, normaliza rutas, lee untracked por chunks de 64 KiB y añade fallback a `git diff` sin `HEAD`.
- Resultado: aprobado (`ACCEPT` en Ronda 2, `HIGH=0, MEDIUM=0, LOW=0`; `[H01]`–`[H04]` `FIXED`).

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener `templates/spec-viva.md` intacta y limpiar placeholders en `_scaffold_new_living_spec` dentro de `archive_change` para no afectar a usuarios que copian la plantilla manualmente | Bajo | `design.md` §1 | Aceptada |
| D02 | Permitir `STATE.md` en `check_diff_scope` solo si `sync_state(check_only=True)["in_sync"]` es `True` y no está en `read_only_contracts` | Bajo | `design.md` §2 | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | Solo dominio `verificacion` y motor Toolkit CLI |
| B. Reversibilidad | 0 | 0 | Código Python 100 % reversible |
| C. Incertidumbre | 0 | 0 | 4 bugs reproducidos y cubiertos con 5 tests de regresión |
| D. Personas | 2 | 2 | Release público `v1.14.0` de `rsdd-cli` |
| E. Exposición | 1 | 1 | Seguridad de alcance UTF-8 (`[H01]`) y protección de `STATE.md` (`[H02]`) cerradas |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`[VER-R14]`).
- `STATE.md` actualizado: Sí (`rsdd state sync --check`).
- Cambio archivado en: `spec/archive/024-archive-y-review-ergonomia`.
- Versión / changelog: `1.14.0`.
