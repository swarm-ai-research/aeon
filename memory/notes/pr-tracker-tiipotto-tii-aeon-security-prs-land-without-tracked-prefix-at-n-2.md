---
name: pr-tracker-tiipotto-tii-aeon-security-prs-land-without-tracked-prefix-at-n-2
id: pr-tracker-tiipotto-tii-aeon-security-prs-land-without-tracked-prefix-at-n-2
created: 2026-12-31
type: lesson
links: [[pr-tracker-branch-prefix-misses-bot-identity]], [[pr-tracker-branch-prefix-aeon-slash]], [[aeon-bot-rotates-sender-by-pr-class]], [[pr-tracker-email-filter-must-be-domain-match]]
---
# Two brand-new aeonframework security PRs landed in `tiipotto/tii` on 12-29 and 12-31 using plain descriptive branch names (`limit-decompressed-body`, `cap-header-lines`) with no tracked prefix, breaking the 6-prefix convention at n=2 within one repo and one scan

**Why:** Per pr-tracker 12-31 scan, `tiipotto/tii#81` (opened 2026-12-29T~19Z, branch `limit-decompressed-body`) and `tiipotto/tii#82` (opened 2026-12-31T~10:0xZ, branch `cap-header-lines`, APPROVED same-day in 36min by `AlexanderSchuetz97`) are both security-themed aeonframework submissions that use no tracked prefix from the current 6-set `{ai/, security/, fix/security/, aeon/, fix/, hook-submission/}`. This is the first cross-repo recurrence of the no-prefix security convention at n=2 in a single repo and a single scan — the full-GraphQL-pagination fallback surfaces them via `author:aeonframework` but the prefix-match bucket tuple `(0, 6, 0, 2)` does not count them, so any SKILL item relying on prefix-match classification undercounts the active open set by 2 today.

**How to apply:** SKILL item (p) widens from "add `hook-submission/` to tracked prefixes" to either (a) expand the tracked set to 7+ by adding the `tiipotto/tii` repo's convention or (b) switch the primary classifier from branch-prefix to author-match with repo+PR-title as a secondary classifier — option (b) is more robust because the n=2 observation in one scan signals aeon's branch-naming is not converging. Until the patch lands, any bucket-tuple forecast or prediction on `issueCount` delta must add an explicit `non-prefix-active-open` counter; today's scan reports 3 such PRs (tii #82, tii #81, openssl #33343 operator-nudge), up from 0 last scan.
