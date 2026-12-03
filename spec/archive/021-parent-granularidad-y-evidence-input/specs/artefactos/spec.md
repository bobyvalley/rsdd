# DELTA — Dominio: Artefactos

## MODIFIED

### [ART-R05] Estado persistente en `STATE.md` y encadenamiento padre-hijo

Descripción: `STATE.md` contiene la foto actual: cambios activos, última acción,
siguiente acción, bloqueos, preguntas pendientes y deuda. En trabajo secuencial
se actualiza cada sesión o hito; en trabajo concurrente multi-PR actúa como
índice reconstruible determinísticamente mediante `rsdd state sync` desde
`spec/changes/` y `spec/archive/`, preservando intactas las secciones humanas.
Opcionalmente, un `proposal.md` puede declarar `Padre: <NNN-slug|EP-XX>`
(`rsdd change new --parent`) para encadenar mini-cambios a un cambio padre o
épica; `rsdd state sync` los agrupa bajo su padre en `## 1. Cambios activos`,
`change export` expone `"parent"` y `close-check` impide cerrar un padre con
hijos activos.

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

- Escenario: encadenamiento padre-hijo en cambios activos y STATE.md
  - Given un cambio hijo en `spec/changes/` que declara `Padre: <parent>` apuntando a un cambio activo o épica en `spec/product/epics/`
  - When se ejecutan `rsdd state sync` y `rsdd change export`
  - Then `STATE.md` agrupa al hijo bajo su padre manteniendo 6 columnas y el manifiesto JSON expone `"parent"`
