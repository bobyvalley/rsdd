# DELTA DE SPEC — Cambio 002-pulido-v021-y-licencia sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R08] Matriz de aceptación y evidencia por criterio

Motivo del cambio: permitir más de una fila cuando un criterio requiere varias
pruebas (por ejemplo dominio e integración).

Descripción: el expediente de evidencia contiene una matriz con al menos una
fila por criterio de aceptación o escenario: criterio, verificación y evidencia
reproducible. Ningún criterio puede quedar sin verificación y evidencia.

- Escenario: criterio automatizado
  - Given un criterio cubierto por uno o varios tests
  - When se completa la matriz
  - Then cada fila indica el test o comando y su resultado

- Escenario: criterio manual
  - Given un criterio no automatizable
  - When se completa la matriz
  - Then la fila describe el procedimiento y la evidencia registrada

- Escenario: criterio sin evidencia
  - Given un criterio sin fila o sin evidencia
  - When se revisa el expediente
  - Then el cierre se rechaza
