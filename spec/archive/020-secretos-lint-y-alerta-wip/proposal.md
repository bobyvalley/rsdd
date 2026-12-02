<!-- R-SDD — Cambio 020 — Nivel 2 -->

# PROPOSAL — 020-secretos-lint-y-alerta-wip

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-12-02
Aprobado por: Roberto Lavalle (2026-12-02)

## 1. Por qué

Para reforzar `INV-04` (cero secretos) y evitar la acumulación de cambios sin cerrar (`ART-NF03` / cambios zombis) sin añadir dependencias externas:

1. **Escaneo ligero de secretos en `rsdd lint`**: detecta patrones de alta confianza (`sk-...`, `ghp_...`, `AKIA...`, `BEGIN ... PRIVATE KEY`) en `/spec` activo (`SPEC-SECRET-LEAK`, `HIGH`) y en tests (`TEST-SECRET-LEAK`, `HIGH`) sin exponer nunca el valor del secreto en logs.
2. **Alerta de límite WIP en `rsdd metrics`**: avisa cuando los cambios activos simultáneos en `spec/changes/` superan `--max-wip` (por defecto `3`).

## 2. Qué cambia

- `packs/toolkit/cli/rsdd_engine.py` y `rsdd.py`: `SECRET_LEAK_RE` en `lint_quality`, parámetro `max_active_wip` en `compute_metrics` y flag `--max-wip` en `rsdd metrics`.
- Tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `test_rsdd_cli.py`.
- Documentación (`docs/05-verificacion.md`, `docs/en/03-verification-evidence-and-agents.md`, `docs/en/06-concurrency-metrics-and-ide-adapters.md`, `packs/toolkit/README.md`) y release `1.10.0`.

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca `packs/toolkit/cli/`, `docs/`, `spec/` y `README*.md` |
| B. Reversibilidad | 1 | Regla aditiva y flag opcional retrocompatible con `1.x` |
| C. Incertidumbre | 1 | Cero falsos positivos verificados sobre el repo |
| D. Personas | 1 | Mejora seguridad e higiene WIP para equipos |
| E. Exposición | 1 | Detección determinista de fugas de credenciales (`INV-04`) |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Rutas permitidas (opcional): `packs/toolkit/`, `docs/`, `spec/`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`, `pyproject.toml`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`, `contracts/change-manifest.v1.md`.

## 5. Criterios de aceptación

- [AC-01] Given un archivo `.md` en `/spec` activo o un archivo de test con un secreto (`sk-...`, `ghp_...`, `AKIA...`, `BEGIN PRIVATE KEY`), When se ejecuta `rsdd lint`, Then reporta `SPEC-SECRET-LEAK` o `TEST-SECRET-LEAK` (`HIGH`) sin incluir el valor del secreto en `detail`, y el repo actual pasa con `HIGH=0`.
- [AC-02] Given `spec/changes/` con más cambios activos que `--max-wip`, When se ejecuta `rsdd metrics`, Then incluye `"max_wip"` en `changes` y emite alerta accionable en `alerts`.
- [AC-03] Given la documentación ES/EN y `packs/toolkit/README.md`, When se revisan, Then documentan `SPEC-SECRET-LEAK`/`TEST-SECRET-LEAK` y `--max-wip` en `1.10.0`.
- [AC-04] Given el repositorio en `1.10.0`, When se ejecutan todas las puertas deterministas y las 5 suites `unittest`, Then pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Sustituir herramientas especializadas de CI como `gitleaks` o `trufflehog`.

## 7. Preguntas abiertas

Ninguna.
