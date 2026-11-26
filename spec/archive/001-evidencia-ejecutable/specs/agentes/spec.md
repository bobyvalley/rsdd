# Delta de agentes — 001-evidencia-ejecutable

## ADDED

### [AGT-R07] Supuestos y decisiones del agente con evidencia

Descripción: el agente registra en `log.md` o en la evidencia los supuestos
materiales que adopta, con evidencia, riesgo y reversibilidad. Si el supuesto
afecta a producto, datos, API, seguridad o es irreversible, se detiene y pregunta
antes de continuar.

- Escenario: supuesto interno
  - Given una decisión de implementación reversible dentro del alcance
  - When el agente la adopta
  - Then la registra como decisión menor con evidencia

- Escenario: supuesto de producto
  - Given un comportamiento no especificado que afecta al usuario
  - When el agente lo detecta
  - Then reporta `NEEDS_CONTEXT` y no implementa el supuesto

- Escenario: supuesto desmentido
  - Given un supuesto registrado que la verificación invalida
  - When se detecta
  - Then se actualiza la evidencia, se corrige el plan y se informa del impacto
