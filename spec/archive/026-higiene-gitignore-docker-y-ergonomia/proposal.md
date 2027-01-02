<!-- R-SDD · proposal.md · Nivel: 2 · 026-higiene-gitignore-docker-y-ergonomia -->

# PROPOSAL — 026-higiene-gitignore-docker-y-ergonomia Higiene .gitignore, soporte Docker/multi-modelo y ergonomía del flujo (v1.15.0)

Autor: Roberto Lavalle / Agente Architect | Fecha: 2027-01-02 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

El uso continuado de R-SDD `v1.14.0–v1.14.1` en un proyecto real de producción
con infraestructura Docker, volúmenes ignorados en `.gitignore` y alternancia de
modelos LLM (`MyNorthStar`, cambios `001`–`008`) sacó a la luz diez hallazgos y
fricciones reproducibles (`FB-01`–`FB-10`):

1. `rsdd check --check-links` y `rsdd lint --root .` recorren directorios
   ignorados en `.gitignore` (p. ej. `data/`), produciendo falsos positivos por
   archivos de terceros o volúmenes locales.
2. `rsdd change new 008-foo` duplica el prefijo numérico (`008-008-foo`) en
   lugar de normalizar un prefijo coincidente o rechazar uno desajustado.
3. `parse_proposal_parent()` en `rsdd_check.py` rechaza `- Padre (opcional):
   Ninguno (nota aclaratoria)` como si fuera un nombre de carpeta literal.
4. `rsdd change archive` no garantiza escribir `Estado final del cambio: MERGED`
   en `log.md` si la línea faltaba o llevaba negrita Markdown, haciendo fallar
   `rsdd conformance` tras archivar.
5. `rsdd review check-scope` marca `SPEC-DRIFT-DURING-BUILD` cuando el diff
   incluye únicamente la transición legítima de aprobación Paso 6
   (`Estado: DRAFT|CLARIFYING -> APPROVED` y `## 8. Aprobación`) en `proposal.md`.
6. Faltaban soporte opcional de `Perfil modelo:` (`model_tier`) en `tasks.md` /
   `change export`, detección Docker/`pip-audit` en `rsdd detect`, regla
   `DOCKER-UNPINNED-IMAGE` en `rsdd lint`, classifier Python 3.14 y alineación
   documental greenfield y de adaptadores IDE.

## 2. Qué cambia

- `scripts/rsdd_check.py`:
  - `iter_project_files()` respetando `.gitignore` (`git ls-files --cached --others --exclude-standard` en repos Git + recorrido `os.walk` con soporte de `.gitignore` fuera de Git), usado por `check_markdown_links()`.
  - `parse_proposal_parent()` tolerante a `Ninguno/None/N/A` con notas aclaratorias e IDs entre backticks con paréntesis.
- `packs/toolkit/cli/rsdd.py`:
  - Normalización de prefijo numérico `NNN-` coincidente y rechazo explícito de prefijo desajustado en `create_change()`.
  - Flag opcional `--strict-proposal` en `rsdd review check-scope`.
- `packs/toolkit/cli/rsdd_engine.py`:
  - Campo opcional `Perfil modelo:` / `model_tier` (`architect` | `executor` | `None`) en `_parse_tasks_ordered()` y `export_change_manifest()`.
  - Detección de stack `docker` (`docker compose`, `trivy config .`) y `pip-audit` en `detect_stack()`.
  - Regla `DOCKER-UNPINNED-IMAGE` (`MEDIUM`, `infra_findings`, integrada en `--baseline`) en `lint_quality()`, y uso de `iter_project_files()` para respetar `.gitignore`.
  - Sellado garantizado de `Estado final del cambio: MERGED` en `archive_change()`.
  - Tolerancia de transición pura de aprobación Paso 6 en `proposal.md` dentro de `check_diff_scope()` (`allow_approval_transition=True`, desactivable con `--strict-proposal`).
- Plantillas, contratos, skills, docs y versión `1.15.0`:
  - `templates/tasks.md`, `contracts/change-manifest.v1.md`, `README.md`, `README.en.md`, `docs/09-adopcion.md`, `docs/16-publicacion-pypi.md`, `packs/toolkit/README.md`, `packs/toolkit/adapters/README.md`, `packs/toolkit/adapters/antigravity/SKILL.md`, `packs/toolkit/skills/rsdd-implement/SKILL.md`, `pyproject.toml` (Python 3.14), `VERSION` y `CHANGELOG.md`.
- Tests unitarios y de regresión en `scripts/test_rsdd_check.py`, `packs/toolkit/cli/test_rsdd_cli.py` y `packs/toolkit/cli/test_rsdd_engine.py`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 1 | Dominio `verificacion` + validador, CLI/motor, plantillas y docs |
| B. Reversibilidad | 0 | Cambios en Python, tests y Markdown retrocompatibles, 100 % reversibles |
| C. Incertidumbre | 0 | Los 10 hallazgos (`FB-01`–`FB-10`) fueron reproducidos en producción real |
| D. Personas | 2 | Release minor público `v1.15.0` de `rsdd-cli` |
| E. Exposición | 2 | Reglas de control de alcance (`check-scope`), higiene de contenedores y enlaces |
| **Total y nivel** | **5 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (E=2) |

## 4. Impacto y riesgo

- Dominios afectados: [`spec/specs/verificacion/spec.md`].
- Padre (opcional): Ninguno (release evolutivo v1.15.0).
- Contratos públicos afectados: Ampliación retrocompatible en `contracts/change-manifest.v1.md` (`model_tier` opcional en tareas; `schema_version` se mantiene en `"1.2"`).
- Riesgo global: Medio (afecta al validador, `check-scope`, `lint`, `detect` y `archive`).
- Reversibilidad: Total.
- Rutas permitidas (opcional): `scripts/rsdd_check.py`, `scripts/test_rsdd_check.py`, `packs/toolkit/cli/**`, `packs/toolkit/README.md`, `packs/toolkit/adapters/**`, `packs/toolkit/skills/**`, `templates/tasks.md`, `contracts/change-manifest.v1.md`, `docs/09-adopcion.md`, `docs/16-publicacion-pypi.md`, `README.md`, `README.en.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `spec/changes/026-higiene-gitignore-docker-y-ergonomia/**`, `spec/STATE.md`
- Contratos de solo lectura (opcional): `spec/CONSTITUTION.md`, `spec/specs/**`, `spec/archive/**`
- Red (opcional): none
- Comandos permitidos (opcional): `python`, `git`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R16] Escenario: Respeto a `.gitignore` en `--check-links` y `rsdd lint`
  - Given un proyecto (con o sin repositorio Git) cuyo `.gitignore` excluye `data/` y contiene archivos `.md`, tests y Dockerfiles defectuosos dentro de `data/`
  - When se ejecutan `rsdd check --check-links` y `rsdd lint --root .`
  - Then se omiten los archivos ignorados en `.gitignore` y solo se reportan defectos en rutas no ignoradas

- [VER-R16] Escenario: Normalización de prefijo `NNN-` en `change new` y parser tolerante de `Padre`
  - Given un repositorio con siguiente consecutivo `001` y propuestas con `- Padre (opcional): Ninguno (nota)`
  - When se ejecuta `rsdd change new 001-demo`, `rsdd change new 099-demo` y `parse_proposal_parent()`
  - Then `001-demo` se normaliza a `001-demo` sin duplicar prefijo, `099-demo` falla con mensaje claro y `Ninguno (nota)` se interpreta como sin padre

- [VER-R16] Escenario: Sellado garantizado `MERGED` en `change archive` y tolerancia Paso 6 en `check-scope`
  - Given un cambio cuyo `log.md` omite la línea `Estado final del cambio:` y un diff Git que modifica únicamente `Estado: DRAFT -> APPROVED` y `## 8. Aprobación` en `proposal.md`
  - When se ejecutan `rsdd change archive` + `rsdd conformance` y `rsdd review check-scope`
  - Then `archive` añade `Estado final del cambio: MERGED` pasando `conformance`, y `check-scope` acepta la aprobación pura Paso 6 mientras bloquea cualquier alteración normativa o el flag `--strict-proposal`

- [VER-R16] Escenario: `model_tier` opcional, detección Docker/`pip-audit` y lint `DOCKER-UNPINNED-IMAGE`
  - Given un cambio con `Perfil modelo: architect|executor` en `tasks.md` y un repositorio con `docker-compose.yml`, `.env.example`, `Dockerfile` con `:latest` y `pip-audit` en `pyproject.toml`
  - When se ejecutan `rsdd change export`, `rsdd detect` y `rsdd lint` (con `--baseline`)
  - Then `export` incluye `"model_tier"`, `detect` sugiere `docker compose`, `trivy config .` y `pip-audit`, y `lint` reporta `DOCKER-UNPINNED-IMAGE` (`MEDIUM`) integrado en el trinquete baseline

- RNF del cambio: `0` dependencias externas en `pyproject.toml`; `100 %` de las suites `unittest` (scripts, CLI, motor, conformidad, `todo-api` y wheel smoke `1.15.0`), `rsdd_check.py --strict --check-links`, `rsdd lint` e inicializador PowerShell en verde (`exit=0`).

## 6. Fuera de alcance de este cambio

- Cambiar `schema_version` (`1.2`) de `change-manifest.v1` o añadir dependencias externas.
- Eliminar el adaptador legacy `--adapter antigravity` (se documenta su convivencia con `--adapter agents-skills` para preservar compatibilidad).
- Publicar directamente en PyPI desde local (se delega en el tag GitHub y OIDC Trusted Publishing).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

Ninguna. Los 10 hallazgos y su resolución están cerrados y autorizados por el propietario del repositorio.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2027-01-02 | Nivel: 2.
