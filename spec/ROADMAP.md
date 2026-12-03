# ROADMAP — Fases e hitos de R-SDD

## Fase 1: `v0.3.0` — Capas opcionales, contratos y flujos conversacionales

- Objetivo verificable: contrato `contracts/runtime-conformance.md`, pack
  `packs/delivery/` en Markdown puro, pack `packs/toolkit/prompts/` con 4
  flujos conversacionales y `--check-links` en `rsdd_check.py` pasando
  `unittest` y CI en verde.
- Estado: DONE
- Cambios incluidos:
  - [x] `003-capas-contratos-y-flujos` (Nivel 2)

## Fase 2: Validación en proyecto real

- Objetivo verificable: al menos 3 cambios Nivel 1–2 cerrados con `evidence.md`
  real en 1–2 proyectos reales (incluyendo prueba de conformidad con un runtime
  externo) y registro priorizado de fricciones.
- Estado: DONE
- Dependencias: Fase 1 completada.
- Evidencia real: 3 cambios cerrados con `evidence.md` y `RUNTIME-COMPLIANT`
  en Speklay y piloto (`001-rsdd-runtime-migration`, `002-rsdd-evidence-v063` y
  `002-rsdd-archive-conformance`). Se levanta la congelación temporal.

## Fase 3: `v0.4.0` — Toolkit ejecutable (CLI ligera + GitHub Action)

- Objetivo verificable: CLI interactiva ligera (`rsdd init/new/check/close-check`)
  en biblioteca estándar y GitHub Action reutilizable probadas en CI con
  degradación limpia.
- Estado: DONE
- Dependencias: Fase 1 completada (Fase 2 de validación real sigue pendiente y
  puede apoyarse en `v0.4.0`).
- Cambios incluidos:
  - [x] `004-toolkit-cli-y-github-action` (Nivel 2)

## Fase 4: `v0.5.0` — Studio local opcional, inglés y guía multi-repo

- Objetivo verificable: UI local opcional *local-first* en `packs/studio/`
  leyendo y escribiendo `/spec`, traducción al inglés (`docs/en/`, `P02`) y
  ejemplo multi-repositorio en `/contracts`.
- Estado: DONE
- Dependencias: Fase 3 completada (Fase 2 de validación real sigue pendiente y
  puede apoyarse en `v0.5.0`).
- Cambios incluidos:
  - [x] `005-studio-ingles-y-multirepo` (Nivel 2)

## Fase 4.5: `v0.6.0` — Motor determinista de deltas, manifiesto y conformidad

- Objetivo verificable: validación estricta de deltas activos y ciclos de tareas,
  `change export` (`contracts/change-manifest.v1.md`), `change archive`,
  `evidence build` y `rsdd conformance` pasando las 3 suites `unittest`.
- Estado: DONE
- Dependencias: Fase 4 completada.
- Cambios incluidos:
  - [x] `006-motor-determinista-deltas-y-manifiesto` (Nivel 2)

## Fase 5: `v1.0.0` — Estabilización Core y Runtime Conformance

- Objetivo verificable: especificación `Core` y suite de conformidad
  `Runtime-Compliant` congeladas, guía de migración publicada y al menos dos
  implementaciones reales conformes.
- Estado: DONE
- Dependencias: Fase 4 completada + RFC MAJOR aprobado.
- Cambios incluidos:
  - [x] `010-estabilizacion-v100` (Nivel 2)

## Fase 6: `v1.1.0` — Concurrencia multi-PR y sincronización determinista de `STATE.md`

- Objetivo verificable: `rsdd state sync [--check]` reconstruyendo `## 1. Cambios activos`
  sin conflictos de merge y detección de colisiones de deltas entre cambios
  activos simultáneos en `rsdd_check.py`.
- Estado: DONE
- Dependencias: Fase 5 completada.
- Cambios incluidos:
  - [x] `011-concurrencia-state-y-deltas` (Nivel 2)

## Fase 7: `v1.2.0` — Métricas ejecutables de verificación (`VER-R07`)

- Objetivo verificable: comando `rsdd metrics [--json] [--out]` calculando
  tamaño medio, tasa de reescalado, cobertura y hallazgos desde `/spec`.
- Estado: DONE
- Dependencias: Fase 6 completada.
- Cambios incluidos:
  - [x] `012-metricas-verificacion` (Nivel 2)

## Fase 8: `v1.3.0` — Integración lista para agentes/IDEs y alcance internacional

- Objetivo verificable: adaptadores ligeros copiables en `packs/toolkit/adapters/`
  (`rsdd init --adapter`) y documentación en inglés completa (`docs/en/`).
- Estado: DONE
- Dependencias: Fase 7 completada.
- Cambios incluidos:
  - [x] `013-adaptadores-ide-y-docs-en` (Nivel 2)

## Fase 9: `v1.4.0` — Calidad semántica y paquete de revisión independiente

- Objetivo verificable: `rsdd lint` (heurísticas en specs y auditoría AST de
  tests), `rsdd review check-scope` y `rsdd review pack` (`VER-R12`).
- Estado: DONE
- Dependencias: Fase 8 completada.
- Cambios incluidos:
  - [x] `014-calidad-semantica-y-revision` (Nivel 2)

## Fase 10: `v1.5.0` — Ejemplo ejecutable con código/tests y publicación PyPI

- Objetivo verificable: ejemplo ejecutable con código + tests reales pasando en
  CI y publicación automatizada de `rsdd-cli` en PyPI.
- Estado: DONE
- Dependencias: Fase 9 completada.
- Cambios incluidos:
  - [x] `015-ejemplo-ejecutable-y-pypi` (Nivel 2)

## Fase 11: `v1.6.0` — Checks deterministas de antipatrones y regla de falsabilidad

- Objetivo verificable: checks ejecutables de compuertas con comando y
  resultado sin fallo, bloqueo de autorrevisión (`INV-05`), detección
  `SPEC-DRIFT-DURING-BUILD` en `rsdd review check-scope` y regla explícita de
  falsabilidad en docs y `rsdd review pack` (`VER-R08`, `VER-R12`).
- Estado: DONE
- Dependencias: Fase 10 completada.
- Cambios incluidos:
  - [x] `016-checks-antipatrones-y-falsabilidad` (Nivel 2)

## Fase 12: `v1.7.0` — Agent Skills estándar, Implementation Repair Brief y seguridad acotada

- Objetivo verificable: 4 *Agent Skills* estándar (`agentskills.io`) en
  `packs/toolkit/skills/` instalables con `rsdd init --adapter agents-skills|claude-skills|all`,
  y `rsdd review pack` con checklist de seguridad acotada al diff (`E >= 1`)
  y plantilla de *Implementation Repair Brief* (`AGT-R08`, `VER-R12`).
- Estado: DONE
- Dependencias: Fase 11 completada.
- Cambios incluidos:
  - [x] `017-agent-skills-y-repair-brief` (Nivel 2)

## Fase 13: `v1.8.0` — Trinquete brownfield, detección de stack y verificación de diff hash

- Objetivo verificable: `rsdd lint --baseline` / `--update-baseline` (trinquete
  sin número de línea), `rsdd detect` (detección de stack en solo lectura) y
  `rsdd conformance --verify-diff-hash` (`VER-R11`, `VER-R12`).
- Estado: DONE
- Dependencias: Fase 12 completada.
- Cambios incluidos:
  - [x] `018-ratchet-detect-y-diff-hash` (Nivel 2)

## Fase 14: `v1.9.0` — Skill `rsdd-implement` y flujo completo delegado en agentes

- Objetivo verificable: 5.ª *Agent Skill* estándar `rsdd-implement` (Paso 7 y
  modo *Implementation Repair Brief*) instalada vía `rsdd init --adapter` y
  empaquetada en `pyproject.toml`, más escenario oficial de desarrollo sin
  código manual (`AGT-R08`).
- Estado: DONE
- Dependencias: Fase 13 completada.
- Cambios incluidos:
  - [x] `019-skill-implement-y-flujo-sin-codigo` (Nivel 2)

## Fase 15: `v1.10.0` — Escaneo de secretos en `rsdd lint` y alerta WIP en `rsdd metrics`

- Objetivo verificable: detección ligera de secretos en `/spec` activo y tests
  (`SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` sin exponer valores) y alerta de
  límite WIP en `rsdd metrics --max-wip` (`VER-R07`, `VER-R12`).
- Estado: DONE
- Dependencias: Fase 14 completada.
- Cambios incluidos:
  - [x] `020-secretos-lint-y-alerta-wip` (Nivel 2)

## Fase 16: `v1.11.0` — Encadenamiento `parent:`, lint de granularidad y contrato `evidence-input.v1`

- Objetivo verificable: campo opcional `Padre:`/`parent:` validado sin ciclos
  ni padres archivados (`rsdd_check.py`, `close-check`, `state sync`,
  `change export`), avisos de granularidad en `rsdd lint` y contrato versionado
  `evidence-input.v1` en `evidence build` (`ART-R05`, `VER-R11`, `VER-R12`).
- Estado: DONE
- Dependencias: Fase 15 completada.
- Cambios incluidos:
  - [x] `021-parent-granularidad-y-evidence-input` (Nivel 2)

## Fase 17: `v1.12.0` — Puerta `ready-check`, permisos declarativos de sandbox y traza de ejecución

- Objetivo verificable: puerta pre-implementación `rsdd change ready-check`,
  permisos declarativos de sandbox (`permissions` en `proposal.md` y
  `change export`), `execution_trace` opcional en `evidence-input.v1` y
  principio *computar en lugar de predecir* (`VER-R11`, `AGT-R04`).
- Estado: DONE
- Dependencias: Fase 16 completada.
- Cambios incluidos:
  - [x] `022-ready-check-permisos-y-traza` (Nivel 2)

## Reglas

- Cada fase tiene un objetivo verificable, no una lista de deseos.
- Cada fase se trocea en cambios Nivel 1–2.
- Un cambio Nivel 3 no se ejecuta de golpe.
