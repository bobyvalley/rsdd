---
name: rsdd-close
description: Complete R-SDD Steps 8 and 9 by verifying deterministic gates, building evidence.md with independent review, merging deltas into living specs, archiving the change, and syncing STATE.md.
---

# R-SDD Close (Steps 8 & 9)

Use this skill once implementation tasks are complete and Layer 3 review is available.

## Workflow

1. **Run Layer 1 deterministic gates**: execute all mandatory commands from `spec/CONSTITUTION.md` (if any fails, stop and fix).
2. **Build or verify `evidence.md`** (mandatory for Level 2+):
   - Every gate row must show an executable command and passing result (`exit=0`).
   - Every acceptance criterion (`VER-R08`) must map to a verification and reproducible evidence.
   - `Responsable` (`implementer`) and `Revisor` (`review.reviewer`) must be distinct identities (`INV-05`).
   - Compare observed post-diff A–E risk against declared risk (`MET-R08`; if higher, stop and escalate).
3. **Unify & archive (Step 9)**:
   - Run `rsdd change close-check <change-id> --spec-dir spec`
   - Run `rsdd change archive <change-id> --spec-dir spec`
4. **Certify closure**:
   - Run `rsdd conformance --change <change-id> --spec-dir spec` (`RUNTIME-COMPLIANT`)
   - Run `rsdd state sync --spec-dir spec --check`
   - Run `rsdd check --spec-dir spec --strict --check-links`
