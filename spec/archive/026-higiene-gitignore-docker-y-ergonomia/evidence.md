<!-- R-SDD · evidence.md · Nivel: 2 · 026-higiene-gitignore-docker-y-ergonomia -->

# EVIDENCE — 026-higiene-gitignore-docker-y-ergonomia (v1.15.0)

## 1. Identidad del cambio

- Cambio: `026-higiene-gitignore-docker-y-ergonomia`.
- Nivel declarado: 2.
- Specs afectadas: `verificacion`.
- Referencia de spec: `spec/changes/026-higiene-gitignore-docker-y-ergonomia/specs/verificacion/spec.md`.
- Responsable: Agente Implementador (v1.15.0).
- Fecha de cierre: `2027-01-02`.

## 2. Candidato congelado

- Base: `486bab8` (`main`, `v1.14.1`).
- Cabeza revisada: working tree congelado sobre `486bab8`.
- Hash del diff: `sha256:a7c41b3b1d2d5fb4c5ce4d5a4ec41652f351835d210185e86fcdfacc7629dc30 (working-tree over 486bab8)`.
- Referencia de spec: `spec/changes/026-higiene-gitignore-docker-y-ergonomia/specs/verificacion/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida y se repite la Capa 3.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests `scripts/` | `python -m unittest discover -s scripts -p "test_*.py"` | OK (`exit=0`, 26/26) |
| Tests `contracts/conformance/` | `python -m unittest discover -s contracts/conformance -p "test_*.py"` | OK (`exit=0`, 5/5) |
| Tests `examples/todo-api/` | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py"` | OK (`exit=0`, 6/6) |
| Tests `packs/toolkit/cli/` (incl. smoke wheel 1.15.0) | `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` | OK (`exit=0`, 89/89) |
| Validador R-SDD | `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` | OK (`exit=0`, 0 errores, 0 avisos) |
| Ejemplo mínimo | `python scripts/rsdd_check.py --spec-dir examples/minimal/spec` | OK (`exit=0`, 0 errores, 0 avisos) |
| Lint R-SDD | `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` | OK (`exit=0`, HIGH=0, MEDIUM=0, LOW=0) |
| Control de alcance (`check-scope`) | `python packs/toolkit/cli/rsdd.py review check-scope 026-higiene-gitignore-docker-y-ergonomia --spec-dir spec --files ...` | OK (`exit=0`, 20 archivo(s) verificados) |
| Inicializador PowerShell (`init-rsdd.ps1`) | `.\scripts\init-rsdd.ps1 -Target "$env:TEMP\rsdd-check-026" -Profile full -Force` | OK (`exit=0`) |
| Higiene diff Git | `git diff --check` | OK (`exit=0`) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| VER-R16 (`.gitignore` en `--check-links` y `lint`, incl. `/data/` anclado) | `test_check_markdown_links_respects_gitignore_outside_and_inside_git`, `test_detect_stack_and_lint_docker_unpinned_images_and_gitignore` | OK (2/2, Git y sin Git) |
| VER-R16 (`change new` `NNN-` y `Padre: Ninguno (...)`) | `test_change_new_normalizes_matching_numeric_prefix_and_rejects_mismatch`, `test_parse_proposal_parent_ignores_ninguno_with_notes_and_keeps_valid_ids` | OK (2/2) |
| VER-R16 (`archive` `MERGED` en 3 variantes y Paso 6 anti-contrabando en `check-scope` + `--strict-proposal`) | `test_archive_change_appends_merged_status_when_log_omits_or_bolds_line`, `test_check_diff_scope_allows_pure_paso6_approval_in_proposal_and_blocks_normative_drift`, `test_review_check_scope_cli_strict_proposal_flag` | OK (3/3) |
| VER-R16 (`model_tier`, Docker `detect`/`lint` multi-stage/globs, Python 3.10–3.14 y wheel `1.15.0`) | `test_export_task_model_tier_optional_valid_and_invalid`, `test_detect_stack_and_lint_docker_unpinned_images_and_gitignore`, `test_pyproject_includes_python_314_classifier`, `test_import_engine_portable`, `test_wheel_install_smoke_in_isolated_venv` | OK (5/5, `rsdd 1.15.0`) |

## 5. Revisión independiente

- Revisor: Revisor Independiente R-SDD Capa 3 (`subagent:1cafeed7-d9eb-4457-921f-2bca3461ea81`, contexto limpio solo lectura — identidad distinta de Responsable, `INV-05`).
- Alcance: `proposal.md`, `design.md`, delta `specs/verificacion/spec.md`, diff completo (`rsdd_check.py`, `rsdd.py`, `rsdd_engine.py`, tests, contrato, plantillas, docs, versión) y verificación adversarial en Ronda 1 y Ronda 2.
- Hallazgos:
  - `[H01]` (`HIGH`, `fixed` en Ronda 2): endurecida la validación del cuerpo de `## 8. Aprobación` (`_is_valid_approval_section_body()`) contra contrabando de ejes/permisos/tablas/secretos y restringida la transición a `DRAFT|CLARIFYING -> APPROVED` (rechaza `APPROVED -> APPROVED`).
  - `[H02]` (`MEDIUM`, `fixed` en Ronda 2): añadida detección de `FROM` sin tag en `Dockerfile` con seguimiento de etapas multi-stage (`AS`) y patrones `${IMG:-...:latest}` / `${TAG-latest}`.
  - `[H03]` (`MEDIUM`, `fixed` en Ronda 2): corregido patrón anclado `/data/` en `_matches_gitignore_fallback()`, deduplicación `sorted({...})` y filtro `rel_parts[:-1]` en `iter_project_files()`.
  - `[H04]` (`MEDIUM`, `fixed` en Ronda 2): compatibilidad Python 3.10 en `test_pyproject_includes_python_314_classifier` y añadido `test_review_check_scope_cli_strict_proposal_flag`.
  - `[H05]` (`LOW`, `fixed` en Ronda 2): regex de sellado `MERGED` cubre `**Estado final del cambio**:` y test ejercita las 3 variantes.
  - `[H06]` (`LOW`, `fixed` en Ronda 2): `detect_stack()` soporta globs `docker-compose*.yml/yaml`, `compose*.yml/yaml` y `*.dockerfile`.
  - `[H07]` (`LOW`, `accepted`, no bloqueante): en carga directa de librería (`from packs.toolkit.cli import rsdd_engine` antes de `import rsdd`), `_load_sibling_rsdd()` registra el hermano bajo `sys.modules["rsdd"]`; no afecta a CLI (`rsdd`, `python -m rsdd`, `python packs/toolkit/cli/rsdd.py`) ni a tests.
- Resultado: aprobado (`ACCEPT` en Ronda 2, `HIGH=0, MEDIUM=0, LOW=1 accepted`).

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Mantener `schema_version: "1.2"` en `change-manifest.v1` exponiendo `"model_tier": null` por defecto de forma retrocompatible | Bajo | `contracts/change-manifest.v1.md` | Aceptada |
| D02 | Conservar `--adapter antigravity` (legacy) y documentar explícitamente su convivencia con `--adapter agents-skills` para no romper usuarios actuales | Bajo | `packs/toolkit/adapters/README.md` | Aceptada |
| D03 | Ubicar `DOCKER-UNPINNED-IMAGE` en `infra_findings` (severidad `MEDIUM`, integrado en `summary` y `--baseline`) para no alterar las claves existentes `spec_findings`/`test_findings` | Bajo | `packs/toolkit/cli/rsdd_engine.py` | Aceptada |
| D04 | Corregir en el mismo cambio el sombreo de `_import_engine()` cuando existe una versión previa de `rsdd-cli` instalada en `site-packages` | Bajo | `packs/toolkit/cli/rsdd.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | Dominio `verificacion`, validador, CLI/motor, plantillas y docs |
| B. Reversibilidad | 0 | 0 | Cambios en Python y Markdown 100 % reversibles |
| C. Incertidumbre | 0 | 0 | 10 hallazgos reproducidos + 6 hallazgos Capa 3 corregidos y verificados |
| D. Personas | 2 | 2 | Release público `v1.15.0` de `rsdd-cli` |
| E. Exposición | 2 | 2 | `check-scope` endurecido (`H01`), `.gitignore` y Docker `:latest` |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: Sí (E=2).
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/verificacion/spec.md`.
- `STATE.md` actualizado: 2027-01-02 (026-higiene-gitignore-docker-y-ergonomia).
- Cambio archivado en: `spec/archive/026-higiene-gitignore-docker-y-ergonomia/`.
- Versión / changelog: según corresponda.
