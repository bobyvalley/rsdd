# EVIDENCE — [010-estabilizacion-v100] Estabilización Core v1.0.0 y Runtime Conformance

## 1. Identidad del cambio

- Cambio: `010-estabilizacion-v100`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R11`).
- Referencia de spec: delta en `specs/verificacion/spec.md` fusionado en
  `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `2a22205`.
- Cabeza revisada: working tree tras `T07` (`010-estabilizacion-v100`).
- Hash del diff: reproducible mediante `git diff 2a22205`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 17 tests en 1.218s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 22 tests en 16.747s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 7.214s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 22.682s |
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` y `python -m packs.toolkit.cli.rsdd --version` | OK — `rsdd 1.0.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v100" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R11 (empaquetado y `--version`) | `test_version_flag_and_pyproject_zero_dependencies` y CLI directa/módulo | `unittest`: `ok`; `pyproject.toml` con `dependencies = []` y salida `rsdd 1.0.0` |
| VER-R11 (`sha256` real del diff) | `test_build_evidence_computes_real_sha256_diff_hash_in_git_repo` | `unittest`: `ok`; `sha256:<64-hex>` en `evidence.md` y `summary["diff_hash"]` |
| VER-R05 (`log.md` placeholders y `STATE.md`) | `test_merged_log_with_placeholders_warns` y `test_archive_change_appends_event_to_state_last_action` | `unittest`: `ok`; cierre real de `010` registra evento en `STATE.md` |
| VER-R10 (suite `Runtime-Compliant`) | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | 5 tests en verde (ciclo completo + 4 casos negativos) |
| ART-R06 (guías brownfield y migración `1.0.0`) | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | `docs/14-adopcion-brownfield.md` y `docs/15-migracion-v1.md` con `0` enlaces rotos |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas, constitución y `ADR-0003`/`ADR-0004`/`ADR-0010`.
- Alcance: `pyproject.toml`, `scripts/`, `packs/`, `contracts/`, `docs/`, `spec/` y `.github/workflows/rsdd.yml`.
- Hallazgos:
  - Ninguno bloqueante; 100% retrocompatible con `0.6.x`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Empaquetado `pyproject.toml` con `dependencies = []` (`ADR-0004`) | Bajo | `pyproject.toml` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | `pyproject.toml`, `scripts/`, `packs/`, `contracts/`, `docs/`, `spec/`, CI |
| B. Reversibilidad | 2 | 2 | Congelación de contratos `1.0.0` y release MAJOR |
| C. Incertidumbre | 0 | 0 | Validado en 3 cambios reales de Fase 2 |
| D. Personas | 2 | 2 | Adoptantes y runtimes externos |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (010-estabilizacion-v100).
- Cambio archivado en: `spec/archive/010-estabilizacion-v100/`.
- Versión / changelog: según corresponda.
