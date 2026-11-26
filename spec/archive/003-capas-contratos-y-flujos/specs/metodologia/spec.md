# DELTA DE SPEC — Cambio 003-capas-contratos-y-flujos sobre Dominio: Metodología

Spec viva base: `/spec/specs/metodologia/spec.md`

## ADDED (requisitos y RNF nuevos)

### [MET-R09] Packs opcionales y matriz de capacidades

Descripción: R-SDD se organiza como una matriz de capacidades donde `Core` es
obligatorio y agnóstico (Markdown y Git), mientras que packs opcionales
(`Delivery`, `Toolkit`, `Studio`) y runtimes externos dependen de `Core` sin
contradecirlo ni duplicarlo. `Core` no conoce packs ni runtimes; `Delivery` no
requiere `Toolkit` ni incluye ejecución de agentes.

- Escenario: Core sin packs
  - Given un repositorio con solo `/spec` y `AGENTS.md`
  - When se ejecuta un cambio Nivel 2 manualmente
  - Then cumple `rsdd_check.py --strict` sin activar ningún pack

- Escenario: Delivery sin tooling
  - Given un proyecto con `Core + Delivery` sin CLI
  - When redacta brief, PRD y arquitectura y los trocea en cambios Nivel 1–2
  - Then el flujo funciona íntegramente en Markdown puro

- Escenario: degradación limpia
  - Given un proyecto que retira un pack opcional
  - When continúa trabajando sobre `/spec`
  - Then todos los artefactos existentes siguen siendo válidos y editables
