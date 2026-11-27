# EVIDENCE — [007-alcance-y-objetivo-en-manifiesto] Alcance y objetivo en manifiesto ejecutable

## 1. Identidad del cambio

- Cambio: `007-alcance-y-objetivo-en-manifiesto`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`).
- Referencia de spec: delta en `specs/verificacion/spec.md` fusionado en
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `c5ced5a`.
- Cabeza revisada: working tree tras `T05` (`007-alcance-y-objetivo-en-manifiesto`).
- Hash del diff: reproducible mediante `git diff c5ced5a`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 16 tests en 0.834s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 12 tests en 2.330s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests OK |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v061" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (`objective` y `scope`) | `test_export_includes_objective_and_scope_fields` y `rsdd.py change export 007-alcance-y-objetivo-en-manifiesto` | `unittest`: `ok`; CLI devuelve `schema_version: "1.1"`, `objective` y `scope` |
| ENG-R04 (retrocompatibilidad) | `test_export_includes_objective_and_scope_fields` y `test_export_change_manifest_topological_order_and_scenarios` | `unittest`: ambos `ok` (`allowed_paths: []`, `read_only_contracts: []`) |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `templates/`, `contracts/`, `packs/toolkit/cli/`, `spec/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; 100% retrocompatible con `change-manifest.v1` `1.0`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Campos opcionales en `proposal.md` para 100% retrocompatibilidad | Bajo | `contracts/change-manifest.v1.md` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | `templates/`, `contracts/`, `rsdd_engine.py`, `verificacion/spec.md` |
| B. Reversibilidad | 2 | 2 | Extensión de contrato público `change-manifest.v1.md` |
| C. Incertidumbre | 0 | 0 | Hallazgo real concreto |
| D. Personas | 1 | 1 | Usuarios de CLI y runtimes |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`VER-R11`).
- `STATE.md` actualizado: 2026-11-27 (`007-alcance-y-objetivo-en-manifiesto`).
- Cambio archivado en: `spec/archive/007-alcance-y-objetivo-en-manifiesto/`.
- Versión / changelog: `VERSION` (`0.6.1`) y `CHANGELOG.md` (`## [0.6.1]`).
