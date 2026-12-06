# Skill Evals — 2026-12-06

**Verdict:** SKILL_EVALS_OK
**Coverage:** 14/49 (28%) ↔ unchanged vs prior (2026-09-13)
**Diff:** 0 new fail · 0 fixed · 13 still failing · 1 stable · 1 new stale (cost-report PASS→STALE)

> No new regressions since the 09-13 BOOTSTRAP run. All 13 previously-tracked failures carry forward. `cost-report` crossed the 2× staleness threshold (27 days since last article; weekly Mon-07Z slot dead under ISS-006). Heartbeat continues to miss its keyword in the shared daily log — the daily log file itself is fresh but written entirely by other skills since heartbeat last ran (11-29).

## Action Queue

1. Investigate heartbeat — missing_pattern:heartbeat\|Heartbeat\|HEARTBEAT (ISS-027, day 84 open; last heartbeat run 2026-11-29)
2. Dispatch cost-report — STALE 27 days (last output 2026-11-09; Mon-07Z dead slot per ISS-006)
3. Add evals.json entry for batch-health — pattern: `memory/logs/*.md`
4. Add evals.json entry for code-health — pattern: `articles/code-health-*.md`
5. Add evals.json entry for compute-pulse — pattern: `memory/logs/*.md`
6. Add evals.json entry for reflect — pattern: `memory/topics/*.md`
7. Add evals.json entry for pr-tracker — pattern: `memory/logs/*.md`
8. +28 more uncovered enabled — see Coverage Gaps

## Still Failing

| Skill | Status | Root cause | Issue | Failing since |
|-------|--------|------------|-------|---------------|
| heartbeat | FAIL | missing_pattern:heartbeat\|Heartbeat\|HEARTBEAT | ISS-027 | 2026-09-13 |
| changelog | NO_OUTPUT | no_file_match | ISS-002 | 2026-06-20 |
| swarm-safety-eval | NO_OUTPUT | no_file_match | ISS-005 | 2026-06-20 |
| repo-pulse | NO_OUTPUT | no_file_match | ISS-009 | 2026-07-12 |
| push-recap | NO_OUTPUT | no_file_match | ISS-010 | 2026-07-12 |
| fork-fleet | NO_OUTPUT | no_file_match | ISS-011 | 2026-07-12 |
| repo-article | NO_OUTPUT | no_file_match | ISS-012 | 2026-07-12 |
| repo-actions | NO_OUTPUT | no_file_match | ISS-013 | 2026-07-12 |
| deep-research | NO_OUTPUT | no_file_match | ISS-014 | 2026-07-12 |
| hn-digest | NO_OUTPUT | no_file_match | ISS-015 | 2026-07-12 |
| rss-digest | NO_OUTPUT | no_file_match | ISS-016 | 2026-07-12 |
| polymarket | NO_OUTPUT | no_file_match | ISS-017 | 2026-07-12 |
| token-alert | NO_OUTPUT | no_file_match | ISS-018 | 2026-07-12 |

## Full Results

| Skill | Status | Diff | Root cause | Quality | Words | Last output |
|-------|--------|------|------------|---------|-------|-------------|
| heartbeat | FAIL | STILL_FAIL | missing_pattern:heartbeat\|Heartbeat\|HEARTBEAT | unknown | 2030 | memory/logs/2026-12-05.md |
| repo-pulse | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| changelog | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| push-recap | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| fork-fleet | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| cost-report | STALE | PASS→STALE | stale_file (27d, weekly Mon cadence, ISS-006 dead slot) | unknown | 303 | articles/cost-report-2026-11-09.md |
| repo-article | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| repo-actions | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| deep-research | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| hn-digest | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| rss-digest | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| polymarket | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| token-alert | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |
| skill-health | PASS | STABLE | — | unknown | 558 | memory/skill-health/last-report.json |
| swarm-safety-eval | NO_OUTPUT | STILL_FAIL | no_file_match | — | — | — |

## Coverage Gaps (enabled in aeon.yml, missing from evals.json)

First 10 of 35 uncovered enabled skills:

- batch-health — inferred pattern: `memory/logs/*.md`
- code-health — inferred pattern: `articles/code-health-*.md`
- compute-futures-eda — inferred pattern: `memory/logs/*.md`
- compute-macro-correlate — inferred pattern: `memory/topics/compute-futures-macro-correlations.md`
- compute-pulse — inferred pattern: `memory/logs/*.md`
- config-validator — inferred pattern: `memory/logs/*.md`
- fleet-control — inferred pattern: `articles/fleet-status--*.md`
- github-monitor — inferred pattern: `memory/logs/*.md`
- gitlawb-fleet-metrics — inferred pattern: `memory/logs/*.md`
- goal-tracker — inferred pattern: `memory/logs/*.md`

+25 more (reflect, skill-freshness, vuln-scanner, surplus-pulse, self-review, skill-analytics, skill-update-check, workflow-security-audit, weekly-shiplog, notegraph, planner, pr-tracker, pr-triage, repo-revive, issue-triage, janitor, memory-flush, memory-structural-dedupe, milestone-tracker, skill-graph, skill-repair, skillpacks, stale-content-pr-sweeper, suggest-edges, agi-tracker).

## Sources

- evals.json=ok · cron-state=ok · skill-health=ok · eval-audit=ok · prior-article=ok (2026-09-13)
