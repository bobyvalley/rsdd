# DESIGN — [011-concurrencia-state-y-deltas] Concurrencia multi-PR y sincronización determinista de STATE.md

## 1. Enfoque técnico elegido

1. **`sync_state(spec_dir, check_only=False)`**:
   - Extrae metadatos de cada carpeta activa en `spec/changes/` con
     `proposal.md` (`_collect_active_change_row`) y lista los directorios de
     `spec/archive/`.
   - Reemplaza únicamente el cuerpo de `## 1. Cambios activos` manteniendo
     intactas las secciones `## 2` a `## 6`.
   - En modo `check_only=True` no escribe en disco y devuelve `in_sync: bool`.
2. **Detección cruzada de colisiones en `scripts/rsdd_check.py`**:
   - Acumula `(dominio, req_id)` de `ADDED` y `MODIFIED`/`REMOVED` en todos los
     cambios activos de `spec/changes/`.
   - Emite `ERROR` si >1 cambio añade el mismo ID; `WARN` si >1 cambio toca el
     mismo ID.
3. **Integración en `archive_change`**:
   - Tras mover a `spec/archive/` y añadir el evento en `## 2`, invoca
     `sync_state` para dejar `## 1` y la cabecera de sincronización coherentes.

## 2. Alternativas descartadas

- Eliminar `STATE.md`: rompería `ART-R05` y la lectura rápida de contexto por
  agentes. Descartada.

## 3. Puertos, adaptadores y contratos

- Nuevo subcomando CLI `rsdd state sync [--spec-dir] [--check] [--json]`.

## 4. Modelo de datos, migraciones e idempotencia

- `sync_state` es idempotente: ejecutarlo dos veces seguidas produce `changed=False`.

## 5. Seguridad, privacidad y observabilidad

- Operación determinista local sin red ni dependencias externas (`ADR-0004`).

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
