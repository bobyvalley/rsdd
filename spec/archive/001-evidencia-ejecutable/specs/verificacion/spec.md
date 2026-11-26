# Delta de verificación — 001-evidencia-ejecutable

## ADDED

### [VER-R08] Matriz de aceptación y evidencia por criterio

Descripción: el expediente de evidencia contiene una matriz con una fila por
criterio de aceptación: criterio, verificación y evidencia reproducible. Ningún
criterio puede quedar sin verificación y evidencia.

- Escenario: criterio automatizado
  - Given un criterio cubierto por un test
  - When se completa la matriz
  - Then la fila indica el test o comando y su resultado

- Escenario: criterio manual
  - Given un criterio no automatizable
  - When se completa la matriz
  - Then la fila describe el procedimiento y la evidencia registrada

- Escenario: criterio sin evidencia
  - Given un criterio sin fila o sin evidencia
  - When se revisa el expediente
  - Then el cierre se rechaza

### [VER-R09] Hallazgos de revisión trazables

Descripción: cada hallazgo de revisión tiene ID, severidad, criterio, evidencia y
disposición (`fixed`, `accepted`, `rejected`). Un hallazgo sin evidencia no
bloquea; los duplicados se agrupan y un riesgo aceptado requiere aprobación
humana.

- Escenario: hallazgo corregido
  - Given un revisor que detecta un fallo con evidencia
  - When el implementador lo corrige
  - Then el hallazgo queda como `fixed` con referencia a la corrección

- Escenario: hallazgo sin evidencia
  - Given un hallazgo sin prueba ni traza
  - When se evalúa
  - Then no bloquea y se marca como `rejected`

- Escenario: riesgo aceptado
  - Given un hallazgo que no se corrige
  - When se acepta el riesgo
  - Then consta como `accepted` y requiere aprobación humana explícita
