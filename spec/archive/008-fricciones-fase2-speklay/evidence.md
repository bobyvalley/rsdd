# EVIDENCE — [008-fricciones-fase2-speklay] Correcciones de fricciones reales de Fase 2

## 1. Identidad del cambio

- Cambio: `008-fricciones-fase2-speklay`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`).
- Referencia de spec: delta en `specs/verificacion/spec.md` fusionado en
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `85f47ad`.
- Cabeza revisada: working tree tras `T05` (`008-fricciones-fase2-speklay`).
- Hash del diff: reproducible mediante `git diff 85f47ad`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 16 tests en 1.280s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 15 tests en 5.090s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v062" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (`scope` multilínea, `acceptance_criteria`, `out_of_scope`) | `test_export_multiline_scope_acceptance_criteria_and_out_of_scope` y `rsdd.py change export 008-fricciones-fase2-speklay` | `unittest`: `ok`; CLI devuelve `schema_version: "1.2"`, 7 rutas multilínea, `acceptance_criteria` y `out_of_scope` |
| VER-R05 (limpieza tabla `STATE.md` en `change archive`) | `test_archive_change_cleans_active_changes_table_in_state` y cierre real de `008` | `unittest`: `ok` (casos A y B); `STATE.md` restaurado a `\| — \| — \| — \| — \| — \| Ninguno \|` |
| VER-R10 (precondición commit base en `runtime-conformance.md`) | Revisión de `contracts/runtime-conformance.md` (`0.4`) y `rsdd_check.py --check-links` | Invariante 6 presente en §3 y enlaces válidos (`0 error(es)`) |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `contracts/`, `packs/toolkit/cli/`, `spec/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; 100% retrocompatible con `change-manifest.v1` `1.0` y `1.1`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Extensión aditiva `1.2.0` 100% retrocompatible | Bajo | `contracts/change-manifest.v1.md` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | `contracts/`, `rsdd_engine.py`, `verificacion/spec.md` |
| B. Reversibilidad | 2 | 2 | Extensión de contratos públicos |
| C. Incertidumbre | 0 | 0 | Fricciones reales concretas |
| D. Personas | 1 | 1 | Usuarios de CLI y runtimes |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md` (`VER-R11`).
- `STATE.md` actualizado: 2026-11-27 (`008-fricciones-fase2-speklay`).
- Cambio archivado en: `spec/archive/008-fricciones-fase2-speklay/`.
- Versión / changelog: `VERSION` (`0.6.2`) y `CHANGELOG.md` (`## [0.6.2]`).
