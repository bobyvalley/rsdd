# TASKS — [014-calidad-semantica-y-revision] Auditoría de calidad de specs/tests y paquete de revisión

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `014-calidad-semantica-y-revision`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Implementar `lint_quality()`, `check_diff_scope()` y `build_review_pack()` en `rsdd_engine.py`
      Cubre: [VER-R12, VER-R04, AGT-R03, AGT-R04]
      Verificación: `test_lint_quality_*`, `test_check_diff_scope_*` y `test_build_review_pack_*` en verde
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T03  Añadir subcomandos `rsdd lint` y `rsdd review {pack,check-scope}` en `rsdd.py`
      Cubre: [VER-R12]
      Verificación: `rsdd lint`, `rsdd review check-scope` y `rsdd review pack`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Ampliar tests en `test_rsdd_engine.py` y `test_rsdd_cli.py`
      Cubre: [VER-R02, VER-R03, VER-R12]
      Verificación: las 4 suites `unittest` en verde
      Dependencias: [T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T05  Actualizar `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `packs/toolkit/README.md` y `spec/ROADMAP.md`
      Cubre: [VER-R12, ART-R06]
      Verificación: enlaces válidos (`--check-links`) y Fase 9 `DONE`
      Dependencias: [T03]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Actualizar `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md` y `spec/STATE.md`
      Cubre: [ART-R10]
      Verificación: coherencia `1.4.0`
      Dependencias: [T04, T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R12]
      Verificación: `rsdd lint`, 4 suites `unittest`, `state sync --check`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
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
- [x] Carpeta movida a `/spec/archive/014-calidad-semantica-y-revision`
- [x] `STATE.md` actualizado
