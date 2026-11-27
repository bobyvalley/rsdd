# DELTA DE SPEC — Cambio 009-cierre-atomico-y-bugs-motor sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Motivo del cambio: corregir `REPO_ROOT` para dominios nuevos, filtrar placeholders en `constitution_gates`, soportar actualización opcional de `tasks.md` + salida JSON (`Esquema C` `1.3`) en `evidence build`, y sellar atómicamente `evidence.md`, `log.md` y checklist de `tasks.md` en `change archive`.

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y que las dependencias
de `tasks.md` forman un grafo acíclico con IDs válidos. El Toolkit provee
compilación determinista Markdown → JSON (`change export`, filtrando placeholders
de plantilla), fusión/archivo atómico de Paso 9 (`change archive`, creando
specs vivas nuevas desde plantilla si no existen, sellando `log.md`,
`evidence.md`, checklist de `tasks.md` y limpiando `STATE.md`), generación de
`evidence.md` desde resultados reales (`evidence build`, con actualización
opcional de `tasks.md` y salida JSON estructurada `Esquema C`) y comprobación
ejecutable de conformidad (`conformance`).

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: ciclo en dependencias de tareas
  - Given `tasks.md` donde `T01` depende de `T02` y `T02` depende de `T01`
  - When se ejecuta `rsdd_check.py`
  - Then reporta error de ciclo en dependencias

- Escenario: fusión determinista de Paso 9, dominio nuevo y cierre atómico
  - Given un cambio listo para cierre (incluso con un dominio nuevo sin spec viva previa) y `log.md`/`evidence.md`/`tasks.md` pendientes de sellado
  - When se ejecuta `change archive`
  - Then crea o actualiza las specs vivas desde `templates/spec-viva.md`, sella `log.md` (`MERGED` sin placeholders), `## 8. Unificación` en `evidence.md`, la checklist de `tasks.md`, archiva el cambio y limpia `## 1. Cambios activos` en `STATE.md`

- Escenario: reescalado detectado al construir evidencia
  - Given resultados de ejecución donde el riesgo observado supera el declarado
  - When se ejecuta `evidence build`
  - Then genera `evidence.md` marcando reescalado obligatorio y devuelve código `2`

- Escenario: exportación de `objective`, `scope` multilínea, `acceptance_criteria` y `out_of_scope` en `change export`
  - Given un `proposal.md` con `## 1. Por qué`, rutas en línea o multilínea, `## 5. Criterios de aceptación` y `## 6. Fuera de alcance`, y `CONSTITUTION.md` con posibles placeholders
  - When se ejecuta `change export`
  - Then incluye `schema_version: "1.2"`, `objective`, `scope`, `acceptance_criteria`, `out_of_scope` y `constitution_gates` sin placeholders

- Escenario: actualización de `tasks.md` y salida JSON estructurada en `evidence build`
  - Given `results.json` con el bloque opcional `"tasks"` y los flags `--json` o `--json-out`
  - When se ejecuta `evidence build`
  - Then actualiza los estados de `tasks.md`, emite el `Esquema C` (`1.3`) y genera `evidence.md` sin declarar archivado previo a `change archive`
