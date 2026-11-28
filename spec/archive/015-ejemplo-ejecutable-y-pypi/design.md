# DESIGN — [015-ejemplo-ejecutable-y-pypi] Ejemplo ejecutable completo y publicación en PyPI

## 1. Enfoque técnico elegido

1. **`examples/todo-api/`**: servicio en memoria 100% stdlib (`TodoItem`,
   `TodoService`) + 6 tests `unittest` reales cubriendo `TODO-R01..R04` + `/spec`
   con cambio archivado `001-gestion-tareas` (`MERGED`, `evidence.md` completo,
   `state sync` limpio y `lint --strict` sin hallazgos).
2. **`pyproject.toml` + `.github/workflows/publish-pypi.yml`**: metadatos PyPI
   estándar, `dependencies = []`, validación de `twine check` + smoke test de
   `.whl` en venv limpio y publicación OIDC.
3. **`docs/16-publicacion-pypi.md`**: guía de instalación y configuración de
   Trusted Publishing en PyPI.

## 2. Alternativas descartadas

- Guardar secretos `PYPI_API_TOKEN` en el workflow: inseguro frente a OIDC.

## 3. Puertos, adaptadores y contratos

- Workflow `publish-pypi.yml` activado en `release: types: [published]`.

## 4. Modelo de datos, migraciones e idempotencia

- 100% aditivo y retrocompatible con `1.0.0`–`1.4.0`.

## 5. Seguridad, privacidad y observabilidad

- Cero tokens estáticos; OIDC efímero (`id-token: write`).

## 6. Riesgos técnicos y plan de vuelta atrás (rollback)

- Rollback: revertir mediante `git revert`.
