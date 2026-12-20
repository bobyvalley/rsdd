<!-- R-SDD · design.md · Nivel: 2 · 024-archive-y-review-ergonomia -->

# DESIGN — 024-archive-y-review-ergonomia (v1.14.0)

## 1. `_scaffold_new_living_spec(dom, today, change_id)` en `rsdd_engine.py`

Cuando `archive_change` crea una spec viva nueva (`not living_path.is_file()`):
1. Lee `TEMPLATES_DIR / "spec-viva.md"`.
2. Sustituye `[Nombre del Dominio]` → `dom`, `[YYYY-MM-DD]` → `today`, `[NNN-slug]` → `change_id`, y `[Persona o equipo]` → `Equipo del repositorio`.
3. Limpia la sección `## 2. Requisitos funcionales y escenarios` eliminando los bloques placeholder `### [DOM-R01]` y `### [DOM-R02]` de la plantilla (dejando la cabecera `## 2. Requisitos funcionales y escenarios\n\n` lista para que `_apply_delta_to_living_spec` inserte todos los bloques `ADDED` sin colisionar nunca con `DOM-R01`/`DOM-R02`).
4. Limpia las filas placeholder de `## 6. Historial de cambios` (cualquier fila que contenga `[Qué se añadió` o `| [NNN-slug] |`) para que solo aparezca la fila real de fusión del cambio.
5. Sustituye placeholders genéricos en `## 1`, `## 3`, `## 4` y `## 5` si contuvieran corchetes triviales (`[...]`) por texto neutro no trivial para garantizar `0` hallazgos `HIGH` en `rsdd lint --strict` tras archivar.

## 2. `check_diff_scope` (`git status --porcelain -uall` y `allow_state_sync`)

1. En `check_diff_scope(...)`:
   - Añadir parámetro `allow_state_sync: bool = True`.
   - En la rama `not base` (`files is None`): invocar `["git", "-C", str(repo_root), "status", "--porcelain", "-uall"]`.
   - Calcular la ruta relativa normalizada de `STATE.md` respecto a `repo_root` (ej. `spec/STATE.md` o `state_rel = (spec_dir / "STATE.md").relative_to(repo_root).as_posix()` si `spec_dir` está bajo `repo_root`).
   - En el bucle de comprobación:
     - `SPEC-ARCHIVE-READONLY`, `CONTRACT-READONLY` y `SPEC-DRIFT-DURING-BUILD` siguen teniendo prioridad absoluta.
     - Antes de emitir `OUT-OF-SCOPE`, si `allow_state_sync and state_rel and fpath == state_rel`: comprobar `sync_state(spec_dir, check_only=True)["in_sync"]`. Si es `True`, el cambio en `STATE.md` proviene de `rsdd state sync` válido y **no** se reporta como `OUT-OF-SCOPE`. Si es `False` (o si `allow_state_sync=False`), sí se reporta `OUT-OF-SCOPE`.
2. En `packs/toolkit/cli/rsdd.py`:
   - Añadir `--strict-state` (`action="store_true"`) al subcomando `review check-scope` pasando `allow_state_sync=not args.strict_state`.

## 3. Nivel efectivo en `export_change_manifest`

En `export_change_manifest`:
```python
axes = _parse_axes(prop_text)
risk = rsdd.classify_risk(axes["a"], axes["b"], axes["c"], axes["d"], axes["e"])
level_m = rsdd_check.LEVEL_ROW.search(prop_text)
declared_level = int(level_m.group(1)) if level_m else 0
effective_level = max(int(risk["level"]), declared_level)
```
Esto garantiza el invariante de R-SDD: el nivel puede escalarse deliberadamente al alza en `proposal.md`, pero nunca bajar por debajo de `classify_risk(a..e)`.

## 4. Hash de working tree en `build_review_pack`

1. Añadir helper `_compute_working_tree_hash(repo_root: Path, base_ref: str, files: list[str] | None = None) -> str`:
   - Calcula `hashlib.sha256()` determinista combinando:
     a) `git -C <repo_root> diff HEAD` (cambios rastreados staged + unstaged; si falla `HEAD` en repo sin commits, `git diff`).
     b) Lista ordenada de archivos untracked obtenidos de `git -C <repo_root> ls-files --others --exclude-standard` (filtrados a `files` si se pasó `files` explícito y acotado): para cada ruta `rel` existente como fichero regular, añade `f"\n--- UNTRACKED {rel} ---\n".encode("utf-8")` + bytes del fichero.
   - Si no hay bytes ni cambios en working tree, devuelve `f"sha256:{empty_sha} (clean working-tree at {base_ref})"`.
   - Si hay cambios, devuelve `f"sha256:{digest} (working-tree over {base_ref})"`.
2. En `build_review_pack`:
   - Si `base` se pasó explícitamente (o `head != "HEAD"`): mantiene `_compute_diff_hash(spec_dir.parent, eff_base, head)` (100 % retrocompatible).
   - Si `not base and head == "HEAD"`: si `eff_base` existe, usa `_compute_working_tree_hash(spec_dir.parent, eff_base, files=files)` (si no hay repo Git, devuelve `"N/A"`).

## 5. Release `v1.14.0`

- Actualizar `VERSION` (`1.14.0`), `pyproject.toml` (`version = "1.14.0"`), `CHANGELOG.md` y validar el wheel con `test_wheel_install_smoke_in_isolated_venv`.
