# PROPOSAL — [010-estabilizacion-v100] Estabilización Core v1.0.0 y Runtime Conformance

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

La **Fase 2** (*Validación en proyecto real*) se ha completado con tres cambios
reales cerrados con `evidence.md` y `RUNTIME-COMPLIANT` (`001-rsdd-runtime-migration`,
`002-rsdd-evidence-v063` y `002-rsdd-archive-conformance`). Es el momento de
estabilizar R-SDD `v1.0.0` (`Fase 5`), incorporando las últimas mejoras de
acabado observadas en Fase 2, el empaquetado estándar sin dependencias, la suite
ejecutable de conformidad `Runtime-Compliant` y las guías brownfield y de
migración `0.x → 1.0.0`.

## 2. Qué cambia

- `ADR-0010`: estabilización `Core 1.0.0`, contratos `1.0.0`/`1.3.0` y
  empaquetado sin dependencias (`ADR-0004`).
- Acabado de Fase 2:
  - `rsdd_check.py` y `close-check`: aviso (`WARN`) si un `log.md` `MERGED` o en
    cierre conserva placeholders (`[Tarea TXX]`, `[Fecha]`, `[Enlace a`).
  - `rsdd_engine.py`: cálculo de `sha256` real del diff (`git diff base..head`)
    en `evidence build` y registro automático de evento en `## 2. Última acción relevante`
    de `STATE.md` al ejecutar `change archive`.
- Empaquetado CLI: `pyproject.toml` (`dependencies = []`), `__init__.py`
  mínimos, `_resolve_repo_root()` y `rsdd --version`.
- Suite ejecutable de conformidad `contracts/conformance/` integrada en CI
  (`.github/workflows/rsdd.yml`) y congelación de `runtime-conformance.md`
  (`1.0.0`).
- Guías `docs/14-adopcion-brownfield.md` y `docs/15-migracion-v1.md`.
- Cierre formal de Fase 2 y Fase 5 en `spec/ROADMAP.md` y publicación de `v1.0.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `scripts/`, `packs/toolkit/`, `contracts/`, `docs/`, `spec/` y CI |
| B. Reversibilidad | 2 | Congela contratos públicos `1.0.0` y publica release MAJOR `v1.0.0` |
| C. Incertidumbre | 0 | Validado en 3 cambios reales de Fase 2 |
| D. Personas | 2 | Todos los adoptantes y runtimes externos |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **7 → Nivel 2** | Override aplicado (B=2 o E=2): Sí (B=2) |

## 4. Impacto y riesgo

- Dominios afectados: `verificacion`.
- Contratos públicos afectados: `contracts/runtime-conformance.md` (`1.0.0`),
  `contracts/change-manifest.v1.md` (`1.3.0`).
- Rutas permitidas (opcional):
  - `pyproject.toml`
  - `scripts/`
  - `packs/`
  - `contracts/`
  - `docs/`
  - `spec/`
  - `.github/workflows/rsdd.yml`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/multi-repo-guide.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [VER-R11] Empaquetado sin dependencias y comando `rsdd --version`.
  - Given el repositorio con `pyproject.toml` (`dependencies = []`)
  - When se ejecuta `python packs/toolkit/cli/rsdd.py --version` o `python -m packs.toolkit.cli.rsdd --version`
  - Then ambos imprimen `rsdd 1.0.0` con código `0`
- [VER-R11] Hash SHA-256 real del diff en `evidence build`.
  - Given un repositorio Git con dos commits `base` y `head`
  - When se ejecuta `evidence build`
  - Then `evidence.md` y el Esquema C (`diff_hash`) incluyen `sha256:<64-hex>`
- [VER-R05] Aviso de placeholders en `log.md` y evento automático en `STATE.md`.
  - Given un `log.md` `MERGED` con `[Tarea TXX]` o un cierre con `change archive`
  - When se ejecuta `rsdd_check.py` o `change archive`
  - Then `rsdd_check.py` emite `WARN` y `change archive` añade la entrada en `## 2. Última acción relevante` de `STATE.md`
- [VER-R10] Suite ejecutable de conformidad `Runtime-Compliant`.
  - Given `contracts/conformance/test_runtime_conformance.py`
  - When se ejecuta en local y CI
  - Then certifica los 5 casos (ciclo completo + 4 casos negativos) en verde
- [ART-R06] Guías de adopción brownfield y migración `0.x → 1.0.0`.
  - Given un proyecto heredado o en `0.x`
  - When consulta `docs/14-adopcion-brownfield.md` y `docs/15-migracion-v1.md`
  - Then encuentra instrucciones agnósticas y enlaces válidos (`0` rotos)
- RNF: cero dependencias externas (`ADR-0004`) y 100% retrocompatible con `0.6.x`.

## 6. Fuera de alcance de este cambio

- Migradores propietarios de herramientas de terceros.
- Cambios rompientes en el formato `/spec` de `0.6.x`.

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿`v1.0.0` rompe compatibilidad con repositorios en `0.6.x`?
  - Respuesta humana: No, mantiene 100% compatibilidad hacia atrás con `0.6.x`.

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
