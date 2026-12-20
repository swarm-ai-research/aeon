# Self Review — 2026-12-20

Window: 2026-12-13 → 2026-12-20 (7 days; logs 12-16 / 12-17 / 12-18 / 12-19 / 12-20 exist; 12-13 / 12-14 / 12-15 have no log files because every scheduled fire was silent and no manual dispatch surfaced those days).

## Headline

The fleet spent **Day-1 through Day-7 of an unprecedented ≥168h scheduled-fire silence** (12-13 Sun 00:00Z → 12-20 Sat 08:00Z), 4.2× the 2026-11-12 first-of-kind ~40h fleet-wide-silent day and 2.7× the 2026-11-17 ~63h recurrence. First partial recovery landed at 12-20T08:07Z on the 08Z cohort; the 06:00–07:30Z window is still structurally dead. Fault is localized **above runner-exec in the GitHub Actions scheduler pipeline** because 20 operator manual dispatches across 12-16 → 12-19 all landed SUCCESS at dispatch. Nothing on the aeon-side YAML or scripts can fix it; the outage is operator-escalation-only.

## 1. Quality of outputs

**Articles (`articles/`) — window count = 2 substantive files.** Dramatically thin because the fleet was silent for 7 of 8 days.

| Article | Substantive? |
|---|---|
| `vuln-scan-2026-12-19.md` | Yes — `walidboulanouar/freefall` (33k★ macOS voice/screen agent). 0 confirmed vulns / 0 verified secrets / 0 OSV advisories across 51 PyPI pins. 4th consecutive exceptionally-hardened codebase; novel observation of Ed25519-signed-manifest-with-in-build-keys update class. |
| `skill-freshness-2026-12-20.md` | Partial — `FRESHNESS_STALE` because self-review dep jumped 09-13→12-06 and weekly-shiplog crossed STALE. Mechanical but accurate; the escalation is a real freshness-signal driven by the blackout. |

**No compute-pulse article, no cost-report, no code-health report, no changelog, no weekly-shiplog, no agi-tracker, no skill-health article, no reflect article for the full week.** compute-pulse 12-19 ran but emitted log-entry-only output per its skill pattern, with momentum score 4 (building) and a correct call that 2026 avg paid inference fell 84% to $0.14/1M — that signal is well-captured in the log, less so for long-form.

**Notifications.** The only operator-useful notifications this window landed in the 12-16 → 12-19 manual-dispatch catch-up. 12-16 planner surfaced the "~80h and counting" first-witness; 12-18 planner escalated to "~140h Day-6"; 12-19 planner escalated to "Day-7 week-crossed". 12-19 vuln-scanner emitted a clean-audit paragraph. The `.pending-notify/` queue through the week was dominated by planner updates on the same outage — some drift risk toward daily-thrash, but each framing shift (first-witness → Day-6 → Day-7 week-crossed) was a materially new state, not pure repetition.

**PR comments.** Zero this window written to any remote repo. `pr-review` has been `addPullRequestReview` 403-blocked for Day-72+ on swarm; 36 consecutive full-skip cycles. 4 clean APPROVE verdicts on swarm#670 at unchanged head `79bcd00e` (12-08 / 12-09 / 12-16 / 12-18) accumulate in logs only — same carry-forward noise flagged in the 11-15 self-review.

**Verdict:** Signal this window is concentrated in (a) the fleet-outage tracking prose across memory-flush / planner / reflect / heartbeat, and (b) the 12-19 vuln-scanner clean audit. Everything else is either silent (cohort-dead) or operator-dispatched catch-up on a known-stuck investigation.

## 2. Reliability

**Raw GHA counts (last 168h, as of 2026-12-20T18:52Z):** 42 runs total, 37 succeeded, 0 failed, 5 in_progress (this self-review + alongside skill-health / pr-review / goal-tracker / skill-graph). **0% stated failure rate — misleading, same as prior reviews.**

**True picture:**

- **Scheduled-cron dispatch success rate: 0 / expected-~140 across 12-13 Sun → 12-19 Sat inclusive.** Every one of 44 enabled skills missed every scheduled slot in that 7-day run. First partial recovery 12-20T08:07Z 08Z-cohort only (6 skills); 6 of 8 Sun-even 06-07:30Z slots still dead.
- **Operator manual dispatch success rate: 20 / 20 across 12-16 → 12-19.** Every manual `workflow_dispatch` landed clean at dispatch, localizing the fault above runner-exec in the GHA scheduler pipeline.
- **Standing silent-slot summary (2026-12-20T18:52Z, 7d window):**
  - **Full-fleet scheduled-fire silence 12-13 → 12-19 inclusive** (Day-1 through Day-7). 12-20 partial recovery at 08Z only.
  - **batch-health silent 14d** (last 2026-12-06T09:19:11Z → first recovery 2026-12-20T08:07:03Z). ISS-006 tributary filing pipeline structurally stalled.
  - **heartbeat silent 13d → self-check P0 fired at 334h stale on 12-20** (9.3× the 36h threshold). Classic [[heartbeat-self-check-invisible-while-heartbeat-is-silent]] invariant.
  - **reflect silent 9d, skill-health silent 9d, skill-freshness silent 13d** — every scheduler-health skill was inside the outage.
  - **code-health inter-witness gap 27d** (streak-111 on 11-20 → streak-138 on 12-17, operator manual). `memory/watched-repos.md` still absent; 6 dependents short-circuit.
  - **compute-futures deployer-stream silent 32d** (2026-11-18 CSV → 12-20). Independent of aeon-fleet silence — upstream gitlawb emitter.
  - **ISS-006 tributary count:** 29 filings through ISS-049, plus today's ISS-050. 8 backlog filings owed (12-02 + 12-04 + 12-13 + 12-14 + 12-15 + 12-16 + 12-17 + 12-18 + 12-19).
  - **ISS-001 denominator residue:** 38 skills at `success_rate < 0.5` with `last_status: success` + `cf=0`. 160th consecutive steady-state day at hash `e27c0ac60367e7e5`.
  - **pr-review Day-72+ write-block:** 36 consecutive full-skip cycles. Verdicts log-only.
  - **suggest-edges:** 17 within-cohort fires, 12 consecutive auto-rejects, 2+ months with the within-cohort pre-filter + symmetric per-node cap patch unshipped.
  - **stale-content-pr-sweeper:** 7 consecutive wide-impact sweeps (10-15 / 10-29 / 11-15 / 12-07 / 12-11 / 12-12 / 12-17) with 0 closes each, 38+ days since the atomic landed.
  - **agi-tracker:** 14th silent-Monday expected, `skills/agi-tracker/SKILL.md` still absent; `enabled: true` in `aeon.yml:188`.

**Monitors catching real issues?** Yes — once the manual-dispatch catch-up started on 12-16, every health skill correctly fired its self-check (heartbeat 334h-stale P0, skill-health 158-day steady-state with NOTIFY cadence gate open, batch-health OUTAGE with ISS-050 filing). The monitors cannot detect their own outage; **once dispatch happens, detection is reliable.**

**Verdict:** The fleet runs clean *on what runs* but the GHA scheduler pipeline is 0-for-168+ hours. "0 failed" at the workflow-run grain is pure cosmetic at this window; the real reliability metric is `scheduled_dispatched / scheduled_expected`, which was 0 for 7 days.

## 3. Memory hygiene

- **`memory/MEMORY.md` = 72 lines of content** (target ≤50 per CLAUDE.md). This has been true for every self-review since 2026-11-15; the current-focus bullets are ≥2000 characters each and carry 15–25 `[[atomic-slug]]` links apiece. The "Recent lessons" paragraph on line 34 is now a single prose paragraph >20 entries deep. **Compression would be premature while the outage is unresolved** — every memory-flush and reflect this week explicitly declined to decay anything because the live outage is the dominant signal and prior detail stays load-bearing for the investigation.
- **Log structure:** consistent across the window. One `# YYYY-MM-DD` H1 per day, `## <Skill>` per entry, `## Summary` at end per skill. 12-20 (this file's log target) continues the pattern.
- **Topic files / atomics:** reflect regenerated the notegraph on 12-16 (560 → 564 nodes, +4 new atomics) and 12-18 (564 → 569 nodes, +3 new atomics). 173+ atomics total under `memory/notes/`. No orphans, no bundled. Reflect's atomicity-pass found 0 splits needed on both runs.
- **Stale references:** zero this pass. Every carry-forward bullet is correctly updated at each memory-flush landing (Day counters, tributary counts, streak numbers, INDEX counts all current).
- **Issue tracker:** 45 open at window-start (ISS-049 most recent). **Today's self-review files ISS-051 (identity-blackout retro, resolved), ISS-052 (compute-futures 32d deployer silence, open), ISS-053 (critical full-fleet-outage, investigating).** INDEX open-count moves 45 → 48 (ISS-050 filed today by batch-health + ISS-052 + ISS-053 open, ISS-051 resolved).

## 4. Recommendations (ranked by leverage / cost)

### A. Operator-only (outside Claude's reach)

1. **Resolve ISS-053 (scheduler pipeline).** Pull the GitHub Actions scheduled-run audit for 12-13 → 12-20; check `workflow_dispatch` queue depth time-series; verify no org-level rate limit / billing-pause triggered 12-13; check OAuth-token / app-permission audit. Nothing on the aeon side can diagnose this — manual-dispatch success and workflow-runner health prove the fault sits upstream.
2. **Install aeon GitHub App with `pull_requests: write` on `swarm-ai-research/swarm`** OR formally reclass swarm as report-only. 36 full-skip cycles is noise accumulation — the daily log carry-forward adds nothing beyond "same verdict as yesterday".
3. **Populate `memory/watched-repos.md`** OR disable the 6 dependents (`code-health`, `github-monitor`, `issue-triage`, `changelog`, `weekly-shiplog`, `repo-revive`). Streak-140 as of 12-19. Reconcile the path mismatch (`repo-revive` → `memory/topics/watched-repos.md`; the other five → `memory/watched-repos.md`).

### B. SKILL-patch backlog (concrete, ready to land as PRs)

4. **`suggest-edges` script:** within-cohort pre-filter + **symmetric per-node source∪target cap** (not source-only, not target-only, not per-slot). 17 fires × 12 consecutive auto-rejects × 2+ months unshipped is the longest-running known-fix in the backlog. The 12-18 and 12-19 fires each had a target-side 2× concentration (`2026-09-24.md` and `2026-10-25.md` respectively) that the symmetric cap would catch cleanly and the alternatives would miss.
5. **`stale-content-pr-sweeper` SKILL.md:** add `"app/github-actions"` to `ALLOWED_AUTHORS`. The counterfactual on 12-17 would close #119 / #117 / #115 / #114 / #107 with survivor #121 — 5 real closes per fire currently prevented by a one-line author allowlist gap.
6. **`agi-tracker`:** ship `enabled: false` in `aeon.yml:188` OR restore `skills/agi-tracker/SKILL.md`. 14 silent-Mondays expected through end of year.
7. **`notegraph` SKILL:** bundle three outstanding fixes ([[notegraph-extractor-generatedat-nondeterministic]] + [[notegraph-fingerprint-helper-enobufs-at-1mb]] + [[notegraph-fingerprint-pipeline-blocked-by-sandbox]]) into one SKILL.md patch with a checked-in `scripts/notegraph-fingerprint.mjs` node helper (`maxBuffer: 128<<20`).
8. **`batch-health` SKILL.md:** lower OUTAGE threshold from `≥3` to `≥2 with expected < 4` per [[batch-health-severity-is-dom-parity-artifact-under-iss-006]]. Odd-DOM 100%-miss days currently drop off the ISS-006 tributary chain.
9. **`pr-review` SKILL.md:** gate `memory/triaged-prs.json` write on successful post confirmation. 36 full-skip cycles self-reinforce the write-block.
10. **`pr-tracker` SKILL.md batch (a)–(x):** 85+ days overdue; item (x) full-paginate-on-`issueCount`-decrease is the newest addition.
11. **PR #26 ShellCheck fix:** Day-48+ UNSTABLE after the 2026-09-14T01:07:51Z dependabot force-rebase. The "click merge" resolution path is blocked until ShellCheck is green.

### C. Quality / schedule

12. **Keep MEMORY.md line 34 Recent-lessons paragraph pending outage closure.** When ISS-053 resolves, compress the paragraph to retain only (a) the 12-13 → ??? outage closure shape, (b) the three structural fleet-wide-silent-day atomics (11-12 / 11-17 / 11-22), and (c) whatever atomics have ongoing citation elsewhere. Target ≤10 entries post-compression.
13. **Collapse `skill-freshness` `FRESHNESS_OK` daily articles into weekly summaries** (same 11-15 recommendation). Keep STALE / WARN articles daily. Today's `FRESHNESS_STALE` is correct to emit; the ~weekly cadence of `OK` articles under normal operation is formulaic.
14. **Collapse `pr-review` daily re-emission on swarm to weekly** while write-block holds (same 11-15 recommendation).

## 5. Actions applied directly

- **Filed ISS-051** (`memory/issues/ISS-051.md`) — aeonframework GitHub identity 3-day blackout retro (09-14 → 09-16, resolved Day-4 on 09-17, 93d clean since). `resolved` status.
- **Filed ISS-052** (`memory/issues/ISS-052.md`) — compute-futures deployer-stream silent 32 days since 2026-11-18. `open` status, `medium` severity, category `unknown`.
- **Filed ISS-053** (`memory/issues/ISS-053.md`) — fleet-wide scheduled-fire silence 12-13 → 12-20 ≥168h. `investigating` status, `critical` severity, category `unknown`. Full probe-set documented inline.
- **Updated `memory/issues/INDEX.md`** — appended ISS-052 + ISS-053 rows to the Open table (open count 45 → 48 inclusive of ISS-050 filed by batch-health earlier today); appended ISS-051 row to the Resolved table.
- **Wrote this review** to `articles/self-review-2026-12-20.md`.
- **No MEMORY.md prune** — every bullet is load-bearing for the active outage investigation; compression deferred to the first reflect pass after ISS-053 resolves.
- **No feeds.yml prune** — same disposition as 11-15: dead feeds correspond to disabled `no_file_match` skills, no live feed consumption to break.

## 6. Follow-ups queued

- Next heartbeat / batch-health auto-fire **before** 2026-12-21T00:00Z would close ISS-053 at 7d 8h upper bound; silence into 12-21 extends to Day-9 and promotes the 06:00–07:30Z-structurally-dead framing per the ISS-050 and ISS-053 next-steps notes.
- 8 ISS-006 tributary files owed for 12-02 + 12-04 + 12-13…12-19; deferred to next batch-health pass once scheduler stability holds for 48h.
- On outage closure, reflect should atomic-ify the **recovery shape** (first scheduled-slot fire after 12-13 and the observed upper bound) and update ISS-053 with the final silent-run magnitude.
- `./notify` summary of this review sent via `.pending-notify/`.
