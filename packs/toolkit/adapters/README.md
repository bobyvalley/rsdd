# Adaptadores ligeros de R-SDD (`packs/toolkit/adapters/`)

Adaptadores mínimos y copiables para conectar distintos IDEs y agentes de IA
con R-SDD sin duplicar la normativa de `/spec` ni acoplar `Core` (`AGT-R08`,
`AGT-NF02`).

| Adaptador | Archivo / origen | Destino en el proyecto |
|---|---|---|
| `claude` | `claude/CLAUDE.md` | `CLAUDE.md` |
| `cursor` | `cursor/rsdd.mdc` | `.cursor/rules/rsdd.mdc` |
| `copilot` | `copilot/copilot-instructions.md` | `.github/copilot-instructions.md` |
| `antigravity` | `antigravity/SKILL.md` | `.agent/skills/rsdd/SKILL.md` (skill única *legacy*) |
| `agents-skills` | `../skills/*` (5 *Agent Skills*) | `.agents/skills/rsdd-*/SKILL.md` (estándar `agentskills.io`) |
| `claude-skills` | `../skills/*` (5 *Agent Skills*) | `.claude/skills/rsdd-*/SKILL.md` |

Detalle de las 5 skills estándar (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-implement`, `rsdd-review`, `rsdd-close`): [`../skills/README.md`](../skills/README.md).

> **Nota sobre `.agent/skills/` vs. `.agents/skills/`:** `antigravity` instala
> la skill monolítica heredada en `.agent/skills/rsdd/SKILL.md`, mientras que
> `agents-skills` instala las 5 *Agent Skills* modulares del estándar
> `agentskills.io` en `.agents/skills/rsdd-*/SKILL.md` (soportadas de forma
> nativa por Antigravity, Codex, OpenCode y Cursor). Si solo usas un agente
> compatible con `agentskills.io`, prefiere `--adapter agents-skills` para
> evitar duplicar contexto; `--adapter all` instala todos los adaptadores por
> compatibilidad retrospectiva.

## Instalación

```bash
python packs/toolkit/cli/rsdd.py init --target . --profile standard --adapter claude --adapter cursor
# o todos a la vez:
python packs/toolkit/cli/rsdd.py init --target . --profile standard --adapter all
```

Si ya existe el archivo destino, no se sobrescribe salvo que pases `--force`.
También puedes copiar cualquiera de los archivos manualmente: si los eliminas,
`AGENTS.md` y `/spec` siguen siendo suficientes (`AGT-NF02`).
