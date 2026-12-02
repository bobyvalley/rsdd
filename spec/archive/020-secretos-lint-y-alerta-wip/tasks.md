<!-- R-SDD — Tareas 020 — Nivel 2 -->

# TASKS — 020-secretos-lint-y-alerta-wip

- [x] T01 Implementar `SECRET_LEAK_RE` (`SPEC-SECRET-LEAK` y `TEST-SECRET-LEAK`) en `lint_quality` (`packs/toolkit/cli/rsdd_engine.py`)
      Cubre: [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Implementar `max_active_wip` en `compute_metrics` (`rsdd_engine.py`) y flag `--max-wip` en `rsdd.py`
      Cubre: [VER-R07]
      Verificación: `python packs/toolkit/cli/rsdd.py metrics --spec-dir spec`
      Dependencias: ninguna
      Estado: DONE

- [x] T03 Añadir tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [VER-R07], [VER-R12]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T01, T02]
      Estado: DONE

- [x] T04 Actualizar docs (`docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `docs/en/06-concurrency-metrics-and-ide-adapters.md`, `packs/toolkit/README.md`) y release `1.10.0` (`spec/ROADMAP.md`, `spec/STATE.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md`, `README.en.md`)
      Cubre: [VER-R07], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T03]
      Estado: DONE

- [x] T05 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `020-secretos-lint-y-alerta-wip` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [VER-R07], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 020-secretos-lint-y-alerta-wip`
      Dependencias: [T04]
      Estado: DONE
