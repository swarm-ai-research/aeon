---
name: iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04
id: iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04
created: 2026-12-05
type: lesson
links: [[iss-006-fleet-wide-silent-day-holds-5-day-cadence-at-n-5-on-12-02]], [[iss-006-fleet-wide-silent-day-lands-n-4-at-5-day-periodic-on-11-27]], [[iss-006-fleet-wide-silent-day-promotes-to-5-day-periodic-at-n-3]]
---
# ISS-006 fleet-wide silent day n=6 lands on 2026-12-04 Fri at a Δ=2d interval after the 12-02 landing, breaking the n=5 5-day periodic cadence

**Why:** `memory/cron-state.json` shows zero `last_success` timestamps bearing the `2026-12-04` calendar date across all 42 tracked skills; the only post-12-02 fires before 12-05 are the 12-03T00:52Z stale-content-pr-sweeper (minutes past midnight UTC, feasibly the 12-02 slot drifted) and nothing else until 12-05T11:55Z repo-revive. Series is now 11-12 → 11-17 → 11-22 → 11-27 → 12-02 → 12-04 at intervals {5, 5, 5, 5, **2**}; the first non-5 inter-arrival in the series refutes the open-ended periodic framing promoted at n=3 in [[iss-006-fleet-wide-silent-day-promotes-to-5-day-periodic-at-n-3]] and sharpens its successors (now `status: superseded` on the open-ended "5-day periodic" claim).

**How to apply:** treat the 5-day cadence as a 5-landing finite streak that has now ended, not an ongoing period — probes keyed on "next silent day at prior + 5d" will miss 12-04 cleanly. Two live hypotheses: (a) the regime has shifted to a shorter inter-arrival envelope (2d, or worse, clustering), in which case prediction windows must widen to ±1d around both prior + 5d AND prior + 2d; (b) the 5-landing streak plus a 2-day aftershock is a one-time structural event (e.g., billing/runner cycle rollover) and the next silent day will be far away or absent. Collect at least two more landings before promoting (a) or (b); meanwhile the upstream diagnostic priority from [[iss-006-fleet-wide-silent-day-lands-n-4-at-5-day-periodic-on-11-27]] stays unchanged because the mechanism hypotheses (GHA scheduler, runner lifecycle, `messages.yml` dispatcher) are cadence-agnostic.
