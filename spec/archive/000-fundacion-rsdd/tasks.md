# TASKS — 000-fundacion-rsdd Fundación de R-SDD

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear la estructura canónica de `/spec` y los archivos base
      Cubre: [ART-R01]
      Verificación: comprobación estructural con `rsdd_check.py`
      Dependencias: Ninguna
      Asignable a: persona
      Estado: DONE

- [x] T02  Redactar las specs normativas de metodología, artefactos, agentes y verificación
      Cubre: [MET-R01, MET-R02, MET-R05, ART-R02, AGT-R01, VER-R01]
      Verificación: revisión contra los requisitos y escenarios del manual
      Dependencias: T01
      Asignable a: persona
      Estado: DONE

- [x] T03  Crear el kit de plantillas canónicas
      Cubre: [ART-R08]
      Verificación: revisión de que cada artefacto de la spec tiene plantilla
      Dependencias: T02
      Asignable a: persona
      Estado: DONE

- [x] T04  Escribir el manual explicativo en `/docs`
      Cubre: [MET-R05, MET-R06, AGT-R06, VER-R05]
      Verificación: revisión de coherencia con `/spec`
      Dependencias: T02
      Asignable a: persona
      Estado: DONE

- [x] T05  Crear el ejemplo mínimo completo
      Cubre: [ART-R02, ART-R03, ART-R04, VER-R03]
      Verificación: `rsdd_check.py --spec-dir examples/minimal/spec`
      Dependencias: T03, T04
      Asignable a: persona
      Estado: DONE

- [x] T06  Implementar los inicializadores PowerShell y bash
      Cubre: [ART-R01]
      Verificación: ejecución en directorio temporal con perfil `full`
      Dependencias: T03
      Asignable a: persona
      Estado: DONE

- [x] T07  Implementar `rsdd_check.py` y el workflow de CI
      Cubre: [VER-R01, VER-R02]
      Verificación: ejecución sobre `spec` y `examples/minimal/spec`
      Dependencias: T01, T05
      Asignable a: persona
      Estado: DONE

- [x] T08  Registrar ADRs, changelog y gobernanza
      Cubre: [ART-R07, MET-R07]
      Verificación: revisión de ADRs y `CHANGELOG.md`
      Dependencias: T02, T04
      Asignable a: persona
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] Desviaciones registradas en `log.md`
- [x] Línea base fusionada en `/spec/specs/` (sin deltas; ver desviación en `log.md`)
- [x] Carpeta movida a `/spec/archive/000-fundacion-rsdd`
- [x] `STATE.md` actualizado
