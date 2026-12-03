---
name: rsdd-propose
description: Classify risk (axes A-E), clarify open questions one at a time, and author an approved R-SDD change folder (proposal, design, deltas, tasks) before writing production code.
---

# R-SDD Propose

Use this skill before coding any non-trivial request. Never write production code before Level 2+ human approval (Step 6).

## Workflow

1. **Minimum startup context (`AGT-R01`)**: read `spec/CONSTITUTION.md`, `spec/STATE.md`, and **only** the affected `spec/specs/<domain>/spec.md` and `contracts/`.
2. **Score risk (axes A–E)**: run `rsdd classify` (or score A–E manually; remember `B=2` or `E=2` overrides to at least Level 2).
   - If Level 0 (`0–2`, no override) and no open questions: execute directly and update living spec only if behavior changes.
3. **Clarify one question at a time**: if product/contract/data behavior is unclear, stop and ask one concrete question with 2–3 options and a recommendation (`NEEDS_CONTEXT`).
4. **Enforce slicing & falsifiability**:
   - Every change should be verifiable in one session (`<= 15` tasks in `tasks.md`; split if larger).
   - Every acceptance criterion (`Given/When/Then`) must be **falsifiable** (able to fail under a reproducible condition).
5. **Create change artifacts** (`rsdd change new <slug> --level <1|2> --domains <d>`):
   - Complete `proposal.md` (`scope.allowed_paths`, `out_of_scope`, criteria), `design.md` (Level 2+), deltas in `specs/`, `tasks.md` (`Cubre:`, `Verificación:`, `Dependencias:`), and `log.md`.
6. **Human gate (Step 6)**: present the plan and wait for explicit approval before implementation. Once approved, run `rsdd change ready-check <id> --spec-dir spec` before starting `rsdd-implement`.
