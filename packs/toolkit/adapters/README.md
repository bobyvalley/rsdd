# Adaptadores ligeros de R-SDD (`packs/toolkit/adapters/`)

Adaptadores mínimos y copiables para conectar distintos IDEs y agentes de IA
con R-SDD sin duplicar la normativa de `/spec` ni acoplar `Core` (`AGT-R08`,
`AGT-NF02`).

| Adaptador | Archivo / origen | Destino en el proyecto |
|---|---|---|
| `claude` | `claude/CLAUDE.md` | `CLAUDE.md` |
| `cursor` | `cursor/rsdd.mdc` | `.cursor/rules/rsdd.mdc` |
| `copilot` | `copilot/copilot-instructions.md` | `.github/copilot-instructions.md` |
| `antigravity` | `antigravity/SKILL.md` | `.agent/skills/rsdd/SKILL.md` |
| `agents-skills` | `../skills/*` (5 *Agent Skills*) | `.agents/skills/rsdd-*/SKILL.md` |
| `claude-skills` | `../skills/*` (5 *Agent Skills*) | `.claude/skills/rsdd-*/SKILL.md` |

Detalle de las 5 skills estándar (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-implement`, `rsdd-review`, `rsdd-close`): [`../skills/README.md`](../skills/README.md).

## Instalación

```bash
python packs/toolkit/cli/rsdd.py init --target . --profile standard --adapter claude --adapter cursor
# o todos a la vez:
python packs/toolkit/cli/rsdd.py init --target . --profile standard --adapter all
```

Si ya existe el archivo destino, no se sobrescribe salvo que pases `--force`.
También puedes copiar cualquiera de los archivos manualmente: si los eliminas,
`AGENTS.md` y `/spec` siguen siendo suficientes (`AGT-NF02`).
