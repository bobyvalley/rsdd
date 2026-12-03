<!-- R-SDD — Tareas 021 — Nivel 2 -->

# TASKS — 021-parent-granularidad-y-evidence-input

- [x] T01 Implementar `parse_proposal_parent` y validación de `parent:` en `scripts/rsdd_check.py` + tests en `scripts/test_rsdd_check.py`
      Cubre: [ART-R05], [VER-R11]
      Verificación: `python -m unittest discover -s scripts -p "test_*.py" -v`
      Dependencias: ninguna
      Estado: DONE

- [x] T02 Implementar `--parent` en `create_change` / `rsdd change new`, bloqueo de cierre con hijos activos en `close_check`, agrupación en `sync_state` y `"parent"` en `export_change_manifest`
      Cubre: [ART-R05], [VER-R11]
      Verificación: `python packs/toolkit/cli/rsdd.py change new --help`
      Dependencias: [T01]
      Estado: DONE

- [x] T03 Implementar reglas de granularidad (`CHANGE-TOO-MANY-TASKS`, `CHANGE-OVERSIZED-DELTA`) en `lint_quality` y `validate_evidence_input` (`evidence-input.v1`) en `build_evidence_with_summary`
      Cubre: [VER-R11], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py lint --spec-dir spec --root .`
      Dependencias: [T01]
      Estado: DONE

- [x] T04 Añadir tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_cli.py`
      Cubre: [ART-R05], [VER-R11], [VER-R12]
      Verificación: `python -m unittest discover -s packs/toolkit/cli -p "test_*.py" -v`
      Dependencias: [T02, T03]
      Estado: DONE

- [x] T05 Actualizar `templates/proposal.md`, `contracts/change-manifest.v1.md`, docs ES/EN, `spec/ROADMAP.md` (Fase 16), `spec/STATE.md`, `VERSION`, `pyproject.toml`, `CHANGELOG.md`, `README.md` y `README.en.md` a `1.11.0`
      Cubre: [ART-R05], [VER-R11], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py --version`
      Dependencias: [T04]
      Estado: DONE

- [x] T06 Completar `evidence.md`, ejecutar todas las puertas deterministas, archivar `021-parent-granularidad-y-evidence-input` y verificar `conformance`, `lint` y `state sync --check`
      Cubre: [ART-R05], [VER-R11], [VER-R12]
      Verificación: `python packs/toolkit/cli/rsdd.py conformance --spec-dir spec --change 021-parent-granularidad-y-evidence-input`
      Dependencias: [T05]
      Estado: DONE
