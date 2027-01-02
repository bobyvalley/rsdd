---
name: rsdd
description: "Apply R-SDD (Risk-Scaled Spec-Driven Development) lifecycle, A-E risk scaling, three-layer verification, and Paso 9 unification."
---

# R-SDD Skill

> **Nota:** Esta es la skill única ligera (`--adapter antigravity`, ruta `.agent/skills/rsdd/SKILL.md`). Si ya utilizas el paquete modular de 5 *Agent Skills* estándar (`--adapter agents-skills` en `.agents/skills/rsdd-*/`), puedes omitir este adaptador para evitar duplicar instrucciones.

Follow `AGENTS.md` and `/spec` as the canonical source of truth:

1. **Startup**: Read `spec/CONSTITUTION.md`, `spec/STATE.md`, and only the affected domain specs in `spec/specs/<domain>/spec.md`.
2. **Nine-step cycle**:
   - Level 0: direct scoped edit + update living spec if behavior changes.
   - Level 1+: work inside `spec/changes/<NNN-slug>/` (`proposal.md`, `tasks.md`, `log.md`; add `design.md`, deltas, and `evidence.md` for Level 2+).
   - Never design or code with open questions (`NEEDS_CONTEXT`); require human approval in Level 2+.
3. **Optional CLI helpers** (if `packs/toolkit/cli/rsdd.py` or `rsdd` is available):
   - `rsdd check --strict --check-links`
   - `rsdd state sync --check`
   - `rsdd change archive <id>`
   - `rsdd conformance --change <id>`
4. **Prohibitions**: Never edit `spec/specs/` or acceptance tests to fake a pass; never commit/push unless explicitly asked.
5. **Final output**: Report `DONE` | `DONE_WITH_CONCERNS` | `NEEDS_CONTEXT` | `BLOCKED`, gates executed, evidence, modified files, and next action.
