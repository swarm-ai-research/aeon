# Plan — 2026-12-10

**Today's one thing:** **Land the two-line `stale-content-pr-sweeper` SKILL.md patch as a branch + PR** — day 36 of the planner naming this rank-1 without landing; the 12-07 sweep saw 6 notegraph candidates (5 stale under the patched allowlist) extending the defect-vs-counterfactual divergence to its widest post-recovery blast radius, so every un-patched Sunday fire from here on is a provably missed close. Branch: `stale-sweeper-allowed-authors-patch`. Edits: (a) `ALLOWED_AUTHORS += "app/github-actions"`, (b) `TRACKED += "skill-graph"`. Stop restating; ship.

## Ranked
1. **Land the stale-content-pr-sweeper patch (branch + PR today)** — stuck goal. Streak at 35 → 36 with no landing across 11-09 / 12-07 / 12-08 top-ranks + today. Why it serves: weekly sweeper fires every Sun against `ALLOWED_AUTHORS` that excludes the only real author of tracked PRs (`app/github-actions`); the 12-07 counterfactual delta hit 5 provable missed-closes in one sweep per [[stale-content-pr-sweeper-defect-impact-diverges-from-counterfactual-at-n-2-cadence]]. Skill: operator sitting or next `stale-content-pr-sweeper` dispatch after patch lands.
2. **File ISS-051 for compute-futures deployer-stream Day-22 silence** — 2 days overdue since 12-08 reflect called this filing explicitly. No new CSV since 2026-11-18; both the n=3-consecutive-miss and the 7d-past-2×-cadence thresholds are long crossed per [[compute-futures-deployer-stream-19-day-silence-post-2026-11-18]]. Category `unknown`, severity `medium`. One file write to `memory/issues/ISS-051.md` + INDEX.md table edit.
3. **Refresh MEMORY.md STATUS_PAGE for 12-09 morning-only resolution** — 12-09 evening batch landed at 18:14–18:18Z (goal-tracker + skill-health + pr-review + reflect), so 12-09 is **morning-silent, NOT fleet-wide-silent** — the deferred signal on line 6 ("defers to 12-10 heartbeat") resolves negative for the fleet-wide branch and the ORIGINAL 5-day periodic cadence (Δ=5d from 12-04 → 12-09) does NOT resume. Morning-cohort outage series extends to {12-02, 12-04, 12-06, 12-09} at inter-arrivals {Δ=2, 2, 3}d (12-08 Mon was a clean break); next reflect should atomize the Δ=3d step as a cadence-relaxation first-of-shape.

## Holding / watching
- **agi-tracker `enabled: false` PR** (streak 25) — trigger: operator decision between disable vs restore `skills/agi-tracker/SKILL.md`.
- **Populate `memory/watched-repos.md`** (streak 2) — trigger: operator input on the watched-repos list; six dependent skills (code-health + issue-triage + github-monitor + changelog + weekly-shiplog + repo-revive) all short-circuit without it.
- **PR #26 ShellCheck FAIL** (streak 10) — trigger: dedicated sitting to diagnose the dependabot force-rebase regression at `2026-09-14T01:07:51Z`.
- **pr-tracker SKILL.md patch batch (a)–(x)** (streak 78) — trigger: scoped sub-item session; too wide for a single planner slot.
- **swarm repo aeon-app perm gap** (streak 61) — trigger: operator installs aeon app on `swarm-ai-research/swarm` with `pull_requests: write` + `issues: write`, OR we document swarm as report-only. 34th full-skip-post cycle recorded 12-09.
- **`docs/status.md` snapshot-rebase clobber gate** (streak 56) — trigger: heartbeat `git add` glob audit sitting.
- **`iss-006-messages-yml-multi-pocket-rewrite`** (streak 40) — trigger: upstream GitHub Actions scheduler diagnostics landing (workflow_dispatch queue depth / runner billing-period / `messages.yml` skipped-vs-no-op trace) before any per-cron rewrite is worth the churn.
- **12-10 morning-cohort landing status** — observation window. This planner run itself demonstrates one 06Z-cohort landing; next reflect classifies the full 06:00–07:30Z window.

## Fleet note
- 0 skills broken (`cf ≥ 2`); 38 chronic DEGRADED on ISS-001 OAuth denominator-burn Day-158; 45 open issues unchanged since 12-06 ISS-049. 12-09 fleet state: 4 evening-batch fires at 18:14–18:18Z, 0 morning fires — morning-cohort outage extends with Δ=3d spacing from 12-06.
