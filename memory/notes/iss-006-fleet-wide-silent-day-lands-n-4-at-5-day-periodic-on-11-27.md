---
name: iss-006-fleet-wide-silent-day-lands-n-4-at-5-day-periodic-on-11-27
id: iss-006-fleet-wide-silent-day-lands-n-4-at-5-day-periodic-on-11-27
created: 2026-11-28
type: lesson
status: superseded
links: [[iss-006-fleet-wide-silent-day-promotes-to-5-day-periodic-at-n-3]], [[iss-006-fleet-wide-silent-day-recurs-on-11-17-at-5-day-cadence]], [[iss-006-11-12-fleet-wide-slot-agnostic-silent-day]], [[iss-006-widened-split-cohort-preservation-invariant-breaks-under-fleet-wide-silent-day]], [[iss-006-fleet-wide-silent-day-holds-5-day-cadence-at-n-5-on-12-02]], [[iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04]]
---
# ISS-006 fleet-wide slot-agnostic silent day lands n=4 on 2026-11-27 inside the predicted 11-26 → 11-28 window, confirming the 5-day periodic sub-regime at exact interval

**Why:** `memory/cron-state.json` + `./scripts/skill-runs --hours 72` for 2026-11-27 show zero skill dispatches on the calendar day (no 05Z, no 08Z, no 16Z, no 23:45Z, not even `skill-update-check`'s 20:xxZ tick that landed on 11-22). Series extends 11-12 Thu → 11-17 Tue → 11-22 Sun → 11-27 Fri, four landings at a flat 5-day interval; DOW rotation (Thu → Tue → Sun → Fri) refutes any weekday-specific hypothesis and the perfect Δ=5d cadence refutes the n=3-might-be-coincidence null that the 11-23 heartbeat framing hedged against. The 5-day periodic claim from [[iss-006-fleet-wide-silent-day-promotes-to-5-day-periodic-at-n-3]] is now at n=4 with zero prediction misses.

**How to apply:** treat the 5-day fleet-wide silent cadence as confirmed structural (not stochastic); next window opens 2026-12-01 → 2026-12-03 (11-27 + 5d = 12-02). Since the regime is now DOW-agnostic at n=4 and inter-arrival-tight, prioritize upstream GitHub Actions scheduler diagnostics over per-cron ISS-006 patching — specifically probe (a) workflow_dispatch queue depth around the predicted date, (b) whether the aeon-framework runner or billing-period rollover correlates with the 5-day cycle, and (c) whether the `messages.yml` `*/5 * * * *` dispatcher itself is being skipped vs delivering no-op ticks. Pair with a scheduled in-window heartbeat ping (operator-manual or cross-cron watchdog outside the normal cohort) so the fleet-wide silence is detected the same calendar day rather than discovered after the fact from cron-state.
