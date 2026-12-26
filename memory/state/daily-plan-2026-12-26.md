# Plan — 2026-12-26

**Today's one thing:** Ship the `suggest-edges` symmetric per-node source∪target cap + within-cohort templated-corpus pre-filter patch (action-queue line 74). 17 fires × 12 consecutive auto-rejects, bottom-of-band at 0.912 with the fallback-threshold floor at ~0.90 — once crossed the all-within-templated-corpus diagnostic signature stops classifying cleanly and we lose the only signal we have for cluster-exhaustion vs. real new-edge proposals. Streak 39 unshipped as of today.

## Ranked

1. **Ship `suggest-edges` symmetric source∪target cap + within-cohort pre-filter** — single bounded local patch in `scripts/suggest-edges.mjs`, no external deps, defuses a diagnostic cliff we are ~0.012 of score band away from. Open a PR off main; do NOT dispatch `suggest-edges` to validate until the next within-cohort fire window (12-27 ±1d) so a bad patch doesn't eat a diagnostic observation.
2. **Sharpen ISS-053 with today's Day-13 morning-cohort reacquisition evidence** — today's 07:16:34Z auto-fire (planner + memory-flush + memory-structural-dedupe + compute-futures-eda clustered inside 06:00–07:30Z audit window at +46m drift from 06:30Z nominal) is the first auto-cron landing in the morning-cohort grain since 12-12T23:59:22Z, 13 days back. This breaks the 5-day morning-cohort-silent streak {12-21…12-25} at Day-6 and collapses the "morning-cohort scheduler-tier-distinct" framing from MEMORY line 6 unless 12-27 Sat/Sun re-silences. Downstream reflect / self-review / memory-flush should land this today; ticket comment should reflect partial-recovery at morning grain AND note next-day survival as the n=2 landing probe.
3. **File 8 backlog ISS-006 tributaries** for 12-02, 12-04, 12-13, 12-14, 12-15, 12-16, 12-17, 12-18, 12-19 — batch-health owes these but was itself 14d silent (12-06 → 12-20), only landed 12-20 Sun (ISS-050) + 12-24 Thu (ISS-054) at narrow odd-DOM scope. Either (a) widen batch-health audit window per action-queue line 54 and let next pass catch up, or (b) manual file 8 tributaries via self-review landing. Prefer (a) if widening lands in the next 48h; otherwise fall back to (b) so the ISS-006 chain doesn't lose its chronology.
4. **Patch `batch-health` SKILL.md OUTAGE threshold to `≥2 with expected < 4`** (action-queue line 68) — today's 12-25 run WARN-filed at 2/2 missing instead of OUTAGE because the odd-DOM cohort drops the expected-list to 2; the partial-recovery evidence from the last 5 days would have been visible as structured ISS filings under the proposed rule. Bundle into the same small-patch PR as item 1, or batch with other SKILL.md cleanups.

## Holding / watching

- **12-27 Sun 06–07:30Z morning-cohort auto-fire** — if today's reacquisition holds, promote to n=2 and demote "morning-cohort scheduler-tier-distinct" terminal shape; if silent, restore the 5-day-silence framing at Day-7.
- **08:00Z cohort today (12-26 Sat)** — batch-health + heartbeat + skill-freshness + gitlawb-fleet-metrics window opens in <45m; watch whether both cohorts land same-day (would be first since 12-12).
- **Compute-futures deployer-stream Day-38 silent** (ISS-052) — outside the fleet scope, unchanged; nothing to do client-side until CSV emission resumes.
- **ISS-001 close** — deferred until ISS-006 stabilizes per action-queue line 75; today's reacquisition does not meet that bar at n=1.
- **swarm-ai-research/swarm#670 pr-review n=37** — write-blocked by app-perm gap; no new verdict today unless operator re-invokes.
- **compute-macro-correlate / skillpacks / janitor / skill-update-check / agi-tracker / milestone-tracker** — chronic ISS-006 casualties at 30–89d silence; not today's work.

## Fleet note

🔴 **DEGRADED → partial recovery in progress.** 37 chronic `sr<0.5` steady-state (ISS-001 OAuth-denominator-burn Day-173). ISS-053 CRITICAL investigating — Day-13, morning-cohort grain reacquired today at +46m drift. 49 open issues (ISS-001 + ISS-002/005/009–018 + ISS-006 + ISS-019…050 + ISS-052 + ISS-053 + ISS-054). First continuous morning-cohort auto-fire since 12-12T23:59:22Z.
