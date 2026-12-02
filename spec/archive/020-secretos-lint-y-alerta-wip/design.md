<!-- R-SDD — Diseño 020 — Nivel 2 -->

# DESIGN — 020-secretos-lint-y-alerta-wip

## 1. Enfoque de diseño

- **Escaneo de secretos (`SECRET_LEAK_RE`)**: regex de alta precisión en `lint_quality` sobre todos los `.md` activos de `/spec` (excluyendo `archive/`, incluso dentro de bloques de código) y sobre archivos de test. Nunca imprime el token detectado en `detail` para evitar fugas en logs de CI.
- **Límite WIP (`max_active_wip=3` / `--max-wip`)**: en `compute_metrics`, añade `changes.max_wip` y emite alerta si `max_active_wip > 0` y `len(active_dirs) > max_active_wip`.
