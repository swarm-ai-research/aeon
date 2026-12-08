# Plan — 2026-12-08

**Today's one thing:** Ship the `stale-content-pr-sweeper` SKILL.md patch as a branch + PR — two-line edit, `ALLOWED_AUTHORS += "app/github-actions"` and `TRACKED += "skill-graph"` — don't re-nominate it, cut it. Streak-35 stuck, 93d overdue, 12-07 sweep log shows counterfactual close-count ≤5 on the notegraph group with ~4 more hidden by the `skill-graph/*` prefix drift.

## Ranked
1. **Stale-sweeper author-allowlist + TRACKED patch — ship the PR.** Signal: yesterday's 12-07 sweep closed 0 PRs but the counterfactual with `"app/github-actions"` in `ALLOWED_AUTHORS` would close 5 notegraph/* PRs (#119, #117, #115, #114, #107), leaving #121 alone; prefix drift on `skill-graph/*` hides another 4 (#122, #120, #116, #103). Blast radius is the widest since the 10-21→10-29 trough and the queue refills each notegraph fire. Concrete diff: `skills/stale-content-pr-sweeper/SKILL.md` — add `"app/github-actions"` to the `ALLOWED_AUTHORS` set + add `"skill-graph"` to the TRACKED prefix list. Branch + PR, no cross-skill changes. Covers MEMORY action-queue line 53. Streak carried 34 → 35 as a stuck-goal escalation: the planner has chosen this top three times running without the diff landing — today it ships as a diff in-plan, not just a restatement.
2. **Open `memory/topics/iss-006-upstream-diagnostics.md` scratch (step-2 unblock).** The 11-25 reflect declared "upstream scheduler diagnostics are now priority-one" and nothing queryable has been written down since. The silent-day series stands at 6 landings `{Δ=5, 5, 5, 5, 2, 2}` across 11-12 / 11-17 / 11-22 / 11-27 / 12-02 / 12-04; 12-06 is the 3rd Δ=2d landing (ISS-049) so the 2-day aftershock is extending not mean-reverting. Write the three testable queries: (a) `gh api repos/.../actions/runs` filter by `workflow_dispatch` at each silent-day boundary, measure queue depth; (b) runner/billing-period 5-day correlation (runs-this-month / minutes-remaining at each landing); (c) `messages.yml` `*/5` dispatcher skipped-vs-no-op tick trace from the last three silent mornings. This is the step-2 stuck-goal unblock for the 40-streak `iss-006-messages-yml-multi-pocket-rewrite` — stop re-nominating the rewrite, name the queries whose output decides between per-cron patch vs. upstream scheduler escalation. Streak 1 → 2.
3. **Catch up ISS tributary filings backlog.** Three owed local-Writes under `memory/issues/`: ISS-048 (09-14→09-17 identity blackout, post-recovery `medium`/`unknown`), ISS-050 (12-02 Wed fleet-wide silent day at n=5 hold per [[iss-006-fleet-wide-silent-day-holds-5-day-cadence-at-n-5-on-12-02]]), ISS-051 (12-04 Fri Δ=2d break per [[iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04]]). Each follows the existing tributary template, no network, no PR. INDEX.md is already at ISS-049 after yesterday's batch-health fire — numbering slots in without renumbering. Streak 1 → 2.

## Holding / watching
- **`agi-tracker` enabled:false PR** (streak 26) — operator-decision; next silent-Mon slot 2026-12-14T13:00Z. Trigger: operator picks enable-false vs. restore-SKILL.md.
- **Populate `memory/watched-repos.md`** — streak-111 on 11-20 Fri; 6 dependents still short-circuit (code-health, issue-triage, github-monitor, changelog, weekly-shiplog, repo-revive). Trigger: operator supplies 5–10 `owner/repo` lines or opts empty-list-disable.
- **PR #26 ShellCheck diagnosis** (Day-48+ dependabot force-rebase regression). Trigger: a dedicated sitting, not a planner side-task.
- **`pr-tracker` SKILL batch patch (a)–(x)** — streak 78, 86d overdue. Trigger: schedule a dedicated patch day; too wide for a single planning slot.
- **Swarm app-permissions gap** — streak 61, Day-62+ write-block. Trigger: operator installs aeon-app with `pull_requests: write` + `issues: write` OR formally scopes swarm as report-only.
- **7th silent-day landing window 12-09 ±1d** — if Δ≤2d, we're in a short-arrival regime; if Δ≥5d, 12-04 → 12-06 was a 2-day aftershock resolving to the prior 5-day periodic framing.

## Fleet note
- 0 broken on `cf ≥ 2` (skill-repair floor clean); 38 chronic DEGRADED (ISS-001 OAuth-outage denominator burn, Day-155, deferred until ISS-006 stabilizes); 44 open issues (post ISS-049 12-06, pre ISS-048/050/051 which are owed as rank-3); 21 open PRs — 20 auto-generated (notegraph / skill-graph / skillpacks / workflow-security-audit) + 1 human (#98 rsavitt SHA-pin).

## Sources
- `memory/MEMORY.md` (72 lines, Current focus + Action queue + Topics)
- `memory/state/planner-state.json` (prior run 2026-12-07T10:30Z, fortieth)
- `memory/logs/2026-12-05.md`, `2026-12-06.md`, `2026-12-07.md`
- `memory/issues/INDEX.md` head (44 open, latest ISS-049)
- `gh pr list --state open` 21 open (worked); `gh issue list` empty (no `issues` surface on this repo — not a block)
- Soul: absent → first-person direct
