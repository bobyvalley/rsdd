<!-- R-SDD · delta-spec.md · 026-higiene-gitignore-docker-y-ergonomia -->

# DELTA — Dominio: verificacion (Cambio 026-higiene-gitignore-docker-y-ergonomia)

## ADDED

### [VER-R16] Higiene `.gitignore`, soporte Docker/multi-modelo y ergonomía del flujo

Descripción: `scripts/rsdd_check.py` expone `iter_project_files()` respetando
`.gitignore` (mediante `git ls-files --cached --others --exclude-standard` en
repositorios Git y recorrido `os.walk` con soporte de `.gitignore` fuera de Git)
para `check --check-links` y `lint --root`, y `parse_proposal_parent()` acepta
valores negativos con nota explicativa (`Ninguno (...)`, `None (...)`,
`N/A ...`) así como identificadores entre comillas invertidas con paréntesis.
`rsdd change new` normaliza un prefijo numérico `NNN-` coincidente con el
consecutivo y rechaza prefijos desajustados; `rsdd change export` expone el
campo opcional `"model_tier"` (`architect` | `executor` | `null`) desde
`Perfil modelo:` en `tasks.md`; `rsdd detect` detecta stacks `docker` y
`pip-audit`; `rsdd lint` audita imágenes Docker sin versión pineada
(`DOCKER-UNPINNED-IMAGE`, `MEDIUM`, integrado en `--baseline`);
`rsdd change archive` garantiza el sellado de `Estado final del cambio: MERGED`
en `log.md`; y `rsdd review check-scope` tolera cambios en `proposal.md`
limitados a la aprobación Paso 6 (`Estado -> APPROVED` y `## 8. Aprobación`,
desactivable con `--strict-proposal`) manteniendo intacta la protección
`SPEC-DRIFT-DURING-BUILD` y `CONTRACT-READONLY`.

- Escenario: Exclusión de rutas en `.gitignore` en `--check-links` y `rsdd lint`
  - Given un proyecto con `.gitignore` ignorando `data/` que contiene archivos `.md` con enlaces rotos, tests defectuosos y Dockerfiles `:latest`
  - When se ejecutan `rsdd check --check-links` y `rsdd lint --root .`
  - Then no se reportan hallazgos sobre archivos dentro de `data/` y sí se detectan defectos en rutas no ignoradas

- Escenario: Normalización `NNN-` en `change new` y parser tolerante de `Padre`
  - Given un repositorio con siguiente cambio `001` y una propuesta con `- Padre (opcional): Ninguno (cambio raíz)`
  - When se ejecutan `rsdd change new 001-demo`, `rsdd change new 099-demo` y `parse_proposal_parent()`
  - Then `001-demo` se crea sin duplicar prefijo, `099-demo` falla con mensaje claro y `parse_proposal_parent()` devuelve `None`

- Escenario: Sellado `MERGED` en `change archive` y aprobación Paso 6 en `check-scope`
  - Given un `log.md` sin línea `Estado final del cambio:` y un diff Git de `proposal.md` con solo `Estado: DRAFT -> APPROVED` y `## 8. Aprobación`
  - When se ejecutan `rsdd change archive`, `rsdd conformance` y `rsdd review check-scope`
  - Then `archive` añade `Estado final del cambio: MERGED` certificando `RUNTIME-COMPLIANT`, y `check-scope` acepta la aprobación pura Paso 6 pero rechaza alteraciones normativas o el flag `--strict-proposal`

- Escenario: `model_tier` en `tasks.md`, detección Docker/`pip-audit` y lint `DOCKER-UNPINNED-IMAGE`
  - Given tareas con `Perfil modelo: architect|executor` y un repo con `docker-compose.yml`, `.env.example`, `Dockerfile` con `:latest` y `pip-audit`
  - When se ejecutan `rsdd change export`, `rsdd detect` y `rsdd lint`
  - Then el manifiesto incluye `"model_tier"`, `detect` sugiere `docker compose`, `trivy config .` y `pip-audit`, y `lint` reporta `DOCKER-UNPINNED-IMAGE` (`MEDIUM`) compatible con `--baseline`

## MODIFIED

Ninguno.

## REMOVED

Ninguno.
