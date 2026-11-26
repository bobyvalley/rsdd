# Delta de metodología — 001-evidencia-ejecutable

## ADDED

### [MET-R08] Riesgo observado y reescalado al cerrar

Descripción: al cerrar, el responsable compara el riesgo declarado con el riesgo
observado en el diff final. Si el riesgo observado supera el declarado, o aparece
B=2 o E=2, se detiene el cierre, se actualiza la clasificación y se pide
aprobación humana. El nivel nunca baja.

- Escenario: exposición no prevista
  - Given un cambio declarado Nivel 1
  - When el diff final toca seguridad, datos personales o contrato público
  - Then se reescala como mínimo a Nivel 2, se detiene el cierre y se registra en
    la evidencia

- Escenario: riesgo observado menor
  - Given un cambio declarado Nivel 2
  - When el riesgo observado resulta menor
  - Then se mantiene el Nivel 2 y no se rebaja la ceremonia

- Escenario: discrepancia sin justificar
  - Given una evidencia con riesgo observado distinto del declarado
  - When no hay justificación ni aprobación
  - Then el cierre se rechaza
