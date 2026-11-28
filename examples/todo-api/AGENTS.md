# AGENTS — Ejemplo `todo-api`

Protocolo operativo para agentes que trabajen en `examples/todo-api/`:

1. Lee `spec/CONSTITUTION.md`, `spec/STATE.md` y solo los dominios afectados en
   `spec/specs/<dominio>/spec.md`.
2. Nunca modifiques `spec/specs/` ni `tests/` para forzar un verde falso.
3. Ejecuta `python -m unittest discover -s tests -p "test_*.py" -v` antes de
   reportar `DONE`.
