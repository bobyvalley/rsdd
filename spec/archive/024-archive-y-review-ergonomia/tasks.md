<!-- R-SDD · tasks.md · Nivel: 2 · 024-archive-y-review-ergonomia -->

# TASKS — 024-archive-y-review-ergonomia (v1.14.0)

- [x] T01  Escribir tests de regresión (TDD) en `packs/toolkit/cli/test_rsdd_engine.py` y `test_rsdd_cli.py` para: (1) `archive_change` sobre dominio nuevo con `DOM-R01`/`DOM-R02` + `lint --strict` sin `SPEC-TRIVIAL-SCENARIO`, (2) `check_diff_scope` con directorio untracked (`-uall`) y `STATE.md` sincronizado vs desfasado vs `--strict-state`, (3) `export_change_manifest` y `build_review_pack` respetando escalado deliberado a Nivel 2 y calculando `diff_hash` real del working tree con archivos untracked
      Cubre: [VER-R14]
      Verificación: Los nuevos tests reproducen los 4 bugs fallando antes del fix
      Dependencias: Ninguna
      Asignable a: agente-testing
      Estado: DONE

- [x] T02  Implementar `_scaffold_new_living_spec` en `packs/toolkit/cli/rsdd_engine.py` y conectarlo en `archive_change` para limpiar placeholders de `templates/spec-viva.md` antes de aplicar deltas `ADDED`
      Cubre: [VER-R14]
      Verificación: `python -m unittest packs.toolkit.cli.test_rsdd_engine` en verde para los tests de `archive_change`
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T03  Actualizar `check_diff_scope` (`git status --porcelain -uall` y `allow_state_sync=True`) en `rsdd_engine.py` y exponer `--strict-state` en `packs/toolkit/cli/rsdd.py`
      Cubre: [VER-R14]
      Verificación: Tests de `check_diff_scope` y CLI `review check-scope` en verde
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T04  Actualizar `export_change_manifest` (`max(classified, declared)`) y `build_review_pack` + `_compute_working_tree_hash` en `rsdd_engine.py`
      Cubre: [VER-R14]
      Verificación: Tests de `export_change_manifest` y `build_review_pack` en verde
      Dependencias: [T01]
      Asignable a: agente-backend
      Estado: DONE

- [x] T05  Actualizar `VERSION` (`1.14.0`), `pyproject.toml` (`1.14.0`) y `CHANGELOG.md`, ejecutar todas las suites de tests (incluyendo `test_wheel_install_smoke_in_isolated_venv`, `contracts/conformance`, `examples/todo-api`, `rsdd_check --strict --check-links`, `rsdd lint`), actualizar `evidence.md`/`log.md` y congelar candidato para revisión independiente Capa 3
      Cubre: [VER-R14]
      Verificación: Todas las suites de `unittest` y `rsdd_check.py --strict --check-links` pasan con `exit=0`
      Dependencias: [T02, T03, T04]
      Asignable a: agente-testing
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada — `ACCEPT` en Ronda 2)
- [x] `evidence.md` completo con candidato congelado y resultados reales
- [x] Desviaciones y notas registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/verificacion/spec.md` vía `rsdd change archive`
- [x] Carpeta movida a `/spec/archive/024-archive-y-review-ergonomia`
- [x] `STATE.md` actualizado y verificado con `rsdd state sync --check`
