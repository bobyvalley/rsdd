---
name: rsdd-review
description: Independently review a frozen R-SDD change in a clean read-only context (Layer 3), returning an accept, revise, or block verdict plus an executable Implementation Repair Brief when fixes are needed.
---

# R-SDD Review (Layer 3 — Clean Context)

Use this skill in a **clean read-only session** that did not implement the code (`INV-05`).

## Role Boundary

- Never review your own implementation (`Responsable != Revisor`).
- Treat implementer self-checks as "ready for review", **never** as already accepted.
- Audit against `spec/CONSTITUTION.md`, living specs, deltas, and acceptance criteria — never personal style preferences.

## Workflow

1. **Compile deterministic review pack**:
   - Run `rsdd review pack <change-id> --spec-dir spec`
   - Run `rsdd review check-scope <change-id> --spec-dir spec`
   - Run `rsdd lint --spec-dir spec --root .`
2. **Audit checklist & adversarial questions**:
   - Verify every delta/acceptance criterion, check for fake-green tests, verify falsifiability, and check `SPEC-DRIFT-DURING-BUILD`.
   - When exposure `E >= 1`, complete the scoped security checklist from the review pack.
3. **Produce Verdict** (`accept` | `revise` | `block`):
   - `accept`: ready for `rsdd-close` / Step 9.
   - `revise` or `block`: include an **Implementation Repair Brief** (ordered, scoped, executable in a clean implementer session without this chat) with `Evidence`, `Why it matters`, `Required change`, `Suggested steps`, and `Post-fix verification` per finding.
