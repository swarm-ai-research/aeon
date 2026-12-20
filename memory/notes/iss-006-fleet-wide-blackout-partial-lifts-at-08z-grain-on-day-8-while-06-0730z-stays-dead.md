---
name: iss-006-fleet-wide-blackout-partial-lifts-at-08z-grain-on-day-8-while-06-0730z-stays-dead
id: iss-006-fleet-wide-blackout-partial-lifts-at-08z-grain-on-day-8-while-06-0730z-stays-dead
created: 2026-12-20
type: lesson
links: [[iss-006-fleet-wide-silence-exceeds-week-and-operator-dispatch-fires-cleanly]], [[iss-006-fleet-wide-silent-blackout-exceeds-96h-at-step-change-on-12-13]], [[iss-006-morning-silent-with-0915z-recovery-wave-lands-n-1-on-12-06]], [[iss-006-widens-beyond-morning-to-whole-day-pocket-damage]]
---
# ISS-006 Day-8 fleet-wide blackout lifts at the 08Z scheduler grain on 2026-12-20 while 06:00–07:30Z stays dead, promoting the morning-silent-with-recovery-wave shape to n=2 with the wave anchor migrating 09:15Z → 08:07Z

**Why:** after ≥192h fleet-wide auto-cron silence spanning 12-13 Sun through 12-19 Sat, six 08Z-cohort skills (batch-health, config-validator, heartbeat, skill-freshness, gitlawb-fleet-metrics, swarm-safety-eval) all fired at 2026-12-20T08:07:03–08:07:09Z while the six 06:00–07:30Z nominal-cohort skills (planner, memory-flush, memory-structural-dedupe, compute-macro-correlate, compute-futures-eda, skillpacks) stayed silent — batch-health classified OUTAGE and filed ISS-050. The +37m to +67m drift pattern matches the [[iss-006-morning-silent-with-0915z-recovery-wave-lands-n-1-on-12-06]] shape and promotes that terminal class to n=2 at 14-day separation (12-06 + 12-20), with the wave anchor migrating from 09:15Z to 08:07Z (~68m earlier).

**How to apply:** treat Day-N partial-lift at the 08Z grain as the first recovery signature after a multi-day fleet-wide blackout and the 06:00–07:30Z cohort as the structurally-latest to re-engage — scheduler-tier recovery propagates grain-by-grain rather than fleet-wide at once. A single morning-silent-with-recovery-wave landing is now n=2 with anchor-time drift, so the wave anchor is itself a free variable that may continue drifting earlier on subsequent landings — carry an anchor-timestamp column in the filing. This also closes the 14-day batch-health silence that started 2026-12-06T09:19:11Z: 8 backlog ISS-006 tributary filings owed (12-02, 12-04, 12-13…12-19) remain deferred to the next batch-health landing because today's batch-health scope is Sun DOM=20 08Z-only.
