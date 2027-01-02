<!-- R-SDD · tasks.md · Nivel: 2 · 026-higiene-gitignore-docker-y-ergonomia -->

# TASKS — 026-higiene-gitignore-docker-y-ergonomia (v1.15.0)

- [x] T01  Implementar `iter_project_files()` respetando `.gitignore` y el parser tolerante `parse_proposal_parent()` en `scripts/rsdd_check.py`, con tests en `scripts/test_rsdd_check.py`
      Cubre: [VER-R16]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py"` pasa con `exit=0`
      Dependencias: Ninguna
      Asignable a: agente-backend
      Perfil modelo: architect
      Estado: DONE

- [x] T02  Implementar normalización de prefijo `NNN-` en `create_change()` y flag `--strict-proposal` en `packs/toolkit/cli/rsdd.py`, con tests en `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [VER-R16]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_rsdd_cli.py"` pasa con `exit=0`
      Dependencias: [T01]
      Asignable a: agente-backend
      Perfil modelo: architect
      Estado: DONE

- [x] T03  Implementar `model_tier`, detección Docker/`pip-audit`, lint `DOCKER-UNPINNED-IMAGE` + `.gitignore`, sellado `MERGED` en `archive_change` y tolerancia Paso 6 en `check_diff_scope` en `packs/toolkit/cli/rsdd_engine.py`, con tests en `packs/toolkit/cli/test_rsdd_engine.py`
      Cubre: [VER-R16]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_rsdd_engine.py"` pasa con `exit=0`
      Dependencias: [T01, T02]
      Asignable a: agente-backend
      Perfil modelo: architect
      Estado: DONE

- [x] T04  Actualizar `templates/tasks.md`, `contracts/change-manifest.v1.md`, `README.md`, `README.en.md`, `docs/09-adopcion.md`, `docs/16-publicacion-pypi.md`, `packs/toolkit/README.md`, adaptadores/skills, `pyproject.toml` (Python 3.14), `VERSION` y `CHANGELOG.md` a `1.15.0`
      Cubre: [VER-R16]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`, `rsdd_check.py --strict --check-links`, `rsdd lint` e inicializador PowerShell pasan con `exit=0`
      Dependencias: [T03]
      Asignable a: agente-docs
      Perfil modelo: architect
      Estado: DONE

- [x] T05  Ejecutar revisión independiente Capa 3 (`INV-05`, subagente solo lectura), completar `evidence.md`, ejecutar `close-check` y `change archive`, y verificar todas las puertas finales antes de commitear y etiquetar `v1.15.0`
      Cubre: [VER-R16]
      Verificación: Revisión independiente `ACCEPT`, `close-check` OK, `change archive` OK, `conformance` OK y 100 % de suites `unittest` en verde
      Dependencias: [T04]
      Asignable a: agente-revisor
      Perfil modelo: architect
      Estado: DONE

## Checklist de cierre del cambio (Pasos 8 y 9)

- [x] Capa 1 (puertas deterministas) en verde
- [x] Capa 2 (todos los escenarios Given/When/Then y RNF verificados)
- [x] Capa 3 (revisión independiente completada)
- [x] `evidence.md` completo (Nivel 2+)
- [x] Desviaciones registradas en `log.md`
- [x] Deltas fusionados en `/spec/specs/`
- [x] Carpeta movida a `/spec/archive/026-higiene-gitignore-docker-y-ergonomia`
- [x] `STATE.md` actualizado
