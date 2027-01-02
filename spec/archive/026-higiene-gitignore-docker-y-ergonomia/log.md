<!-- R-SDD · log.md · 026-higiene-gitignore-docker-y-ergonomia -->

# LOG — 026-higiene-gitignore-docker-y-ergonomia

Estado final del cambio: MERGED

## Registro cronológico

- **2027-01-02**: Abierto cambio Nivel 2 `026-higiene-gitignore-docker-y-ergonomia` (`v1.15.0`) a partir de los 10 hallazgos `FB-01`–`FB-10` recogidos en uso real (`MyNorthStar`), aprobado por Roberto Lavalle. Implementadas `T01`–`T04` en `scripts/rsdd_check.py`, `packs/toolkit/cli/rsdd.py`, `packs/toolkit/cli/rsdd_engine.py`, tests, plantillas, contrato, skills y docs.
- **2027-01-02**: Primera ejecución completa de suites reveló ajuste menor en test `test_detect_stack_and_lint_docker_unpinned_images_and_gitignore` (`upd["total"]` incluye también el hallazgo preexistente de `_setup_change_repo`), corregido en `test_rsdd_engine.py`. Preparando candidato congelado y revisión independiente Capa 3 (`T05`).
- **2027-01-02**: Revisión independiente Capa 3 Ronda 1 (`subagent:1cafeed7-d9eb-4457-921f-2bca3461ea81`) devolvió `revise` (`H01` HIGH, `H02`–`H04` MEDIUM, `H05`–`H06` LOW). Corregidos todos los hallazgos más el sombreo de `_import_engine()` frente a wheels previos en `site-packages`. Re-ejecutadas todas las suites: 126/126 tests OK (26 `scripts`, 5 `conformance`, 6 `todo-api`, 89 `packs/toolkit/cli` incl. wheel smoke `1.15.0`), `rsdd_check.py --strict --check-links` = 0 errores / 0 avisos, `rsdd lint` = HIGH=0/MEDIUM=0/LOW=0.
- **2027-01-02**: Revisión independiente Capa 3 Ronda 2 (`subagent:1cafeed7-d9eb-4457-921f-2bca3461ea81`) emite **`ACCEPT`** sobre `sha256:a7c41b3b1d2d5fb4c5ce4d5a4ec41652f351835d210185e86fcdfacc7629dc30` (`HIGH=0, MEDIUM=0, LOW=1 accepted`). Ejecutando cierre Paso 9 (`close-check`, `change archive`, `conformance`).
