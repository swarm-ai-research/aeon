## Summary

Ran merge-gate review on `swarm-ai-research/swarm` per the operator override.

**Repo scan**: 2 open PRs — #671 (dependabot, skipped) and #670 (rsavitt, reviewed).

**Verdict for `swarm-ai-research/swarm#670`** — "Learned coalition and degradation detectors (heavy + lite), plus opt-in benchmark hardening":

> **APPROVE — 5/5 confidence. No blockers, 0 critical, 0 issues.**

Evidence supporting APPROVE:
- **All CI checks green**: `lint` (ruff), `type-check` (mypy swarm/), `test (3.10 compat / 3.11 compat / 3.12 full)`, `invariants`, `quality-gate`, `agentgit-gate`, `core-import`, CodeQL (python + js-ts), Memory Tests.
- **Coverage looks right-sized** for the change: new `tests/test_coalition_ml_lite.py` and `tests/test_degradation_ml_lite.py` test feature-shape, probability bounds, causality, determinism, name/order-invariance, and head-to-head AUROC vs the repo baseline; `tests/test_graph_structural_roc.py` + `tests/test_detection.py` cover each hardening knob; `tests/test_coalition_recovery_harness.py` covers the hard-panel plumbing.
- **Defaults preserved**: `inbound_ratio`, `cross_coalition_density`, `gaming_from_onset`, and `initial_quality_std` all default to RNG-equivalent no-ops; a test asserts hardened-sample interactions prefix matches the default sample bit-for-bit.
- **Only touched production file** (`swarm/detection/degradation.py`) keeps the `is_deg` and `not is_deg` branches disjoint — the `elif → if` change is behaviour-preserving; the new `initial_quality_std` block is gated on `is_deg`.

**Delivery failure (not a review failure)**: `gh pr review` and `gh pr comment` both returned `Resource not accessible by integration` — the Aeon GitHub App lacks `pull_requests: write` on the swarm repo (known carryover `swarm-repo-app-perm-gap`). Verdict logged to `memory/logs/2026-12-22.md` under a `### pr-review` section; if you want the review posted on PR #670, the app's permission on `swarm-ai-research/swarm` needs raising, or post the verdict above manually.

Files modified: `memory/logs/2026-12-22.md` (appended pr-review log entry).

Follow-up: resolve `swarm-repo-app-perm-gap` so future auto-reviews on this repo can post.
