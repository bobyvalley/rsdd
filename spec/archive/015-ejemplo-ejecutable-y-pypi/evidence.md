# EVIDENCE — [015-ejemplo-ejecutable-y-pypi] Ejemplo ejecutable completo y publicación en PyPI

## 1. Identidad del cambio

- Cambio: `015-ejemplo-ejecutable-y-pypi`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R10`).
- Referencia de spec: delta en `specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `1a3250a`.
- Cabeza revisada: working tree tras `T06` (`015-ejemplo-ejecutable-y-pypi`).
- Hash del diff: reproducible mediante `git diff 1a3250a`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 19 tests en 4.933s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 35 tests en 43.429s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 4.719s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 7.614s |
| Tests ejemplo ejecutable | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK — 6 tests en 0.002s |
| Auditoría estática `lint` | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK — `HIGH=0, MEDIUM=0, LOW=0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo ejecutable | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v150" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R10 (`examples/todo-api/` ejecutable y conforme) | `test_todo_api_example_is_runtime_compliant_and_lint_clean` y suite `examples/todo-api/tests` | `unittest`: 6 tests + CLI checks todos en `0` (`RUNTIME-COMPLIANT` y `lint --strict` limpio) |
| VER-R10 (PyPI OIDC sin secretos) | `test_version_flag_and_pyproject_zero_dependencies` y `.github/workflows/publish-pypi.yml` | `unittest`: `ok`; `dependencies = []`, `id-token: write` sin tokens estáticos |
| ART-R06 (`docs/16-publicacion-pypi.md` y READMEs) | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | `0 error(es), 0 aviso(s)` en todos los enlaces |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `examples/todo-api/`, `pyproject.toml`, `.github/workflows/`, `docs/`, `spec/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; cero dependencias externas (`ADR-0004`) y cero secretos estáticos.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Publicación en PyPI mediante Trusted Publishing OIDC sin tokens | Bajo | `.github/workflows/publish-pypi.yml` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | `examples/todo-api/`, `pyproject.toml`, `.github/workflows/`, `docs/`, `spec/` |
| B. Reversibilidad | 1 | 1 | Aditivo y retrocompatible |
| C. Incertidumbre | 0 | 0 | Estándar OIDC y stdlib |
| D. Personas | 2 | 2 | Adoptantes externos y usuarios `pipx` |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (015-ejemplo-ejecutable-y-pypi).
- Cambio archivado en: `spec/archive/015-ejemplo-ejecutable-y-pypi/`.
- Versión / changelog: según corresponda.
