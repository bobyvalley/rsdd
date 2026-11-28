# EVIDENCE — [001-gestion-tareas] Implementación inicial de todo-api

## 1. Identidad del cambio

- Cambio: `001-gestion-tareas`.
- Nivel declarado: 2.
- Specs afectadas: `todos` (`TODO-R01`–`TODO-R04`).
- Referencia de spec: `spec/specs/todos/spec.md`.
- Responsable: Roberto Lavalle.
- Fecha de cierre: 2026-11-28.

## 2. Candidato congelado

- Base: `1a3250a`.
- Cabeza revisada: `examples/todo-api/` completo.
- Hash del diff: `git diff 1a3250a -- examples/todo-api`.
- Referencia de spec: `spec/specs/todos/spec.md`.
- Invariante: si el candidato cambia después de la revisión, esta evidencia deja de ser válida.

## 3. Puertas deterministas

| Puerta | Comando | Resultado |
|---|---|---|
| Tests unitarios | `python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v` | OK — 6 tests |
| Validador R-SDD | `python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links` | OK — 0 error(es), 0 aviso(s) |

## 4. Matriz de aceptación

| Criterio | Verificación | Evidencia |
|---|---|---|
| TODO-R01 (creación y validación) | `test_create_valid_todo_assigns_id_and_pending_state`, `test_create_rejects_empty_or_too_long_title` | `unittest`: ambos `ok` |
| TODO-R02 (completado) | `test_complete_marks_todo_done_and_rejects_unknown_id` | `unittest`: `ok` |
| TODO-R03 (filtrado) | `test_list_todos_filters_by_completed_status` | `unittest`: `ok` |
| TODO-R04 (eliminación) | `test_delete_removes_todo_and_rejects_unknown_id` | `unittest`: `ok` |
| TODO-NF01 (< 500 ms) | `test_create_performance_under_threshold` | `unittest`: `ok` |

## 5. Revisión independiente

- Revisor: auditoría contra `spec/specs/todos/spec.md` y constitución.
- Alcance: `src/todo_service.py`, `tests/test_todo_service.py` y `/spec`.
- Hallazgos:
  - Ninguno bloqueante.
- Resultado: aprobado.

## 6. Decisiones y supuestos

| ID | Supuesto o decisión | Riesgo | Evidencia | Disposición |
|---|---|---|---|---|
| D01 | Almacenamiento en memoria sin dependencias externas | Bajo | `src/todo_service.py` | Aceptada |

## 7. Riesgo observado

| Eje | Declarado | Observado | Justificación |
|---|---|---:|---|
| A. Alcance | 1 | 1 | Un dominio (`todos`) |
| B. Reversibilidad | 1 | 1 | Ejemplo aislado |
| C. Incertidumbre | 0 | 0 | Requisitos claros |
| D. Personas | 1 | 1 | Adoptantes |
| E. Exposición | 1 | 1 | Sin secretos ni PII |

- Nivel observado: 2. Nivel final: 2.
- Override aplicado: No.
- Reescalado: No.

## 8. Unificación

- Deltas fusionados en: `spec/specs/todos/spec.md`.
- `STATE.md` actualizado: 2026-11-28 (`001-gestion-tareas`).
- Cambio archivado en: `spec/archive/001-gestion-tareas/`.
- Versión / changelog: ejemplo inicial.
