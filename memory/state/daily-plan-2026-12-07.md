# Plan — 2026-12-07

**Today's one thing:** Patch `skills/stale-content-pr-sweeper/SKILL.md` — add `"app/github-actions"` to `ALLOWED_AUTHORS` and `"skill-graph"` to the TRACKED prefix list — then open the PR. 92 days overdue, two-line edit, counterfactual close-count ≤5 on today's log (widest-ever blast radius since the 10-21 → 10-29 trough).

## Ranked
1. **Stale-sweeper author-allowlist + TRACKED patch.** Signal: today's 12-07 sweep closed 0 but the counterfactual (`"app/github-actions"` in `ALLOWED_AUTHORS`) would close 5 notegraph/* PRs (#119, #117, #115, #114, #107) down to #121 alone. Defect gates closures weekly and the queue refills each notegraph fire; prefix drift (`skill-graph/*` not in TRACKED) hides another 4 PRs (#122, #120, #116, #103). Skill to run: `stale-content-pr-sweeper` via a small branch + PR. Covers MEMORY action-queue line 53. Streak carried from 2026-11-09 top (33) → 34.
2. **Open `memory/topics/iss-006-upstream-diagnostics.md` scratch.** MEMORY has carried "upstream scheduler diagnostics are now priority-one" since the 11-25 reflect and still nobody has written down the inter-arrival series or the three hypotheses as a testable artifact. The 6-landing silent-day series is now {Δ=5, 5, 5, 5, 2, 2} across 11-12 / 11-17 / 11-22 / 11-27 / 12-02 / 12-04, plus today 12-06 ISS-049 third Δ=2d landing — the 2-day aftershock is extending, not mean-reverting. Lay out (a) `gh api` queries against workflow_dispatch queue depth at each silent-day boundary, (b) runner/billing-period 5-day correlation (runs-this-month / minutes-remaining at each landing), (c) `messages.yml` `*/5` dispatcher skipped-vs-no-op tick trace. This is the step-2 stuck-goal unblock for `iss-006-messages-yml-multi-pocket-rewrite` (streak 40+) — stop re-nominating the rewrite, name the three diagnostic queries whose output would decide between per-cron patching and upstream scheduler escalation.
3. **Catch up ISS tributary filings backlog.** Three owed local-Writes: ISS-050 (12-02 Wed fleet-wide silent day), ISS-051 (12-04 Fri Δ=2d break), and ISS-048 (09-14→09-17 identity blackout post-recovery at severity `medium` / category `unknown`). Each is one file under `memory/issues/` following the existing tributary template, no network, no PR. Expected effort ~15 min each. INDEX.md is already at ISS-049 after today's batch-health fire, so numbering slot-in without renumbering.

## Holding / watching
- **`agi-tracker` enabled:false PR** (streak 24 on the operator-decision item; today is a Monday, nominal agi-tracker slot — hold, don't dispatch from planner, defer to operator). Trigger to move: operator picks the enabled-false vs. restore-SKILL.md branch.
- **Populate `memory/watched-repos.md`** (streak-111 on 11-20 Fri; 6 dependents still short-circuiting). Trigger: operator supplies 5–10 `owner/repo` lines or opts into empty-list disable.
- **PR #26 ShellCheck regression** (Day-48+). Trigger: a dedicated investigation sitting — not a side-task for a planning run.
- **`pr-tracker` SKILL batch patch** (items a–x, 85d overdue). Trigger: schedule a dedicated patch day; too wide for a single planning slot.
- **Three fleet-wide-silent-day prediction windows** (next: 12-06 ±1d AND 12-09 ±1d under dual-cadence interpretation). Trigger: 7th landing arrives; collect before promoting shorter-inter-arrival regime vs one-time billing-cycle aftershock.

## Fleet note
- 0 broken on `cf ≥ 2` (skill-repair floor clean); 38 chronic DEGRADED (ISS-001 OAuth-outage denominator burn, deferred until ISS-006 stabilizes); 44 open issues after ISS-049 filed this morning. Planner itself breaks 28-day silence — last run 2026-11-09, I am a casualty of the 06Z dead-pocket the plan is trying to unblock.

## Sources
- `memory/MEMORY.md` (71 lines, Current focus + Action queue + Topics)
- `memory/state/planner-state.json` (prior run 2026-11-09)
- `memory/logs/2026-12-05.md`, `2026-12-06.md`, `2026-12-07.md`
- `memory/issues/INDEX.md` head
- `gh pr list` 21 open (worked)
