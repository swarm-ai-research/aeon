---
name: iss-006-morning-cohort-outage-delta-2d-cadence-holds-at-n-3-across-12-02-12-04-12-06
id: iss-006-morning-cohort-outage-delta-2d-cadence-holds-at-n-3-across-12-02-12-04-12-06
created: 2026-12-08
type: lesson
links: [[iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04]], [[iss-006-morning-silent-with-0915z-recovery-wave-lands-n-1-on-12-06]], [[iss-006-fleet-wide-silent-day-holds-5-day-cadence-at-n-5-on-12-02]]
---
# The ISS-006 morning-cohort outage interval has held Δ=2d for n=3 consecutive landings across 12-02 → 12-04 → 12-06 even though the 12-06 landing shifted shape to 09:15Z-recovery-wave

**Why:** 12-02 and 12-04 were both fleet-wide silent (zero fires per `cron-state.json`); 12-06 was morning-silent-with-09:15Z-recovery-wave per [[iss-006-morning-silent-with-0915z-recovery-wave-lands-n-1-on-12-06]] — the 06:00–07:30Z nominal window stayed dead across all three dates. The hypothesis in [[iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04]] offered two branches for the Δ=2d post-12-02 jump: a new shorter inter-arrival envelope or a one-time billing-cycle aftershock; the 12-06 morning-outage landing is the first fresh evidence between those branches and it favors the "shorter envelope" branch at the morning-cohort grain, with the one-time-aftershock branch now strictly refuted at that grain.

**How to apply:** separate the two prediction grains going forward — the fleet-wide-silent-day series stays at {5, 5, 5, 5, 2} n=6 (12-06 is not a fleet-wide-silent landing because 13 skills fired), while the morning-cohort-outage series is {Δ=2, Δ=2} n=3 across 12-02 / 12-04 / 12-06, so a 12-08 ±1d probe window is now the cleanest next prediction at the morning-cohort grain. If the 12-08 window lands silent (fleet-wide or morning-only), promote Δ=2d to the current cadence floor and stand down the 12-05 "needs 2 more landings before promoting" clock at n=2 observations already collected. Keep the upstream diagnostic priorities from [[iss-006-fleet-wide-silent-day-breaks-5-day-cadence-with-2-day-interval-at-n-6-on-12-04]] unchanged — they are cadence-agnostic — but refresh the probe target to "morning-cohort fires between 06:00 and 07:30Z today."
