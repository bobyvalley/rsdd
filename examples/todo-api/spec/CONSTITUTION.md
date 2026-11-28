# CONSTITUTION — Ejemplo `todo-api`

## 1. Principios

- Cero dependencias externas: biblioteca estándar de Python 3.
- Toda funcionalidad nueva se especifica primero en `spec/specs/todos/spec.md`.

## 2. Puertas deterministas (Calidad)

- `python -m unittest discover -s tests -p "test_*.py" -v`
- `python ../../scripts/rsdd_check.py --spec-dir spec --root . --strict --check-links`
