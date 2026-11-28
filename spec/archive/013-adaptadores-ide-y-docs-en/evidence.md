# EVIDENCE — [013-adaptadores-ide-y-docs-en] Adaptadores ligeros para IDEs/agentes y documentación en inglés

## 1. Identidad del cambio

- Cambio: `013-adaptadores-ide-y-docs-en`.
- Nivel declarado: 2.
- Specs afectadas: `agentes` (`AGT-R08`).
- Referencia de spec: delta en `specs/agentes/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `90a4e09`.
- Cabeza revisada: working tree tras `T06` (`013-adaptadores-ide-y-docs-en`).
- Hash del diff: reproducible mediante `git diff 90a4e09`.
- Referencia de spec: `spec/specs/agentes/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 19 tests en 2.461s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 29 tests en 39.642s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 4.435s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 6.510s |
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK — `rsdd 1.3.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v130" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| AGT-R08 (`rsdd init --adapter`) | `test_init_with_ide_adapters_and_no_overwrite_without_force` | `unittest`: `ok`; instala `claude`, `cursor`, `copilot`, `antigravity` y respeta archivos sin `--force` |
| ART-R06 (`docs/en/05` y `06`) | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | `0 error(es), 0 aviso(s)` en todos los enlaces relativos |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `packs/toolkit/`, `docs/en/`, `spec/`, `pyproject.toml` y raíz.
- Hallazgos:
  - Ninguno bloqueante; degradación limpia (`AGT-NF02`) y 100% retrocompatible.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Adaptadores ligeros sin duplicar normativa de `/spec` (`AGT-NF02`) | Bajo | `packs/toolkit/adapters/` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | `packs/toolkit/adapters/`, `rsdd.py`, `docs/en/`, `agentes/spec.md`, `pyproject.toml` |
| B. Reversibilidad | 1 | 1 | Retrocompatible con `1.0.0`–`1.2.0` |
| C. Incertidumbre | 0 | 0 | Formatos estándar conocidos |
| D. Personas | 2 | 2 | Usuarios de múltiples IDEs y comunidad internacional |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/agentes/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (013-adaptadores-ide-y-docs-en).
- Cambio archivado en: `spec/archive/013-adaptadores-ide-y-docs-en/`.
- Versión / changelog: según corresponda.
