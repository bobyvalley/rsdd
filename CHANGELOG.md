# Changelog

Todos los cambios relevantes de R-SDD se documentan aquí. El formato sigue
[Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el versionado usa
[SemVer](https://semver.org/lang/es/).

## [Unreleased]

### Añadido

- Nada todavía.

## [1.15.0] — 2027-01-02

### Añadido

- **Respeto a `.gitignore` en `--check-links` y `rsdd lint` (`VER-R16`)**:
  `scripts/rsdd_check.py` incorpora `iter_project_files()` (usando
  `git ls-files --cached --others --exclude-standard` dentro de repos Git y
  recorrido `os.walk` con soporte de `.gitignore` fuera de Git), evitando falsos
  positivos por archivos de terceros o volúmenes locales ignorados (`data/`,
  `.venv/`, `node_modules/`, etc.) tanto en `rsdd check --check-links` como en
  `rsdd lint --root`.
- **Metadato opcional `Perfil modelo` (`model_tier`) en `tasks.md` y
  `change export` (`VER-R16`)**: las tareas en `tasks.md` pueden declarar
  opcionalmente `Perfil modelo: architect | executor`, exportado como
  `"model_tier"` en `change-manifest.v1` (`schema_version: "1.2"`,
  retrocompatible) para flujos multi-modelo.
- **Detección Docker/Compose y `pip-audit` en `rsdd detect` + regla
  `DOCKER-UNPINNED-IMAGE` en `rsdd lint` (`VER-R16`)**: `rsdd detect` detecta
  stacks `docker` (`docker-compose*.yml`, `compose*.yml`, `Dockerfile`), sugiere
  `docker compose [--env-file .env.example] config -q`, `trivy config .` y
  `pip-audit` en proyectos Python; `rsdd lint` reporta `DOCKER-UNPINNED-IMAGE`
  (`MEDIUM`, en `infra_findings` e integrado en el trinquete `--baseline`) ante
  imágenes `:latest` o sin tag en Compose/Dockerfile.
- **Classifier Python 3.14 y guía de instalación por tag GitHub**:
  `pyproject.toml` declara soporte explícito para Python 3.14 y `README.md`,
  `README.en.md` y `docs/16-publicacion-pypi.md` documentan la instalación
  fallback desde tag de GitHub (`git+https://github.com/bobyvalley/rsdd.git@vX.Y.Z`).

### Corregido

- **Autonumeración inteligente en `rsdd change new` (`VER-R16`)**: si el slug
  recibido ya comienza por `NNN-` coincidiendo con el siguiente consecutivo, se
  normaliza sin duplicar el prefijo (`008-slug` en lugar de `008-008-slug`); si
  el prefijo numérico no coincide con el consecutivo, falla con mensaje claro.
- **Parser tolerante de `Padre (opcional)` en `rsdd_check.py` (`VER-R16`)**:
  `parse_proposal_parent()` acepta valores negativos con nota explicativa como
  `Ninguno (cambio raíz)`, `None (standalone)` o `N/A — independiente` y
  soporta identificadores entre backticks acompañados de paréntesis aclaratorio.
- **Sellado garantizado de `Estado final del cambio: MERGED` en
  `rsdd change archive` (`VER-R16`)**: si `log.md` omite la línea
  `Estado final del cambio:` o la envuelve en negrita Markdown, `archive_change`
  la normaliza o añade automáticamente antes de archivar para que
  `rsdd conformance` siempre pase tras el archivo.
- **Transición de aprobación Paso 6 en `rsdd review check-scope` (`VER-R16`)**:
  `check_diff_scope` tolera cambios en `proposal.md` que modifiquen
  exclusivamente `Estado: DRAFT|CLARIFYING -> APPROVED` y `## 8. Aprobación`
  (desactivable con `--strict-proposal`), manteniendo el bloqueo
  `SPEC-DRIFT-DURING-BUILD` ante cualquier alteración normativa o degradación de
  estado y respetando `CONTRACT-READONLY`.
- **Coherencia documental greenfield y adaptadores IDE**: alineados `README.md`
  y `docs/09-adopcion.md` con `_is_greenfield_with_active_deltas` y aclarada en
  `packs/toolkit/adapters/README.md` la convivencia entre `.agent/skills/rsdd/`
  (legacy) y `.agents/skills/rsdd-*/` (`agentskills.io`).

## [1.14.1] — 2026-12-29

### Corregido

- **Lectura multilínea de listas de rutas y comandos en `proposal.md` (`VER-R15`)**:
  `_extract_path_list()` en `packs/toolkit/cli/rsdd_engine.py` ahora lee líneas
  de continuación sangradas (con espacios o tabuladores normalizados a 4 espacios
  vía `_indent_width()`) que contengan exclusivamente valores entre comillas
  invertidas y separadores `,`, `.`, `y` o `and` en `Rutas permitidas`,
  `Contratos de solo lectura` y `Comandos permitidos`, evitando perder rutas
  protegidas (`CONTRACT-READONLY`) o comandos permitidos al exportar el
  manifiesto. Las continuaciones sin comillas invertidas siguen ignorándose de
  forma intencionada. Reutiliza `_is_unrestricted()` en `_parse_tokens()` sin
  alterar `schema_version` (`1.2`).

## [1.14.0] — 2026-12-20

### Corregido

- **Fusión limpia de dominios nuevos en `rsdd change archive` (`VER-R14`)**: al
  crear una spec viva nueva desde `templates/spec-viva.md`,
  `_scaffold_new_living_spec()` elimina los bloques placeholder `[DOM-R01]` /
  `[DOM-R02]` y la fila `[NNN-slug]` antes de aplicar los deltas `ADDED`,
  evitando la pérdida silenciosa de requisitos con prefijo `DOM` y eliminando
  los falsos errores `SPEC-TRIVIAL-SCENARIO` en `rsdd lint --strict`.
- **Expansión de archivos untracked y `STATE.md` sincronizado en `rsdd review check-scope` (`VER-R14`)**:
  usa `git status --porcelain -uall` para comprobar archivos individuales dentro
  de directorios untracked y admite `spec/STATE.md` únicamente cuando está en
  sincronía determinista con `rsdd state sync` (bloqueable explícitamente con
  `--strict-state` o mediante `read_only_contracts`).
- **Nivel escalado y huella de working tree en `change export` y `review pack` (`VER-R14`)**:
  `export_change_manifest()` respeta el escalado deliberado declarado en
  `proposal.md` (`max(classified, declared)`), y `build_review_pack()` calcula
  un `sha256` real del working tree (`git diff HEAD` + archivos untracked
  ordenados) cuando no se indica `--base`.

## [1.13.0] — 2026-12-19

### Corregido

- **Imports portables en el paquete instalado (`VER-R13`)**: `packs/toolkit/cli/rsdd.py`
  (`_import_engine()`) y `packs/toolkit/cli/rsdd_engine.py` ahora resuelven
  `packs.toolkit.cli.*` y `scripts.rsdd_check` tanto en ejecución desde el repo
  como instalados vía wheel en `venv`, `--user` o `pipx`, eliminando
  `ModuleNotFoundError: No module named 'rsdd_engine'`.
- **Resolución multi-entorno de `templates/` y `VERSION` (`VER-R13`)**:
  `_resolve_repo_root()` y `get_version()` ahora comprueban
  `rsdd/_data`, `sys.prefix/share/rsdd`, `site.USER_BASE/share/rsdd`,
  `sys.base_prefix/share/rsdd` y `importlib.metadata.version("rsdd-cli")` antes
  del fallback.

### Añadido

- **Módulo raíz `python -m rsdd` (`VER-R13`)**: paquete `rsdd/` (`__init__.py` y
  `__main__.py`) para ejecutar R-SDD en cualquier entorno Python sin depender
  de `Scripts/` en el `PATH`.
- **Auditoría Java/JUnit 5 en `rsdd lint` (`VER-R13`)**: escaneo de `*IT.java`
  y `*Tests.java` (Maven Failsafe) y detección ligera de métodos `@Test` Java
  vacíos o sin aserciones (`TEST-NO-ASSERTION`).
- **Detección enriquecida de Maven en `rsdd detect` (`VER-R13`)**: inspección de
  `pom.xml` para `maven-failsafe-plugin`/Testcontainers (`mvn verify`), ArchUnit
  (puerta `Arquitectura`), Checkstyle/SpotBugs/Spotless y preferencia `mvn` vs
  `./mvnw`.
- **Validación *greenfield* en `rsdd_check.py --strict` (`VER-R13`)**: omite
  el aviso `No hay specs vivas` cuando `spec/archive/` está vacío y existe al
  menos un cambio activo con deltas `ADDED`.
- **Smoke test de wheel en entorno aislado**: test automatizado en
  `test_rsdd_cli.py` y step equivalente en `.github/workflows/rsdd.yml`.

## [1.12.0] — 2026-12-04

### Añadido

- **Puerta previa a implementación (`rsdd change ready-check <id> [--json]`, `VER-R11`)**:
  comprueba antes del Paso 7 que `proposal.md` está completo (`Por qué`,
  `Criterios de aceptación` con `Given/When/Then`, `Fuera de alcance`),
  `APPROVED` en Nivel 2+, cero preguntas abiertas, `Padre:` válido sin ciclos,
  deltas sin colisiones `ADDED`, 100 % de requisitos delta cubiertos en
  `tasks.md` y cero hallazgos `HIGH` de calidad/secretos.
- **Permisos declarativos de sandbox (`VER-R11`, `AGT-R04`)**: campos
  opcionales `Red (opcional)` (`none` | `local` | `restricted`) y
  `Comandos permitidos (opcional)` en `templates/proposal.md`, exportados
  retrocompatiblemente bajo `"permissions"` en `rsdd change export`.
- **Traza de ejecución en `evidence-input.v1` (`VER-R11`)**: campo opcional
  `"execution_trace"` validado en `evidence build`, renderizado en
  `## 9. Traza de ejecución` (sin interferir con `## 3. Puertas deterministas`)
  y propagado a `Esquema C`, junto con el principio *computar en lugar de
  predecir* en `docs/06-agentes.md`, `rsdd-implement` y `docs/en/`.
- 5 nuevos tests en `test_rsdd_engine.py` y `test_rsdd_cli.py`, más
  actualización de `contracts/change-manifest.v1.md` (`1.4.0`), skills y docs.

## [1.11.0] — 2026-12-03

### Añadido

- **Encadenamiento `parent:` (`ART-R05`, `VER-R11`)**: campo opcional
  `Padre:`/`parent:` en `templates/proposal.md` y flag `--parent` en
  `rsdd change new`; `scripts/rsdd_check.py` valida existencia en `changes/` o
  `product/epics/`, no archivado y ausencia de ciclos; `close-check` impide
  cerrar padres con hijos activos; `rsdd change export` expone `"parent"` y
  `rsdd state sync` agrupa hijos bajo su padre en `STATE.md`.
- **Lint de granularidad (`VER-R12`)**: `rsdd lint` reporta
  `CHANGE-TOO-MANY-TASKS` (`MEDIUM`, `>15` tareas según `ART-NF03`) y
  `CHANGE-OVERSIZED-DELTA` (`LOW`, `>8` requisitos delta o `>3` dominios) en
  cambios activos.
- **Contrato versionado `evidence-input.v1` (`VER-R11`)**: `Esquema B` en
  `contracts/change-manifest.v1.md` incorpora `"schema_version": "1.0"`
  (opcional por retrocompatibilidad) y validación estricta de tipos mediante
  `validate_evidence_input` en `evidence build`.
- 6 nuevos tests en `test_rsdd_check.py`, `test_rsdd_engine.py` y
  `test_rsdd_cli.py`, más documentación ES/EN.

## [1.10.0] — 2026-12-02

### Añadido

- **Escaneo ligero de secretos en `rsdd lint` (`VER-R12`, `INV-04`)**: detecta
  patrones de alta confianza (`sk-...`, `gh[pousr]_...`, `AKIA...`,
  `BEGIN ... PRIVATE KEY`) en `/spec` activo (`SPEC-SECRET-LEAK`, `HIGH`) y en
  tests (`TEST-SECRET-LEAK`, `HIGH`) sin imprimir el valor del secreto en logs.
- **Alerta de límite WIP en `rsdd metrics` (`VER-R07`)**: nuevo parámetro
  `--max-wip` (por defecto `3`) y campo `changes.max_wip`, emitiendo alerta
  cuando los cambios activos simultáneos superan el límite.
- Actualización de documentación ES/EN y 3 nuevos tests en
  `test_rsdd_engine.py` y `test_rsdd_cli.py`.

## [1.9.0] — 2026-11-30

### Añadido

- **5.ª *Agent Skill* estándar (`rsdd-implement`, `AGT-R08`)**: cierra el ciclo
  completo en 5 skills (`rsdd-bootstrap → rsdd-propose → rsdd-implement →
  rsdd-review → rsdd-close`), cubriendo el Paso 7 y la aplicación de
  *Implementation Repair Briefs* con control de `check-scope`, `lint` y
  prohibición de autoaprobación (`INV-05`), instalada por `rsdd init --adapter`
  y empaquetada en `pyproject.toml`.
- **Escenario oficial "desarrollo sin código manual"**: ampliación de
  `docs/07-escenarios.md` (`### 2.4`), `packs/toolkit/skills/README.md`,
  `packs/toolkit/adapters/README.md`, `packs/toolkit/README.md` y
  `docs/en/06-concurrency-metrics-and-ide-adapters.md`.

## [1.8.0] — 2026-11-30

### Añadido

- **Trinquete (*ratchet*) en `rsdd lint` (`VER-R12`)**: nuevos flags
  `--baseline <ruta>` y `--update-baseline <ruta>` con huellas estables sin
  número de línea (`code|file|detail`) y multiplicidad (`Counter`), permitiendo
  adopción gradual en *brownfield* sin que la deuda heredada bloquee CI mientras
  cualquier hallazgo nuevo falla y el trinquete nunca sube.
- **Detección automática de stack (`rsdd detect`, `VER-R12`)**: escaneo en solo
  lectura (Python, Node/TS, Java Maven/Gradle, Go, Rust, linters y CI) que
  sugiere comandos de Capa 1 para `spec/CONSTITUTION.md` (integrado también en
  `rsdd-bootstrap`).
- **Verificación criptográfica del candidato congelado (`VER-R11`)**: nuevo flag
  `rsdd conformance --verify-diff-hash` que recomputa el `sha256` de
  `git diff base..head` y falla si no coincide con `evidence.md`.
- `.gitignore` actualizado con `*.egg-info/`, `dist/` y `build/`; documentación
  ES/EN y 4 nuevos tests en `test_rsdd_engine.py` y `test_rsdd_cli.py`.

## [1.7.0] — 2026-11-30

### Añadido

- **4 *Agent Skills* estándar (`agentskills.io`, `AGT-R08`)**: nuevas skills
  `rsdd-bootstrap`, `rsdd-propose`, `rsdd-review` y `rsdd-close` en
  `packs/toolkit/skills/`, instalables mediante `rsdd init --adapter agents-skills`
  (`.agents/skills/`), `--adapter claude-skills` (`.claude/skills/`) y
  `--adapter all`, empaquetadas en `pyproject.toml`.
- ***Implementation Repair Brief* y seguridad acotada al diff (`VER-R12`)**:
  `rsdd review pack` (`review_pack_version: "1.1"`) incorpora `exposure`,
  `security_checklist` condicional de 5 ítems cuando `E >= 1`, y plantilla de
  veredicto (`accept` / `revise` / `block`) con *Implementation Repair Brief*
  autocontenido para sesiones limpias de reparación.
- Refuerzo ergonómico en `packs/toolkit/prompts/` (`entrevista-cambio.md`,
  `asistente-cierre.md`), documentación ES/EN y 2 nuevos tests en
  `test_rsdd_engine.py` y `test_rsdd_cli.py`.

## [1.6.0] — 2026-11-30

### Añadido

- **Checks deterministas contra antipatrones (`VER-R08`, `VER-R12`)**:
  - `scripts/rsdd_check.py`: exige tabla de `Puertas deterministas` con
    comando ejecutable y resultado sin fallo cuando `check_pending=True`, y
    rechaza autorrevisión cuando `Responsable` y `Revisor` son idénticos
    (`INV-05`).
  - `packs/toolkit/cli/rsdd_engine.py` (`evidence build`): añade campos
    opcionales `implementer` (`Esquema B`/`C`, manteniendo `schema_version`
    `"1.3"`) y `exit_code` en `gates[]`, rechazando puertas sin comando o
    autorrevisión (`implementer == review.reviewer`).
  - `rsdd review check-scope`: detecta deriva de spec durante BUILD
    (`SPEC-DRIFT-DURING-BUILD` si el diff toca `spec/specs/` o
    `proposal.md`/`design.md`/deltas aprobados), añade el flag explícito
    `--allow-spec-drift` y emite código máquina-legible en cada violación.
  - **Regla de falsabilidad**: incorporada en `docs/08-antipatrones.md` (junto
    al nuevo antipatrón `#19. Deriva de spec durante la implementación`),
    `docs/12-evidencia-ejecutable.md`, `docs/05-verificacion.md`,
    `docs/en/03-verification-evidence-and-agents.md`, `templates/evidence.md` y
    como 6.ª pregunta adversarial en `rsdd review pack`.
- Limpieza de 4 tests duplicados en `packs/toolkit/cli/test_rsdd_engine.py` y
  nuevos tests en `test_rsdd_check.py`, `test_rsdd_engine.py` y
  `test_rsdd_cli.py`.

## [1.5.1] — 2026-11-28

### Corregido

- Actualizado `README.md` con `examples/todo-api/` en el árbol de estructura y
  el resumen de versiones `v1.1.0`–`v1.5.0` en la sección *Estado y hoja de
  ruta* (coherente con el paquete `rsdd-cli` en PyPI).

## [1.5.0] — 2026-11-28

### Añadido

- **Ejemplo ejecutable completo (`examples/todo-api/`)**: código en Python 3
  estándar (`src/todo_service.py`), 6 tests `unittest` reales
  (`tests/test_todo_service.py`), `/spec` completo y cambio
  `001-gestion-tareas` archivado (`RUNTIME-COMPLIANT` y `lint`-clean),
  verificado en `.github/workflows/rsdd.yml`.
- **Publicación PyPI sin credenciales estáticas**: metadatos completos en
  `pyproject.toml` (`keywords`, `classifiers`, `[project.urls]`), workflow
  `.github/workflows/publish-pypi.yml` (build + `twine check` + smoke test de
  wheel + OIDC Trusted Publishing) y guía `docs/16-publicacion-pypi.md`.
- Actualización de `VER-R10` en `spec/specs/verificacion/spec.md`,
  `spec/ROADMAP.md` (Fase 10 `DONE`), `README.md`, `README.en.md` y tests en
  `packs/toolkit/cli/test_rsdd_cli.py`.

## [1.4.0] — 2026-11-28

### Añadido

- **Auditoría de calidad y revisión independiente (`VER-R12`)**:
  - `rsdd lint`: heurísticas de escenarios triviales/ambiguos en specs y
    auditoría estática AST/regex de tests con verde falso (tautologías, tests
    Python sin aserciones y skips sin motivo).
  - `rsdd review check-scope <id>`: control determinista de `allowed_paths`,
    `read_only_contracts` y solo lectura en `spec/archive/`.
  - `rsdd review pack <id>`: paquete adversarial de contexto limpio para Capa 3
    con checklist criterio por criterio y 5 preguntas adversariales.
- Actualización de `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`,
  `packs/toolkit/README.md` y `spec/ROADMAP.md` (Fase 9 `DONE`).
- 5 nuevos tests unitarios en `test_rsdd_engine.py` y `test_rsdd_cli.py`.

## [1.3.0] — 2026-11-28

### Añadido

- **Adaptadores ligeros por IDE/agente (`AGT-R08`)**: nuevo directorio
  `packs/toolkit/adapters/` (`claude`, `cursor`, `copilot`, `antigravity`),
  soporte `rsdd init --adapter <nombre|all>` en `rsdd.py` y empaquetado de datos
  en `pyproject.toml`.
- **Documentación internacional completa (`docs/en/`)**: nuevas guías
  `docs/en/05-brownfield-and-migration.md` y
  `docs/en/06-concurrency-metrics-and-ide-adapters.md`, más actualización de
  `docs/en/README.md` y `README.en.md`.
- Actualización de `spec/ROADMAP.md` (Fase 8 `DONE`, Fases 9 y 10 planificadas)
  y `packs/toolkit/README.md`.
- Nuevo test unitario en `packs/toolkit/cli/test_rsdd_cli.py`.

## [1.2.0] — 2026-11-28

### Añadido

- **Métricas ejecutables (`VER-R07`)**: nuevo subcomando
  `rsdd metrics [--spec-dir spec] [--json] [--out reporte.md]` y funciones
  `compute_metrics()` / `format_metrics_markdown()` en `rsdd_engine.py` (solo
  lectura sobre `/spec`, cero dependencias externas).
- Actualización de `VER-R07` en `spec/specs/verificacion/spec.md`,
  `docs/05-verificacion.md`, `packs/toolkit/README.md` y `spec/ROADMAP.md`
  (Fase 7 `DONE`).
- 3 nuevos tests unitarios en `test_rsdd_engine.py` y `test_rsdd_cli.py`.

## [1.1.0] — 2026-11-28

### Añadido

- **Concurrencia multi-PR sin conflictos en `STATE.md`**: nuevo subcomando
  `rsdd state sync [--spec-dir spec] [--check] [--json]` y función
  `sync_state()` en `rsdd_engine.py`, que reconstruyen determinísticamente
  `## 1. Cambios activos` desde `spec/changes/` y `spec/archive/` preservando
  intactas las secciones humanas `## 2`–`## 6` (también invocado al archivar).
- **Detección de colisiones entre cambios activos concurrentes** en
  `scripts/rsdd_check.py`: `ERROR` si dos cambios activos declaran `ADDED` para
  el mismo `DOM-RXX` en el mismo dominio, y `WARN` si ambos modifican o
  eliminan el mismo `DOM-RXX`.
- Actualización de `ART-R05`, `VER-R11`, `docs/07-escenarios.md` y
  `spec/ROADMAP.md` (Fases 6–8).
- 5 nuevos tests unitarios en `test_rsdd_check.py`, `test_rsdd_cli.py` y
  `test_rsdd_engine.py`.

## [1.0.0] — 2026-11-28

### Estabilización y hitos

- **Cierre de Fase 2 (validación en proyecto real)**: completados 3 cambios
  reales en Speklay y piloto (`001-rsdd-runtime-migration`,
  `002-rsdd-evidence-v063` y `002-rsdd-archive-conformance`) con `evidence.md` y
  conformidad `RUNTIME-COMPLIANT`. Se levanta la congelación temporal de features.
- **Cierre de Fase 5 (`v1.0.0`)**: especificación `R-SDD Core 1.0.0` y contratos
  públicos congelados (`runtime-conformance.md` `1.0.0`, `multi-repo-guide.md`
  `1.0.0`, `change-manifest.v1.md` `1.3.0`), respaldados por `ADR-0010` y 100%
  retrocompatibles con `0.6.x`.

### Añadido

- **Empaquetado CLI sin dependencias (`ADR-0004`)**: `pyproject.toml`
  (`dependencies = []`), paquetes Python (`__init__.py`), `_resolve_repo_root()`
  y flag `rsdd --version`.
- **Suite oficial `Runtime-Compliant`**: `contracts/conformance/` (5 tests
  ejecutables) integrada en `.github/workflows/rsdd.yml`.
- **Guías de adopción y migración**: `docs/14-adopcion-brownfield.md` y
  `docs/15-migracion-v1.md` (`0.x → 1.0.0`, `ADR-0003`).
- **Acabado de Fase 2**:
  - `rsdd_engine.py`: cálculo de `sha256` real del diff (`git diff base..head`)
    en `evidence build` (`diff_hash` en Esquema C) y registro automático del
    evento de archivo en `## 2. Última acción relevante` de `spec/STATE.md`.
  - `rsdd_check.py` y `close-check`: aviso (`WARN`) si un `log.md` `MERGED` o
    en cierre conserva placeholders (`[Tarea TXX]`, `[Fecha]`, `[Enlace a`).
  - Nuevos tests unitarios en `test_rsdd_check.py`, `test_rsdd_cli.py` y
    `test_rsdd_engine.py`.

## [0.6.3] — 2026-11-27

### Arreglado

- `packs/toolkit/cli/rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_engine.py`:
  corregido `REPO_ROOT = CLI_DIR.parents[2]` (evita `FileNotFoundError` al
  archivar un dominio nuevo sin spec viva previa).
- `_extract_constitution_gates`: filtrados los placeholders de plantilla con
  `[...]` o `<...>` (p. ej. `[comando, ej. npm test]`).
- `archive_change`: corregido el regex de `Estado final del cambio:` en
  `log.md` cuando conserva placeholders entre corchetes.

### Añadido

- Soporte opcional de `"tasks"` en `results.json` (`_apply_task_statuses`) y
  flags `--json` / `--json-out` en `rsdd evidence build` (`Esquema C` `1.3.0`
  en `contracts/change-manifest.v1.md`).
- Cierre honesto y atómico: `build_evidence` no declara archivado previo a
  `change archive`, y `archive_change` sella atómicamente `evidence.md`,
  `log.md` y la checklist de cierre de `tasks.md`.
- 4 nuevos tests unitarios en `packs/toolkit/cli/test_rsdd_engine.py`.

## [0.6.2] — 2026-11-27

### Arreglado

- `packs/toolkit/cli/rsdd_engine.py`: soporte de listas multilínea en
  `_extract_path_list` (`Rutas permitidas` y `Contratos de solo lectura`),
  limpieza automática de la fila del cambio archivado en `## 1. Cambios activos`
  de `spec/STATE.md` al ejecutar `change archive`, e higiene de
  `_clean_modified_block` para `Motivo del cambio:` multilínea.

### Añadido

- Extensión retrocompatible `1.2.0` (`schema_version: "1.2"`) de
  `contracts/change-manifest.v1.md` y `change export` incluyendo
  `acceptance_criteria` y `out_of_scope` (o `[]` si se omiten).
- Precondición de commit base con artefactos aprobados en
  `contracts/runtime-conformance.md` (`0.4`).
- 3 nuevos tests unitarios en `packs/toolkit/cli/test_rsdd_engine.py`.

## [0.6.1] — 2026-11-27

### Añadido

- Extensión retrocompatible `1.1.0` de `contracts/change-manifest.v1.md` y
  `packs/toolkit/cli/rsdd_engine.py`: `change export` incluye `objective`
  (desde `## 1. Por qué`) y `scope: { allowed_paths, read_only_contracts }`
  (campos opcionales en `templates/proposal.md`, devolviendo `[]` si se omiten),
  originado por el primer hallazgo real de la Fase 2 en Speklay.

## [0.6.0] — 2026-11-27

### Añadido

- Endurecimiento de `scripts/rsdd_check.py`: validación de deltas activos
  (`ADDED` no duplicado, `MODIFIED`/`REMOVED` existentes en spec viva),
  detección de ciclos y dependencias inexistentes en `tasks.md`, y aviso de
  cobertura delta → `Cubre:`.
- Nuevo motor determinista `packs/toolkit/cli/rsdd_engine.py` y subcomandos en
  `packs/toolkit/cli/rsdd.py`: `change export`, `change archive [--dry-run]`,
  `evidence build` (con detección de reescalado obligatorio, exit `2`) y
  `conformance`.
- Contrato público `contracts/change-manifest.v1.md` y `ADR-0009`.
- Nuevo requisito `VER-R11` en `spec/specs/verificacion/spec.md`.
- 4 tests en `scripts/test_rsdd_check.py` y 6 tests en
  `packs/toolkit/cli/test_rsdd_engine.py`.

### Notas

- Se establece congelación de nuevas features hasta completar la Fase 2 del
  `spec/ROADMAP.md` (validación en proyectos reales).

## [0.5.0] — 2026-11-27

### Añadido

- Pack opcional `packs/studio/`: UI local *local-first* sobre `/spec` en Python 3
  estándar + HTML/CSS/JS vanilla (cero dependencias externas, bind en
  `127.0.0.1`, solo lectura en `spec/archive/`), suite `test_studio.py` y CI
  aislado en `.github/workflows/studio.yml`.
- Traducción al inglés en `README.en.md` y `docs/en/` (4 guías consolidadas,
  cerrando `P02` y manteniendo español canónico según `ADR-0002`).
- Guía multi-repositorio `contracts/multi-repo-guide.md` y contrato de evento de
  ejemplo `contracts/examples/account-lockout.v1.md`.
- `ADR-0008` y actualización de `ART-R06` y `VER-R10`.

## [0.4.0] — 2026-11-27

### Añadido

- CLI ligera opcional `packs/toolkit/cli/rsdd.py` en biblioteca estándar de
  Python 3 (`init`, `check`, `classify`, `change new`, `change close-check` y
  `status`) delegando la validación en `scripts/rsdd_check.py`.
- GitHub Composite Action reutilizable en `packs/toolkit/action/action.yml` y
  dogfooding en `.github/workflows/rsdd.yml`.
- Suite de tests unitarios `packs/toolkit/cli/test_rsdd_cli.py` (5 tests).
- Ampliación de `VER-R10` en `spec/specs/verificacion/spec.md` con `close-check`
  y validación mediante acción de CI.

## [0.3.0] — 2026-11-26

### Añadido

- Arquitectura modular por capas opcionales (`MET-R09`, `VER-R10`, `ADR-0007`) y
  activación de `spec/ROADMAP.md`.
- Contrato público agnóstico `contracts/runtime-conformance.md` para motores de
  ejecución externos (`Runtime-Compliant`).
- Pack opcional `packs/delivery/` en Markdown puro para Nivel 3 (`brief`,
  `prd`, `architecture`, `epic` y flujo `discovery-a-cambios`).
- Pack opcional `packs/toolkit/prompts/` con 4 flujos conversacionales para
  entrevistar y redactar artefactos R-SDD.
- Flag `--check-links` en `scripts/rsdd_check.py`, 3 tests unitarios adicionales
  en `scripts/test_rsdd_check.py` y ejecución en CI.
- Nuevo capítulo `docs/13-capas-y-extensiones.md` y asignación de `Roberto Lavalle`
  como owner de los 4 dominios normativos.

## [0.2.1] — 2026-11-26

### Añadido

- Licencia formal **MIT** (`LICENSE` y `ADR-0006`) a nombre de Roberto Lavalle,
  cerrando `P01`.
- `ADR-0005` documentando `evidence.md` como artefacto separado.
- Suite de tests unitarios `scripts/test_rsdd_check.py` (`unittest`, sin
  dependencias) y ejecución en CI junto con prueba de `scripts/init-rsdd.sh`.

### Corregido

- `scripts/rsdd_check.py` permite cambios Nivel 2 en `DRAFT`/`CLARIFYING` sin
  `evidence.md` (emite aviso, no error), valida la tabla real de
  `Matriz de aceptación`, exige fecha `YYYY-MM-DD` en `Última sincronización` y
  valida `evidence.md` en `spec/archive/` cuando existe.
- Eliminada la duplicación de la tabla de riesgo observado entre
  `templates/proposal.md` y `templates/evidence.md`.
- Aclarados `ART-R09`, `ART-R10`, `VER-R08`, `docs/12-evidencia-ejecutable.md` y
  `.github/PULL_REQUEST_TEMPLATE.md`.

## [0.2.0] — 2026-11-26

### Añadido

- Expediente de evidencia `evidence.md` obligatorio en Nivel 2+.
- Candidato congelado y matriz de aceptación criterio → verificación → evidencia.
- Riesgo observado y reescalado al cerrar; el nivel nunca baja.
- Hallazgos de revisión con ID, evidencia y disposición.
- Registro de supuestos del agente con riesgo y evidencia.
- Sincronización declarada en specs vivas y `STATE.md`.
- Nuevo manual `docs/12-evidencia-ejecutable.md`.
- Validación estructural ampliada en `scripts/rsdd_check.py`.
- Ejemplo mínimo actualizado con evidencia y riesgo observado.

## [0.1.0] — 2026-11-26

### Añadido

- Fundación de R-SDD como metodología y especificación normativa.
- Modelo de artefactos: `CONSTITUTION.md`, `PROJECT.md`, `STATE.md`,
  `GLOSSARY.md`, specs vivas, cambios con deltas, ADRs y archivo.
- Escalado por riesgo con cinco ejes (A–E), regla de override y reescalado en
  caliente.
- Ciclo de nueve pasos con criterios de salida.
- Verificación en tres capas y puertas deterministas.
- Protocolo de agentes: estados, autonomía, roles, permisos y formatos de
  escalado/handoff.
- Kit de plantillas copiables.
- Ejemplo mínimo completo con un cambio cerrado.
- Scripts de inicialización para PowerShell y bash.
- Validador determinista `scripts/rsdd_check.py` y workflow de CI.
- ADRs de fundación, dogfooding y versionado.

### Notas

- La licencia está pendiente de decisión.
- La traducción al inglés se planifica para una versión futura.
