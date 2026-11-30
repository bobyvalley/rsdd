# DELTA — Dominio: Verificación

## MODIFIED

### [VER-R12] Auditoría de calidad de specs/tests y paquete determinista de revisión independiente

Descripción: el Toolkit provee auditoría estática determinista sobre specs y
tests (`rsdd lint`), verificación de alcance y deriva de spec sobre el diff
(`rsdd review check-scope`, con `--allow-spec-drift` explícito para cierre)
y compilación de un paquete adversarial de contexto limpio para Capa 3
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
