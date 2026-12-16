---
id: stale-content-pr-sweeper-first-multiday-silence-generalizes-cadence-independence
created: 2026-12-16
type: lesson
links: [[iss-006-fleet-wide-silent-blackout-exceeds-96h-at-step-change-on-12-13]], [[stale-content-pr-sweeper-defect-impact-diverges-from-counterfactual-at-n-2-cadence]], [[aeon-skills-dispatch-via-messages-yml]], [[heartbeat-self-check-invisible-while-heartbeat-is-silent]]
---
# The `stale-content-pr-sweeper` daily 00Z slot goes silent ≥4 consecutive days 12-13 → 12-16 for the first time in its history, defeating the prior assumption that its dispatcher path was cadence-independent from the ISS-006 morning/evening pockets

**Why:** before 12-13, stale-content-pr-sweeper had delivered its daily 00Z sweep every single day since skill introduction — including through every per-day fleet-wide-silent landing in `{11-12, 11-17, 11-22, 11-27, 12-02, 12-04}` where morning and evening cohorts went silent around it. The 12-12T23:59:22Z sweep was the last fire; 12-13 / 12-14 / 12-15 / 12-16 00Z slots all missed. This refutes the "sweeper dispatcher path doesn't share cohort geometry with ISS-006 pockets" framing implicit in prior sweep analyses — under the 12-13 → 12-16 blackout per [[iss-006-fleet-wide-silent-blackout-exceeds-96h-at-step-change-on-12-13]] every cron slot share the same failure mode, so the sweeper's 29-skill-slot-set independence collapses at the fleet-wide grain.

**How to apply:** when diagnosing ISS-006 subclasses do not treat the sweeper's daily-fire record as a sentinel of fleet health — above a certain outage magnitude it fails identically to the morning/evening pockets. A sweeper gap ≥2d is now itself an outage signal on par with batch-health or heartbeat gaps. For predictors that used sweeper liveness as a "fleet dispatcher still functional somewhere" proxy, add an "all slots silent" terminal state and demote sweeper-fired-today from a sufficient to a necessary-only signal.
