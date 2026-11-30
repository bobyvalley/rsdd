<!-- R-SDD — Tareas 017 — Nivel 2 -->

# TASKS — 017-agent-skills-y-repair-brief

- [x] T01 Crear las 4 Agent Skills estándar (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`) y `README.md` en `packs/toolkit/skills/`
      Cubre: [AGT-R08]
      Verificación: `python scripts/rsdd_check.py --spec-dir spec --strict --check-links`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Añadir soporte `--adapter agents-skills` y `--adapter claude-skills` (y en `all`) en `packs/toolkit/cli/rsdd.py` + registrar `data-files` en `pyproject.toml`
      Cubre: [AGT-R08]
      Verificación: `python packs/toolkit/cli/rsdd.py init --help`
      Dependencias: [T01]
      Estado: DONE

- [x] T03 Añadir `SCOPED_SECURITY_CHECKLIST` (`E >= 1`) y `REPAIR_BRIEF_TEMPLATE` en `build_review_pack` / `format_review_pack_markdown` (`packs/toolkit/cli/rsdd_engine.py`)
      Cubre: [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py review pack 016-checks-antipatrones-y-falsabilidad --spec-dir spec --json`
      Dependencias: ninguna
      Estado: DONE

- [x] T04 Añadir tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [AGT-R08], [VER-R12]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T02, T03]
      Estado: DONE

- [x] T05 Actualizar prompts (`entrevista-cambio.md`, `asistente-cierre.md`), docs (`packs/toolkit/README.md`, `packs/toolkit/adapters/README.md`, `docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `docs/en/06-concurrency-metrics-and-ide-adapters.md`) y release `1.7.0` (`spec/ROADMAP.md`, `spec/STATE.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md`)
      Cubre: [AGT-R08], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T04]
      Estado: DONE

- [x] T06 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `017-agent-skills-y-repair-brief` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [AGT-R08], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 017-agent-skills-y-repair-brief`
      Dependencias: [T05]
      Estado: DONE
