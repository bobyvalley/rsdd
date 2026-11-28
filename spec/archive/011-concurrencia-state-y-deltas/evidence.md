# EVIDENCE — [011-concurrencia-state-y-deltas] Concurrencia multi-PR y sincronización determinista de STATE.md

## 1. Identidad del cambio

- Cambio: `011-concurrencia-state-y-deltas`.
- Nivel declarado: 2.
- Specs afectadas: `artefactos` (`ART-R05`), `verificacion` (`VER-R11`).
- Referencia de spec: deltas en `specs/artefactos/spec.md` y `specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `46162e4`.
- Cabeza revisada: working tree tras `T06` (`011-concurrencia-state-y-deltas`).
- Hash del diff: reproducible mediante `git diff 46162e4`.
- Referencia de spec: `spec/specs/artefactos/spec.md`, `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 19 tests en 2.467s |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 25 tests en 49.496s |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK — 5 tests en 5.283s |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK — 5 tests en 16.780s |
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK — `rsdd 1.1.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v110" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| ART-R05 (`rsdd state sync [--check]`) | `test_sync_state_regenerates_active_table_and_preserves_human_sections` y `test_state_sync_cli_check_and_fix` | `unittest`: ambos `ok`; `STATE.md` del repo sincronizado (`activos: 1, archivados: 11`) |
| VER-R11 (colisiones concurrentes en `rsdd_check.py`) | `test_concurrent_active_changes_added_collision_errors` y `test_concurrent_active_changes_modified_overlap_warns` | `unittest`: ambos `ok` (`ERROR` en `ADDED`, `WARN` en `MODIFIED`) |
| VER-R05 (cierre sin edición previa de `STATE.md`) | `test_archive_change_syncs_state_even_when_pr_never_edited_state` y cierre real de `011` | `unittest`: `ok`; `change archive` deja `state sync --check` en `0` |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `scripts/`, `packs/toolkit/`, `spec/`, `docs/` y raíz.
- Hallazgos:
  - Ninguno bloqueante; 100% retrocompatible con `1.0.0`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Preservar intactas las secciones humanas `## 2`–`## 6` en `sync_state` | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | `scripts/`, `packs/toolkit/`, `artefactos/spec.md`, `verificacion/spec.md`, `docs/` |
| B. Reversibilidad | 1 | 1 | Retrocompatible con `1.0.0` |
| C. Incertidumbre | 0 | 0 | Reglas deterministas claras |
| D. Personas | 2 | 2 | Equipos multi-PR y usuarios de CLI |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/artefactos/spec.md`, `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (011-concurrencia-state-y-deltas).
- Cambio archivado en: `spec/archive/011-concurrencia-state-y-deltas/`.
- Versión / changelog: según corresponda.
