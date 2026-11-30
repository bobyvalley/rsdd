<!-- R-SDD — Diseño 017 — Nivel 2 -->

# DESIGN — 017-agent-skills-y-repair-brief

## 1. Enfoque de diseño

### 1.1 Agent Skills estándar (`packs/toolkit/skills/` y `rsdd init --adapter`)

- Las 4 skills (`rsdd-bootstrap`, `rsdd-propose`, `rsdd-review`, `rsdd-close`) siguen el formato `agentskills.io` (`SKILL.md` con frontmatter YAML `name` y `description`).
- Delegan en `AGENTS.md`, `/spec` y los comandos `rsdd`, sin duplicar reglas normativas (`AGT-NF02`).
- `rsdd.py` mantiene `ADAPTER_SPECS` para adaptadores de archivo único (`claude`, `cursor`, `copilot`, `antigravity`) y añade `SKILL_ADAPTER_TARGETS` (`agents-skills` → `.agents/skills`, `claude-skills` → `.claude/skills`), ambos incluidos en `all` y protegidos por `_copy_if_needed(..., force, ...)`.
- `pyproject.toml` declara las 4 skills en `[tool.setuptools.data-files]`.

### 1.2 Implementation Repair Brief + Seguridad acotada (`rsdd review pack`)

- `build_review_pack` sube `review_pack_version` a `"1.1"` manteniendo todas las claves previas y añade:
  - `"exposure"`: `int(axes.get("e", 0))`.
  - `"security_checklist"`: 5 ítems (`SCOPED_SECURITY_CHECKLIST`) si `exposure >= 1`, `[]` si `exposure == 0`.
  - `"repair_brief_template"`: `verdicts: ["accept", "revise", "block"]` y `required_fields`.
- `format_review_pack_markdown` muestra `- **Exposición (eje E)**: ...` y añade las secciones fijas `## 5. Checklist de seguridad acotada al diff` y `## 6. Veredicto e Implementation Repair Brief`.
