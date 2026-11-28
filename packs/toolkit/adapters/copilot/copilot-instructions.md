# R-SDD Copilot Instructions

This repository uses **R-SDD (Risk-Scaled Spec-Driven Development)**.

- Always follow `AGENTS.md`, `spec/CONSTITUTION.md`, and `spec/STATE.md`.
- Read only the affected domain specs in `spec/specs/<domain>/spec.md` and relevant files in `contracts/`.
- Respect the A–E risk level of the active change in `spec/changes/<id>/`:
  - Do not proceed past clarification if `proposal.md` has open questions.
  - Require explicit human approval in Level 2+ before editing production code.
- Never modify `spec/specs/` or acceptance tests to force green checks, and never introduce secrets or real user data.
- Verify changes with `python scripts/rsdd_check.py --spec-dir spec --strict --check-links` and project tests before finishing.
