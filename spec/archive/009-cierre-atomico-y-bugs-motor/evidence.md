# EVIDENCE — [009-cierre-atomico-y-bugs-motor] Cierre atómico y corrección de bugs del motor

## 1. Identidad del cambio

- Cambio: `009-cierre-atomico-y-bugs-motor`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`).
- Referencia de spec: delta en `specs/verificacion/spec.md` fusionado en
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `f605477`.
- Cabeza revisada: working tree tras `T05` (`009-cierre-atomico-y-bugs-motor`).
- Hash del diff: reproducible mediante `git diff f605477`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 16 tests en 1.085s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 19 tests en 4.638s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 3.279s |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v063" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (dominio nuevo sin spec viva) | `test_archive_change_creates_new_domain_living_spec_from_template` | `unittest`: `ok` (`billing/spec.md` creado desde `templates/spec-viva.md` y `conformance` = `0`) |
| VER-R11 (placeholders en `constitution_gates`) | `test_export_filters_placeholder_constitution_gates` | `unittest`: `ok` (`[comando, ej. npm test]` excluido) |
| VER-R11 (`tasks` en `results.json` + `--json`/`--json-out`) | `test_evidence_build_updates_tasks_and_emits_structured_json` | `unittest`: `ok` (`Esquema C` `1.3`, `tasks_updated: ["T01", "T02"]`) |
| VER-R05 (cierre atómico de `log.md`, `evidence.md` y `tasks.md`) | `test_archive_change_atomically_seals_log_evidence_and_tasks_checklist` y cierre real de `009` | `unittest`: `ok`; cierre real sella atómicamente `MERGED`, `## 8. Unificación`, checklist y `STATE.md` |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `contracts/`, `packs/toolkit/cli/`, `spec/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; 100% retrocompatible con `Esquema A` (`1.2`) y `build_evidence()`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Contrato `1.3.0` 100% retrocompatible | Bajo | `contracts/change-manifest.v1.md` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | `contracts/`, `packs/toolkit/cli/`, `verificacion/spec.md` |
| B. Reversibilidad | 2 | 2 | Extensión de contrato público |
| C. Incertidumbre | 0 | 0 | Bugs reales concretos |
| D. Personas | 1 | 1 | Usuarios de CLI y runtimes |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-27 (009-cierre-atomico-y-bugs-motor).
- Cambio archivado en: `spec/archive/009-cierre-atomico-y-bugs-motor/`.
- Versión / changelog: según corresponda.
