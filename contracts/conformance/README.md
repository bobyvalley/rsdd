# Suite de certificación `Runtime-Compliant`

Suite ejecutable y sin dependencias externas (`ADR-0004`) para certificar que
cualquier flujo o runtime externo cumple [`../runtime-conformance.md`](../runtime-conformance.md).

## Casos cubiertos

1. `test_compliant_end_to_end_lifecycle`: ciclo completo (`init` → `change new` →
   `proposal.md` aprobado con `scope` multilínea y `acceptance_criteria` →
   `change export` `1.2` → `evidence build` con `"tasks"` y `--json-out` `1.3` →
   `change archive` atómico → `conformance` `RUNTIME-COMPLIANT` y
   `rsdd_check.py --strict`).
2. `test_rejects_open_questions_before_design`: `proposal.md` `APPROVED` con
   preguntas abiertas (`- [ ]`) falla `rsdd_check` y `close-check`.
3. `test_rejects_pending_tasks_on_close_check`: una tarea pendiente (`- [ ] T01`)
   bloquea `close-check` y `change archive`.
4. `test_enforces_mandatory_rescaling_exit_code_2`: `observed_risk` superior al
   declarado devuelve código de salida `2` en `evidence build`.
5. `test_detects_unmerged_delta_as_non_compliant`: si un requisito fusionado falta
   en la spec viva, `conformance` devuelve código `1` (`NON-COMPLIANT`).

## Ejecución

```bash
python -m unittest discover -s contracts/conformance -p "test_*.py" -v
```
