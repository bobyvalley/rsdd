<!-- R-SDD · Plantilla: delta-spec.md · Nivel: 2+ · Deltas sobre spec viva -->

# DELTA SPEC — Dominio: agentes

Cambio: `022-ready-check-permisos-y-traza`

## ADDED

Ninguno.

## MODIFIED

### [AGT-R04] Separación de roles y mínimo privilegio

Motivo del cambio: formalizar la declaración opcional de permisos de sandbox en `proposal.md` para runtimes externos y el principio de computar mediante herramientas deterministas antes que predecir token a token.

Descripción: en equipos multiagente se separan analista, arquitecto,
planificador, implementador, testing, revisor y orquestador. El implementador no
edita specs ni tests de aceptación; el revisor no implementa. El mínimo
privilegio puede declararse opcionalmente en `proposal.md` (`Red (opcional)` y
`Comandos permitidos (opcional)`) para consumo de runtimes conformes vía
`change export`, y el implementador prioriza computar mediante herramientas o
scripts deterministas antes que predecir salidas mecánicas token a token.

- Escenario: implementación
  - Given un cambio Nivel 2 aprobado
  - When el implementador ejecuta una tarea
  - Then solo escribe código de su alcance y no toca `/spec` ni tests de
    aceptación

- Escenario: revisión
  - Given un cambio terminado
  - When el revisor lo audita
  - Then usa contexto limpio y solo lectura, y compara contra spec, deltas y
    constitución

- Escenario: permisos declarativos de sandbox en proposal.md
  - Given un cambio que declara `Red (opcional): none` y `Comandos permitidos (opcional): python, git`
  - When se exporta el manifiesto del cambio
  - Then el runtime recibe los permisos mínimos declarados en `permissions` para aplicarlos en su sandbox

- Escenario: computar mediante herramientas deterministas
  - Given una tarea con transformación mecánica o verificación reproducible
  - When el agente implementa el Paso 7
  - Then invoca scripts, codemods o comandos deterministas y valida con `stdout`/`stderr` real en lugar de predecir resultados token a token

## REMOVED

Ninguno.
