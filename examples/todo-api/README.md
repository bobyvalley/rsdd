# Ejemplo ejecutable R-SDD: `todo-api`

Servicio ligero de gestión de tareas en Python 3 estándar (cero dependencias
externas) aplicando **R-SDD** de punta a punta: spec viva, código, tests reales,
evidencia trazable y conformidad `Runtime-Compliant`.

## Comandos de verificación

```bash
python -m unittest discover -s examples/todo-api/tests -p "test_*.py" -v
python scripts/rsdd_check.py --spec-dir examples/todo-api/spec --root examples/todo-api --strict --check-links
python packs/toolkit/cli/rsdd.py state sync --spec-dir examples/todo-api/spec --check
python packs/toolkit/cli/rsdd.py conformance --spec-dir examples/todo-api/spec --root examples/todo-api --change 001-gestion-tareas
python packs/toolkit/cli/rsdd.py lint --spec-dir examples/todo-api/spec --root examples/todo-api --strict
python packs/toolkit/cli/rsdd.py metrics --spec-dir examples/todo-api/spec
```
