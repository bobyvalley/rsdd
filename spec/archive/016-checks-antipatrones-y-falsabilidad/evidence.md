<!-- R-SDD — Evidencia 016 — Nivel 2 -->

# EVIDENCE — [016-checks-antipatrones-y-falsabilidad] Checks deterministas de antipatrones y regla de falsabilidad

## 1. Identidad del cambio

- Cambio: `016-checks-antipatrones-y-falsabilidad`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R08`, `VER-R12`).
- Referencia de spec: `spec/changes/016-checks-antipatrones-y-falsabilidad/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-30.

## 2. Candidato congelado

- Base: `2b0a402` (`v1.5.1`).
- Cabeza revisada: `HEAD` tras `T01`–`T05`.
- Hash del diff: `git diff 2b0a402` (verificado en cierre).
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK (`exit=0`) — `rsdd 1.6.0` |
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
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v160" -Profile full -Force` + `rsdd_check.py` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R08 (puertas ejecutables y separación `INV-05`) | `test_evidence_rejects_gate_without_command_or_failed_when_merged`, `test_evidence_rejects_self_review_same_owner_and_reviewer`, `test_build_evidence_rejects_self_review_and_formats_exit_code` | `unittest`: todos `ok` (`exit=0`) |
| VER-R12 (`SPEC-DRIFT-DURING-BUILD` y 6 preguntas en `review pack`) | `test_check_diff_scope_detects_spec_drift_during_build`, `test_build_review_pack_generates_clean_context_and_adversarial_checklist`, `test_lint_and_review_cli_commands` | `unittest`: todos `ok` (`exit=0`) |

## 5. Revisión independiente

- Revisor: auditoría independiente de contexto limpio contra `spec/specs/verificacion/spec.md`, deltas, `CONSTITUTION.md` y `contracts/change-manifest.v1.md`.
- Alcance: `scripts/rsdd_check.py`, `packs/toolkit/cli/`, `docs/`, `templates/`, `contracts/`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README*.md`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener `schema_version: "1.3"` en `Esquema C` añadiendo `implementer` y `exit_code` como campos opcionales | Bajo | `contracts/change-manifest.v1.md` | Aceptada |
| D02 | Exigir comando y resultado ejecutable en puertas solo cuando `check_pending=True` para preservar compatibilidad con `001-evidencia-ejecutable` | Bajo | `scripts/rsdd_check.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 1 | 1 | Validador, CLI, docs, plantilla y contrato |
| B. Reversibilidad | 1 | 1 | Cambios aditivos y retrocompatibles |
| C. Incertidumbre | 1 | 1 | Validado contra los 15 archivos históricos |
| D. Personas | 1 | 1 | Usuarios y runtimes externos |
| E. Exposición | 1 | 1 | Sin secretos ni PII |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-30 (016-checks-antipatrones-y-falsabilidad).
- Cambio archivado en: `spec/archive/016-checks-antipatrones-y-falsabilidad/`.
- Versión / changelog: según corresponda.
