# DESIGN — [009-cierre-atomico-y-bugs-motor] Cierre atómico y corrección de bugs del motor

## 1. Enfoque técnico elegido

1. **`REPO_ROOT` correcto**: cambiar `CLI_DIR.parents[1]` → `CLI_DIR.parents[2]`
   en `packs/toolkit/cli/rsdd_engine.py` y `packs/toolkit/cli/test_rsdd_engine.py`.
2. **Filtrado de placeholders en `_extract_constitution_gates`**: ignorar tokens
   que contengan `[`, `]`, `<` o `>`.
3. **Actualización de `tasks.md` (`_apply_task_statuses`)**: valida estados
   canónicos (`PENDING`, `IN_PROGRESS`, `DONE`, `DONE_WITH_CONCERNS`,
   `NEEDS_CONTEXT`, `BLOCKED`), actualiza checkbox `[x]`/`[ ]` y campo `Estado:`.
4. **Salida estructurada `Esquema C` (`1.3`) en `evidence build`**: nueva función
   `build_evidence_with_summary(..., json_out=...)` y flags `--json` /
   `--json-out` en `rsdd.py`; `build_evidence` delega manteniendo retorno
   `(ev_path, rescaled)`.
5. **Cierre honesto y atómico**: `build_evidence` escribe estado previo al
   archivo en `## 8. Unificación`; `archive_change` sella atómicamente `log.md`
   (`Estado final del cambio:[^\n]*` → `MERGED` y limpieza de placeholders en
   `## Evidencia de cierre`), `## 8. Unificación` en `evidence.md` (solo si
   contiene marcadores previos al archivo) y checklist de cierre en `tasks.md`
   (si no quedan tareas `T\d+` pendientes).

## 2. Alternativas descartadas

- Introducir un nuevo artefacto `closure.md`: añade burocracia innecesaria.

## 3. Puertos, adaptadores y contratos

- `contracts/change-manifest.v1.md` pasa a `1.3.0` añadiendo `"tasks"` opcional
  en Esquema B y nuevo Esquema C (`schema_version: "1.3"`).

## 4. Modelo de datos, migraciones e idempotencia

- 100% retrocompatible: Esquema A sigue en `"1.2"`, `"tasks"` en Esquema B es
  opcional y `build_evidence` mantiene su firma/retorno.

## 5. Seguridad, privacidad y observabilidad

- Evita inconsistencias de cierre y placeholders residuales en `spec/archive/`.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert` sin afectar datos archivados.
