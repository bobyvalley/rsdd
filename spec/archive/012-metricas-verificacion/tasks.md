# TASKS — [012-metricas-verificacion] Métricas ejecutables de verificación (VER-R07)

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `012-metricas-verificacion`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Implementar `compute_metrics()` y `format_metrics_markdown()` en `rsdd_engine.py`
      Cubre: [VER-R07, VER-R11, ART-NF03]
      Verificación: `test_compute_metrics_*` en verde
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T03  Añadir subcomando `rsdd metrics` en `rsdd.py`
      Cubre: [VER-R07]
      Verificación: `rsdd.py metrics --spec-dir spec` y `--json`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Ampliar tests en `test_rsdd_engine.py` y `test_rsdd_cli.py`
      Cubre: [VER-R02, VER-R03, VER-R07]
      Verificación: las 4 suites `unittest` en verde
      Dependencias: [T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T05  Actualizar `docs/05-verificacion.md`, `packs/toolkit/README.md` y `spec/ROADMAP.md`
      Cubre: [VER-R07, ART-R06]
      Verificación: enlaces válidos (`--check-links`) y Fase 7 `DONE`
      Dependencias: [T03]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Actualizar `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md` y `spec/STATE.md`
      Cubre: [ART-R10]
      Verificación: coherencia `1.2.0`
      Dependencias: [T04, T05]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R07, VER-R11]
      Verificación: `rsdd metrics`, 4 suites `unittest`, `state sync --check`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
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
- [x] Carpeta movida a `/spec/archive/012-metricas-verificacion`
- [x] `STATE.md` actualizado
