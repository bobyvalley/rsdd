# EVIDENCE — [014-calidad-semantica-y-revision] Auditoría de calidad de specs/tests y paquete de revisión

## 1. Identidad del cambio

- Cambio: `014-calidad-semantica-y-revision`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R12`).
- Referencia de spec: delta en `specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `e12845b`.
- Cabeza revisada: working tree tras `T06` (`014-calidad-semantica-y-revision`).
- Hash del diff: reproducible mediante `git diff e12845b`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Auditoría estática `lint` | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK — `HIGH=0, MEDIUM=0, LOW=0` |
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 19 tests en 4.682s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 34 tests en 61.189s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 6.783s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 7.628s |
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK — `rsdd 1.4.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v140" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R12 (`rsdd lint` AST y specs) | `test_lint_quality_detects_ambiguous_specs_trivial_scenarios_and_fake_tests` y `test_lint_quality_clean_on_rsdd_repo` | `unittest`: ambos `ok`; `rsdd lint` sobre el repo da `HIGH=0, MEDIUM=0, LOW=0` |
| VER-R12 (`rsdd review check-scope` y `pack`) | `test_check_diff_scope_enforces_allowed_paths_and_read_only_contracts`, `test_build_review_pack_generates_clean_context_and_adversarial_checklist` y `test_lint_and_review_cli_commands` | `unittest`: todos `ok`; bloquea fugas de alcance y compila contexto limpio + 5 preguntas |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `packs/toolkit/`, `spec/`, `docs/`, `docs/en/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; cero dependencias externas (`ADR-0004`) y 100% retrocompatible.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Usar `ast` stdlib para tests `.py` evitando falsos positivos en cadenas | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | `packs/toolkit/`, `verificacion/spec.md`, `docs/`, `docs/en/` |
| B. Reversibilidad | 1 | 1 | Comandos aditivos de solo lectura |
| C. Incertidumbre | 0 | 0 | Reglas deterministas y `ast` stdlib |
| D. Personas | 2 | 2 | Revisores, implementadores y runtimes |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (014-calidad-semantica-y-revision).
- Cambio archivado en: `spec/archive/014-calidad-semantica-y-revision/`.
- Versión / changelog: según corresponda.
