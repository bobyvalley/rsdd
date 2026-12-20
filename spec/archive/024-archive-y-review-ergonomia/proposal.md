<!-- R-SDD · proposal.md · Nivel: 2 · 024-archive-y-review-ergonomia -->

# PROPOSAL — 024-archive-y-review-ergonomia Fusión limpia de specs vivas nuevas y ergonomía de revisión en working tree (v1.14.0)

Autor: Roberto Lavalle / Agente Principal | Fecha: 2026-12-20 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

El uso real de R-SDD `v1.13.0` en un proyecto Java 25 / Spring Boot 4 (`mybusinessprospectingtool`, cambios `001`..`003`) reveló cuatro bugs y fricciones reproducibles en el motor `rsdd_engine.py`:
1. **`archive_change` sobre dominios nuevos**: al crear una spec viva desde `templates/spec-viva.md`, conservaba los bloques placeholder `### [DOM-R01]`/`### [DOM-R02]` y la fila `| [NNN-slug] |`, haciendo fallar `rsdd lint --strict` por `SPEC-TRIVIAL-SCENARIO` y **perdiendo silenciosamente** requisitos `ADDED` con ID `DOM-R01`/`DOM-R02` por colisión con los placeholders.
2. **`review check-scope` sin `--files`**: ejecutaba `git status --porcelain` sin `-uall` (devolviendo directorios untracked enteros que fallan contra `allowed_paths`) y reportaba `OUT-OF-SCOPE` sobre `spec/STATE.md` cuando `rsdd state sync` lo sincroniza durante Paso 7.
3. **`export_change_manifest` y `review pack` con escalado deliberado**: calculaba `level` únicamente desde `classify_risk(a..e)` ignorando el nivel escalado declarado en `proposal.md` (`Nivel 2`), reportando `Nivel: 1` erróneo.
4. **`review pack` sobre working tree sin commit previo**: calculaba `git diff <HEAD>..<HEAD>` (siempre vacío, `sha256:e3b0c442...`) ignorando el diff del working tree y los archivos nuevos untracked.

## 2. Qué cambia

- `packs/toolkit/cli/rsdd_engine.py`:
  - Nuevo helper `_scaffold_new_living_spec(dom, today, change_id)` usado en `archive_change` para limpiar los bloques placeholder `[DOM-R01]`/`[DOM-R02]` y la fila placeholder `| [NNN-slug] |` antes de aplicar `_apply_delta_to_living_spec`.
  - `check_diff_scope`: usa `git status --porcelain -uall` y admite implícitamente `STATE.md` sincronizado (`allow_state_sync=True`, salvo que esté en `read_only_contracts` o se pase `--strict-state` o esté desfasado).
  - `export_change_manifest`: respeta el escalado deliberado (`level = max(risk["level"], declared_level)`).
  - `build_review_pack`: cuando no se indica `--base` y `head == "HEAD"`, calcula `_compute_working_tree_hash(repo_root, checked_files)` combinando `git diff HEAD` + archivos untracked ordenados en lugar de un diff vacío.
- `packs/toolkit/cli/rsdd.py`: añade flag opcional `--strict-state` en `rsdd review check-scope`.
- `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`: tests de regresión TDD para los 4 escenarios.
- `VERSION`, `pyproject.toml` y `CHANGELOG.md`: release `1.14.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Un solo dominio (`verificacion`) + CLI/motor de Toolkit |
| B. Reversibilidad | 0 | Cambios en motor CLI y tests, 100 % reversibles |
| C. Incertidumbre | 0 | Causas raíz reproducidas y verificadas en producción real |
| D. Personas | 2 | Afecta a todos los usuarios/agentes que usen `rsdd-cli` v1.14.0 |
| E. Exposición | 1 | Garantía de no pérdida silenciosa de requisitos al archivar y de alcance en revisión |
| **Total y nivel** | **4 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: [`spec/specs/verificacion/spec.md`].
- Contratos públicos afectados: Ninguno incompatible (retrocompatible con `change-manifest.v1` `1.2` y `review_pack_version` `1.1`).
- Riesgo global: Medio (afecta al motor de fusión de Paso 9 y al control de alcance en revisión).
- Reversibilidad: Total.
- Rutas permitidas (opcional): `packs/toolkit/cli/**`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `spec/changes/024-archive-y-review-ergonomia/tasks.md`, `spec/changes/024-archive-y-review-ergonomia/log.md`, `spec/changes/024-archive-y-review-ergonomia/evidence.md`, `spec/STATE.md`
- Contratos de solo lectura (opcional): `spec/CONSTITUTION.md`, `spec/specs/**`, `spec/archive/**`, `templates/**`, `scripts/rsdd_check.py`, `spec/changes/024-archive-y-review-ergonomia/proposal.md`, `spec/changes/024-archive-y-review-ergonomia/design.md`, `spec/changes/024-archive-y-review-ergonomia/specs/**`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R14] Escenario: Archivo de dominio nuevo sin placeholders y sin pérdida de `DOM-R01`/`DOM-R02`
  - Given un cambio listo para cierre sobre un dominio nuevo (`domain-core`) cuyos deltas `ADDED` definen `[DOM-R01]` y `[DOM-R02]`
  - When se ejecuta `rsdd change archive <id>` seguido de `rsdd lint --strict`
  - Then `spec/specs/domain-core/spec.md` contiene los requisitos reales `[DOM-R01]` y `[DOM-R02]` del delta sin bloques placeholder ni fila `[NNN-slug]`, y `rsdd lint --strict` devuelve `0` hallazgos `SPEC-TRIVIAL-SCENARIO`

- [VER-R14] Escenario: `check-scope` con directorios untracked expandidos y `STATE.md` sincronizado
  - Given un repositorio Git con archivos nuevos dentro de un directorio untracked cubierto por `scope.allowed_paths` y con `spec/STATE.md` recién actualizado por `rsdd state sync`
  - When se ejecuta `rsdd review check-scope <id>` sin `--files`
  - Then expande cada archivo individual con `-uall`, permite `spec/STATE.md` si está sincronizado (y lo bloquea con `--strict-state` o si está desfasado) y devuelve `compliant = True`

- [VER-R14] Escenario: `export` y `review pack` respetan nivel escalado y calculan `diff_hash` real en working tree
  - Given un cambio en working tree con ejes A–E de suma `3` escalado deliberadamente a `Nivel 2` en `proposal.md` y archivos nuevos/modificados sin commitear
  - When se ejecutan `rsdd change export <id>` y `rsdd review pack <id>` sin `--base`
  - Then ambos reportan `level = 2` y `review pack` emite un `diff_hash` `sha256` real distinto del hash vacío (`e3b0c442...`) que cambia si se altera el working tree

- RNF del cambio: 0 dependencias externas en `pyproject.toml`; 100 % de tests unitarios, CLI, conformidad y smoke test de wheel en verde; `rsdd_check.py --strict --check-links` en verde sobre `spec/` y `examples/minimal/spec`.

## 6. Fuera de alcance de este cambio

- Cambios en `templates/spec-viva.md` o en `scripts/rsdd_check.py`.
- Cambios en `packs/studio/` o en contratos de `evidence-input.v1`.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

Ninguna. Los 4 casos fueron reproducidos en producción real en `mybusinessprospectingtool`.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-12-20 | Nivel: 2.
