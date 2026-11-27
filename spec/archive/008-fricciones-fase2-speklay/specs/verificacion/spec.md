# DELTA DE SPEC — Cambio 008-fricciones-fase2-speklay sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Motivo del cambio: soportar `scope` multilínea, exportar `acceptance_criteria` y `out_of_scope` (`schema_version: "1.2"`) y limpiar `## 1. Cambios activos` en `STATE.md` al ejecutar `change archive`.

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y que las dependencias
de `tasks.md` forman un grafo acíclico con IDs válidos. El Toolkit provee
compilación determinista Markdown → JSON (`change export`, incluyendo
`objective`, `scope` en línea o multilínea, `acceptance_criteria` y
`out_of_scope`), fusión/archivo de Paso 9 (`change archive`, limpiando la fila
del cambio en `## 1. Cambios activos` de `STATE.md`), generación de
`evidence.md` desde resultados reales (`evidence build`) y comprobación
ejecutable de conformidad (`conformance`).

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: ciclo en dependencias de tareas
  - Given `tasks.md` donde `T01` depende de `T02` y `T02` depende de `T01`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error de ciclo en dependencias

- Escenario: fusión determinista de Paso 9 y limpieza de `STATE.md`
  - Given un cambio listo para cierre con deltas, `evidence.md` completo y fila activa en `STATE.md`
  - When se ejecuta `change archive`
  - Then fusiona los deltas en las specs vivas, actualiza fechas, archiva el cambio y limpia su fila en `## 1. Cambios activos` de `STATE.md`

- Escenario: reescalado detectado al construir evidencia
  - Given resultados de ejecución donde el riesgo observado supera el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`

- Escenario: exportación de `objective`, `scope` multilínea, `acceptance_criteria` y `out_of_scope` en `change export`
  - Given un `proposal.md` con `## 1. Por qué`, rutas en línea o multilínea, `## 5. Criterios de aceptación` y `## 6. Fuera de alcance`
  - When se ejecuta `change export`
  - Then incluye `schema_version: "1.2"`, `objective`, `scope`, `acceptance_criteria` y `out_of_scope` (o `[]` si se omiten)
