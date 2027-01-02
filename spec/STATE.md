# STATE — Estado actual de R-SDD

Última actualización: 2027-01-02 por rsdd state sync
Última sincronización de specs: 2027-01-02 (026-higiene-gitignore-docker-y-ergonomia)
Modo de trabajo: Secuencial
Fase actual (ROADMAP): v1.12.0 — Fases 1 a 17 DONE

## 1. Cambios activos

| ID cambio | Nivel | Dominios afectados | Responsable | Estado | Próxima acción |
|---|---|---|---|---|---|
| — | — | — | — | — | Ninguno |

No hay cambios activos. Los cambios `000-fundacion-rsdd`, `001-evidencia-ejecutable`, `002-pulido-v021-y-licencia`, `003-capas-contratos-y-flujos`, `004-toolkit-cli-y-github-action`, `005-studio-ingles-y-multirepo`, `006-motor-determinista-deltas-y-manifiesto`, `007-alcance-y-objetivo-en-manifiesto`, `008-fricciones-fase2-speklay`, `009-cierre-atomico-y-bugs-motor`, `010-estabilizacion-v100`, `011-concurrencia-state-y-deltas`, `012-metricas-verificacion`, `013-adaptadores-ide-y-docs-en`, `014-calidad-semantica-y-revision`, `015-ejemplo-ejecutable-y-pypi`, `016-checks-antipatrones-y-falsabilidad`, `017-agent-skills-y-repair-brief`, `018-ratchet-detect-y-diff-hash`, `019-skill-implement-y-flujo-sin-codigo`, `020-secretos-lint-y-alerta-wip`, `021-parent-granularidad-y-evidence-input`, `022-ready-check-permisos-y-traza`, `023-packaging-windows-y-java-maven`, `024-archive-y-review-ergonomia`, `025-listas-multilinea-proposal`, `026-higiene-gitignore-docker-y-ergonomia` están archivados.

## 2. Última acción relevante

- 2027-01-02: archivado cambio `026-higiene-gitignore-docker-y-ergonomia` vía `rsdd change archive`.
- 2026-12-29: archivado cambio `025-listas-multilinea-proposal` vía `rsdd change archive`.
- 2026-12-20: archivado cambio `024-archive-y-review-ergonomia` vía `rsdd change archive`.
- 2026-12-19: archivado cambio `023-packaging-windows-y-java-maven` vía `rsdd change archive`.
- 2026-12-04: archivado cambio `022-ready-check-permisos-y-traza` vía `rsdd change archive`.
- 2026-12-03: archivado cambio `021-parent-granularidad-y-evidence-input` vía `rsdd change archive`.
- 2026-12-02: archivado cambio `020-secretos-lint-y-alerta-wip` vía `rsdd change archive`.
- 2026-11-30: archivado cambio `019-skill-implement-y-flujo-sin-codigo` vía `rsdd change archive`.
- 2026-11-30: archivado cambio `018-ratchet-detect-y-diff-hash` vía `rsdd change archive`.
- 2026-11-30: archivado cambio `017-agent-skills-y-repair-brief` vía `rsdd change archive`.
- 2026-11-30: archivado cambio `016-checks-antipatrones-y-falsabilidad` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `015-ejemplo-ejecutable-y-pypi` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `014-calidad-semantica-y-revision` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `013-adaptadores-ide-y-docs-en` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `012-metricas-verificacion` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `011-concurrencia-state-y-deltas` vía `rsdd change archive`.
- 2026-11-28: archivado cambio `010-estabilizacion-v100` vía `rsdd change archive`.
- 2026-11-26: fundación (`v0.1.0`), evidencia ejecutable (`v0.2.0`), licencia
  MIT (`v0.2.1`) y capas opcionales + contratos (`v0.3.0`).
- 2026-11-27: `v0.4.0` (CLI + Action), `v0.5.0` (Studio + inglés + multi-repo),
  `v0.6.0` (motor determinista de deltas/manifiesto/conformidad), `v0.6.1`
  (`objective` y `scope`), `v0.6.2` (4 fricciones de Fase 2) y `v0.6.3`
  (cierre atómico y corrección de bugs del motor).

## 3. Siguiente acción prevista

- Mantenimiento evolutivo de la rama `1.x` y activación de Trusted Publishing
  en PyPI según `docs/16-publicacion-pypi.md`.

## 4. Bloqueos abiertos (BLOCKED)

- Ninguno.

## 5. Preguntas pendientes para humanos (NEEDS_CONTEXT)

- Ninguna.

## 6. Deuda o avisos recientes (DONE_WITH_CONCERNS / hotfixes pendientes)

- El validador cubre estructura, consistencia de deltas, grafo acíclico de
  tareas, matriz de aceptación y enlaces relativos; no valida calidad semántica
  de la revisión.
