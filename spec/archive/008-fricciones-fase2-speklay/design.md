# DESIGN — [008-fricciones-fase2-speklay] Correcciones de fricciones reales de Fase 2

## 1. Enfoque técnico elegido

1. **Parsing multilínea en `_extract_path_list`**: detectar la línea cabecera
   `- Rutas permitidas...:` o `- Contratos de solo lectura...:` con su nivel
   de sangría, extraer valores en línea si existen y continuar leyendo
   sub-viñetas con sangría mayor hasta encontrar línea en blanco, encabezado
   `#` o viñeta de igual/menor sangría.
2. **Extracción de `acceptance_criteria` y `out_of_scope`**: nuevo helper
   `_extract_bullet_items(section_text)` en `rsdd_engine.py` que agrupa
   viñetas de primer nivel con sus sub-viñetas (`- Given`, `- When`, `- Then`)
   y líneas de continuación, filtrando placeholders.
3. **Limpieza de `## 1. Cambios activos` en `STATE.md`**: nuevo helper
   `_remove_active_change_from_state(state_text, change_id)` invocado por
   `archive_change` que elimina la fila cuya primera celda coincide con
   `change_id` y restaura `| — | — | — | — | — | Ninguno |` si no quedan filas.
4. **Higiene de `_clean_modified_block`**: descartar `Motivo del cambio:` y sus
   líneas de continuación inmediatas hasta la siguiente línea en blanco,
   `Descripción:`, `#` o `- `.
5. **Precondición en `contracts/runtime-conformance.md`**: documentar en §3 el
   invariante 6 sobre commit base con artefactos aprobados antes de lanzar un
   implementador en worktree aislado.

## 2. Alternativas descartadas

- Exigir formato de una sola línea en `proposal.md`: incómodo para proyectos con
  múltiples rutas permitidas. Descartada.

## 3. Puertos, adaptadores y contratos

- `contracts/change-manifest.v1.md` pasa a `1.2.0` (`schema_version: "1.2"`).
- `contracts/runtime-conformance.md` pasa a `0.4`.

## 4. Modelo de datos, migraciones e idempotencia

- 100% retrocompatible: `acceptance_criteria`, `out_of_scope` y `scope`
  devuelven `[]` cuando no se declaran.

## 5. Seguridad, privacidad y observabilidad

- Mejora el cumplimiento de mínimo privilegio (`AGT-R04`) en runtimes externos.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir cambios en `rsdd_engine.py` y contratos mediante `git revert`.
