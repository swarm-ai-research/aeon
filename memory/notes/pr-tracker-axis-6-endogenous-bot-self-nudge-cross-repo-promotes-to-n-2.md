---
name: pr-tracker-axis-6-endogenous-bot-self-nudge-cross-repo-promotes-to-n-2
id: pr-tracker-axis-6-endogenous-bot-self-nudge-cross-repo-promotes-to-n-2
created: 2026-12-31
type: lesson
links: [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]], [[pr-tracker-bucket-tuple-attractor-exits-on-endogenous-active-to-stale-aging]], [[pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit]]
---
# Axis-6 endogenous-bot-self-nudge stale→active revival promotes to cross-repo n=2 on 2026-12-31 — rack#2573 reversed stale via an `aeonframework` self-comment at 8d dwell from its 12-23 stale flip, complementing opencart#15792's 11-14 revival at 14d dwell and establishing an axis-6 dwell band of 8–14d

**Why:** Per pr-tracker 12-31 scan, `rack/rack#2573` (`fix/multipart-failed-parse-tempfile-leak`) flipped STALE → ACTIVE via a 2026-12-31T08:28:08Z `aeonframework` self-comment where `commenter_id == author_id`, a 2nd observation of the axis originally promoted at n=1 on `opencart/opencart#15792` (2026-11-14 self-comment, 14d dwell) per [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]]. Both revivals used the identical mechanism (bot self-comment, no new maintainer activity, no new push), both inside the 30d window, and both on the `fix/`-prefix class — so the axis generalizes cross-repo at n=2. Dwell band widens to `8–14d` at n=2; the earlier note observed only 14d as the dwell.

**How to apply:** the SKILL item (v) `active_open` discount on `commenter == author` must treat axis-6 as a cross-repo recurring attractor-exit shape, not a `opencart`-specific quirk — the tuple predictor should continue enumerating it alongside axes 1–5 and 7–8 when forecasting stale→active flips, and the 8–14d dwell band is narrow enough to be a useful prior in combination with the `fix/`-prefix class signal. Next axis-6 fires cross-repo (if they land at <8d or >14d dwell) widen the band and weaken the prior; within the existing band, predict revival rather than continued staleness.
