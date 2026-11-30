# DELTA — Dominio: Verificación

## MODIFIED

### [VER-R08] Matriz de aceptación, puertas ejecutables y evidencia por criterio

Descripción: el expediente de evidencia contiene una tabla de `Puertas deterministas`
donde cada fila declara comando ejecutable y resultado sin fallo (con `exit_code`
opcional en `Esquema B`), una `Matriz de aceptación` con al menos una fila por
criterio de aceptación o escenario (criterio, verificación y evidencia reproducible)
y separación verificable entre `Responsable` (`implementer`) y `Revisor`
(`review.reviewer`, `INV-05`). Bajo la regla de falsabilidad, ningún criterio que
no pueda fallar bajo una condición concreta y reproducible se admite como válido.

- Escenario: criterio automatizado
  - Given un criterio cubierto por uno o varios tests
  - When se completa la matriz
  - Then cada fila indica el test o comando y su resultado

- Escenario: criterio manual
  - Given un criterio no automatizable
  - When se verifica
  - Then la fila describe el procedimiento y la evidencia registrada

- Escenario: criterio sin evidencia
  - Given un criterio sin fila o sin evidencia
  - When se revisa el expediente
  - Then el cierre se rechaza

- Escenario: compuerta declarada sin ejecución o fallida
  - Given un `evidence.md` listo para cierre (`check_pending=True`) con una fila en `Puertas deterministas` sin comando ejecutable, pendiente o con resultado fallido (`FAIL`/`exit!=0`)
  - When se valida con `rsdd_check.py` / `close-check` / `conformance` o se construye con `evidence build`
  - Then se reporta error bloqueante y se rechaza el cierre

- Escenario: autorrevisión detectada (INV-05)
  - Given un expediente o `results.json` donde `Responsable` (`implementer`) y `Revisor` (`review.reviewer`) tienen la misma identidad normalizada
  - When se ejecuta `rsdd_check.py`, `conformance` o `evidence build`
  - Then se rechaza por violar la separación de roles (`INV-05`)

### [VER-R12] Auditoría de calidad de specs/tests y paquete determinista de revisión independiente

Descripción: el Toolkit provee auditoría estática determinista sobre specs y
tests (`rsdd lint`), verificación de alcance y deriva de spec sobre el diff
(`rsdd review check-scope`, con `--allow-spec-drift` explícito para cierre)
y compilación de un paquete adversarial de contexto limpio para Capa 3
(`rsdd review pack` con 6 preguntas adversariales incluyendo falsabilidad),
elevando el suelo determinista sin sustituir la revisión independiente humana o
de agente limpio.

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
