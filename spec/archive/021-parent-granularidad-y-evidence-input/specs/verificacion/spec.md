# DELTA — Dominio: Verificación

## MODIFIED

### [VER-R11] Consistencia de deltas, grafo de tareas y conformidad ejecutable

Descripción: el validador comprueba que los deltas activos (`ADDED`,
`MODIFIED`, `REMOVED`) son coherentes con las specs vivas y entre cambios activos
concurrentes (`ERROR` en colisión `ADDED`, `WARN` en solapamiento
`MODIFIED`/`REMOVED`), que la jerarquía opcional `Padre:`/`parent:` apunta a
un cambio activo o épica existente sin ciclos ni referencias a `spec/archive/`
(bloqueando `close-check` si un padre tiene hijos activos), que las
dependencias de `tasks.md` forman un grafo acíclico con IDs válidos y emite
aviso si `log.md` conserva placeholders de plantilla. El Toolkit provee
compilación determinista Markdown → JSON (`change export`, filtrando
placeholders y exportando `"parent"`), sincronización determinista de
`STATE.md` (`state sync [--check]`), fusión/archivo atómico de Paso 9
(`change archive`, creando specs vivas nuevas desde plantilla si no existen,
sellando `log.md`, `evidence.md`, checklist de `tasks.md`, limpiando `STATE.md`
y registrando el evento en `## 2. Última acción relevante`), generación de
`evidence.md` desde resultados reales validados contra el contrato versionado
`evidence-input.v1` (`evidence build`, `schema_version: "1.0"`, con `sha256`
del diff cuando hay repo Git, actualización opcional de `tasks.md` y salida JSON
`Esquema C`), verificación criptográfica opcional de la huella `sha256` del
candidato congelado (`rsdd conformance --verify-diff-hash`), CLI empaquetable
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

### [VER-R12] Auditoría de calidad de specs/tests y paquete determinista de revisión independiente

Descripción: el Toolkit provee auditoría estática determinista sobre specs y
tests (`rsdd lint`, con soporte de trinquete *ratchet* mediante `--baseline` y
`--update-baseline` para adopción gradual en *brownfield*, escaneo ligero de
secretos `SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` sin exponer el valor según
`INV-04`, y avisos de granularidad `CHANGE-TOO-MANY-TASKS` /
`CHANGE-OVERSIZED-DELTA` en cambios activos), detección automática de stack y
puertas de Capa 1 en solo lectura (`rsdd detect`), verificación de alcance y
deriva de spec sobre el diff (`rsdd review check-scope`, con
`--allow-spec-drift` explícito para cierre) y compilación de un paquete
adversarial de contexto limpio para Capa 3 (`rsdd review pack` con 6 preguntas
adversariales incluyendo falsabilidad, checklist de seguridad acotada al diff
cuando `E >= 1` y plantilla estructurada de *Implementation Repair Brief* para
veredictos `revise` o `block`), elevando el suelo determinista sin sustituir la
revisión independiente humana o de agente limpio.

- Escenario: escenario trivial o ambiguo en spec
  - Given una spec con un `Then` vacío/trivial o un término ambiguo sin métrica numérica
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `SPEC-TRIVIAL-SCENARIO` (`HIGH`) o `SPEC-AMBIGUOUS-TERM` (`LOW`)

- Escenario: verde falso en tests
  - Given un test con aserción tautológica o una función de test Python sin aserciones (`ast`)
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `TEST-TAUTOLOGY` (`HIGH`) o `TEST-NO-ASSERTION` (`MEDIUM`)

- Escenario: fuga de secreto en spec o tests
  - Given un archivo `.md` en `/spec` activo o un archivo de test con una clave o credencial (`sk-...`, `ghp_...`, `AKIA...`, `PRIVATE KEY`)
  - When se ejecuta `rsdd lint`
  - Then reporta hallazgo `SPEC-SECRET-LEAK` o `TEST-SECRET-LEAK` (`HIGH`) sin imprimir el valor del secreto en la salida

- Escenario: aviso de granularidad en cambios activos
  - Given un cambio activo en `spec/changes/` con más de 15 tareas en `tasks.md` o un delta con más de 8 requisitos / más de 3 dominios
  - When se ejecuta `rsdd lint`
  - Then reporta aviso `CHANGE-TOO-MANY-TASKS` (`MEDIUM`) o `CHANGE-OVERSIZED-DELTA` (`LOW`) sin afectar a `spec/archive/`

- Escenario: trinquete de lint en brownfield (--baseline y --update-baseline)
  - Given un proyecto con deuda heredada capturada en un archivo baseline JSON
  - When se ejecuta `rsdd lint --baseline <ruta>`
  - Then ignora la deuda heredada incluso si cambia de número de línea, falla (`exit 1`) ante cualquier hallazgo nuevo y `--update-baseline` rechaza subir deuda

- Escenario: detección automática de stack y puertas de Capa 1 (rsdd detect)
  - Given un repositorio con manifiestos de stack, linters o CI
  - When se ejecuta `rsdd detect [--root .] [--json]`
  - Then devuelve en modo solo lectura los stacks, gestores, linters, CI y comandos sugeridos para `CONSTITUTION.md`

- Escenario: violación de alcance en diff
  - Given un diff que toca `spec/archive/`, un contrato de solo lectura o una ruta fuera de `scope.allowed_paths`
  - When se ejecuta `rsdd review check-scope <id>`
  - Then devuelve código distinto de cero indicando el código y las violaciones detectadas

- Escenario: deriva de spec durante implementación
  - Given un diff de implementación que modifica `spec/specs/` o `proposal.md`/`design.md`/deltas de `spec/changes/<id>/` sin `--allow-spec-drift`
  - When se ejecuta `rsdd review check-scope <id>`
  - Then reporta violación `SPEC-DRIFT-DURING-BUILD` con código de salida `1`

- Escenario: compilación de paquete de revisión de contexto limpio
  - Given un cambio activo o archivado
  - When se ejecuta `rsdd review pack <id>`
  - Then genera un paquete con constitución, criterios, deltas, `diff_hash`, resultado de `check-scope`, checklist por criterio y 6 preguntas adversariales (incluyendo falsabilidad)

- Escenario: paquete de revisión con seguridad acotada (E>=1) y Repair Brief
  - Given un cambio con eje `E >= 1`
  - When se ejecuta `rsdd review pack <id>`
  - Then incluye la checklist de seguridad acotada al diff (`5` ítems) y la sección de veredicto (`accept`/`revise`/`block`) con plantilla de *Implementation Repair Brief*; y si `E = 0`, omite la checklist de seguridad
