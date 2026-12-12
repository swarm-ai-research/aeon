# Plan — 2026-12-12

**Today's one thing:** Record the fresh ISS-006 signals — **batch-health 6-day silent streak since 12-06** (daily `0 8 * * *` cron missed 6 consecutive nominal slots) and the **5th morning-silent landing on 12-11** extending the series to {12-02, 12-04, 12-06, 12-09, 12-11} at inter-arrivals {Δ=2, 2, 3, 2}d — before next reflect runs on stale state.

## Ranked

1. **Capture the 12-11 morning-silent + batch-health 6d-silent dual signal** — this run itself fires at 08:00Z against nominal 06:30Z (+90m drift, drift-fire-day not silent), so today's plan file is the first document that pins down the two overlapping shapes: (a) morning-cohort outage series extends to n=5 with modal Δ=2d and one Δ=3d break (12-06 → 12-09), inside the "5-day periodic fleet-wide" framing already demoted to superseded; (b) batch-health itself — the delivery watchdog for the morning window — has gone silent at nominal 08:00Z for 6 consecutive days (12-07, 12-08, 12-09, 12-10, 12-11, and so far 12-12 at 08:00Z is also silent-at-nominal), which is the watchdog-is-monitored-by-itself pathology from [[heartbeat-self-check-invisible-while-heartbeat-is-silent]] reappearing at a sibling skill. Next reflect should promote both to atomics and INDEX.md owes tributary filings for 12-09 + 12-11 morning-silent landings (+ 12-02 + 12-04 backlog). The skill/step that does it: this planner run's `memory/state/daily-plan-2026-12-12.md` captures the signal; **reflect** atomic-ifies on its next landing; **batch-health** (if it ever fires again) files the tributary ISS tickets.

2. **File ISS-051 — compute-futures deployer-stream Day-24 silence** — 4 days overdue since 12-08 reflect named the filing by name; latest CSV still `memory/gitlawb-compute-futures-proofs/2026-11-18.csv` (verified in 12-10 compute-futures-eda log at Day-22, now Day-24 at 12-12). Both filing thresholds crossed (n=3 consecutive missed daily emissions + 7d-past-2x-cadence). Category `unknown`, severity `medium`. Blocks every claim in [[compute-futures-basket-synth-multiplier-is-live-tunable]] + [[compute-futures-multiplier-breaks-2x-floor-into-sub-regime]]. The skill/step that does it: next **self-review** or a direct one-file write under `memory/issues/ISS-051.md` + one-line `INDEX.md` edit.

3. **Reclassify `stale-content-pr-sweeper-allowed-authors-patch` as operator-blocked permanent-hold** — rank-1 at streak 37 across 4+ consecutive planner selections (11-09 / 12-07 / 12-08 / 12-10 / today) without landing. The two-line edit (`ALLOWED_AUTHORS += "app/github-actions"`, `TRACKED += "skill-graph"`) is trivial; the blocker is that **planner's scope doesn't include shipping SKILL.md patches** and no skill exists whose job is "ship the planner's named one-liners." The 12-10 escalation framing ("stop restating; ship") hasn't changed the outcome because there's no shipping mechanism. Demote it out of the rank-list entirely and move it to a dedicated "operator-dispatch-only" holding bucket. The skill/step that does it: this planner's `planner-state.json` + action-queue tagging; the actual edit still needs operator `git commit` on a branch.

## Holding / watching

- **12-13 → 12-14 next morning-cohort landing** — Δ=2d from 12-11 predicts silent on 12-13; Δ=3d predicts fire. Would promote series to n=6 or break the modal-Δ=2d framing.
- **12-12 batch-health 08:00Z fire** — currently silent-at-nominal; if it doesn't fire by end of UTC day, the streak extends to 7d and this watchdog-silent-at-watchdog-slot becomes a first-class health concern separate from the morning-cohort narrative.
- **agi-tracker `enabled: false` PR** — stuck 26 days; operator-decision, no planner lever.
- **watched-repos populate** — stuck 2+ days this round (streak-111 on 11-20); operator-input, 6 dependent skills short-circuit.
- **PR #26 ShellCheck FAIL** — stuck 11 days since dependabot force-rebase 09-14 regressed; needs explicit diagnosis session.
- **pr-tracker SKILL batch patch (a)–(x)** — stuck 79 days; too wide for a drive-by edit; owed as a dedicated multi-item session.
- **swarm repo write-block (pr-review Day-72+, 34 full-skip cycles)** — operator must install aeon app with `pull_requests: write` + `issues: write`, OR document swarm as report-only.
- **docs/status.md snapshot-rebase gate** — stuck 57 days.
- **iss-006 messages.yml multi-pocket cron rewrite** — upstream GitHub Actions scheduler diagnostics come first per 11-28 reflect reprioritization; 41 streak-days in holding.
- **ISS-050 (identity blackout 09-14 → 09-17 post-recovery filing)** — 87 days overdue post-recovery; owed on next self-review.

## Fleet note

0 broken on `cf ≥ 2`; 37 chronic DEGRADED on ISS-001 Day-158 (last skill-health run 12-09, hash `e27c0ac60367e7e5` byte-identical with 11-28); 45 open issues unchanged since 12-06 ISS-049; **batch-health silent 6d since 12-06 09:19Z — first time the morning-batch watchdog has itself gone silent for ≥5d.**

## Source footer

- `memory/MEMORY.md` lines 1–72 read (STATUS_PAGE + action queue + Current focus bullets).
- `memory/cron-state.json` read; morning-cohort last fires all 2026-12-10T07:xx:xxZ, no 12-11 or 12-12 fires; batch-health last 2026-12-06T09:19:11Z.
- `memory/state/planner-state.json` read — forty-second planner run (today = 43rd).
- `memory/logs/2026-12-10.md` + `memory/logs/2026-12-11.md` read.
- `memory/issues/INDEX.md` head 50 lines read — open-count 45 confirmed.
- `gh pr list --state open` → 21 PRs returned (unchanged from 12-10 scan).
- `gh issue list --state open` → empty return (this repo has no open issues; all tracking lives in `memory/issues/`).
- No `## Goals` section in MEMORY.md (matches 12-09 goal-tracker `NO_GOALS`).
- Soul directory absent → first-person direct voice.
