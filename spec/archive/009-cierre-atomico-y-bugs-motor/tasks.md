# TASKS — [009-cierre-atomico-y-bugs-motor] Cierre atómico y corrección de bugs del motor

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `009-cierre-atomico-y-bugs-motor`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar `contracts/change-manifest.v1.md` y `contracts/README.md` (`1.3.0`)
      Cubre: [VER-R10, VER-R11]
      Verificación: enlaces relativos válidos y esquema `1.3.0`
      Dependencias: [T01]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T03  Corregir y ampliar `packs/toolkit/cli/rsdd_engine.py` y `packs/toolkit/cli/rsdd.py`
      Cubre: [VER-R11, VER-R05, AGT-R04]
      Verificación: `REPO_ROOT`, `_extract_constitution_gates`, `_apply_task_statuses`, `Esquema C` y cierre atómico
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Ampliar `packs/toolkit/cli/test_rsdd_engine.py`
      Cubre: [VER-R02, VER-R03, VER-R11, VER-R05]
      Verificación: las 3 suites `unittest` en verde
      Dependencias: [T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T05  Actualizar `VERSION`, `CHANGELOG.md`, `README.md`, `README.en.md` y `spec/STATE.md`
      Cubre: [ART-R10]
      Verificación: coherencia `0.6.3`
      Dependencias: [T04]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R11]
      Verificación: 3 suites `unittest`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
      Dependencias: [T05]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/009-cierre-atomico-y-bugs-motor`
- [x] `STATE.md` actualizado
