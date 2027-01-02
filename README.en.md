# R-SDD — Risk-Scaled Spec-Driven Development

> **Language**: [Español (canonical)](README.md) | **English**
>
> **Note**: Spanish (`/spec`) is the canonical normative source (`ADR-0002`).
> If any translation contradicts `/spec`, `/spec` prevails.

*Ceremony scales with risk, not with habit.*

R-SDD is a lightweight, tool-agnostic methodology designed for human-agent
teams. It uses **a single specification format** and activates more or less
ceremony depending on the real risk of each change: a typo needs no proposal;
a data migration or public contract does.

The specification is the primary artifact. Code is derived from it and verified
against it. State lives in versioned files inside the repository, not in chat.

Status: `v1.15.0` — Stable (`Core`, `Runtime-Compliant` contracts, deterministic
engine, concurrency, metrics, IDE adapters, `rsdd lint`/`review`, executable
example [`examples/todo-api/`](examples/todo-api/), and PyPI packaging).

> **Start in 5 minutes**: you only need 4 Markdown files in `/spec`
> (`CONSTITUTION.md`, `PROJECT.md`, `STATE.md`, and one living spec). Everything
> else (`Delivery`, `Toolkit`, `Studio`, or an external `Runtime`) is **100%
> optional**.

---

## Core Idea

You do not switch frameworks based on project size. You choose **how many
pieces of the same format to activate** according to the risk of each change.

| Level | Points | Ceremony | Activated artifacts |
|---|---:|---|---|
| **Level 0** | 0–2 | Direct | Nothing new. Clear commit; update living spec if behavior changes. |
| **Level 1** | 3–4 | Light change | Short `proposal.md` + `tasks.md` + Given/When/Then criteria + `log.md` if issues arise. |
| **Level 2** | 5–7 | Full change | Above + deltas in `/spec/specs` + `design.md` + `evidence.md` + ADR if relevant. |
| **Level 3** | 8–10 | Product / project | Above + brief/PRD + architecture + `ROADMAP.md`; each phase is sliced into Level 1–2 changes with evidence. |

Risk is scored across five axes (A–E): scope, reversibility, uncertainty,
people, and exposure. If **B = 2** or **E = 2**, the change is **at least
Level 2** regardless of total score. If unforeseen risk emerges during
execution, **re-scale immediately** and pause implementation.

---

## Nine-Step Lifecycle

```mermaid
flowchart LR
  L["1. Read"] --> P["2. Propose"]
  P --> A["3. Clarify"]
  A --> D["4. Design<br/>(Level 2+)"]
  D --> PL["5. Plan"]
  PL --> AP["6. Approve"]
  AP --> E["7. Execute"]
  E --> V["8. Verify"]
  V --> U["9. Unify"]
  U --> L
```

Step **9 (Unify)** is non-negotiable: merge deltas into living specs, archive the
change folder into `spec/archive/`, and update `STATE.md` synchronization dates.

---

## Three-Layer Verification

1. **Deterministic gates** (no AI): build, strict typing, tests, lint,
   architecture rules, and secret scanning.
2. **Traceability**: every Given/When/Then scenario and critical NFR has an
   automated test or documented manual check recorded in `evidence.md`.
3. **Independent review**: human or clean-context reviewer agent auditing
   against the living spec, deltas, and constitution — never personal taste.

If one layer fails, do not proceed to the next.

---

## Quick Start

### Initialize R-SDD in a project

Windows (PowerShell):

```powershell
.\scripts\init-rsdd.ps1 -Target C:\path\to\your-project -Profile standard
```

Linux/macOS (bash):

```bash
./scripts/init-rsdd.sh /path/to/your-project standard
```

Or install the zero-dependency CLI (`rsdd-cli`, Python 3.10–3.14):

```bash
pip install rsdd-cli
# or directly from a reproducible GitHub release tag:
pip install "rsdd-cli @ git+https://github.com/bobyvalley/rsdd.git@v1.15.0"
python -m rsdd init --target /path/to/your-project --profile full --pack delivery --adapter agents-skills
```

### Validate structure & links

```bash
python scripts/rsdd_check.py --spec-dir spec --strict --check-links
```

### Optional local UI (`packs/studio/`)

```bash
python packs/studio/server.py --spec-dir spec
```

---

## English Documentation

| Guide | Contents |
|---|---|
| [`docs/en/README.md`](docs/en/README.md) | Index and canonical Spanish notice |
| [`docs/en/01-overview-and-principles.md`](docs/en/01-overview-and-principles.md) | Problem, goals, and 10 non-negotiable principles |
| [`docs/en/02-risk-levels-and-lifecycle.md`](docs/en/02-risk-levels-and-lifecycle.md) | `/spec` artifacts, A–E risk scaling, and 9-step lifecycle |
| [`docs/en/03-verification-evidence-and-agents.md`](docs/en/03-verification-evidence-and-agents.md) | 3-layer verification, `evidence.md`, and agent protocol |
| [`docs/en/04-layers-toolkit-and-adoption.md`](docs/en/04-layers-toolkit-and-adoption.md) | Capability matrix (`Core`, `Delivery`, `Toolkit`, `Studio`, `Runtime`) and adoption |
| [`docs/en/05-brownfield-and-migration.md`](docs/en/05-brownfield-and-migration.md) | Incremental brownfield adoption and `0.x → 1.x` migration |
| [`docs/en/06-concurrency-metrics-and-ide-adapters.md`](docs/en/06-concurrency-metrics-and-ide-adapters.md) | Multi-PR concurrency, `rsdd metrics`, and IDE/agent adapters |

---

## Contributing, Authorship & License

R-SDD is an **open methodology** created by **Roberto Lavalle** so that **anyone
can use, adapt, and benefit from it**. All critique, edge cases, and
improvement proposals are welcome (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).

Licensed under the **MIT License** ([`LICENSE`](LICENSE)).
