# TASKS — [002-pulido-v021-y-licencia] Pulido v0.2.1 y licencia MIT

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear carpeta y artefactos iniciales de `002-pulido-v021-y-licencia`
      Cubre: [MET-R05, ART-R01]
      Verificación: artefactos creados según plantillas
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar specs vivas (`artefactos`, `verificacion`) y crear ADRs 0005 y 0006
      Cubre: [ART-R07, ART-R09, ART-R10, VER-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [T01]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T03  Añadir `LICENSE` (MIT) y cerrar `P01` en README, CONTRIBUTING, PROJECT y STATE
      Cubre: [ART-R10]
      Verificación: `LICENSE` presente y sin referencias pendientes de licencia
      Dependencias: [T01]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T04  Eliminar duplicación de riesgo observado en `templates/proposal.md` y alinear docs/PR
      Cubre: [ART-R08, ART-R09, ART-R10, VER-R08]
      Verificación: coherencia entre spec, `docs/12-evidencia-ejecutable.md`, plantillas y ejemplo
      Dependencias: [T02]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T05  Mejorar `scripts/rsdd_check.py` (ciclo DRAFT/APPROVED, matriz real, fechas, archive)
      Cubre: [ART-R09, ART-R10, VER-R02, VER-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict` y `examples/minimal/spec`
      Dependencias: [T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T06  Crear suite `scripts/test_rsdd_check.py` y ampliar `.github/workflows/rsdd.yml`
      Cubre: [VER-R02, VER-R03, VER-R08, ART-R09, ART-R10]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py" -v`
      Dependencias: [T05]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T07  Ejecutar puertas completas, completar `evidence.md`, publicar `0.2.1` y archivar
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05]
      Verificación: todas las puertas Capa 1, 2 y 3 en verde tras archivar
      Dependencias: [T02, T03, T04, T05, T06]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/002-pulido-v021-y-licencia`
- [x] `STATE.md` actualizado
