# DELTA DE SPEC — Cambio 011-concurrencia-state-y-deltas sobre Dominio: Artefactos

Spec viva base: `/spec/specs/artefactos/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [ART-R05] Estado persistente en `STATE.md`

Motivo del cambio: habilitar sincronización determinista del índice de cambios activos mediante `rsdd state sync` para evitar conflictos de merge en trabajo concurrente multi-PR.

Descripción: `STATE.md` contiene la foto actual: cambios activos, última acción,
siguiente acción, bloqueos, preguntas pendientes y deuda. En trabajo secuencial
se actualiza cada sesión o hito; en trabajo concurrente multi-PR actúa como
índice reconstruible determinísticamente mediante `rsdd state sync` desde
`spec/changes/` y `spec/archive/`, preservando intactas las secciones humanas.

- Escenario: retomar tras una sesión
  - Given un agente nuevo sin contexto conversacional
  - When lee `STATE.md` y `tasks.md`
  - Then identifica el cambio activo, la tarea siguiente y los bloqueos

- Escenario: trabajo concurrente
  - Given varios cambios activos
  - When se actualiza `STATE.md`
  - Then actúa como índice ligero y el estado fino queda en cada `tasks.md`

- Escenario: reconstrucción determinista del índice en modo concurrente
  - Given varios PRs activos en `spec/changes/` que no editaron `STATE.md` manualmente
  - When se ejecuta `rsdd state sync` (o `rsdd state sync --check` en CI)
  - Then reconstruye `## 1. Cambios activos` y la lista de archivados preservando `## 2`–`## 6` sin conflictos de merge
