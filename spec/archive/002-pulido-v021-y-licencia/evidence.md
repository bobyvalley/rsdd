# EVIDENCE — [002-pulido-v021-y-licencia] Pulido v0.2.1 y licencia MIT

## 1. Identidad del cambio

- Cambio: `002-pulido-v021-y-licencia`.
- Nivel declarado: 2.
- Specs afectadas: `artefactos`, `verificacion`.
- Referencia de spec: deltas en `specs/artefactos/spec.md` y
  `specs/verificacion/spec.md` fusionados en `spec/specs/`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-26.

## 2. Candidato congelado

- Base: `666562a`.
- Cabeza revisada: working tree tras `T06` (sin commit ni push por regla de `AGENTS.md`).
- Hash del diff: reproducible mediante `git diff 666562a`.
- Referencia de spec: `spec/specs/artefactos/spec.md` y
  `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK — 9 tests en 0.890s |
| Validador spec normativa | `python scripts/rsdd_check.py --spec-dir spec --strict` | OK — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK — 0 error(es), 0 aviso(s) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v021" -Profile full -Force` + `rsdd_check.py` | OK — 0 error(es), 1 aviso esperado (sin specs vivas) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| ART-R09 | `test_level2_draft_without_evidence_warns_not_errors` y `test_level2_approved_without_evidence_errors` | `unittest`: ambos `ok` |
| ART-R10 | `test_living_spec_missing_sync_date_errors` y `test_state_missing_sync_errors` | `unittest`: ambos `ok` |
| VER-R08 | `test_evidence_with_empty_acceptance_matrix_errors` y `test_evidence_valid_passes` | `unittest`: ambos `ok`; `examples/minimal/spec`: 0 errores |
| Q01 / MIT | Inspección de `LICENSE`, `ADR-0006`, `README.md`, `CONTRIBUTING.md`, `PROJECT.md` y `STATE.md` | `LICENSE` MIT creado a nombre de Roberto Lavalle; `P01` cerrada |

## 5. Revisión independiente

- Revisor: auditoría contra specs vivas, deltas y constitución.
- Alcance: `spec/`, `docs/`, `templates/`, `scripts/`, `examples/minimal/`, `.github/` y raíz.
- Hallazgos:
  - H01 (LOW, `ART-R06`): el archivo `spec/archive/001-evidencia-ejecutable/evidence.md` tenía celdas pendientes; disposición `accepted` (se mantiene inmutable por `ART-R06` con aprobación humana Q02 y lección registrada en `log.md`).
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Licencia MIT única para texto, plantillas y scripts | Bajo | `ADR-0006`, `LICENSE` | Aprobada por Roberto Lavalle |
| D02 | Mantener `archive/001-evidencia-ejecutable/` inmutable | Bajo | `ART-R06`, `002/log.md` | Aprobada por Roberto Lavalle |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 2 | 2 | Afecta specs, docs, plantillas, scripts, CI, ejemplo y raíz |
| B. Reversibilidad | 2 | 2 | Publicación de `LICENSE` MIT |
| C. Incertidumbre | 0 | 0 | Preguntas Q01–Q03 resueltas antes de diseñar |
| D. Personas | 1 | 1 | Usuarios y contribuidores |
| E. Exposición | 1 | 1 | Repositorio público |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (B=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/artefactos/spec.md` y `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-26 (`002-pulido-v021-y-licencia`).
- Cambio archivado en: `spec/archive/002-pulido-v021-y-licencia/`.
- Versión / changelog: `VERSION` (`0.2.1`) y `CHANGELOG.md` (`## [0.2.1]`).
