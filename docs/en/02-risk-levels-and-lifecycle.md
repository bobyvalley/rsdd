# 02 — Artifact Model, Risk Levels, and Lifecycle

## 1. Canonical `/spec` Structure

```text
/spec
  CONSTITUTION.md        Mandatory (blocks merge) vs. recommended rules (1–2 pages)
  PROJECT.md             Problem, users, measurable outcomes (OUT-nn), out of scope
  STATE.md               Current snapshot (read by every agent on startup)
  ROADMAP.md             Phases and milestones (Level 2–3)
  GLOSSARY.md            Ubiquitous domain language
  /decisions             Immutable ADRs (NNNN-slug.md)
  /product               Brief and PRD (Level 3)
  /architecture          System context, domains, ports, contracts (Level 2–3)
  /specs/<domain>/spec.md Living specs (current truth)
  /changes/<NNN-slug>/   Active changes (proposal, design, specs/ deltas, tasks, log, evidence)
  /archive/              Read-only closed (`MERGED`) or cancelled (`ABANDONED`) changes
```

## 2. Five-Axis Risk Classification (A–E)

Score each axis `0`, `1`, or `2` **before** designing or coding:

| Axis | 0 points | 1 point | 2 points |
|---|---|---|---|
| **A. Scope** | One file | One domain | Multiple domains |
| **B. Reversibility** | Trivial | With effort | Irreversible: data, public contracts, money |
| **C. Uncertainty** | Know what & how | Unsure how | Unsure what or for whom |
| **D. People** | One person/agent | One team | Multiple teams or external |
| **E. Exposure** | Internal | End users | Security, compliance, payments, PII |

- **Level 0 (0–2 pts)**: Direct commit (update living spec if behavior changes).
- **Level 1 (3–4 pts)**: Light change (`proposal.md`, `tasks.md`, `log.md`).
- **Level 2 (5–7 pts)**: Full change (+ `design.md`, deltas, `evidence.md`, human approval before coding).
- **Level 3 (8–10 pts)**: Product/project (+ brief/PRD, architecture, `ROADMAP.md`, sliced into Level 1–2 changes).
- **Override rule**: if **`B = 2` or `E = 2`**, the change is **at least Level 2**.
- **Hot re-scaling**: if new risk emerges mid-flight, stop, promote the level, and never downgrade it.

## 3. The Nine-Step Lifecycle

1. **Read**: `CONSTITUTION.md`, `STATE.md`, and affected domain specs only.
2. **Propose**: score A–E and create `proposal.md` with Given/When/Then criteria.
3. **Clarify**: resolve all open questions to zero before designing.
4. **Design (Level 2+)**: write `design.md`, spec deltas (`ADDED`/`MODIFIED`/`REMOVED`), and ADRs.
5. **Plan**: write `tasks.md` (1 task = 1 reviewable commit/PR, max 15–20 tasks).
6. **Approve**: human gate before production code in Level 2+.
7. **Execute**: one task at a time → deterministic gates → update status.
8. **Verify**: 3 sequential layers (deterministic → traceability → independent review).
9. **Unify**: merge deltas into living specs, complete `evidence.md`, archive to `spec/archive/`, and update `STATE.md` synchronization dates.
