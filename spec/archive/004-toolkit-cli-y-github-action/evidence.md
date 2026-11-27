# EVIDENCE — [004-toolkit-cli-y-github-action] Toolkit ejecutable (CLI ligera y GitHub Action)

## 1. Identidad del cambio

- Cambio: `004-toolkit-cli-y-github-action`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion` (`VER-R10`).
- Referencia de spec: delta fusionado en `spec/specs/verificacion/spec.md`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-27.

## 2. Candidato congelado

- Base: `697e069`.
- Cabeza revisada: working tree tras `T06` (sin commit ni push por regla de `AGENTS.md`).
- Hash del diff: reproducible mediante `git diff 697e069`.
- Referencia de spec: `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 12 tests en 0.335s |
| Tests unitarios CLI | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK — 5 tests en 0.406s |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Dogfooding `close-check` | `python packs/toolkit/cli/rsdd.py change close-check 004-toolkit-cli-y-github-action --spec-dir spec` | OK — validado antes de archivar |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v040" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| CLI-R01 | `test_classify_levels_and_overrides` | `unittest`: `ok` (niveles 0–3, overrides `B=2`/`E=2` y error en valor inválido) |
| CLI-R02 | `test_init_full_with_delivery_pack_and_clean_check` | `unittest`: `ok` (crea `full + delivery` y pasa `rsdd check`) |
| CLI-R03 | `test_change_new_autonumbering_and_level2_files` | `unittest`: `ok` (autonumeración `001`/`002` y artefactos por nivel) |
| VER-R10 (`close-check` y Action CI) | `test_change_close_check_fails_when_incomplete_and_passes_when_ready` y `.github/workflows/rsdd.yml` | `unittest`: `ok`; `packs/toolkit/action/action.yml` integrado en CI |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `packs/toolkit/`, `spec/`, `.github/workflows/rsdd.yml`, `docs/` y `README.md`.
- Hallazgos:
  - Ninguno bloqueante; cero dependencias externas y delegación directa en `scripts/rsdd_check.py`.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | CLI autocontenida en `packs/toolkit/cli/rsdd.py` delegando en `scripts/rsdd_check.py` | Bajo | `design.md` | Aceptada |
| D02 | Mantener Fase 2 (`Validación en proyecto real`) en `PENDING` al cerrar `v0.4.0` | Bajo | `spec/ROADMAP.md`, `log.md` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Afecta `packs/toolkit/`, CI, `verificacion/spec.md`, `docs/` y `README.md` |
| B. Reversibilidad | 1 | 1 | `packs/toolkit/` es opcional con degradación limpia |
| C. Incertidumbre | 0 | 0 | Alcance definido antes de codificar |
| D. Personas | 1 | 1 | Usuarios y equipos en CI |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-27 (`004-toolkit-cli-y-github-action`).
- Cambio archivado en: `spec/archive/004-toolkit-cli-y-github-action/`.
- Versión / changelog: `VERSION` (`0.4.0`) y `CHANGELOG.md` (`## [0.4.0]`).
