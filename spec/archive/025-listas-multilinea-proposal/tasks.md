<!-- R-SDD · tasks.md · Nivel: 2 · 025-listas-multilinea-proposal -->

# TASKS — 025-listas-multilinea-proposal (v1.14.1)

- [x] T01  Confirmar que `proposal.md` está en `Estado: APPROVED` (aprobación humana previa) y escribir en `packs/toolkit/cli/test_rsdd_engine.py` los 13 tests unitarios (un test por caso de `_extract_path_list` según `design.md` §3A) más los 2 tests E2E (`export_change_manifest` y `check_diff_scope` con `allowed_paths` y `read_only_contracts` multilínea). Ejecutar `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` ANTES de tocar `rsdd_engine.py` y registrar en `log.md` los tests que fallan (casos 1–4, 11–13 y E2E)
      Cubre: [VER-R15]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` falla exactamente en los nuevos tests esperados antes del fix y 0 tests existentes se modifican
      Dependencias: Ninguna
      Asignable a: agente-testing
      Estado: DONE

- [x] T02  Implementar `_indent_width`, `_is_unrestricted`, `_is_continuation_path_line` y actualizar `_extract_path_list` (reutilizando `_is_unrestricted` dentro de `_parse_tokens`) en `packs/toolkit/cli/rsdd_engine.py` exactamente según `design.md` §2
      Cubre: [VER-R15]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py"` pasa con `exit=0` (100 % de tests nuevos y existentes en verde)
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T03  Documentar el formato multilínea con comillas invertidas (y la exclusión intencionada de continuaciones sin comillas invertidas) en `contracts/change-manifest.v1.md`, `docs/05-verificacion.md` y `docs/06-agentes.md` sin alterar `schema_version` (`1.2`) ni `templates/proposal.md`
      Cubre: [VER-R15]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` y `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .` pasan con `exit=0`
      Dependencias: [T02]
      Asignable a: agente-docs
      Estado: DONE

- [x] T04  Subir la versión a `1.14.1` en `VERSION`, `pyproject.toml` y `CHANGELOG.md` (entrada `### Corregido` referenciando `VER-R15`), comprobar con `git grep` que no queden otras referencias vigentes a `1.14.0` y verificar `python packs/toolkit/cli/rsdd.py --version`
      Cubre: [VER-R15]
      Verificación: `python packs/toolkit/cli/rsdd.py --version` imprime `rsdd 1.14.1` y los tests de wheel smoke en `test_rsdd_cli.py` pasan con `exit=0`
      Dependencias: [T02, T03]
      Asignable a: agente-backend
      Estado: DONE

- [x] T05  Ejecutar todas las puertas deterministas de verificación (`packs/toolkit/cli`, `scripts`, `contracts/conformance`, `examples/todo-api`, `rsdd_check.py --strict --check-links`, `examples/minimal/spec`, `rsdd lint`, `rsdd review check-scope 025-listas-multilinea-proposal --files ...` sobre los archivos de implementación, inicializador `init-rsdd.ps1`/`init-rsdd.sh` en directorio temporal y `git diff --check`), actualizar `evidence.md` y `log.md` con resultados reales y congelar candidato generando `rsdd review pack 025-listas-multilinea-proposal`
      Cubre: [VER-R15]
      Verificación: Todas las puertas deterministas ejecutan con `exit=0` y `check-scope` sobre los archivos de implementación devuelve `compliant: true` (nota: sin commit previo de la planificación, `proposal.md`/`design.md`/`specs/` aparecen como untracked en `git status`)
      Dependencias: [T01, T02, T03, T04]
      Asignable a: agente-testing
      Estado: DONE

- [x] T06  Ejecutar revisión independiente Capa 3 (`INV-05`: subagente revisor en solo lectura con contexto limpio o revisión humana; nunca auto-revisión), resolver hallazgos si los hubiera, completar `evidence.md` y `log.md`, validar con `rsdd change close-check 025-listas-multilinea-proposal`, archivar con `rsdd change archive 025-listas-multilinea-proposal` (sin tocar otros cambios en `spec/archive/`) y re-ejecutar las puertas finales sin hacer commit, push, tag ni publicar en PyPI
      Cubre: [VER-R15]
      Verificación: Revisión independiente `ACCEPT`, `close-check` OK, `change archive` OK, `rsdd_check.py --strict --check-links` y `unittest` en verde (`exit=0`)
      Dependencias: [T05]
      Asignable a: agente-revisor / agente-cierre
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada por identidad distinta al implementador, `INV-05`)
- [x] `evidence.md` completo con candidato congelado, matriz de aceptación y riesgo observado
- [x] Desviaciones, evidencia TDD previa y notas registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/verificacion/spec.md` vía `rsdd change archive`
- [x] Carpeta movida a `/spec/archive/025-listas-multilinea-proposal`
- [x] `STATE.md` actualizado y verificado con `rsdd state sync --check`
