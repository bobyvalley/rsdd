# 05 — Brownfield Adoption & `0.x → 1.x` Migration

> **Canonical notice (`ADR-0002`)**: Spanish (`/spec`) is the canonical
> normative source. See [`docs/14-adopcion-brownfield.md`](../14-adopcion-brownfield.md)
> and [`docs/15-migracion-v1.md`](../15-migracion-v1.md) for the Spanish guides.

---

## 1. Incremental Brownfield Adoption (5 Steps)

Adopting R-SDD in an existing codebase with legacy documentation does **not**
require rewriting everything from scratch:

1. **Detect stack & initialize `/spec`**: run `rsdd detect --root .` and
   `rsdd init --target . --profile standard`, then fill `spec/CONSTITUTION.md`
   with the real deterministic gates (build, tests, typecheck, lint) that pass
   in CI. To adopt `rsdd lint` without failing on legacy test debt, freeze a
   strict ratchet baseline (`rsdd lint --update-baseline spec/lint-baseline.json`
   and enforce `--baseline spec/lint-baseline.json` in CI).
2. **Archive raw legacy docs as baseline**: move scattered historical specs
   into `spec/archive/000-baseline/legacy/` with a short `log.md` marked
   `Estado final del cambio: MERGED`. Never mix unverified legacy notes into
   `/spec/specs/`.
3. **Curate 8–12 cohesive domains**: create living specs (`spec/specs/<domain>/spec.md`)
   from [`templates/spec-viva.md`](../../templates/spec-viva.md) documenting
   **only** behavior verified against real code and tests.
4. **Run your first Level 2 change**: validate the 9-step cycle end-to-end
   (`proposal.md` with explicit `Rutas permitidas`, `design.md`, deltas,
   `evidence.md`, and `rsdd change archive`).
5. **Verify integrity**:
   ```bash
   python scripts/rsdd_check.py --spec-dir spec --strict --check-links
   ```

---

## 2. Migrating from `0.x` to `1.x`

- **From `0.6.x`**: **100% backwards-compatible** — no breaking changes in
  `/spec` Markdown artifacts or `change export` (`schema_version: "1.2"`). You
  can either update vendored scripts or install the zero-dependency CLI via
  `pip install .` / `pipx install .` (`rsdd --version`).
- **From `0.1.x`–`0.5.x`**: ensure every living spec includes
  `Última sincronización: YYYY-MM-DD (...)`, Level 2+ changes include the 8-section
  `evidence.md`, and all `tasks.md` items declare `Cubre:` and `Verificación:`.

Next: [`06-concurrency-metrics-and-ide-adapters.md`](06-concurrency-metrics-and-ide-adapters.md).
