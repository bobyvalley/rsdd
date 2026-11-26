# ADR-0004: Markdown puro y scripts sin dependencias

Fecha: 2026-11-26

Estado: ACCEPTED

Decisores: Fundación del proyecto

## 1. Contexto

R-SDD debe ser agnóstico de herramientas y fácil de adoptar. Una CLI obligatoria o
una dependencia externa limitaría la adopción y añadiría mantenimiento.

## 2. Decisión

- Todos los artefactos y plantillas son **Markdown puro**.
- Los scripts de inicialización y validación usan la **biblioteca estándar** de
  Python o PowerShell/bash, sin dependencias externas.
- Una CLI `rsdd` solo se considerará si aporta valor demostrable y no se
  convierte en requisito para usar el método.
- El método debe poder aplicarse con Git, un editor de texto y revisión humana.

## 3. Alternativas consideradas

- **CLI obligatoria**: mejor experiencia, pero lock-in y mantenimiento.
- **Plantillas en formato propietario**: peor portabilidad.
- **Scripts con dependencias**: más potentes, pero frágiles y difíciles de
  instalar en entornos corporativos.

## 4. Consecuencias

- Positivas: portabilidad, bajo coste, fácil auditoría.
- Negativas: menos automatización avanzada.
- Mitigación: el validador cubre comprobaciones estructurales y puede ampliarse
  sin romper la promesa de cero dependencias.
