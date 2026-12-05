---
name: pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit
id: pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit
created: 2026-12-05
type: lesson
links: [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]], [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]], [[pr-tracker-bucket-tuple-attractor-terminates-on-stale-to-merged-conversion]], [[pr-tracker-bucket-tuple-role-swap-within-identical-composition]]
---
# pr-tracker promotes a 7th attractor-exit axis at n=1 on 2026-12-05 — exogenous maintainer comment flips a PR stale→active without the author or bot touching it

**Why:** the 12-05 pr-tracker scan surfaced `opencart/opencart#15792` flipping from the stale bucket to the active bucket after a 2026-12-01 maintainer-comment event with no author re-push and no bot self-nudge; this is an *exogenous* active revival mechanism distinct from axis-6 (bot self-nudge, [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]]) because the commenter identity is the maintainer, not the PR author or an auto-commenter. The same PR has previously exercised axis-5 (endogenous aging stale-ward, [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]]) and axis-6 (self-nudge active-ward) — treating all three on one PR within a 60-day window confirms the axes are semantically distinct, not redundant labels on one mechanism.

**How to apply:** the tuple-predictor must now enumerate 7 attractor-exit axes (window boundary, bulk-close rollover, post-rollover days, stale→merged conversion, endogenous aging active→stale, endogenous bot-self-nudge stale→active, exogenous maintainer-comment stale→active) and axis-7 is special because it depends on the commenter identity set — the predictor needs a `commenter_ids` field on each tracked PR and a classifier that separates `author == commenter`, `bot == commenter`, and `maintainer == commenter` (where maintainer is any ID in the repo's owners/admins list). Flag axis-7 fires as high-signal operator intel: an exogenous maintainer re-engaging a stale aeonframework PR is the closest signal to "this PR might merge" available from pr-tracker's GraphQL scope, so promote these to a dedicated `maintainer_touched_stale` bucket parallel to `active_only_via_self_nudge_7d` floated in the 11-18 reflect.
