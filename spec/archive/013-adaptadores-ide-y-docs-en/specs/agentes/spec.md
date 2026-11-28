# DELTA DE SPEC — Cambio 013-adaptadores-ide-y-docs-en sobre Dominio: Agentes

Spec viva base: `/spec/specs/agentes/spec.md`

## ADDED (nuevos requisitos)

### [AGT-R08] Adaptadores ligeros por IDE/agente sin acoplar Core

Descripción: el pack opcional `Toolkit` provee adaptadores ligeros y copiables
(`packs/toolkit/adapters/`) para distintos entornos de agentes e IDEs, que
apuntan a `AGENTS.md`, `spec/CONSTITUTION.md` y `spec/STATE.md` sin duplicar la
normativa de `/spec`.

- Escenario: instalación opcional mediante CLI
  - Given un proyecto nuevo o existente
  - When se ejecuta `rsdd init --adapter <nombre|all>`
  - Then copia los adaptadores seleccionados en las rutas esperadas sin modificar `Core`

- Escenario: degradación limpia
  - Given un proyecto que elimina los adaptadores de IDE
  - When un agente o humano trabaja sobre el repositorio
  - Then `/spec` y `AGENTS.md` siguen siendo suficientes y autosuficientes

- Escenario: protección de personalizaciones locales
  - Given un archivo de adaptador ya existente en el proyecto
  - When se ejecuta `rsdd init --adapter ...` sin `--force`
  - Then omite la sobrescritura y preserva el archivo existente
