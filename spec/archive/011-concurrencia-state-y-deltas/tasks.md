# TASKS — [011-concurrencia-state-y-deltas] Concurrencia multi-PR y sincronización determinista de STATE.md

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `011-concurrencia-state-y-deltas`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Detección de colisiones concurrentes en `scripts/rsdd_check.py`
      Cubre: [VER-R11, ART-R05]
      Verificación: `test_concurrent_active_changes_*` en verde
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T03  Implementar `sync_state()` y `rsdd state sync [--check]`
      Cubre: [ART-R05, VER-R11]
      Verificación: `rsdd.py state sync --check`
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Ampliar tests en `test_rsdd_check.py`, `test_rsdd_cli.py` y `test_rsdd_engine.py`
      Cubre: [VER-R02, VER-R03, VER-R11, ART-R05]
      Verificación: las 4 suites `unittest` en verde
      Dependencias: [T02, T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T05  Actualizar `spec/ROADMAP.md`, `docs/07-escenarios.md` y `packs/toolkit/README.md`
      Cubre: [ART-R05, ART-R06]
      Verificación: enlaces válidos (`--check-links`)
      Dependencias: [T03]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Actualizar `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md` y `spec/STATE.md`
      Cubre: [ART-R10]
      Verificación: coherencia `1.1.0`
      Dependencias: [T04, T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R11]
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
- [x] Carpeta movida a `/spec/archive/011-concurrencia-state-y-deltas`
- [x] `STATE.md` actualizado
