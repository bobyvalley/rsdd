# TASKS — [006-motor-determinista-deltas-y-manifiesto] Motor determinista de deltas, manifiesto ejecutable y conformidad

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `006-motor-determinista-deltas-y-manifiesto` y `ADR-0009`
      Cubre: [MET-R05, ART-R01, ART-R07]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar `spec/specs/verificacion/spec.md` (`VER-R11`) y crear `contracts/change-manifest.v1.md`
      Cubre: [VER-R11, ART-R10, MET-R09]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [T01]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T03  Endurecer `scripts/rsdd_check.py` (deltas activos, grafo acíclico de tareas, cobertura)
      Cubre: [VER-R02, VER-R11, ART-R03, ART-R04]
      Verificación: `rsdd_check.py --spec-dir spec --strict` y tests de `T06`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Crear motor determinista `packs/toolkit/cli/rsdd_engine.py`
      Cubre: [VER-R11, ART-R03, ART-R09, MET-R08, MET-R09]
      Verificación: importación limpia y tests unitarios en `T06`
      Dependencias: [T03]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T05  Exponer `change export`, `change archive`, `evidence build` y `conformance` en `rsdd.py`
      Cubre: [VER-R11, MET-R09]
      Verificación: `python packs/toolkit/cli/rsdd.py --help`
      Dependencias: [T04]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T06  Ampliar `scripts/test_rsdd_check.py` y crear `packs/toolkit/cli/test_rsdd_engine.py`
      Cubre: [VER-R02, VER-R03, VER-R11]
      Verificación: las 3 suites `unittest` en verde
      Dependencias: [T03, T04, T05]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T07  Actualizar documentación (`packs/toolkit/`, `contracts/`, `docs/12`, `docs/13`, `README.md`, `README.en.md`)
      Cubre: [VER-R11, MET-R09, ART-R08]
      Verificación: `rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T08  Actualizar `spec/ROADMAP.md`, `VERSION`, `CHANGELOG.md` y `spec/STATE.md` (congelación hasta Fase 2)
      Cubre: [ART-R10, MET-R05]
      Verificación: coherencia de versión `0.6.0` y nota de congelación
      Dependencias: [T07]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T09  Verificación completa, completar `evidence.md`, archivar y validar `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R11]
      Verificación: 3 suites `unittest`, `rsdd_check.py --strict --check-links`, `close-check`, `conformance` tras archivar, `examples/minimal` e `init-rsdd.ps1`
      Dependencias: [T06, T08]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/006-motor-determinista-deltas-y-manifiesto`
- [x] `STATE.md` actualizado
