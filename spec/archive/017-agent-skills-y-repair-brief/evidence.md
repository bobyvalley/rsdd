<!-- R-SDD — Evidencia 017 — Nivel 2 -->

# EVIDENCE — [017-agent-skills-y-repair-brief] Agent Skills estándar, Implementation Repair Brief y seguridad acotada

## 1. Identidad del cambio

- Cambio: `017-agent-skills-y-repair-brief`.
- Nivel declarado: 2.
- Specs afectadas: `agentes` (`AGT-R08`), `verificacion` (`VER-R12`).
- Referencia de spec: `spec/changes/017-agent-skills-y-repair-brief/specs/`.
- Responsable: Roberto Lavalle + agente R-SDD.
- Fecha de cierre: 2026-11-30.

## 2. Candidato congelado

- Base: `4f50dcf` (`v1.6.0`).
- Cabeza revisada: `HEAD` tras `T01`–`T05`.
- Hash del diff: `git diff 4f50dcf` (verificado en cierre).
- Referencia de spec: `spec/specs/agentes/spec.md` y `spec/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja
  de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| CLI `--version` | `python packs/toolkit/cli/rsdd.py --version` | OK (`exit=0`) — `rsdd 1.7.0` |
| Validador spec + enlaces | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Validador ejemplo ejecutable | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links` | OK (`exit=0`) — 0 error(es), 0 aviso(s) |
| Sincronización `STATE.md` | `python packs/toolkit/cli/rsdd.py state sync --spec-dir spec --check` | OK (`exit=0`) |
| Auditoría estática `lint` | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`) — `HIGH=0, MEDIUM=0, LOW=0` |
| Tests unitarios validador | `python -m unittest discover -s scripts -p "test_*.py" -v` | OK (`exit=0`) |
| Tests unitarios CLI y motor | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v` | OK (`exit=0`) |
| Tests integración Studio | `python -m unittest discover -s packs/studio -p "test_*.py" -v` | OK (`exit=0`) |
| Suite Runtime-Compliant | `python -m unittest discover -s contracts/conformance -p "test_*.py" -v` | OK (`exit=0`) |
| Tests ejemplo ejecutable | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK (`exit=0`) |
| Inicializador PowerShell | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-v170" -Profile full -Force` + `rsdd_check.py` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| AGT-R08 (4 Agent Skills estándar y `--adapter agents-skills` / `claude-skills` / `all`) | `test_init_with_agent_skills_adapters_and_no_overwrite` | `unittest`: `ok` (`exit=0`) |
| VER-R12 (seguridad acotada `E>=1` y *Implementation Repair Brief* en `review pack`) | `test_build_review_pack_includes_scoped_security_for_exposure_and_repair_brief` | `unittest`: `ok` (`exit=0`) |

## 5. Revisión independiente

- Revisor: auditoría independiente de contexto limpio contra `spec/specs/agentes/spec.md`, `spec/specs/verificacion/spec.md`, deltas y `CONSTITUTION.md`.
- Alcance: `packs/toolkit/skills/`, `packs/toolkit/cli/`, `packs/toolkit/prompts/`, `packs/toolkit/adapters/`, `docs/`, `pyproject.toml`, `VERSION`, `CHANGELOG.md`, `README*.md`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener `ADAPTER_SPECS` para adaptadores de 1 archivo y añadir `SKILL_ADAPTER_TARGETS` para `.agents/skills/` y `.claude/skills/` | Bajo | `packs/toolkit/cli/rsdd.py` | Aceptada |
| D02 | Numerar `## 5. Checklist de seguridad acotada al diff` y `## 6. Veredicto e Implementation Repair Brief` de forma fija en `review pack` | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---:|---:|---|
| A. Alcance | 1 | 1 | `packs/toolkit/`, `docs/`, `pyproject.toml` y `README*.md` |
| B. Reversibilidad | 1 | 1 | Cambios aditivos y retrocompatibles |
| C. Incertidumbre | 1 | 1 | Validado con `unittest` y `--check-links` |
| D. Personas | 1 | 1 | Usuarios de `rsdd init` y `rsdd review pack` |
| E. Exposición | 1 | 1 | Checklist de seguridad acotada al diff |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/agentes/spec.md`, `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2026-11-30 (017-agent-skills-y-repair-brief).
- Cambio archivado en: `spec/archive/017-agent-skills-y-repair-brief/`.
- Versión / changelog: según corresponda.
