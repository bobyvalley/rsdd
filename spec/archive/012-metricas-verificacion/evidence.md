# EVIDENCE — [012-metricas-verificacion] Métricas ejecutables de verificación (VER-R07)

## 1. Identidad del cambio

- Cambio: `012-metricas-verificacion`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R07`).
- Referencia de spec: delta en `specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `5ff1a84`.
- Cabeza revisada: working tree tras `T06` (`012-metricas-verificacion`).
- Hash del diff: reproducible mediante `git diff 5ff1a84`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 19 tests en 3.731s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 28 tests en 34.874s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 3.834s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 5.770s |
| CLI `rsdd metrics` y `--version` | `python packs/toolkit/cli/rsdd.py metrics --spec-dir spec` y `--version` | OK — `rsdd 1.2.0` y 0 alertas |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v120" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R07 (`rsdd metrics [--json] [--out]`) | `test_compute_metrics_on_repo_spec`, `test_compute_metrics_detects_rescaling_oversized_and_findings` y `test_metrics_cli_markdown_json_and_out_file` | `unittest`: todos `ok`; sobre `/spec` reporta 4 dominios, 37 requisitos, 95 tareas (0 sin verif.), 22 deltas (0 sin matriz) y 0 alertas |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `packs/toolkit/cli/`, `spec/`, `docs/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; operación de solo lectura y 100% retrocompatible.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Operación `rsdd metrics` estrictamente de solo lectura sobre `/spec` | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | `packs/toolkit/cli/`, `verificacion/spec.md`, `docs/05-verificacion.md` |
| B. Reversibilidad | 1 | 1 | Comando aditivo de solo lectura |
| C. Incertidumbre | 0 | 0 | Métricas definidas en `VER-R07` |
| D. Personas | 1 | 1 | Equipos y revisores |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (012-metricas-verificacion).
- Cambio archivado en: `spec/archive/012-metricas-verificacion/`.
- Versión / changelog: según corresponda.
