<!-- R-SDD — Tareas 018 — Nivel 2 -->

# TASKS — 018-ratchet-detect-y-diff-hash

- [x] T01 Implementar trinquete (`apply_lint_baseline`, `update_lint_baseline`) en `packs/toolkit/cli/rsdd_engine.py` y flags `--baseline` / `--update-baseline` en `rsdd.py`
      Cubre: [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py lint --help`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Implementar `detect_stack` y `format_detect_markdown` en `rsdd_engine.py` y subcomando `rsdd detect` en `rsdd.py`
      Cubre: [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py detect --root .`
      Dependencias: ninguna
      Estado: DONE

- [x] T03 Implementar `verify_diff_hash` en `check_runtime_conformance` (`rsdd_engine.py`) y flag `--verify-diff-hash` en `rsdd.py`
      Cubre: [VER-R11]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --help`
      Dependencias: ninguna
      Estado: DONE

- [x] T04 Añadir tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [VER-R11], [VER-R12]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T01, T02, T03]
      Estado: DONE

- [x] T05 Actualizar `.gitignore`, `rsdd-bootstrap/SKILL.md`, docs ES/EN, `spec/ROADMAP.md`, `spec/STATE.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md` y `README.en.md` a `1.8.0`
      Cubre: [VER-R11], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T04]
      Estado: DONE

- [x] T06 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `018-ratchet-detect-y-diff-hash` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [VER-R11], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 018-ratchet-detect-y-diff-hash`
      Dependencias: [T05]
      Estado: DONE
