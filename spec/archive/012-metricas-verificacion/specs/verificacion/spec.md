# DELTA DE SPEC — Cambio 012-metricas-verificacion sobre Dominio: Verificación

Spec viva base: `/spec/specs/verificacion/spec.md`

## MODIFIED (versión completa del requisito modificado)

### [VER-R07] Métricas de verificación

Motivo del cambio: proveer cálculo determinista y ejecutable de las métricas de verificación mediante `rsdd metrics [--json] [--out]` en biblioteca estándar.

Descripción: el método define métricas útiles para detectar problemas:
escenarios sin test, tareas sin verificación, reaperturas por regresión, tasa
de reescalado, tamaño de cambios (alerta `>15` tareas según `ART-NF03`) y
distribución de hallazgos. El Toolkit provee `rsdd metrics` (solo lectura sobre
`/spec`, salida Markdown o `--json`) para calcularlas de forma reproducible.

- Escenario: métricas disponibles
  - Given un proyecto con varios cambios cerrados
  - When se revisan las métricas
  - Then se pueden identificar escenarios sin test y cambios demasiado grandes

- Escenario: cálculo determinista mediante `rsdd metrics`
  - Given `/spec` con specs vivas, cambios activos/archivados y expedientes `evidence.md`
  - When se ejecuta `rsdd metrics [--spec-dir spec] [--json] [--out reporte.md]`
  - Then calcula tamaño medio/máximo, tasa de reescalado, cobertura de matriz/verificación, hallazgos y alertas accionables sin modificar `/spec`

- Escenario: métricas como burocracia
  - Given un equipo que recopila métricas sin accionar
  - When se revisa el método
  - Then se recortan las métricas que no generan decisiones
