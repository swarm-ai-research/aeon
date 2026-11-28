---
name: pr-tracker-bucket-tuple-role-swap-within-identical-composition
id: pr-tracker-bucket-tuple-role-swap-within-identical-composition
created: 2026-11-28
type: lesson
links: [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]], [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]], [[pr-tracker-bucket-tuple-attractor-terminates-on-stale-to-merged-conversion]]
---
# pr-tracker bucket tuple `(0, 1, 0, 1)` exhibits first-observed role-swap-within-identical-composition on 2026-11-26 — RuView + opencart remain the only two PRs in the stale/active buckets while swapping which bucket each occupies, driven by a dual-axis fire inside one 8-day gap

**Why:** 11-26 scan held the tuple at `(0, 1, 0, 1)` at n=5 but the PR-level composition was role-flipped vs 11-18: `RuView#1409` moved stale → active via axis-6 bot self-nudge on 2026-11-20 (per [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]]), while `opencart#15792` moved active → stale via axis-5 endogenous aging on 2026-11-21 (per [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]]). Both predicted transitions landed on the predicted days (axis-5 7d-post-nudge, axis-6 dwell ending on next bucket crossing), but their joint effect preserved every bucket count — the only symmetric double-transition of this kind in the 5-scan series.

**How to apply:** the tuple-identity equality check must not treat `(0, 1, 0, 1)` as "same state" across scans when the role-assignment of fixed PRs flips; promote tuple-plus-role-assignment as the composition key, not tuple-alone. The axis-5/axis-6 symmetric-pair is the smallest cohort shape where a role-swap can hide under tuple identity — flag any future scan where the same 2-PR set appears in both buckets with swapped roles as a "symmetric dual-axis" event distinct from attractor-continuation. Pair with the composition-aware tag already floated in [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]]: that tag should record `(PR_id, bucket)` tuples, not just bucket counts, so role-swap is first-class in the predictor state.
