---
name: rsdd-implement
description: Implement an approved R-SDD change (Step 7) task by task in dependency order—or apply an Implementation Repair Brief—while enforcing scope, deterministic gates, and zero spec drift.
---

# R-SDD Implement (Step 7 & Repair Mode)

Use this skill to implement an approved `spec/changes/<id>/` or to apply an **Implementation Repair Brief** returned by `rsdd-review`.

## Preconditions & Boundaries (`AGT-R01`, `AGT-R03`, `INV-05`)

1. Read `spec/CONSTITUTION.md`, `spec/STATE.md`, **only** the affected living specs/contracts, and `spec/changes/<id>/{proposal,design,tasks,log}.md` + `specs/`.
2. Run `rsdd change ready-check <id> --spec-dir spec`. If `proposal.md` is not `APPROVED` (Level 2+), has open questions, or `ready-check` fails, **stop** and report `NEEDS_CONTEXT`. Commit the Step 6 approval (`Estado: APPROVED` + `## 8. Aprobación`) separately before editing production code so the review base commit is clean.
3. **Never** edit `spec/specs/`, `spec/archive/`, `read_only_contracts`, or approved `proposal.md`/`design.md`/deltas (`SPEC-DRIFT-DURING-BUILD`).
4. **Never** weaken acceptance tests to force a green check, and **never** self-approve or run `rsdd change archive`.

## Execution Workflow

1. **Task-by-task execution (or Repair Brief fixes)**:
   - Follow dependency order in `tasks.md` (one task at a time).
   - Compute over predict: invoke deterministic scripts, linters, codemods, or CLI commands rather than token-predicting mechanical outputs; inspect real `stdout`/`stderr` before advancing.
   - Write behavioral/E2E tests alongside implementation; run Layer 1 gates from `CONSTITUTION.md` after each task.
   - Mark completed tasks (`DONE` / `DONE_WITH_CONCERNS`) in `tasks.md` and log minor assumptions in `log.md`.
2. **Escalation & blockers**:
   - If unforeseen risk (`B=2`, `E=2`, migration, public contract) appears, stop and escalate (`MET-R04`).
   - If stuck after 2–3 consecutive verification failures, stop and report `BLOCKED`.
3. **Freeze & handoff**:
   - Run `rsdd review check-scope <id> --spec-dir spec` and `rsdd lint --spec-dir spec --root .` (with `--baseline` if configured).
   - Deliver the frozen candidate summary and instruct the user/orchestrator to launch **`rsdd-review`** in a clean session.
