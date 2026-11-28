# DESIGN — [014-calidad-semantica-y-revision] Auditoría de calidad de specs/tests y paquete de revisión

## 1. Enfoque técnico elegido

1. **`lint_quality(spec_dir, root, check_tests=True)`**:
   - Usa `ast` de stdlib para inspeccionar archivos `.py` de test, evitando
     falsos positivos sobre cadenas literales en tests unitarios.
   - Usa regex multi-lenguaje para tautologías en Java/TS/JS (`assertTrue(true)`,
     `assertFalse(false)`, `expect(true).toBe(true)`).
   - Detecta escenarios vacíos/triviales (`SPEC-TRIVIAL-SCENARIO`, `HIGH`) y
     términos ambiguos sin umbral numérico en `Then`/`Descripción:`
     (`SPEC-AMBIGUOUS-TERM`, `LOW`).
2. **`check_diff_scope(spec_dir, change_id, base, head, files)`**:
   - Normaliza rutas `/` y compara con `_match_scope_pattern` (prefijo `/`,
     `/**` y `fnmatch`).
   - Rechaza cualquier edición en `spec/archive/`, en `read_only_contracts` o
     fuera de `allowed_paths`.
3. **`build_review_pack` + `format_review_pack_markdown`**:
   - Compila constitución obligatoria, criterios, deltas, `diff_hash`,
     `scope_check`, checklist por criterio y 5 preguntas adversariales.

## 2. Alternativas descartadas

- Analizar tests `.py` con regex: produciría falsos positivos sobre tests que
  contienen cadenas `"assertTrue(true)"` como fixture. Descartada.

## 3. Puertos, adaptadores y contratos

- Subcomandos aditivos `rsdd lint` y `rsdd review {pack,check-scope}`.

## 4. Modelo de datos, migraciones e idempotencia

- 100% de solo lectura e idempotente (salvo `--out <ruta>` explícito).

## 5. Seguridad, privacidad y observabilidad

- Sin dependencias externas (`ADR-0004`) ni llamadas de red.

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
