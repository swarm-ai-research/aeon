## Summary

Executed **stale-content-pr-sweeper** on 2026-12-11.

**Result:** `n_closed = 0`, no `./notify` fired (steady state).

**Per-SKILL execution (as written):**
- 21 open PRs listed → 6 matched `TRACKED` prefix + ISO-date suffix (all `notegraph/*`: #107, #114, #115, #117, #119, #121) → **all 6 dropped at the author allowlist** (`ALLOWED_AUTHORS = {"aeonframework"}`; all six are authored by `app/github-actions`). Groups = 0, nothing to sweep.

**Counterfactual note logged:** all 6 notegraph candidates are DIRTY/CONFLICTING and all older than 2 days. Under the memory-tracked patched allowlist (`+ "app/github-actions"`), the newest #121 (2026-12-01) would survive and the other 5 would close with supersession notes — **n=3 wide-impact occurrence** of [[stale-content-pr-sweeper-defect-impact-diverges-from-counterfactual-at-n-2-cadence]]. Patch remains owed per MEMORY.md action queue line 53.

**Files modified:** `memory/logs/2026-12-11.md` (new).

**No PR, no commit, no notify** — pure gh-CLI read path plus log append.
