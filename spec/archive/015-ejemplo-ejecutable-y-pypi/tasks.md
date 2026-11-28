# TASKS — [015-ejemplo-ejecutable-y-pypi] Ejemplo ejecutable completo y publicación en PyPI

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `015-ejemplo-ejecutable-y-pypi`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Crear ejemplo ejecutable `examples/todo-api/` (código, tests y `/spec` cerrado)
      Cubre: [VER-R10, VER-R03, VER-R12, ART-R01]
      Verificación: 6 tests `unittest`, `rsdd_check`, `state sync --check`, `conformance` y `lint --strict`
      Dependencias: [T01]
      Asignable a: [agente-implementador]
      Estado: DONE

- [x] T03  Completar `pyproject.toml`, crear `.github/workflows/publish-pypi.yml` y actualizar `rsdd.yml`
      Cubre: [VER-R10]
      Verificación: metadatos PyPI válidos y CI actualizado
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Crear `docs/16-publicacion-pypi.md` y actualizar `README.md`, `README.en.md` y `ROADMAP.md`
      Cubre: [ART-R06]
      Verificación: enlaces válidos (`--check-links`) y Fase 10 `DONE`
      Dependencias: [T03]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T05  Ampliar tests en `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [VER-R02, VER-R03, VER-R10]
      Verificación: `test_todo_api_example_is_runtime_compliant_and_lint_clean` en verde
      Dependencias: [T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T06  Actualizar `VERSION`, `CHANGELOG.md` y `spec/STATE.md`
      Cubre: [ART-R10]
      Verificación: coherencia `1.5.0`
      Dependencias: [T04, T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R10]
      Verificación: 5 suites `unittest`, `rsdd lint`, `state sync --check`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
      Dependencias: [T06]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/015-ejemplo-ejecutable-y-pypi`
- [x] `STATE.md` actualizado
