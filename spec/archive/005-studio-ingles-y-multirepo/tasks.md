# TASKS — [005-studio-ingles-y-multirepo] Studio local opcional, traducción al inglés y guía multi-repo

Regla: 1 tarea = 1 commit o PR revisable. Ninguna tarea sin requisito y
verificación.

- [x] T01  Crear cambio `005-studio-ingles-y-multirepo` y `ADR-0008`
      Cubre: [MET-R05, ART-R01, ART-R07]
      Verificación: artefactos conformes a `templates/`
      Dependencias: [Ninguna]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T02  Actualizar specs vivas (`artefactos/spec.md` y `verificacion/spec.md`)
      Cubre: [ART-R06, ART-R10, VER-R10]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict`
      Dependencias: [T01]
      Asignable a: [agente-metodología]
      Estado: DONE

- [x] T03  Implementar servidor local `packs/studio/server.py` (cero dependencias, `127.0.0.1`, solo lectura `archive/`)
      Cubre: [MET-R09, ART-R06, VER-R10]
      Verificación: `--help` e importación limpia
      Dependencias: [T02]
      Asignable a: [agente-backend]
      Estado: DONE

- [x] T04  Implementar frontend `packs/studio/static/` (4 pestañas) y `packs/studio/README.md`
      Cubre: [MET-R09, ART-R06]
      Verificación: enlaces relativos válidos y pruebas end-to-end en `T05`
      Dependencias: [T03]
      Asignable a: [agente-frontend]
      Estado: DONE

- [x] T05  Crear `packs/studio/test_studio.py` y workflow aislado `.github/workflows/studio.yml`
      Cubre: [VER-R02, VER-R03, VER-R10, ART-R06]
      Verificación: `python -m unittest discover -s packs/studio -p "test_*.py" -v`
      Dependencias: [T03, T04]
      Asignable a: [agente-testing]
      Estado: DONE

- [x] T06  Crear guía y ejemplo multi-repositorio en `contracts/`
      Cubre: [MET-R09, ART-R01]
      Verificación: `rsdd_check.py --check-links` sin errores
      Dependencias: [T02]
      Asignable a: [agente-arquitectura]
      Estado: DONE

- [x] T07  Crear traducción al inglés (`README.en.md` y `docs/en/`, cerrando `P02`)
      Cubre: [ART-R10]
      Verificación: `rsdd_check.py --check-links` sin errores
      Dependencias: [T06]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T08  Actualizar docs globales, `ROADMAP.md`, `VERSION`, `CHANGELOG.md` y `STATE.md`
      Cubre: [ART-R10, MET-R09]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T03, T04, T05, T06, T07]
      Asignable a: [agente-documentación]
      Estado: DONE

- [x] T09  Verificación completa (Capas 1, 2 y 3), completar `evidence.md` y archivar (`v0.5.0`)
      Cubre: [MET-R05, ART-R06, ART-R09, ART-R10, VER-R05]
      Verificación: 3 suites `unittest`, `rsdd_check.py --strict --check-links`, `close-check`, `examples/minimal` e `init-rsdd.ps1`
      Dependencias: [T08]
      Asignable a: [agente-orquestador]
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/005-studio-ingles-y-multirepo`
- [x] `STATE.md` actualizado
