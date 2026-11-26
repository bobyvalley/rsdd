# TASKS — [001-evidencia-ejecutable] Evidencia ejecutable y riesgo observado

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Actualizar specs vivas de artefactos, metodología, verificación y agentes
      Cubre: [ART-R09, ART-R10, MET-R08, VER-R08, VER-R09, AGT-R07]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Crear plantilla `evidence.md` y actualizar proposal, tasks, state, log y constitution
      Cubre: [ART-R09, ART-R10, MET-R08, VER-R08]
      Verificación: plantillas copiables y coherentes con las specs
      Dependencias: [T01]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T03  Actualizar manual, README, AGENTS y CONTRIBUTING con el nuevo flujo
      Cubre: [ART-R09, VER-R08, VER-R09, AGT-R07]
      Verificación: enlaces relativos y `rsdd_check.py`
      Dependencias: [T01, T02]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T04  Extender `rsdd_check.py` para evidencia, matriz y sincronización
      Cubre: [ART-R09, ART-R10, VER-R08]
      Verificación: validador en `spec` y `examples/minimal/spec`
      Dependencias: [T01, T02]
      Asignable a: [agente-tooling]
      Estado: DONE

- [x] T05  Actualizar ejemplo mínimo con evidencia, riesgo observado y estado sincronizado
      Cubre: [ART-R09, ART-R10, MET-R08, VER-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir examples/minimal/spec`
      Dependencias: [T02, T04]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T06  Fusionar deltas, archivar cambio, actualizar VERSION y CHANGELOG
      Cubre: [MET-R05, ART-R06, ART-R10]
      Verificación: validador, diff y archivo en `spec/archive/001-evidencia-ejecutable/`
      Dependencias: [T01, T02, T03, T04, T05]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/001-evidencia-ejecutable/`
- [x] `STATE.md` actualizado
- [x] `CHANGELOG.md` y `VERSION` actualizados
