# DELTA DE SPEC — Cambio 007-alcance-y-objetivo-en-manifiesto sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Motivo del cambio: exportar `objective` y `scope` (`allowed_paths`,
`read_only_contracts`) en `change export` para habilitar mínimo privilegio en
runtimes externos.

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y que las dependencias
de `tasks.md` forman un grafo acíclico con IDs válidos. El Toolkit provee
compilación determinista Markdown → JSON (`change export`, incluyendo
`objective` y `scope`), fusión/archivo de Paso 9 (`change archive`), generación
de `evidence.md` desde resultados reales (`evidence build`) y comprobación
ejecutable de conformidad (`conformance`).

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: ciclo en dependencias de tareas
  - Given `tasks.md` donde `T01` depende de `T02` y `T02` depende de `T01`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error de ciclo en dependencias

- Escenario: fusión determinista de Paso 9
  - Given un cambio listo para cierre con deltas y `evidence.md` completo
  - When se ejecuta `change archive`
  - Then fusiona los deltas en las specs vivas, actualiza fechas, archiva el cambio y actualiza `STATE.md`

- Escenario: reescalado detectado al construir evidencia
  - Given resultados de ejecución donde el riesgo observado supera el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`

- Escenario: exportación de `objective` y `scope` en `change export`
  - Given un `proposal.md` con `## 1. Por qué` y campos opcionales `Rutas permitidas` y `Contratos de solo lectura`
  - When se ejecuta `change export`
  - Then incluye `schema_version: "1.1"`, `objective` y `scope: { allowed_paths, read_only_contracts }` (o `[]` si se omiten)
