<!-- R-SDD — Evidencia 020 — Nivel 2 -->

# EVIDENCE — [020-secretos-lint-y-alerta-wip] Escaneo de secretos en rsdd lint y alerta WIP en rsdd metrics

## 1. Identidad del cambio

- Cambio: `020-secretos-lint-y-alerta-wip`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R07`, `VER-R12`).
- Referencia de spec: `spec/changes/020-secretos-lint-y-alerta-wip/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-12-02.

## 2. Candidato congelado

- Base: `4c2b78d` (`v1.9.0`).
- Cabeza revisada: `HEAD` tras `T01`–`T04`.
- Hash del diff: `git diff 4c2b78d` (verificado en cierre).
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK (`exit=0`) — `rsdd 1.10.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo ejecutable | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Sincronización `STATE.md` | `python packs/toolkit/cli/rsdd.py state sync --spec-dir spec --check` | OK (`exit=0`) |
| Auditoría estática `lint` | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`) — `HIGH=0, MEDIUM=0, LOW=0` |
| Métricas `rsdd metrics` | `python packs/toolkit/cli/rsdd.py metrics --spec-dir spec` | OK (`exit=0`) |
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK (`exit=0`) |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK (`exit=0`) |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK (`exit=0`) |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK (`exit=0`) |
| Tests ejemplo ejecutable | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK (`exit=0`) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v1100" -Profile full -Force` + `rsdd_check.py` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R07 (`rsdd metrics --max-wip`) | `test_compute_metrics_alerts_when_active_changes_exceed_wip_limit`, `test_metrics_cli_max_wip_option` | `unittest`: ambos `ok` (`exit=0`) |
| VER-R12 (`SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` en `rsdd lint`) | `test_lint_quality_detects_secret_leaks_without_echoing_value`, `test_lint_quality_clean_on_rsdd_repo` | `unittest`: ambos `ok` (`exit=0`) |

## 5. Revisión independiente

- Revisor: auditoría independiente de contexto limpio contra `spec/specs/verificacion/spec.md`, delta y `CONSTITUTION.md`.
- Alcance: `packs/toolkit/cli/`, `packs/toolkit/README.md`, `docs/`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README*.md`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Reportar mensaje genérico sin el valor del secreto en `SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` (`INV-04`) | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 1 | 1 | `packs/toolkit/cli/`, `docs/` y `README*.md` |
| B. Reversibilidad | 1 | 1 | Regla aditiva y flag opcional |
| C. Incertidumbre | 1 | 1 | Cero falsos positivos en el repo |
| D. Personas | 1 | 1 | Higiene WIP y seguridad |
| E. Exposición | 1 | 1 | Detección determinista de credenciales (`INV-04`) |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-12-02 (020-secretos-lint-y-alerta-wip).
- Cambio archivado en: `spec/archive/020-secretos-lint-y-alerta-wip/`.
- Versión / changelog: según corresponda.
