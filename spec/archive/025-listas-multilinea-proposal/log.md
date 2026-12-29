<!-- R-SDD · log.md · 025-listas-multilinea-proposal -->

# LOG — 025-listas-multilinea-proposal

Estado final del cambio: MERGED

## Registro cronológico

- **2026-12-29**: Creado cambio Nivel 2 `025-listas-multilinea-proposal` (`v1.14.1`) con `proposal.md`, `design.md`, delta `specs/verificacion/spec.md` (`[VER-R15]`), `tasks.md` (`T01`–`T06`) y borrador de `evidence.md`. Revisada la solución de referencia y añadido ajuste `_indent_width()` (`expandtabs(4)`) en `design.md` para cubrir sangría mixta espacios/tabuladores en el caso 12, más cobertura E2E de `read_only_contracts` (`CONTRACT-READONLY`) en `check_diff_scope`. Queda listo para aprobación humana y paso a implementación.
- **2026-12-29**: Aprobado por Roberto Lavalle (`Estado: APPROVED`, `D01`–`D03` aceptadas). `rsdd change ready-check 025-listas-multilinea-proposal` OK (`exit=0`).
- **2026-12-29**: **T01 (TDD previo)**: añadidos 13 tests unitarios + 2 tests E2E en `packs/toolkit/cli/test_rsdd_engine.py`. Ejecutado `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`: `Ran 82 tests in 46.138s`, `FAILED (failures=9)`. Fallaron exactamente: `case01`, `case02`, `case03`, `case04`, `case11`, `case12`, `case13`, `test_export_change_manifest_reads_multiline_scope_and_commands` y `test_check_diff_scope_enforces_multiline_allowed_paths_and_readonly_contracts`. Los 6 casos guarda (`case05`–`case10`) y los 67 tests existentes pasaron.
- **2026-12-29**: Implementadas `T02` (`rsdd_engine.py`), `T03` (`contracts/change-manifest.v1.md`, `docs/05-verificacion.md`, `docs/06-agentes.md`), `T04` (`VERSION`, `pyproject.toml`, `CHANGELOG.md` → `1.14.1`) y `T05` (puertas deterministas: 82/82 CLI + wheel smoke `1.14.1`, 24/24 `scripts`, 5/5 `contracts/conformance`, 6/6 `examples/todo-api`, `rsdd_check.py --strict --check-links` 0 errores, `rsdd lint` limpio, `check-scope` OK en 12 archivos, `init-rsdd.ps1` OK, `git diff --check` OK). Candidato congelado (`sha256:5fbd7edad8dc251635a54fb8cef08d00e39ab00cfca74743dbca355ce8a94b14`) y enviado a revisión independiente Capa 3.
- **2026-12-29**: Revisión independiente Capa 3 (`subagent:6eae925b-f02a-4526-8d61-0b8d1d49e21f`) emite **`ACCEPT`** (`HIGH=0, MEDIUM=0, LOW=2`: `[H01]` preexistente no bloqueante en `if sub_m:` sin `and not unrestricted`, `[H02]` transitorio en `STATE.md` resuelto al archivar). Ejecutando cierre Paso 9 (`close-check` + `change archive`).
