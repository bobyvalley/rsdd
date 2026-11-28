# DESIGN — [012-metricas-verificacion] Métricas ejecutables de verificación (VER-R07)

## 1. Enfoque técnico elegido

1. **`compute_metrics(spec_dir)` en `packs/toolkit/cli/rsdd_engine.py`**:
   - Recorre `spec/specs/*/spec.md`, `spec/changes/*/`, `spec/archive/*/` y
     `spec/STATE.md` en modo solo lectura.
   - Emite diccionario con `metrics_version: "1.0"`, `living_specs_count`,
     `requirements_total`, `changes`, `size`, `rescaling`, `traceability`,
     `findings`, `open_debt_items` y `alerts`.
   - Tolerante a cambios antiguos Nivel 0–1 o archivados sin `evidence.md`.
2. **`format_metrics_markdown(metrics)`**:
   - Resume en tablas limpias (< 1 página) con alertas accionables al final.
3. **Subcomando `rsdd metrics`**:
   - `--spec-dir` (default `"spec"`), `--json` y `--out`.

## 2. Alternativas descartadas

- Base de datos externa o dependencias de terceros: viola `ADR-0004`.

## 3. Puertos, adaptadores y contratos

- Nuevo subcomando CLI `rsdd metrics [--spec-dir] [--json] [--out]`.

## 4. Modelo de datos, migraciones e idempotencia

- Operación de solo lectura 100% idempotente.

## 5. Seguridad, privacidad y observabilidad

- No expone secretos ni modifica `/spec`.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
