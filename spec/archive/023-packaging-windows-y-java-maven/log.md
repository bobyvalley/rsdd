<!-- R-SDD · log.md · Diario del cambio 023-packaging-windows-y-java-maven -->

# LOG — 023-packaging-windows-y-java-maven

Estado final del cambio: MERGED

## Registro cronológico

- **2026-12-19**: Cambio Nivel 2 `023-packaging-windows-y-java-maven` creado, diseñado, planificado en 7 tareas atómicas (`T01`..`T07`) y aprobado para implementación (Paso 7) a partir de los hallazgos reales en `mybusinessprospectingtool` (`RSDD-IMP-01`..`RSDD-IMP-06`).
- **2026-12-19**: `ready-check` en verde. Implementadas y verificadas en TDD las tareas `T01`..`T07`:
  - `T01`: `_import_engine()`, imports de paquete `packs.toolkit.cli.*` / `scripts.rsdd_check` y resolución multi-entorno (`rsdd/_data`, `sys.prefix`, `site.USER_BASE`, `sys.base_prefix`, `importlib.metadata`) en `rsdd.py` y `rsdd_engine.py` + 3 tests unitarios.
  - `T02`: Paquete raíz `rsdd/__init__.py` y `rsdd/__main__.py` (`python -m rsdd`), `pyproject.toml` actualizado a `1.13.0` + smoke test real de wheel en `venv` temporal fuera del repo.
  - `T03`: `lint_quality` ampliado a `*IT.java`, `*Tests.java` y detección ligera de métodos `@Test` Java vacíos o sin aserciones (`TEST-NO-ASSERTION`), ignorando comentarios/strings y `@Test(expected=...)`.
  - `T04`: `detect_stack` inspecciona `pom.xml` (Failsafe/Testcontainers → `mvn verify`, ArchUnit → `Arquitectura`, Checkstyle/SpotBugs/Spotless → `Lint`, respetando `mvn` vs `./mvnw`).
  - `T05`: `_is_greenfield_with_active_deltas` en `scripts/rsdd_check.py` para evitar falso `WARN` en proyectos *greenfield* con deltas `ADDED` activos antes del primer `archive`.
  - `T06`: Smoke test de wheel añadido a `.github/workflows/rsdd.yml`; `VERSION`, `CHANGELOG.md`, `README.md` y `README.en.md` sincronizados en `1.13.0`.
  - `T07`: Suite completa en verde (`scripts` 24/24, `packs/toolkit/cli` 61/61, `contracts/conformance` 5/5, `examples/todo-api` 6/6, `check --strict --check-links`, `lint`, `review check-scope`). Candidato congelado en árbol de trabajo local pendiente de revisión independiente (`rsdd-review`). No se ha hecho `git push` ni `change archive`.
- **2026-12-19**: Revisión independiente Capa 3 (`rsdd-review`) devolvió `REVISE` con hallazgos `[H01]`–`[H06]`. Aplicado el Repair Brief completo (`setuptools` en CI, `_import_rsdd_check()` anti-sombreo CWD, text blocks/char literals/`@DisplayName`/`verifyNoInteractions` en `_lint_java_empty_tests`, `sysconfig`/`--target` en `_candidate_data_roots()`, caso negativo `archive/` en greenfield y comandos sin truncar en `evidence.md`). Re-ejecutada toda la suite en verde (97/97 tests, `check --strict --check-links` 0/0, `lint --strict` 0/0/0) y reenviado al revisor independiente para veredicto final.
