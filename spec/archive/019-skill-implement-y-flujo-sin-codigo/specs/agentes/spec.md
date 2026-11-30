# DELTA — Dominio: Agentes

## MODIFIED

### [AGT-R08] Adaptadores ligeros y Agent Skills por IDE/agente sin acoplar Core

Descripción: el pack opcional `Toolkit` provee adaptadores ligeros y copiables
(`packs/toolkit/adapters/`) y 5 *Agent Skills* estándar (`packs/toolkit/skills/`
según `agentskills.io`: `rsdd-bootstrap`, `rsdd-propose`, `rsdd-implement`,
`rsdd-review`, `rsdd-close`) que cubren el ciclo completo Paso 0 → Paso 9 para
distintos entornos de agentes e IDEs, instalables mediante
`rsdd init --adapter <claude|cursor|copilot|antigravity|agents-skills|claude-skills|all>`
en `.agents/skills/` y `.claude/skills/`, apuntando a `AGENTS.md`,
`spec/CONSTITUTION.md` y `spec/STATE.md` sin duplicar la normativa de `/spec`.

- Escenario: instalación opcional mediante CLI
  - Given un proyecto nuevo o existente
  - When se ejecuta `rsdd init --adapter <nombre|all>`
  - Then copia los adaptadores seleccionados en las rutas esperadas sin modificar `Core`

- Escenario: instalación de Agent Skills estándar
  - Given un proyecto nuevo o existente
  - When se ejecuta `rsdd init --adapter agents-skills --adapter claude-skills`
  - Then copia las 5 skills `SKILL.md` en `.agents/skills/` y `.claude/skills/` sin sobrescribir archivos existentes sin `--force`

- Escenario: degradación limpia
  - Given un proyecto que elimina los adaptadores de IDE o skills
  - When un agente o humano trabaja sobre el repositorio
  - Then `/spec` y `AGENTS.md` siguen siendo suficientes y autosuficientes

- Escenario: protección de personalizaciones locales
  - Given un archivo de adaptador o skill ya existente en el proyecto
  - When se ejecuta `rsdd init --adapter ...` sin `--force`
  - Then omite la sobrescritura y preserva el archivo existente
