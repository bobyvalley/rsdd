<!-- R-SDD — Diseño 016 — Nivel 2 -->

# DESIGN — 016-checks-antipatrones-y-falsabilidad

## 1. Enfoque de diseño

El objetivo es convertir tres antipatrones de verificación ya conocidos en comprobaciones deterministas sin romper ninguno de los 15 cambios archivados ni los contratos `1.x`.

### 1.1 Puertas deterministas ejecutables (`scripts/rsdd_check.py` y `rsdd_engine.py`)

- Toda evidencia debe incluir la tabla `## 3. Puertas deterministas` con al menos una fila (`has_markdown_table_rows`).
- Cuando `check_pending=True` (`close-check`, `conformance` o cambio marcado `MERGED`), cada fila de `## 3. Puertas deterministas` se valida en 3 columnas (`Puerta | Comando | Resultado`):
  - El comando no puede ser vacío ni placeholder (`[comando]`, `N/A`, `pendiente`, `-`, `TBD`, `TODO`).
  - El resultado no puede ser vacío, placeholder ni `pendiente`.
  - El resultado no puede indicar fallo (`FAIL`, `fallo`, `error` al inicio o `exit=<N!=0>`).
- Cuando `check_pending=False` (auditoría histórica de `spec/archive/` como `001-evidencia-ejecutable`), solo se exige la presencia de la tabla con filas para mantener 100% retrocompatibilidad.
- En `build_evidence_with_summary`: cada elemento de `gates[]` exige `command` no vacío/placeholder y admite `exit_code` opcional, formateando `(exit=N)` en `evidence.md`.

### 1.2 Separación de roles `Responsable != Revisor` (`INV-05`)

- `scripts/rsdd_check.py`: extrae `Responsable` de `## 1. Identidad del cambio` y `Revisor` de `## 5. Revisión independiente`. Normaliza ambos (minúsculas, sin backticks, sin punto final ni espacios redundantes). Si ambos son no-placeholder e idénticos, emite error `autorrevisión detectada (INV-05)`. Si `check_pending=True`, exige además que `Revisor` no sea placeholder.
- `rsdd_engine.build_evidence_with_summary`: acepta `"implementer"` (o `"owner"`, por defecto `"runtime / agente ejecutor"`) y compara contra `review.reviewer`. Si son idénticos tras normalizar, lanza `ValueError` antes de escribir `evidence.md`. Añade `"implementer"` a `Esquema C` manteniendo `"schema_version": "1.3"` para compatibilidad con `1.x`.

### 1.3 Detección de deriva de spec durante BUILD (`SPEC-DRIFT-DURING-BUILD`)

- En `check_diff_scope(spec_dir, change_id, *, base="", head="HEAD", files=None, allow_spec_drift=False)`:
  - Cada violación incluye `"code"`, `"file"`, `"reason"`.
  - Códigos: `SPEC-ARCHIVE-READONLY`, `CONTRACT-READONLY`, `SPEC-DRIFT-DURING-BUILD`, `OUT-OF-SCOPE`.
  - Se considera deriva de spec tocar `spec/specs/**`, `spec/changes/<id>/proposal.md`, `spec/changes/<id>/design.md` o `spec/changes/<id>/specs/**` mientras `allow_spec_drift=False`.
  - Tocar `spec/changes/<id>/tasks.md`, `log.md` o `evidence.md` NO es deriva de spec (son artefactos vivos de ejecución).
  - En CLI `rsdd review check-scope`, el flag `--allow-spec-drift` permite explícitamente estas rutas en commits de cierre o dogfooding.

### 1.4 Regla de falsabilidad

- `ADVERSARIAL_REVIEW_QUESTIONS` pasa de 5 a 6 preguntas añadiendo la verificación explícita de falsabilidad de criterios de aceptación.
- Se documenta explícitamente en `docs/08-antipatrones.md` (incluyendo antipatrón `#19. Deriva de spec durante la implementación`), `docs/12-evidencia-ejecutable.md`, `docs/05-verificacion.md` y `docs/en/03-verification-evidence-and-agents.md`.
