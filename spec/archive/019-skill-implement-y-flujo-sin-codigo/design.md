<!-- R-SDD — Diseño 019 — Nivel 2 -->

# DESIGN — 019-skill-implement-y-flujo-sin-codigo

## 1. Enfoque de diseño

- **5.ª skill (`rsdd-implement`)**: cubre el Paso 7 del ciclo (ejecución tarea a tarea de `tasks.md` y modo reparación con *Implementation Repair Brief*), manteniendo las fronteras estrictas de `AGT-R03`, `AGT-R04` e `INV-05` (nunca edita specs aprobadas ni aprueba o cierra su propio cambio).
- **Instalación uniforme**: se añade `"rsdd-implement"` a `SKILL_NAMES` en `rsdd.py` y a `[tool.setuptools.data-files]` en `pyproject.toml`, aprovechando el mismo mecanismo sin sobrescritura de `1.7.0`.
- **Documentación**: se amplía `docs/07-escenarios.md` (`### 2.4`) con el flujo completo sin código manual, las 4 responsabilidades humanas, el refuerzo de Capa 1 (E2E/comportamiento), la opción de escalar a runtimes `Runtime-Compliant` (como Speklay) y los límites reales (`BLOCKED`).
