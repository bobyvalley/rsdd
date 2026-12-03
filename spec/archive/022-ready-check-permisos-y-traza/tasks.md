<!-- R-SDD · Plantilla: tasks.md · Nivel: 1+ · Máximo 15–20 tareas -->

# TASKS — 022-ready-check-permisos-y-traza Puerta ready-check, permisos declarativos de sandbox y traza de ejecución

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación. Si superas 15–20 tareas, divide el cambio.

- [x] T01  Implementar `ready_check` en `packs/toolkit/cli/rsdd_engine.py` y subcomando `rsdd change ready-check` en `packs/toolkit/cli/rsdd.py`
      Cubre: VER-R11
      Verificación: Tests unitarios y CLI de `ready-check` en verde
      Dependencias: Ninguna
      Asignable a: agente-backend
      Estado: DONE

- [x] T02  Añadir campos opcionales de permisos en `templates/proposal.md` y extraer `"permissions"` en `export_change_manifest`
      Cubre: VER-R11, AGT-R04
      Verificación: Tests unitarios de exportación de `permissions` y validación de `init-rsdd.ps1`
      Dependencias: T01
      Asignable a: agente-backend
      Estado: DONE

- [x] T03  Validar y renderizar `"execution_trace"` opcional en `validate_evidence_input` y `build_evidence_with_summary`
      Cubre: VER-R11
      Verificación: Tests unitarios de `execution_trace` y `validate_evidence_file`
      Dependencias: T02
      Asignable a: agente-backend
      Estado: DONE

- [x] T04  Añadir tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: VER-R11, AGT-R04
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: T01, T02, T03
      Asignable a: agente-testing
      Estado: DONE

- [x] T05  Actualizar contratos, skills, manual (`docs/06-agentes.md`, `docs/en/03-verification-evidence-and-agents.md`, `packs/toolkit/README.md`) y metadatos de versión `1.12.0`
      Cubre: VER-R11, AGT-R04
      Verificación: `rsdd_check.py --spec-dir spec --strict --check-links` sin enlaces rotos
      Dependencias: T04
      Asignable a: agente-backend
      Estado: DONE

- [x] T06  Ejecutar puertas deterministas, construir `evidence.md`, archivar atómicamente con `rsdd change archive` y validar conformidad
      Cubre: VER-R11, AGT-R04
      Verificación: Todas las suites en verde, `rsdd lint --strict`, `rsdd state sync --check` y `rsdd conformance`
      Dependencias: T05
      Asignable a: persona
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/022-ready-check-permisos-y-traza`
- [x] `STATE.md` actualizado
