# EVIDENCE — [006-motor-determinista-deltas-y-manifiesto] Motor determinista de deltas, manifiesto ejecutable y conformidad

## 1. Identidad del cambio

- Cambio: `006-motor-determinista-deltas-y-manifiesto`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`).
- Referencia de spec: delta en `specs/verificacion/spec.md` fusionado en
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `e492bf5`.
- Cabeza revisada: working tree tras `T08` y correcciones de `section()` y `_field()`.
- Hash del diff: reproducible mediante `git diff e492bf5`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 16 tests en 0.470s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 11 tests en 1.871s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 2.956s |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v060" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (deltas y ciclos) | `test_delta_added_duplicate_in_living_spec_errors`, `test_delta_modified_or_removed_missing_in_living_spec_errors`, `test_tasks_dependency_cycle_errors`, `test_tasks_missing_dependency_errors` | `unittest`: los 4 tests `ok` |
| ENG-R01 (`export` y `archive`) | `test_export_change_manifest_topological_order_and_scenarios`, `test_archive_change_dry_run_does_not_modify_files`, `test_archive_change_merges_added_modified_removed_and_updates_state` | `unittest`: los 3 tests `ok` |
| ENG-R02 (`evidence build`) | `test_evidence_build_generates_valid_evidence` y `test_evidence_build_detects_mandatory_rescaling` | `unittest`: ambos `ok` (código `2` en reescalado) |
| ENG-R03 (`conformance`) | `test_conformance_passes_archived_and_fails_non_compliant` y `rsdd.py conformance` tras archivar | `unittest`: `ok`; `rsdd conformance`: `RUNTIME-COMPLIANT` |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `scripts/`, `packs/toolkit/cli/`, `contracts/`, `spec/`, `docs/` y `README.md`.
- Hallazgos:
  - H01 (HIGH, `VER-R11`): `section()` truncaba secciones `##` ante subsecciones `###`. Disposición: `fixed` (`^##(?!#)`).
  - H02 (MEDIUM, `ENG-R01`): `_field()` en `rsdd_engine.py` no admitía sangría en `tasks.md`. Disposición: `fixed` (`^\s*`).
- Resultado: aprobado tras corregir H01 y H02.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Manifiesto JSON compilado de solo lectura desde Markdown | Bajo | `ADR-0009`, `contracts/change-manifest.v1.md` | Aceptada |
| D02 | Colisiones de deltas validados solo en `spec/changes/` | Bajo | `design.md`, `rsdd_check.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Toca `rsdd_check.py`, `rsdd_engine.py`, `rsdd.py`, `contracts/`, `spec/`, `docs/` |
| B. Reversibilidad | 2 | 2 | Contrato público `contracts/change-manifest.v1.md` |
| C. Incertidumbre | 0 | 0 | Alcance definido antes de codificar |
| D. Personas | 2 | 2 | Usuarios de CLI y runtimes externos |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`VER-R11`).
- `STATE.md` actualizado: 2026-11-27 (`006-motor-determinista-deltas-y-manifiesto`).
- Cambio archivado en: `spec/archive/006-motor-determinista-deltas-y-manifiesto/`.
- Versión / changelog: `VERSION` (`0.6.0`) y `CHANGELOG.md` (`## [0.6.0]`).
