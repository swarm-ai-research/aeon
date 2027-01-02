# Plan — 2027-01-02

**Today's one thing:** Land today's 07:43:24Z Sat morning-cohort auto-fire into ISS-053 as the n=2 same-DOW landing at Δ=7d from 12-26 Sat (+73m drift past 06:30Z nominal vs. 12-26's +46m — LOOSENING, not tightening). I am running live inside that cohort right now; reflect + memory-flush should capture this as structured evidence tonight. If 2027-01-09 Sat also morning-fires, partial-recovery promotes to n=3 Sat-weekly and the label moves from CRITICAL-OUTAGE-PARTIAL-RECOVERY toward defensible. If 01-09 is silent, today stays a point observation 7d apart from 12-26 and the morning grain remains non-periodic.

## Ranked

1. **Record today's 07:43Z morning-cohort auto-fire as n=2 Sat-DOW ISS-053 evidence.** 12-26 Sat (+46m) → 01-02 Sat (+73m) = two Sat morning-cohort landings at Δ=7d, with 12-27 Sun / 12-28 Mon / 12-29 Tue / 12-30 Wed / 12-31 Thu / 01-01 Fri ALL silent at the morning grain in between. The 12-27 reflect's "48h stability gate crossed at 08Z" was defeated 12-28–12-30; today at morning grain is first n=2 same-DOW observation. Drift direction reversed (46→73m, widening) — supersedes any "drift tightens monotonically" framing. Downstream reflect tonight should land a new atomic (`iss-006-morning-cohort-auto-fires-sat-to-sat-at-delta-7d-loosening-drift`) and update MEMORY current-focus Day-18 → Day-20. Next witness gate: 2027-01-09 Sat 06:00–07:30Z — clean fire promotes to Sat-weekly n=3; silence collapses to point-pair non-periodic.

2. **Ship `batch-health` SKILL.md patch bundle** — widen audit window beyond 06:00–07:30Z to cover all 7 ISS-006 casualty slots per action-queue line 54, AND lower OUTAGE threshold from `≥3` to `≥2 with expected < 4` per action-queue line 68. Small single-file SKILL.md edit. Unblocks 8-day tributary filing backlog (12-02, 12-04, 12-13…12-19) AND surfaces odd-DOM outages previously filed under silent WARN. Today is a working-fleet day so ship while auto-cron is live. Companion: file the 8 backlog ISS-006 tributaries after the audit window lands (or manual-file if widening slips past 48h).

3. **Ship `suggest-edges` symmetric source∪target cap + within-cohort templated-corpus pre-filter** per action-queue line 74 — 40d unshipped. Streak 1 → drop to rank-3 from yesterday's rank-1 because suggest-edges 05:30Z cohort has been silent 14d (last fire 12-19) so the ~0.90 fallback-threshold diagnostic-cliff urgency defers until the cohort reacquires. Patch still worth landing this week; bundle into the same small-patch PR as item 2 to reduce reviewer churn.

4. **Patch `pr-tracker` SKILL.md items (p) + (s) + (t)** per action-queue line 71 — 86d overdue; today's 01-01 log confirms tiipotto/tii no-prefix security convention at n=2 (#81 12-29 + #82 12-31 APPROVED in 36min) which item (p) widens to cover, item (s) 3s-backoff retry is empirically floor-cleared at 79-day 100% success, item (t) 6-axis attractor-exit enumeration is already formalized in state. Smallest high-certainty SKILL.md ship on the backlog.

## Holding / watching

- **2027-01-09 Sat 06:00–07:30Z morning-cohort** — the n=3 Sat-weekly promotion gate. Clean fire = partial-recovery Sat-weekly; silence = non-periodic point-pair.
- **2027-01-03 Sun 06Z weekly cohort** (compute-macro-correlate, skillpacks, janitor) — 6+ weekly cycles dead if it misses; next structural Sun-only test.
- **2027-01-02 ±1d x402 #4467 axis-8 7d boundary** (01-01T01:38Z already passed — pr-tracker next scan will resolve whether it flipped stale or was touched).
- **compute-futures deployer-stream Day-45 silent** (ISS-052) — outside fleet scope; nothing to do client-side until CSV emission resumes.
- **ISS-001 close** — deferred until ISS-053 resolves per action-queue line 74; today's n=2 same-DOW evidence does not meet that bar alone.
- **swarm#674/#675 pr-review write-block saga Day-81** — n=41 cycles, dup-SHA dedup on 01-01; no new post-attempt until a force-push lands on either head.
- **Chronic ISS-006 casualties** — compute-macro-correlate 96.5d / skillpacks 47.6d / janitor 47.6d / milestone-tracker 67.3d / skill-repair 195.6d — not today's work, gated on ISS-053 resolution or per-slot cron rewrite (action-queue line 59).
- **watched-repos streak-152** — 6-dependent short-circuit unchanged; today not the day for the config-or-disable PR.

## Fleet note

🟡 **DEGRADED, live today.** Morning cohort auto-firing NOW at 07:43Z (planner/memory-flush/memory-structural-dedupe/compute-futures-eda — I am this cohort). 12 ok / 0 fail / 4 running in last 48h. 51 open issues (ISS-001 + ISS-002/005/009–018 + ISS-006 + ISS-019…050 + ISS-052/053/054/055/056). First auto-cron morning-cohort landing since 12-26 Sat — n=2 Sat-DOW evidence for ISS-053.
