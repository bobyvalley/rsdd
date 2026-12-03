<!-- R-SDD · Plantilla: delta-spec.md · Nivel: 2+ · Deltas sobre spec viva -->

# DELTA SPEC — Dominio: verificacion

Cambio: `022-ready-check-permisos-y-traza`

## ADDED

Ninguno.

## MODIFIED

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Motivo del cambio: añadir la puerta determinista previa a implementación (`rsdd change ready-check`), la exportación aditiva de `"permissions"` en `change export` y el soporte opcional de `"execution_trace"` en `evidence-input.v1`.

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y entre cambios activos
concurrentes (`ERROR` en colisión `ADDED`, `WARN` en solapamiento
`MODIFIED`/`REMOVED`), que la jerarquía opcional `Padre:`/`parent:` apunta a
un cambio activo o épica existente sin ciclos ni referencias a `spec/archive/`
(bloqueando `close-check` si un padre tiene hijos activos), que las
dependencias de `tasks.md` forman un grafo acíclico con IDs válidos y emite
aviso si `log.md` conserva placeholders de plantilla. El Toolkit provee
validación previa a implementación (`rsdd change ready-check <id> [--json]`
comprobando completitud de `proposal.md`, `APPROVED` en Nivel 2+, cero preguntas
abiertas, cobertura completa de requisitos delta en `tasks.md` y cero hallazgos
`HIGH` de calidad/secretos), compilación determinista Markdown → JSON
(`change export`, filtrando placeholders y exportando `"parent"` y
`"permissions"` con `network` y `allowed_commands`), sincronización
determinista de `STATE.md` (`state sync [--check]`), fusión/archivo atómico de
Paso 9 (`change archive`, creando specs vivas nuevas desde plantilla si no
existen, sellando `log.md`, `evidence.md`, checklist de `tasks.md`, limpiando
`STATE.md` y registrando el evento en `## 2. Última acción relevante`),
generación de `evidence.md` desde resultados reales validados contra el contrato
versionado `evidence-input.v1` (`evidence build`, `schema_version: "1.0"`, con
`sha256` del diff cuando hay repo Git, actualización opcional de `tasks.md`,
sección opcional `## 9. Traza de ejecución` para `execution_trace` y salida
JSON `Esquema C`), verificación criptográfica opcional de la huella `sha256`
del candidato congelado (`rsdd conformance --verify-diff-hash`), CLI empaquetable
sin dependencias con `--version` y suite ejecutable de conformidad en
`contracts/conformance/`.

- Escenario: delta contradictorio con spec viva
  - Given un cambio activo en `spec/changes/` con `ADDED` de un ID ya existente o `MODIFIED`/`REMOVED` de un ID inexistente
  - When se ejecuta `rsdd_check.py`
  - Then reporta error bloqueante

- Escenario: colisión concurrente entre cambios activos
  - Given dos cambios activos simultáneos en `spec/changes/` que añaden (`ADDED`) o modifican/eliminan el mismo `DOM-RXX`
  - When se ejecuta `rsdd_check.py`
  - Then reporta `ERROR` en colisión `ADDED` y `WARN` en solapamiento `MODIFIED`/`REMOVED`

- Escenario: validación de parent en cambios activos
  - Given un cambio activo con `Padre:` inexistente, ya archivado en `spec/archive/`, auto-referenciado o con ciclo, o un padre con hijos activos en `close-check`
  - When se ejecuta `rsdd_check.py` o `close-check`
  - Then reporta error bloqueante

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

- Escenario: validación de contrato evidence-input.v1 en evidence build
  - Given un JSON de entrada para `evidence build` con `schema_version` no soportada o tipos inválidos en `gates`, `matrix`, `review` o `tasks`
  - When se ejecuta `evidence build`
  - Then rechaza la entrada con `ValueError` y código de salida `1`

- Escenario: certificación de conformidad `Runtime-Compliant`, `state sync` y `--version`
  - Given la suite `contracts/conformance/`, `STATE.md` y la CLI empaquetable sin dependencias
  - When se ejecutan en CI o local
  - Then la suite certifica conformidad, `state sync --check` valida el índice de `STATE.md` y `rsdd --version` devuelve la versión vigente

- Escenario: verificación de huella sha256 del candidato congelado
  - Given un cambio con `evidence.md` que registra `sha256` de `git diff base..head`
  - When se ejecuta `rsdd conformance --change <id> --verify-diff-hash`
  - Then pasa si el `sha256` recomputado coincide con el árbol Git actual y falla si falta o fue alterado

- Escenario: puerta de preparación previa a implementación (ready-check)
  - Given un cambio activo con propuesta incompleta, sin `APPROVED` en Nivel 2+, preguntas abiertas, deltas sin tarea o hallazgo `HIGH`
  - When se ejecuta `rsdd change ready-check <id> [--json]`
  - Then devuelve código `1` con los errores detectados; y si el cambio está completo y limpio, devuelve código `0`

- Escenario: exportación de permisos declarativos de sandbox en change export
  - Given un `proposal.md` que declara `Red (opcional)` y `Comandos permitidos (opcional)` (o los omite)
  - When se ejecuta `rsdd change export <id>`
  - Then exporta `"permissions": {"network": ..., "allowed_commands": [...]}` manteniendo intacto `scope`

- Escenario: traza de ejecución por tarea en evidence-input.v1
  - Given un JSON de entrada para `evidence build` con `"execution_trace"` válido (incluyendo intentos previos con `exit_code != 0`)
  - When se ejecuta `evidence build`
  - Then valida la estructura, genera `## 9. Traza de ejecución` en `evidence.md` y propaga `"execution_trace"` al `Esquema C` sin falsos positivos en `rsdd_check.py`

## REMOVED

Ninguno.
