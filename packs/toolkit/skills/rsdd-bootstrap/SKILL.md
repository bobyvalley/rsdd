---
name: rsdd-bootstrap
description: Initialize or onboard a greenfield or brownfield repository into R-SDD by interviewing the user one question at a time and populating /spec and AGENTS.md without writing application code.
---

# R-SDD Bootstrap

Use this skill when starting R-SDD in a new or existing (brownfield) repository. Do **not** write application code during bootstrap.

## Workflow

1. **Inspect existing context**: read `AGENTS.md` and `spec/` if present, and run `rsdd detect --root .` (read-only) to identify stacks, linters, CI, and suggested Layer 1 gates.
2. **Initialize structure** (if `/spec` is missing): run `rsdd init --target . --profile standard` (or `full` for multi-team products).
3. **Interview one question at a time** (include a recommended option and concrete examples):
   - Core product problem, users/roles, and out-of-scope boundaries.
   - Main business domains (1 living spec per domain in `spec/specs/<domain>/spec.md`).
   - Mandatory Layer 1 deterministic gates (confirm `rsdd detect` suggestions: build, typecheck, tests, lint, secrets) and `OBLIGATORIO` rules.
4. **Populate canonical files**: update `spec/PROJECT.md`, `spec/CONSTITUTION.md`, `spec/STATE.md`, `AGENTS.md`, and initial living specs.
5. **Validate**: run `python scripts/rsdd_check.py --spec-dir spec --strict` (or `rsdd check --strict`) and report `DONE` or `NEEDS_CONTEXT`.
