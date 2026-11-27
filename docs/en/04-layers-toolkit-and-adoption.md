# 04 — Capability Matrix, Packs, Multi-Repo, and Adoption

## 1. Capability Matrix (Not a Maturity Ladder)

R-SDD separates a mandatory, tool-agnostic **`Core`** from optional packs and
external runtimes:

- **`Core` (Mandatory)**: `/spec`, A–E scaling, 9-step cycle, deltas, `evidence.md`, Markdown + Git.
- **`Delivery` (`packs/delivery/`, Optional)**: pure-Markdown Level 3 templates (`brief.md`, `prd.md`, `architecture.md`, `epic.md`) and discovery-to-change slicing. Requires only `Core`.
- **`Toolkit` (`packs/toolkit/`, Optional)**: conversational agent prompts, zero-dependency Python CLI (`packs/toolkit/cli/rsdd.py`), and reusable GitHub Composite Action (`packs/toolkit/action/`).
- **`Studio` (`packs/studio/`, Optional)**: local-first web UI over `/spec` using Python stdlib + vanilla HTML/CSS/JS, enforcing read-only `spec/archive/`.
- **`Runtime` (External & Optional)**: any external agent execution engine conforming to [`contracts/runtime-conformance.md`](../../contracts/runtime-conformance.md).

Clean degradation is guaranteed: removing any optional pack leaves `/spec` 100%
valid and editable by hand.

## 2. Multi-Repository Contracts

For multi-service teams, each service keeps its own `/spec` while shared public
interfaces live in `/contracts` (see [`contracts/multi-repo-guide.md`](../../contracts/multi-repo-guide.md)
and [`contracts/examples/account-lockout.v1.md`](../../contracts/examples/account-lockout.v1.md)).
Any public contract change is at least Level 2 (`B=2` or `E=2`) and follows
expand-and-contract versioning with consumer approval.

## 3. Incremental Adoption

- **Greenfield**: start with `CONSTITUTION.md`, `PROJECT.md`, `STATE.md`,
  `AGENTS.md`, and one living spec per domain; run a Level 2 walking skeleton
  first.
- **Brownfield**: do not specify the whole legacy system upfront. Write
  `CONSTITUTION.md` in two blocks (*as-is* vs. *target*), add characterization
  tests, and specify domains incrementally as you touch them.
