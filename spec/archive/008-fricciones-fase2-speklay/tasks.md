# TASKS — [008-fricciones-fase2-speklay] Correcciones de fricciones reales de Fase 2

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `008-fricciones-fase2-speklay`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar `contracts/change-manifest.v1.md`, `contracts/runtime-conformance.md` y `contracts/README.md`
      Cubre: [VER-R10, VER-R11]
      Verificación: enlaces relativos válidos, esquema `1.2.0` y contrato `0.4`
      Dependencias: [T01]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T03  Actualizar `packs/toolkit/cli/rsdd_engine.py`
      Cubre: [VER-R11, VER-R05, AGT-R04]
      Verificación: `rsdd.py change export 008-fricciones-fase2-speklay`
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
      Verificación: coherencia `0.6.2`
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
- [x] Carpeta movida a `/spec/archive/008-fricciones-fase2-speklay`
- [x] `STATE.md` actualizado
