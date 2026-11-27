# TASKS — [010-estabilizacion-v100] Estabilización Core v1.0.0 y Runtime Conformance

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear `ADR-0010` y cambio `010-estabilizacion-v100`
      Cubre: [MET-R05, ART-R01, ART-R06]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Implementar mejoras de Fase 2 en `rsdd_check.py`, `rsdd_engine.py` y `rsdd.py`
      Cubre: [VER-R11, VER-R05, VER-R02]
      Verificación: aviso de placeholders en `log.md`, `--version`, `sha256` real del diff y evento en `STATE.md`
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T03  Añadir empaquetado estándar sin dependencias (`pyproject.toml` y `__init__.py`)
      Cubre: [VER-R11, ART-R06]
      Verificación: `rsdd.py --version` y `python -m packs.toolkit.cli.rsdd --version`
      Dependencias: [T01]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Crear suite `contracts/conformance/`, congelar contratos `1.0.0` y actualizar CI
      Cubre: [VER-R10, VER-R11]
      Verificación: 5 tests de conformidad en verde en local y `.github/workflows/rsdd.yml`
      Dependencias: [T02, T03]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T05  Ampliar tests en `test_rsdd_check.py`, `test_rsdd_cli.py` y `test_rsdd_engine.py`
      Cubre: [VER-R02, VER-R03, VER-R11]
      Verificación: suites `unittest` en verde
      Dependencias: [T02, T03]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T06  Crear guías `docs/14-adopcion-brownfield.md` y `docs/15-migracion-v1.md`
      Cubre: [ART-R06]
      Verificación: enlaces válidos (`--check-links`) y sin marcas de terceros
      Dependencias: [T01]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Actualizar `VERSION`, `CHANGELOG.md`, `ROADMAP.md`, `STATE.md` y READMEs
      Cubre: [ART-R10, MET-R05]
      Verificación: coherencia `1.0.0` y cierre de Fase 2 y Fase 5
      Dependencias: [T04, T05, T06]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T08  Verificación completa, cierre automático (`change archive`) y `conformance`
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05, VER-R11]
      Verificación: 4 suites `unittest`, `rsdd_check.py --strict --check-links`, `conformance` e `init-rsdd.ps1`
      Dependencias: [T07]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/010-estabilizacion-v100`
- [x] `STATE.md` actualizado
