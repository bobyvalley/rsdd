# DESIGN — [006-motor-determinista-deltas-y-manifiesto] Motor determinista de deltas, manifiesto ejecutable y conformidad

## 1. Enfoque técnico elegido

Separar responsabilidades limpiamente:

- `scripts/rsdd_check.py`: mantiene validación estructural sin dependencias,
  añadiendo comprobación de deltas activos (`ADDED`/`MODIFIED`/`REMOVED` contra
  specs vivas), grafo acíclico de `tasks.md` (algoritmo de Kahn) y cobertura
  delta → `Cubre:`.
- `packs/toolkit/cli/rsdd_engine.py`: implementa las 4 operaciones de motor:
  1. `export_change_manifest(spec_dir, change_id)`
  2. `archive_change(spec_dir, change_id, dry_run=False, skip_close_check=False)`
  3. `build_evidence(spec_dir, change_id, results)`
  4. `check_runtime_conformance(spec_dir, root, change_id)`
- `packs/toolkit/cli/rsdd.py`: expone `change export`, `change archive`,
  `evidence build` y `conformance`.

## 2. Alternativas descartadas

- **Migrar `/spec` a YAML/JSON nativo**: rompería la legibilidad humana y
  `ADR-0004` (Markdown puro). Descartada.
- **Comprobar colisiones `ADDED` en `spec/archive/`**: daría falsos positivos
  sobre cambios ya fusionados. Descartada; solo se valida en `spec/changes/`.

## 3. Puertos, adaptadores y contratos

- Contrato JSON público en `contracts/change-manifest.v1.md` (`schema_version: "1.0"`).
- Códigos de salida CLI: `0` correcto, `1` error, `2` reescalado obligatorio en
  `evidence build`.

## 4. Modelo de datos, migraciones e idempotencia

- 100% retrocompatible con `v0.5.0`. `change archive --dry-run` no muta disco.

## 5. Seguridad, privacidad y observabilidad

- Sin red, sin dependencias externas, sin ejecución de shell arbitrario desde
  datos de Markdown.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Riesgo: formatos libres en deltas antiguos. Mitigación: avisar si no hay IDs
  en deltas y respetar `spec/archive/` intacto.
- Plan de rollback: revertir `rsdd_engine.py`, subcomandos nuevos y chequeos
  estrictos de `rsdd_check.py`.
- ADRs asociadas: `/spec/decisions/0009-manifiesto-ejecutable-y-motor-de-deltas.md`.
