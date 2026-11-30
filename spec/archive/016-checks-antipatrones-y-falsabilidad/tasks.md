<!-- R-SDD — Tareas 016 — Nivel 2 -->

# TASKS — 016-checks-antipatrones-y-falsabilidad

- [x] T01 Implementar checks deterministas de puertas ejecutables y autorrevisión (`INV-05`) en `scripts/rsdd_check.py` + tests en `scripts/test_rsdd_check.py`
      Cubre: [VER-R08]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py" -v`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Implementar separación `implementer != reviewer`, soporte `exit_code`, detección `SPEC-DRIFT-DURING-BUILD` (`--allow-spec-drift`) y 6.ª pregunta de falsabilidad en `packs/toolkit/cli/rsdd_engine.py` y `rsdd.py`
      Cubre: [VER-R08], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py review check-scope --help`
      Dependencias: [T01]
      Estado: DONE

- [x] T03 Eliminar tests duplicados en `packs/toolkit/cli/test_rsdd_engine.py` y añadir tests unitarios y CLI en `test_rsdd_engine.py` y `test_rsdd_cli.py`
      Cubre: [VER-R08], [VER-R12]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T02]
      Estado: DONE

- [x] T04 Actualizar documentación (`docs/08-antipatrones.md`, `docs/12-evidencia-ejecutable.md`, `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `contracts/change-manifest.v1.md`, `packs/toolkit/README.md`) y `templates/evidence.md`
      Cubre: [VER-R08], [VER-R12]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T02]
      Estado: DONE

- [x] T05 Actualizar `spec/ROADMAP.md` (Fase 11), `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md` y `README.en.md` a `1.6.0`
      Cubre: [VER-R08], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T03, T04]
      Estado: DONE

- [x] T06 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `016-checks-antipatrones-y-falsabilidad` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [VER-R08], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 016-checks-antipatrones-y-falsabilidad`
      Dependencias: [T05]
      Estado: DONE
