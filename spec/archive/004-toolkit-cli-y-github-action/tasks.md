# TASKS — [004-toolkit-cli-y-github-action] Toolkit ejecutable (CLI ligera y GitHub Action)

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear carpeta y artefactos base de `004-toolkit-cli-y-github-action`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos creados según plantillas
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar `spec/specs/verificacion/spec.md` con escenarios de `close-check` y Action CI
      Cubre: [VER-R10, ART-R10]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [T01]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T03  Implementar CLI ligera `packs/toolkit/cli/rsdd.py` (6 subcomandos en biblioteca estándar)
      Cubre: [MET-R09, VER-R10, ART-R08, ART-R09]
      Verificación: `--help`, `status`, `classify`, `check`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T04  Crear GitHub Composite Action `packs/toolkit/action/`
      Cubre: [MET-R09, VER-R10]
      Verificación: YAML válido y dogfooding en `.github/workflows/rsdd.yml`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T05  Crear suite `packs/toolkit/cli/test_rsdd_cli.py` y actualizar CI
      Cubre: [VER-R02, VER-R03, VER-R10, MET-R09]
      Verificación: ambas suites `unittest` en verde
      Dependencias: [T03, T04]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T06  Actualizar documentación (`packs/toolkit/`, `docs/13`, `README.md`, `scripts/README.md`)
      Cubre: [MET-R09, ART-R08, VER-R10]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T03, T04]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T07  Ejecutar verificación completa (Capas 1, 2 y 3) incluyendo `close-check`
      Cubre: [VER-R01, VER-R05, ART-R09]
      Verificación: todas las puertas deterministas y tests en verde
      Dependencias: [T02, T03, T04, T05, T06]
      Asignable a: [agente-verificación]
      Estado: DONE

- [x] T08  Completar `evidence.md`, actualizar `ROADMAP`/`VERSION`/`CHANGELOG`/`STATE` y archivar
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05]
      Verificación: todas las puertas en verde tras archivar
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
- [x] Carpeta movida a `/spec/archive/004-toolkit-cli-y-github-action`
- [x] `STATE.md` actualizado
