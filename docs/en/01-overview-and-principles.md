# 01 — Overview and Non-Negotiable Principles

## 1. The Problem

Teams building software with AI agents face a recurring tension:

- Code is cheap to generate, while product context, decisions, and acceptance
  criteria remain expensive.
- Agents lose context across sessions and tend to fill gaps with plausible
  assumptions.
- Existing approaches are often either too informal (a prompt in chat) or too
  heavy (full ceremony for every trivial change).
- Specifications drift out of date as soon as code moves ahead.

R-SDD resolves this with one idea: **a single specification format whose
ceremony scales proportionally with real risk**.

## 2. What R-SDD Is (and Is Not)

- **It is** an operational, tool-agnostic methodology combining modular living
  specs, delta-based changes, A–E risk scaling, 3-layer verification,
  executable evidence, and an agent governance protocol.
- **It is not** a code framework, a mandatory CLI, a proprietary SaaS, or a
  replacement for Git, CI, or your issue tracker.

## 3. The Ten Non-Negotiable Principles

1. **The spec is the primary artifact**: code is derived from it and verified
   against it.
2. **Ceremony grows with risk, not habit**: a typo needs no proposal; a data
   migration or public contract does.
3. **Every acceptance criterion is verifiable**: if it cannot be checked
   objectively, it is a wish, not a requirement.
4. **Mandatory traceability**: no task without a requirement; no requirement
   without verification and evidence.
5. **State lives in files, not in chat**: `STATE.md`, `tasks.md`, and `log.md`
   make work resumable across sessions.
6. **Specs are modular**: one folder per domain with explicit boundaries and
   contracts.
7. **Minimum necessary context**: agents load only `CONSTITUTION.md`, `STATE.md`,
   and the affected domain specs/contracts.
8. **Agents never invent or cheat**: if information is missing, ask
   (`NEEDS_CONTEXT`) or stop (`BLOCKED`). Never weaken acceptance tests or specs
   to force a green build.
9. **Deterministic gates before opinion**: builds, tests, linters, architecture
   rules, and secret scans run before any human or AI review.
10. **Strict separation of present and future**: living specs describe the
    system as it **is**; changes describe how it **will be** via deltas.

If principles conflict, prioritize: **P8 (no inventing/cheating)** > **P1 (spec
as truth)** > **P2 (proportionality to risk)**.
