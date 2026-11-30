<!-- R-SDD — Cambio 018 — Nivel 2 -->

# PROPOSAL — 018-ratchet-detect-y-diff-hash

Estado: APPROVED
Responsable: Roberto Lavalle
Fecha: 2026-11-30
Aprobado por: Roberto Lavalle (2026-11-30)

## 1. Por qué

Para facilitar la adopción *brownfield* sin falsos rojos y blindar criptográficamente el candidato congelado de Capa 3:

1. **Trinquete (*ratchet*) en `rsdd lint`**: permite adoptar `rsdd lint --baseline` en repositorios con deuda heredada sin bloquear CI, fallando solo por hallazgos nuevos (`--update-baseline` solo permite mantener o reducir deuda).
2. **Detección automática de stack y puertas (`rsdd detect`)**: analiza el repositorio en modo solo lectura (Python, Node/TS, Java/Maven/Gradle, Go, Rust, linters y CI) y sugiere comandos de Capa 1 listos para `spec/CONSTITUTION.md` y `rsdd-bootstrap`.
3. **Verificación de huella del candidato congelado (`rsdd conformance --verify-diff-hash`)**: recomputa `sha256` de `git diff base..head` y falla si no coincide con el registrado en `evidence.md`.

## 2. Qué cambia

- `packs/toolkit/cli/rsdd_engine.py` y `rsdd.py`: `apply_lint_baseline`, `update_lint_baseline`, `detect_stack`, `format_detect_markdown`, `--baseline` / `--update-baseline` en `lint`, subcomando `detect` y `--verify-diff-hash` en `conformance`.
- Tests unitarios y CLI en `packs/toolkit/cli/test_rsdd_engine.py` y `test_rsdd_cli.py`.
- `.gitignore`, `packs/toolkit/skills/rsdd-bootstrap/SKILL.md`, `packs/toolkit/README.md`, `docs/05-verificacion.md`, `docs/14-adopcion-brownfield.md`, `docs/en/03-verification-evidence-and-agents.md`, `docs/en/05-brownfield-and-migration.md` y release `1.8.0`.

## 3. Clasificación de riesgo (ejes A–E)

| Eje | Puntuación (0–2) | Justificación |
|---|---:|---|
| A. Alcance | 1 | Toca `packs/toolkit/`, `docs/`, `spec/`, `.gitignore` y `README*.md` |
| B. Reversibilidad | 1 | Flags y subcomando aditivos, 100% retrocompatibles con `1.x` |
| C. Incertidumbre | 1 | Verificación Git real en `--verify-diff-hash` y trinquete |
| D. Personas | 1 | Afecta a adoptantes *brownfield* y runtimes en CI |
| E. Exposición | 1 | Refuerza integridad criptográfica de evidencias |
| **Total y nivel** | **5** | **Nivel 2** |

- Override aplicado: No.

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Rutas permitidas (opcional): `packs/toolkit/`, `docs/`, `spec/`, `.gitignore`, `README.md`, `README.en.md`, `CHANGELOG.md`, `VERSION`, `pyproject.toml`.
- Contratos de solo lectura (opcional): `contracts/runtime-conformance.md`, `contracts/change-manifest.v1.md`.

## 5. Criterios de aceptación

- [AC-01] Given un repo con deuda heredada en `rsdd lint`, When se crea un baseline con `--update-baseline` y se ejecuta `--baseline`, Then los hallazgos heredados se ignoran (incluso si cambian de línea), cualquier hallazgo nuevo falla (`exit 1`), falta de baseline devuelve `exit 2`, y `--update-baseline` rechaza subidas de deuda (`exit 1`).
- [AC-02] Given un repositorio con manifiestos reales, When se ejecuta `rsdd detect [--root .] [--json]`, Then detecta stacks, gestores, linters, CI y sugiere puertas de Capa 1 en modo solo lectura.
- [AC-03] Given un cambio con `evidence.md` que contiene `sha256` del diff, When se ejecuta `rsdd conformance --verify-diff-hash`, Then pasa (`exit 0`) si coincide con `git diff base..head` y falla (`exit 1`) si falta o fue alterado.
- [AC-04] Given `.gitignore`, `rsdd-bootstrap/SKILL.md` y la documentación ES/EN, When se revisan, Then ignoran `*.egg-info/`/`dist/`/`build/` y documentan `1.8.0`.
- [AC-05] Given el repositorio completo en `1.8.0`, When se ejecutan todas las puertas deterministas y las 5 suites `unittest`, Then pasan con 0 errores y 0 avisos.

## 6. Fuera de alcance

- Paneles TUI en terminal o hooks acoplados a un IDE específico (`AGT-NF02`).
- Ejecución de binarios externos o red dentro de `rsdd detect`.

## 7. Preguntas abiertas

Ninguna.
