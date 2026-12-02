# DELTA — Dominio: Verificación

## MODIFIED

### [VER-R07] Métricas de verificación

Descripción: el método define métricas útiles para detectar problemas:
escenarios sin test, tareas sin verificación, reaperturas por regresión, tasa
de reescalado, tamaño de cambios (alerta `>15` tareas según `ART-NF03`), límite
WIP de cambios activos simultáneos (`--max-wip`, por defecto `3`) y distribución
de hallazgos. El Toolkit provee `rsdd metrics` (solo lectura sobre `/spec`,
salida Markdown o `--json`) para calcularlas de forma reproducible.

- Escenario: métricas disponibles
  - Given un proyecto con varios cambios cerrados
  - When se revisan las métricas
  - Then se pueden identificar escenarios sin test y cambios demasiado grandes

- Escenario: cálculo determinista mediante `rsdd metrics`
  - Given `/spec` con specs vivas, cambios activos/archivados y expedientes `evidence.md`
  - When se ejecuta `rsdd metrics [--spec-dir spec] [--max-wip N] [--json] [--out reporte.md]`
  - Then calcula tamaño medio/máximo, tasa de reescalado, cobertura de matriz/verificación, hallazgos y alertas accionables sin modificar `/spec`

- Escenario: alerta de límite WIP en rsdd metrics
  - Given más cambios activos simultáneos en `spec/changes/` que el umbral `--max-wip`
  - When se ejecuta `rsdd metrics`
  - Then incluye `max_wip` en `changes` y emite una alerta accionable recomendando cerrar o archivar cambios antes de abrir nuevos

- Escenario: métricas como burocracia
  - Given un equipo que recopila métricas sin accionar
  - When se revisa el método
  - Then se recortan las métricas que no generan decisiones

### [VER-R12] Auditoría de calidad de specs/tests y paquete determinista de revisión independiente

Descripción: el Toolkit provee auditoría estática determinista sobre specs y
tests (`rsdd lint`, con soporte de trinquete *ratchet* mediante `--baseline` y
`--update-baseline` para adopción gradual en *brownfield*, y escaneo ligero de
secretos `SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK` sin exponer el valor según
`INV-04`), detección automática de stack y puertas de Capa 1 en solo lectura
(`rsdd detect`), verificación de alcance y deriva de spec sobre el diff
(`rsdd review check-scope`, con `--allow-spec-drift` explícito para cierre) y
compilación de un paquete adversarial de contexto limpio para Capa 3
(`rsdd review pack` con 6 preguntas adversariales incluyendo falsabilidad,
checklist de seguridad acotada al diff cuando `E >= 1` y plantilla estructurada
de *Implementation Repair Brief* para veredictos `revise` o `block`), elevando
el suelo determinista sin sustituir la revisión independiente humana o de agente
limpio.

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
