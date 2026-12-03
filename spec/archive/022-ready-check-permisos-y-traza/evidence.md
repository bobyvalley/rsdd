# EVIDENCE — [022-ready-check-permisos-y-traza]

## 1. Identidad del cambio

- Cambio: `022-ready-check-permisos-y-traza`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion`, `agentes`.
- Referencia de spec: deltas en `spec/changes/022-ready-check-permisos-y-traza/specs/`.
- Responsable: agente-implementador.
- Fecha de cierre: 2026-12-04.

## 2. Candidato congelado

- Base: `e709559`.
- Cabeza revisada: `HEAD` (pre-cierre `v1.12.0`).
- Referencia de spec: `spec/specs/` sincronizada con `022-ready-check-permisos-y-traza`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Validador estricta + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK (exit=0) |
| Ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (exit=0) |
| Ejemplo todo-api | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --strict --check-links` | OK (exit=0) |
| Tests validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 23 tests (exit=0) |
| Tests CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 55 tests (exit=0) |
| Tests Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests (exit=0) |
| Tests Conformance | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests (exit=0) |
| Tests todo-api | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK — 6 tests (exit=0) |
| Lint estricto | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root . --strict` | OK — HIGH=0, MEDIUM=0, LOW=0 (exit=0) |
| Inicializador Windows | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check" -Profile full -Force` | OK (exit=0) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (puerta `rsdd change ready-check`) | `test_ready_check_fails_on_incomplete_proposal_uncovered_delta_or_high_lint`, `test_ready_check_detects_added_collision_and_invalid_parent`, `test_change_ready_check_cli_text_and_json` | OK en `test_rsdd_engine.py`, `test_rsdd_cli.py` y ejecución real sobre `022-ready-check-permisos-y-traza` |
| VER-R11 (permisos declarativos en `change export`) | `test_export_permissions_defaults_valid_and_invalid_network` | OK en `test_rsdd_engine.py` |
| VER-R11 (`execution_trace` en `evidence-input.v1`) | `test_evidence_build_execution_trace_valid_invalid_and_conformance` | OK en `test_rsdd_engine.py` |
| AGT-R04 (mínimo privilegio declarativo y computar vs. predecir) | Revisión de `templates/proposal.md`, `contracts/change-manifest.v1.md`, `docs/06-agentes.md`, `rsdd-implement/SKILL.md` | OK — coherente en spec, contrato, plantillas, skills y docs |

## 5. Revisión independiente

- Revisor: Roberto Lavalle.
- Alcance: spec, deltas, constitución, contratos, tests y docs de `022-ready-check-permisos-y-traza`.
- Hallazgos:
  - Ningún hallazgo bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Exportar `"permissions"` como clave top-level en `change-manifest.v1` sin alterar `scope` ni `schema_version` (`1.2`) | bajo | `design.md` | aceptada |
| D02 | Emitir `## 9. Traza de ejecución` al final de `evidence.md` solo si `execution_trace` tiene elementos | bajo | `design.md` | aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 2 | 2 | Cambios acotados a CLI, plantilla, contratos, skills y docs |
| B. Reversibilidad | 1 | 1 | Aditivo y 100 % retrocompatible |
| C. Incertidumbre | 0 | 0 | Especificado en `plan-v1.12.0.md` |
| D. Personas | 1 | 1 | Usuarios CLI y runtimes conformes |
| E. Exposición | 1 | 1 | Contrato `change-manifest.v1` y puerta `ready-check` |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/agentes/spec.md`, `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-12-04 (022-ready-check-permisos-y-traza).
- Cambio archivado en: `spec/archive/022-ready-check-permisos-y-traza/`.
- Versión / changelog: según corresponda.
## 9. Traza de ejecución

| Tarea | Comando | Exit | Resumen |
|---|---|---:|---|
| T01–T04 | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | 0 | 55 tests OK |
| T06 | `python packs/toolkit/cli/rsdd.py change ready-check 022-ready-check-permisos-y-traza --spec-dir spec --json` | 0 | ready: true |
