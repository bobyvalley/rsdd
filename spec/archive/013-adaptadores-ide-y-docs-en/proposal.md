# PROPOSAL — [013-adaptadores-ide-y-docs-en] Adaptadores ligeros para IDEs/agentes y documentación en inglés

Autor: Roberto Lavalle + agente R-SDD | Fecha: 2026-11-28 | Estado: APPROVED

## 1. Por qué (problema u oportunidad)

Quien adopta R-SDD hoy quiere integrar las reglas en su agente o IDE en un
solo paso sin perder portabilidad (`AGT-NF02`), y la comunidad internacional
necesita en `docs/en/` las guías completas de adopción brownfield, migración
`1.x`, concurrencia multi-PR y métricas.

## 2. Qué cambia

- Nuevo directorio `packs/toolkit/adapters/` con 4 adaptadores ligeros copiables
  (`claude`, `cursor`, `copilot`, `antigravity`) que delegan siempre en
  `AGENTS.md` y `/spec` sin duplicar normativa.
- Nuevo flag `rsdd init --adapter <claude|cursor|copilot|antigravity|all>` en
  `packs/toolkit/cli/rsdd.py` y empaquetado de datos en `pyproject.toml`.
- Nuevo requisito `[AGT-R08]` en `spec/specs/agentes/spec.md`.
- Guías en inglés `docs/en/05-brownfield-and-migration.md` y
  `docs/en/06-concurrency-metrics-and-ide-adapters.md` + actualización de
  `docs/en/README.md` y `README.en.md`.
- Actualización de `spec/ROADMAP.md` (Fase 8 `DONE`, Fases 9 y 10 planificadas).
- Publicación de `v1.3.0`.

## 3. Clasificación de nivel (ejes A–E)

| Eje | Puntuación (0/1/2) | Justificación breve |
|---|---|---|
| A. Alcance | 2 | Toca `packs/toolkit/adapters/`, `rsdd.py`, `docs/en/`, `agentes/spec.md`, `pyproject.toml` |
| B. Reversibilidad | 1 | Reversible con esfuerzo, 100% retrocompatible |
| C. Incertidumbre | 0 | Formatos de adaptadores estándar conocidos |
| D. Personas | 2 | Adoptantes de múltiples IDEs y comunidad internacional |
| E. Exposición | 1 | Repositorio público, sin secretos ni PII |
| **Total y nivel** | **6 → Nivel 2** | Override aplicado (B=2 o E=2): No |

## 4. Impacto y riesgo

- Dominios afectados: `agentes`.
- Contratos públicos afectados: ninguno.
- Rutas permitidas (opcional):
  - `packs/toolkit/`
  - `docs/en/`
  - `spec/`
  - `pyproject.toml`
  - `VERSION`
  - `CHANGELOG.md`
  - `README.md`
  - `README.en.md`
- Contratos de solo lectura (opcional):
  - `contracts/runtime-conformance.md`
  - `contracts/change-manifest.v1.md`

## 5. Criterios de aceptación (Given/When/Then) y RNF

- [AGT-R08] Instalación de adaptadores ligeros mediante `rsdd init --adapter`.
  - Given un proyecto inicializado o nuevo
  - When se ejecuta `rsdd init --adapter claude --adapter cursor` o `--adapter all`
  - Then copia los adaptadores solicitados sin sobrescribir archivos existentes salvo `--force`, y sin acoplar `Core`
- [ART-R06] Documentación internacional completa en `docs/en/`.
  - Given un adoptante de habla inglesa
  - When consulta `docs/en/05-brownfield-and-migration.md` y `docs/en/06-concurrency-metrics-and-ide-adapters.md`
  - Then encuentra las guías de brownfield, migración, concurrencia, métricas y adaptadores con `0` enlaces rotos
- RNF: cero dependencias externas (`ADR-0004`) y degradación limpia (`AGT-NF02`).

## 6. Fuera de alcance de este cambio

- Auditoría semántica `rsdd lint` y paquete de revisión `rsdd review` (reservados para `v1.4.0`, Fase 9).
- Ejemplo ejecutable con código/tests y publicación en PyPI (reservados para `v1.5.0`, Fase 10).

## 7. Preguntas abiertas (deben llegar a CERO antes del Paso 4)

- [x] [Q01] ¿Los adaptadores sustituyen a `AGENTS.md` o `/spec`?
  - Respuesta humana: No, actúan como puente ligero hacia `AGENTS.md` y `/spec` (`AGT-NF02`).

## 8. Aprobación

- Aprobado por: Roberto Lavalle | Fecha: 2026-11-28 | Nivel: 2.

> Nota: al cerrar el cambio, el riesgo observado se registra en `evidence.md`
> (Nivel 2+); el nivel nunca baja.
