# DELTA DE SPEC — Cambio 011-concurrencia-state-y-deltas sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Motivo del cambio: añadir detección de colisiones de deltas entre cambios activos concurrentes y verificación determinista `rsdd state sync --check`.

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y entre cambios activos
concurrentes (`ERROR` en colisión `ADDED`, `WARN` en solapamiento
`MODIFIED`/`REMOVED`), que las dependencias de `tasks.md` forman un grafo
acíclico con IDs válidos y emite aviso si `log.md` conserva placeholders de
plantilla. El Toolkit provee compilación determinista Markdown → JSON
(`change export`, filtrando placeholders), sincronización determinista de
`STATE.md` (`state sync [--check]`), fusión/archivo atómico de Paso 9
(`change archive`, creando specs vivas nuevas desde plantilla si no existen,
sellando `log.md`, `evidence.md`, checklist de `tasks.md`, limpiando `STATE.md`
y registrando el evento en `## 2. Última acción relevante`), generación de
`evidence.md` desde resultados reales (`evidence build`, con `sha256` del diff
cuando hay repo Git, actualización opcional de `tasks.md` y salida JSON
`Esquema C`), CLI empaquetable sin dependencias con `--version` y suite
ejecutable de conformidad en `contracts/conformance/`.

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: colisión concurrente entre cambios activos
  - Given dos cambios activos simultáneos en `spec/changes/` que añaden (`ADDED`) o modifican/eliminan el mismo `DOM-RXX`
  - When se ejecuta `rsdd_check.py`
  - Then reporta `ERROR` en colisión `ADDED` y `WARN` en solapamiento `MODIFIED`/`REMOVED`

- Escenario: ciclo en dependencias de tareas
  - Given `tasks.md` donde `T01` depende de `T02` y `T02` depende de `T01`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error de ciclo en dependencias

- Escenario: fusión determinista de Paso 9, dominio nuevo y cierre atómico
  - Given un cambio listo para cierre (incluso con un dominio nuevo sin spec viva previa) y `log.md`/`evidence.md`/`tasks.md` pendientes de sellado
  - When se ejecuta `change archive`
  - Then crea o actualiza las specs vivas desde `templates/spec-viva.md`, sella `log.md` (`MERGED` sin placeholders), `## 8. Unificación` en `evidence.md`, la checklist de `tasks.md`, archiva el cambio, sincroniza `## 1. Cambios activos` y registra el evento en `## 2. Última acción relevante` de `STATE.md`

- Escenario: reescalado detectado al construir evidencia
  - Given resultados de ejecución donde el riesgo observado supera el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`

- Escenario: exportación de `objective`, `scope` multilínea, `acceptance_criteria` y `out_of_scope` en `change export`
  - Given un `proposal.md` con `## 1. Por qué`, rutas en línea o multilínea, `## 5. Criterios de aceptación` y `## 6. Fuera de alcance`, y `CONSTITUTION.md` con posibles placeholders
  - When se ejecuta `change export`
  - Then incluye `schema_version: "1.2"`, `objective`, `scope`, `acceptance_criteria`, `out_of_scope` y `constitution_gates` sin placeholders

- Escenario: actualización de `tasks.md`, hash SHA-256 real y salida JSON en `evidence build`
  - Given `results.json` con el bloque opcional `"tasks"`, `--json`/`--json-out` y un repo Git válido
  - When se ejecuta `evidence build`
  - Then actualiza los estados de `tasks.md`, calcula `sha256` del diff en `evidence.md` y `diff_hash`, y emite el `Esquema C` (`1.3`)

- Escenario: certificación de conformidad `Runtime-Compliant`, `state sync` y `--version`
  - Given la suite `contracts/conformance/`, `STATE.md` y la CLI empaquetable sin dependencias
  - When se ejecutan en CI o local
  - Then la suite certifica conformidad, `state sync --check` valida el índice de `STATE.md` y `rsdd --version` devuelve la versión vigente
