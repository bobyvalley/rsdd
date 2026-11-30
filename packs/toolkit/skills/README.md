# Agent Skills estándar de R-SDD (`packs/toolkit/skills/`)

Colección opcional de 4 *Agent Skills* compatibles con el estándar
[Agent Skills](https://agentskills.io) (`SKILL.md` con frontmatter YAML),
instalables en `.agents/skills/` (Codex, OpenCode, Cursor, Antigravity) y
`.claude/skills/` (Claude Code).

| Skill | Cuándo usarla | Qué hace |
|---|---|---|
| [`rsdd-bootstrap`](rsdd-bootstrap/SKILL.md) | Proyecto nuevo o brownfield | Entrevista pregunta a pregunta y rellena `/spec` y `AGENTS.md` sin codificar |
| [`rsdd-propose`](rsdd-propose/SKILL.md) | Antes de implementar un cambio | Clasifica riesgo A–E, aclara dudas, aplica falsabilidad y crea `spec/changes/<id>/` |
| [`rsdd-review`](rsdd-review/SKILL.md) | Capa 3 en sesión limpia | Ejecuta `review pack`/`check-scope`/`lint` y emite veredicto + *Implementation Repair Brief* |
| [`rsdd-close`](rsdd-close/SKILL.md) | Pasos 8 y 9 al terminar | Verifica puertas, sella `evidence.md` (`INV-05`), archiva deltas y certifica `conformance` |

## Instalación con `rsdd init`

```bash
# Para Codex / OpenCode / Cursor / Antigravity (.agents/skills/)
rsdd init --target . --profile standard --adapter agents-skills

# Para Claude Code (.claude/skills/)
rsdd init --target . --profile standard --adapter claude-skills

# Ambos + todos los adaptadores ligeros de IDE
rsdd init --target . --profile standard --adapter all
```

No sobrescribe skills ya personalizadas salvo que pases `--force`. Si eliminas
`.agents/skills/` o `.claude/skills/`, `AGENTS.md` y `/spec` siguen siendo
autosuficientes (`AGT-NF02`).
