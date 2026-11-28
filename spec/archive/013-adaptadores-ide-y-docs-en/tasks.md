# TASKS — [013-adaptadores-ide-y-docs-en] Adaptadores ligeros para IDEs/agentes y documentación en inglés

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `013-adaptadores-ide-y-docs-en`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Crear adaptadores ligeros copiables en `packs/toolkit/adapters/`
      Cubre: [AGT-R08, AGT-R01, AGT-NF02]
      Verificación: 4 adaptadores + `README.md` sin duplicar normativa
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T03  Añadir soporte `--adapter` en `packs/toolkit/cli/rsdd.py` y `pyproject.toml`
      Cubre: [AGT-R08]
      Verificación: `rsdd init --adapter ...` y `pyproject.toml`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Completar documentación internacional (`docs/en/05`, `06`, `README.md` y `README.en.md`)
      Cubre: [ART-R06]
      Verificación: enlaces válidos (`--check-links`)
      Dependencias: [T01]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T05  Ampliar tests en `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [VER-R02, VER-R03, AGT-R08]
      Verificación: `test_init_with_ide_adapters_and_no_overwrite_without_force` en verde
      Dependencias: [T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T06  Actualizar `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `ROADMAP.md`, `STATE.md`, `README.md` y `packs/toolkit/README.md`
      Cubre: [ART-R10, MET-R05]
      Verificación: coherencia `1.3.0` y Fase 8 `DONE`
      Dependencias: [T04, T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, AGT-R08]
      Verificación: 4 suites `unittest`, `state sync --check`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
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
- [x] Carpeta movida a `/spec/archive/013-adaptadores-ide-y-docs-en`
- [x] `STATE.md` actualizado
