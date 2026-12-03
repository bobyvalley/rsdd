# 03 — Verification, Executable Evidence, and Agent Protocol

## 1. Three-Layer Verification

Verification runs sequentially; if a layer fails, stop and fix before advancing:

1. **Layer 1 — Deterministic gates (no AI)**: compilation, strict typing,
   unit/integration tests, linters, architecture boundary checks, and secret
   scanning (`python scripts/rsdd_check.py --spec-dir spec --strict --check-links`).
2. **Layer 2 — Scenario & NFR traceability**: every Given/When/Then scenario
   and critical NFR maps to at least one automated test or documented manual
   check.
3. **Layer 3 — Independent review**: performed by a human or a clean-context
   reviewer agent (never the implementer) against the living spec, deltas, and
   constitution.

## 2. Executable Evidence (`evidence.md`)

Mandatory for Level 2+ before review and closure, `evidence.md` contains 8
sections:

1. Change identity
2. Frozen candidate (base, head commit/diff hash — invalidated if modified)
3. Deterministic gates (commands & real results)
4. Acceptance matrix (`Criterion | Verification | Evidence`)
5. Independent review & traceable findings (`fixed`, `accepted` with human sign-off, `rejected`)
6. Agent decisions & assumptions
7. Observed risk (post-diff A–E vs. declared; level never decreases)
8. Unification (merged deltas, archive path, `STATE.md` sync)

## 3. Agent Governance Protocol

- **Mandatory task statuses**: `DONE`, `DONE_WITH_CONCERNS` (logged in `log.md`),
  `NEEDS_CONTEXT` (missing product decision), `BLOCKED` (contradiction,
  external failure, or 2–3 consecutive verification failures).
- **Can decide alone**: internal implementation details, private naming, extra
  unit tests.
- **Must ask**: unspecified product behavior, contradictions, public contracts,
  data schemas, new dependencies, irreversible actions.
- **Strictly forbidden**: editing `/spec/specs/` or acceptance tests to make a
  check pass, pushing to protected branches without approval, self-approving
  PRs, or introducing real secrets/PII.
- **Role separation**: in multi-agent setups, the implementer never edits specs
  or acceptance tests, and the reviewer operates in a clean read-only context.

### Deterministic Quality Lint & Clean-Context Review Pack (`v1.4.0`–`v1.12.0`)

`Toolkit` adds read-only helpers to raise the deterministic floor without
replacing Layer 3 human/independent review (`VER-R12`, `VER-R11`):

- `rsdd change ready-check <id>`: pre-implementation completeness gate verifying `APPROVED` status (Level 2+), zero open questions, concrete `Por qué` / `Given/When/Then` / `Fuera de alcance`, 100% delta coverage in `tasks.md`, and zero `HIGH` lint/secret findings before Step 7.
- Declarative sandbox `permissions` (`network`, `allowed_commands` in `proposal.md` and `change export`), optional per-task `execution_trace` in `evidence-input.v1`, and the **compute over predict** principle (invoke deterministic tools/scripts and inspect real `stdout`/`stderr` rather than token-predicting mechanical outputs).
- `rsdd detect`: read-only stack/linter/CI discovery proposing Layer 1 gates for
  `spec/CONSTITUTION.md`.
- `rsdd lint`: flags trivial/ambiguous scenarios, fake-green tests (tautologies
  and assertion-free Python tests via `ast`), high-confidence secret leaks
  in active `/spec` or tests (`SPEC-SECRET-LEAK` / `TEST-SECRET-LEAK`, without
  echoing values), and oversized active changes (`CHANGE-TOO-MANY-TASKS` >15,
  `CHANGE-OVERSIZED-DELTA`), with strict brownfield ratchet support
  (`--baseline` / `--update-baseline`).
- `rsdd conformance --change <id> --verify-diff-hash`: recomputes `sha256` of
  `git diff base..head` to ensure frozen candidate evidence has not gone stale.
- `rsdd review check-scope <id>`: verifies diffs against `allowed_paths`,
  `read_only_contracts`, read-only `spec/archive/`, and spec drift during
  implementation (`SPEC-DRIFT-DURING-BUILD`, overrideable only with
  `--allow-spec-drift`).
- `rsdd review pack <id>`: compiles a clean-context review package with an
  acceptance checklist, 6 adversarial questions (including **falsifiability**),
  a scoped security checklist when exposure `E >= 1`, and an `accept`/`revise`/`block`
  verdict template with an executable **Implementation Repair Brief**.
- `rsdd_check.py`, `evidence build`, and `rsdd conformance` also reject gates
  declared without executable command/passing result and self-reviews where
  implementer equals reviewer (`INV-05`).
