# R-SDD Project Instructions (Claude Code)

Follow the canonical R-SDD protocol defined in `AGENTS.md` and `/spec`:

1. **Startup (minimum context)**: Read `AGENTS.md`, `spec/CONSTITUTION.md`, `spec/STATE.md`, and ONLY the living specs (`spec/specs/<domain>/spec.md`) and contracts (`contracts/`) affected by the request.
2. **Risk scaling (A–E)**: Classify the change into Level 0–3. If `B=2` or `E=2`, apply at least Level 2. Never lower the level during execution.
3. **Clarify & approve**: Do not design or code Level 1+ changes while `proposal.md` has open questions (`NEEDS_CONTEXT`), and do not write production code in Level 2+ without human approval.
4. **Guardrails**:
   - NEVER modify `spec/specs/` or acceptance tests to force a passing check.
   - NEVER invent product requirements or commit secrets/PII.
   - NEVER commit or push unless explicitly requested.
5. **Verification & Step 9**: Run the deterministic gates in `spec/CONSTITUTION.md` (`python scripts/rsdd_check.py --spec-dir spec --strict --check-links`), fill `evidence.md` in Level 2+, and close with `rsdd change archive <id>`.
6. **Report**: Always report status (`DONE` | `DONE_WITH_CONCERNS` | `NEEDS_CONTEXT` | `BLOCKED`), gates run, modified files, and next action.
