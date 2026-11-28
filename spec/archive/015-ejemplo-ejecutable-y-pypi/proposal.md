# PROPOSAL — [015-ejemplo-ejecutable-y-pypi] Ejemplo ejecutable completo y publicación en PyPI

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Hasta `v1.4.0`, `examples/minimal/` solo contenía Markdown sin código ni tests
ejecutables, y `pyproject.toml` no incluía los metadatos completos ni el
workflow OIDC necesarios para publicar `rsdd-cli` en PyPI sin secretos
estáticos.

## 2. Qué cambia

- Nuevo ejemplo ejecutable completo en `examples/todo-api/` (Python stdlib,
  6 tests `unittest` reales, `/spec` completo y cambio `001-gestion-tareas`
  cerrado `RUNTIME-COMPLIANT` y `lint`-clean).
- Actualización de `VER-R10` en `spec/specs/verificacion/spec.md` añadiendo el
  escenario de validación en CI del ejemplo ejecutable.
- Metadatos completos en `pyproject.toml` (`keywords`, `classifiers`, `[project.urls]`),
  nuevo workflow `.github/workflows/publish-pypi.yml` (Trusted Publishing OIDC)
  y actualización de `.github/workflows/rsdd.yml`.
- Nueva guía `docs/16-publicacion-pypi.md` + actualización de `README.md`,
  `README.en.md` y `spec/ROADMAP.md` (Fase 10 `DONE`).
- Nuevos tests en `packs/toolkit/cli/test_rsdd_cli.py`.
- Publicación de `v1.5.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `examples/todo-api/`, `pyproject.toml`, `.github/workflows/`, `docs/`, `spec/` |
| B. Reversibilidad | 1 | Reversible con esfuerzo, aditivo y 100% retrocompatible |
| C. Incertidumbre | 0 | Estructura y flujo OIDC estándar |
| D. Personas | 2 | Adoptantes externos y usuarios `pipx` |
| E. Exposición | 1 | Repositorio público, sin credenciales ni secretos |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: ninguno.
- Rutas permitidas (opcional):
  - `examples/todo-api/`
  - `pyproject.toml`
  - `.github/workflows/`
  - `docs/`
  - `packs/toolkit/cli/test_rsdd_cli.py`
  - `spec/`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`
  - `contracts/change-manifest.v1.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R10] Ejemplo ejecutable completo (`examples/todo-api/`).
  - Given `examples/todo-api/` con código Python stdlib, 6 tests reales y `/spec` cerrado
  - When se ejecutan `unittest`, `rsdd_check.py --strict --check-links`, `state sync --check`, `conformance` y `rsdd lint --strict`
  - Then todos pasan con código `0` y sin hallazgos
- [VER-R10] Empaquetado PyPI y workflow OIDC sin secretos estáticos.
  - Given `pyproject.toml` con metadatos completos y `.github/workflows/publish-pypi.yml`
  - When se publica una release en GitHub
  - Then construye el wheel, ejecuta smoke test de instalación y publica vía OIDC (`id-token: write`)
- [ART-R06] Documentación de publicación y ejemplo en `docs/16-publicacion-pypi.md` y READMEs.
  - Given un mantenedor o adoptante
  - When consulta `docs/16-publicacion-pypi.md`
  - Then encuentra instrucciones completas sin enlaces rotos (`0` errores)
- RNF: cero dependencias externas (`ADR-0004`) y cero secretos estáticos.

## 6. Fuera de alcance de este cambio

- Credenciales o tokens personales embebidos en el repositorio.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Se requieren tokens estáticos en GitHub Actions para publicar en PyPI?
  - Respuesta humana: No, usar Trusted Publishing OIDC (`id-token: write`).

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
