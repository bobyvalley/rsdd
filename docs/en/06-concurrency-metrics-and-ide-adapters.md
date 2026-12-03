# 06 — Multi-PR Concurrency, Metrics & IDE Adapters

> **Canonical notice (`ADR-0002`)**: Spanish (`/spec`) is the canonical
> normative source. This guide documents capabilities introduced in `v1.1.0`–`v1.3.0`.

---

## 1. Multi-PR Concurrency (`v1.1.0`)

In teams opening parallel PRs, editing `spec/STATE.md` manually causes constant
merge conflicts:

- **Zero-conflict PR workflow & `parent:` hierarchy**: each PR works strictly
  inside `spec/changes/<id>/` without touching `spec/STATE.md` and may declare
  `Padre: <parent>` (`rsdd change new --parent`) to link mini-changes to an
  active parent or epic (`rsdd state sync` groups children under their parent
  and `close-check` blocks closing a parent with active children).
- **Cross-PR delta collision detection**: `scripts/rsdd_check.py` reports
  `ERROR` if two active changes declare `ADDED` for the same `DOM-RXX`, and
  `WARN` if both declare `MODIFIED` or `REMOVED` on the same requirement.
- **Deterministic state reconstruction**:
  ```bash
  rsdd state sync --spec-dir spec          # rebuilds ## 1. Cambios activos, preserves ## 2..## 6
  rsdd state sync --spec-dir spec --check  # CI gate (exit 1 if out of sync)
  ```
  `rsdd change archive` also invokes `sync_state` automatically.

---

## 2. Executable Verification Metrics (`v1.2.0`)

Read-only extraction of `VER-R07` health indicators from `/spec`:

```bash
rsdd metrics --spec-dir spec [--max-wip 3]
rsdd metrics --spec-dir spec --json --out metrics.json
```

Reports living domains, requirement counts, active/archived changes (alerting
when active WIP exceeds `--max-wip`), average/max `tasks.md` size (flagging
`>15` tasks per `ART-NF03`), rescaling rate, traceability gaps, review findings
(`fixed`/`accepted`/`rejected`), and open debt items.

---

## 3. Ready-to-Use IDE Adapters & Agent Skills (`v1.3.0`–`v1.9.0`)

Lightweight, copyable adapters live in [`packs/toolkit/adapters/`](../../packs/toolkit/adapters/README.md)
and 5 standard [Agent Skills](https://agentskills.io) (`rsdd-bootstrap`,
`rsdd-propose`, `rsdd-implement`, `rsdd-review`, `rsdd-close`) covering the full
Step 0 → Step 9 lifecycle without manual coding live in
[`packs/toolkit/skills/`](../../packs/toolkit/skills/README.md). Both delegate
directly to `AGENTS.md` and `/spec` without duplicating rules (`AGT-NF02`):

```bash
rsdd init --target . --profile standard --adapter claude --adapter cursor
# install standard Agent Skills into .agents/skills/ and .claude/skills/:
rsdd init --target . --profile standard --adapter agents-skills --adapter claude-skills
# or install all IDE adapters and Agent Skills at once:
rsdd init --target . --profile standard --adapter all
```

Existing adapter files are preserved unless `--force` is passed.
