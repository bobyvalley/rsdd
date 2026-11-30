<!-- R-SDD — Tareas 019 — Nivel 2 -->

# TASKS — 019-skill-implement-y-flujo-sin-codigo

- [x] T01 Crear `packs/toolkit/skills/rsdd-implement/SKILL.md` y actualizar `packs/toolkit/skills/README.md`
      Cubre: [AGT-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Registrar `"rsdd-implement"` en `SKILL_NAMES` (`packs/toolkit/cli/rsdd.py`) y `[tool.setuptools.data-files]` (`pyproject.toml`), y actualizar `test_init_with_agent_skills_adapters_and_no_overwrite` en `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [AGT-R08]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T01]
      Estado: DONE

- [x] T03 Ampliar `docs/07-escenarios.md` (`### 2.4`) con el flujo completo delegado en agentes y actualizar `packs/toolkit/adapters/README.md`, `packs/toolkit/README.md` y `docs/en/06-concurrency-metrics-and-ide-adapters.md`
      Cubre: [AGT-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: [T01]
      Estado: DONE

- [x] T04 Actualizar `spec/ROADMAP.md` (Fase 14), `spec/STATE.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md` y `README.en.md` a `1.9.0`
      Cubre: [AGT-R08]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T02, T03]
      Estado: DONE

- [x] T05 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `019-skill-implement-y-flujo-sin-codigo` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [AGT-R08]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 019-skill-implement-y-flujo-sin-codigo`
      Dependencias: [T04]
      Estado: DONE
