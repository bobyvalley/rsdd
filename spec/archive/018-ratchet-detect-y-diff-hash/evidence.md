<!-- R-SDD — Evidencia 018 — Nivel 2 -->

# EVIDENCE — [018-ratchet-detect-y-diff-hash] Trinquete brownfield, detección de stack y verificación de diff hash

## 1. Identidad del cambio

- Cambio: `018-ratchet-detect-y-diff-hash`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`, `VER-R12`).
- Referencia de spec: `spec/changes/018-ratchet-detect-y-diff-hash/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-30.

## 2. Candidato congelado

- Base: `6d5d68b` (`v1.7.0`).
- Cabeza revisada: `HEAD` tras `T01`–`T05`.
- Hash del diff: `git diff 6d5d68b` (verificado en cierre).
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK (`exit=0`) — `rsdd 1.8.0` |
| CLI `detect` | `python packs/toolkit/cli/rsdd.py detect --root .` | OK (`exit=0`) |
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
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v180" -Profile full -Force` + `rsdd_check.py` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (`conformance --verify-diff-hash`) | `test_conformance_verify_diff_hash_passes_on_matching_commit_and_fails_on_tampered_hash` | `unittest`: `ok` (`exit=0`) |
| VER-R12 (`lint --baseline`/`--update-baseline` y `rsdd detect`) | `test_lint_baseline_ratchet_allows_inherited_blocks_new_and_refuses_upward_update`, `test_detect_stack_identifies_python_node_java_and_ci`, `test_detect_cli_and_lint_baseline_exit_codes` | `unittest`: todos `ok` (`exit=0`) |

## 5. Revisión independiente

- Revisor: auditoría independiente de contexto limpio contra `spec/specs/verificacion/spec.md`, deltas y `CONSTITUTION.md`.
- Alcance: `packs/toolkit/cli/`, `packs/toolkit/skills/rsdd-bootstrap/`, `docs/`, `.gitignore`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README*.md`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Huellas de trinquete `code\|file\|detail` sin número de línea comparadas por multiplicidad (`Counter`) | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |
| D02 | `rsdd detect` opera en solo lectura sin ejecutar binarios externos ni red | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 1 | 1 | `packs/toolkit/`, `docs/`, `.gitignore` y `README*.md` |
| B. Reversibilidad | 1 | 1 | Flags y subcomando aditivos retrocompatibles |
| C. Incertidumbre | 1 | 1 | Validado con Git real y `unittest` |
| D. Personas | 1 | 1 | Adoptantes *brownfield* y CI |
| E. Exposición | 1 | 1 | Integridad criptográfica de evidencias |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-30 (018-ratchet-detect-y-diff-hash).
- Cambio archivado en: `spec/archive/018-ratchet-detect-y-diff-hash/`.
- Versión / changelog: según corresponda.
