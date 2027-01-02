<!-- R-SDD · design.md · Nivel: 2 · 026-higiene-gitignore-docker-y-ergonomia -->

# DESIGN — 026-higiene-gitignore-docker-y-ergonomia (v1.15.0)

## 1. Arquitectura de los cambios (cero dependencias externas)

1. **Iteración de archivos respetando `.gitignore` (`scripts/rsdd_check.py`)**:
   - `iter_project_files(root, *, suffix=None, skip_dirs=None)` comprueba con
     `git -C <root> rev-parse --is-inside-work-tree` si está dentro de un árbol
     Git; en caso afirmativo delega en
     `git ls-files -z --cached --others --exclude-standard` (rápido y fiel a la
     semántica completa de Git).
   - Fuera de repos Git (o sin `git` instalado), recurre a `os.walk()` podando
     `skip_dirs` y patrones simples de `<root>/.gitignore`
     (`_load_gitignore_patterns` / `_matches_gitignore_fallback`).
   - Consumido por `check_markdown_links()` y `lint_quality()` (tests y Docker).

2. **Parser tolerante de `Padre` (`scripts/rsdd_check.py`)**:
   - `NO_PARENT_PREFIX_RE` reconoce `ninguno|ninguna|none|n/a|na` seguidos de
     fin de línea, espacios o signos aclaratorios `(`, `.`, `,`, `;`, `:`, `—`,
     `–` sin capturar slugs reales con guion como `none-auth`.
   - `BACKTICK_ID_WITH_NOTE_RE` extrae IDs rodeados de backticks con paréntesis
     explicativo opcional.

3. **Prefijo numérico en `rsdd change new` (`packs/toolkit/cli/rsdd.py`)**:
   - En `create_change()`, si `slug` coincide con `^(\d{3})-`: si el número
     coincide con `next_change_number(spec_dir)`, se elimina el prefijo
     redundante evitando `NNN-NNN-slug`; si no coincide, se lanza `ValueError`
     indicando el consecutivo real y el slug limpio esperado.

4. **`model_tier` en tareas (`packs/toolkit/cli/rsdd_engine.py`, `templates/tasks.md`, `contracts/change-manifest.v1.md`)**:
   - `_parse_task_model_tier()` lee `Perfil modelo:` / `Model tier:` (`architect`
     | `executor`), normaliza placeholders a `None` y rechaza valores fuera de
     catálogo con `ValueError`. Se exporta bajo `"model_tier"` en cada tarea sin
     alterar `schema_version` (`1.2`).

5. **Docker/Compose y `pip-audit` (`packs/toolkit/cli/rsdd_engine.py`)**:
   - `detect_stack()` añade stack `"docker"` si existen `docker-compose*.yml`,
     `compose*.yml` o `Dockerfile*`, sugiriendo
     `docker compose [--env-file .env.example] config -q` y `trivy config .`; en
     Python sugiere `pip-audit` cuando figura en `pyproject.toml`.
   - `_lint_docker_unpinned_images()` añade hallazgos `DOCKER-UNPINNED-IMAGE`
     (`MEDIUM`) bajo `infra_findings` (integrado en `summary`,
     `format_lint_markdown`, `apply_lint_baseline` y `update_lint_baseline`) sin
     falsos positivos en `FROM scratch`, etapas alias o comentarios.

6. **Sellado `MERGED` en `archive_change` y transición Paso 6 en `check_diff_scope`**:
   - `archive_change()` normaliza `(?:\*\*)?Estado final del cambio:(?:\*\*)?[^\n]*`
     y añade `Estado final del cambio: MERGED` si la línea no existe.
   - `check_diff_scope(..., allow_approval_transition=True)` usa
     `_is_proposal_only_approval_change()` (normalizando solo `Estado: -> APPROVED`
     y `## 8. Aprobación` frente a `base`/`HEAD`) para tolerar la aprobación
     legítima Paso 6 cuando `proposal.md` no está bloqueado en
     `read_only_contracts` ni se pasa `--strict-proposal`.

7. **Documentación y distribución `v1.15.0`**:
   - Classifier Python 3.14 en `pyproject.toml`, fallback por tag GitHub en
     `README.md`, `README.en.md` y `docs/16-publicacion-pypi.md`, alineación
     greenfield en `README.md` y `docs/09-adopcion.md`, aclaración de
     adaptadores `.agent/skills/` vs `.agents/skills/` y recomendación de commit
     separado Paso 6 en `rsdd-implement`.
