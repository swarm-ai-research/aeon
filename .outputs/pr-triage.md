Done. Terminal state: `PR_TRIAGE_OK` with per-PR write-blocked notes.

## Summary

Ran `pr-triage` in **repo mode** on `swarm-ai-research/swarm` (var override).

**Triaged 2 PRs, both ACCEPTED** (clean rubric: scope / format / originality / size all pass; neither touches `.github/workflows/`, root `aeon`, or `scripts/prefetch-*`/`postprocess-*`):

- **swarm#674** — rsavitt — *Fix inverted `quality_gap` direction in adaptive governance* — +83/-26, size 109, across `CHANGELOG.md` + `swarm/governance/{adaptive,adaptive_controller}.py` + `tests/test_adaptive_governance.py`
- **swarm#675** — rsavitt — *Forward every governance setting from scenario YAML* — +62/-226, size 288, across `CHANGELOG.md` + `swarm/scenarios/loader.py` + `tests/test_scenarios.py`

**Write status:** `PR_TRIAGE_NO_PERMISSION swarm-ai-research/swarm` — aeon-app still has no write on swarm per the Day-75+ saga. `gh pr comment` returned `GraphQL: Resource not accessible by integration (addComment)` on both PRs; `gh label create` returned HTTP 403, so `triage:accepted` could not be created and labels were skipped. Verdicts are recorded in state only.

**No notify** — ACCEPTED outcomes for a repeat external contributor (rsavitt has 20 prior triage records in this repo); no first-PR welcome, no OUT-OF-SCOPE closure.

**Files modified:**
- `memory/triaged-prs.json` — appended #674 (`6d5870f`) and #675 (`25502bb`) ACCEPTED records
- `memory/logs/2026-12-31.md` — created; contains the pr-triage log entry

**Follow-up:** write-block unchanged — pending install of aeon app on swarm with `pull_requests: write` + `issues: write`, or documenting swarm as report-only (unchanged action from prior logs).
