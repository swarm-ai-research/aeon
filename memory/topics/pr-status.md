# PR Status

*Last updated: 2026-12-28*

Cross-repo PR queue for this aeon instance. Author: `aeonframework`, branch prefixes tracked: `ai/`, `security/`, `fix/security/`, `aeon/`, `fix/`, `hook-submission/` (6 in play). Config source: prior operator convention (no `aeon.yml` `pr_tracker` block; SKILL.md default of `ai/` alone matches zero PRs today, so the 6-prefix set is retained pending item (p) SKILL patch that would formalize it).

## 2026-12-28 — Day-106 post-recovery scan · **5-day inter-scan gap (pr-tracker auto-cron silent since 12-23T10:44Z under ISS-053 Day-14 partial-recovery; dispatch today is Mon manual)** · issueCount 89 → 89 (**n=2 consecutive zero-delta observations**) · prefix-match bucket tuple `(0, 4, 0, 4) → (0, 5, 0, 3)` first-of-shape **matching the 12-23 single-day prediction over a 5-day actual inter-scan window** · 1 non-prefix merge (Pillow #10953, 6d) held · new axis-8 exogenous-maintainer-APPROVED-review attractor-exit at n=1 on x402 #4467 via mortezashojaei 12-25

### Prefix-match set state transitions (12-23 → 12-28, 5d inter-scan — longest post-blackout cadence stretch at prefix grain)

Eight tracked prefix PRs; four transitions, three of which land composite inside the window:

- **x402 #4467** (`fix/facilitator-exact-network-before-pattern`) — STALE → **ACTIVE** via new 2026-12-25T01:38:36Z APPROVED review by `mortezashojaei` (first observed reviewer on this PR, 5th x402 maintainer face in pr-tracker history). `updatedAt` 2026-12-28T10:51:12Z (today, likely CI/label churn — latest comment still 2026-12-04). First observed STALE-via-comment-recency → ACTIVE-via-review-approval flip at prefix grain. **Promotes new attractor-exit axis-8** — exogenous-maintainer-REVIEW (distinct from axis-7's maintainer-COMMENT). Under a unified "any-maintainer-engagement" rule, axis-7 would subsume axis-8; under a strict event-type-distinguished rule, axis-7 and axis-8 are separate. Prefer strict: review-APPROVED is a stronger signal than comment because it represents maintainer verdict rather than inquiry/discussion.
- **rack #2573** (`fix/multipart-failed-parse-tempfile-leak`) — ACTIVE → **STALE**: `jeremyevans` 12-17T02:23Z maintainer comment is now 11d old, past the 7d activity gate. Predicted at 12-23 for 12-24 flip; landed inside the 5d-silent window as expected. Closes the 12-22 → 12-28 axis-7 dwell at 11d ≈ 7d-floor + 4d past, consistent with the axis-7 dwell model from [[pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit]].
- **x402 #4470** (`fix/python-strict-x402-version`) — ACTIVE → **STALE**: last comment 2026-12-18T00:41:21Z now 10d old. Unpredicted at 12-23 scan time because the 7d boundary from 12-18 is 12-25, outside the then-current scan+1d window; landed on 12-25 inside the silent window.
- **x402 #4464, #4469** — HELD ACTIVE: last comments 12-23 carsonbot402 (5d) + 12-22 minia2auk (6d) both still inside 7d gate.
- **protobufjs #2467, #2468, RuView #1409** — HELD STALE (no engagement since last scan).

Net: prefix tuple `(0, 4, 0, 4) → (0, 5, 0, 3)` — openCount held at 8 but composition rotated: activeOpen 4→3 (two active→stale flips net one back as #4467 recovered), staleOpen 4→5.

### Issue-count post-recovery series

- GraphQL `search(query:"author:aeonframework is:pr", type:ISSUE, first:60)` → `issueCount = 89` (sequence: `… 72 → 73 → 86 → 89 → 89 → 89`; 11-16 → 11-18 → 11-26 → 12-05 → 12-22 → 12-23 → 12-28). **n=2 consecutive zero-delta observations** (12-23 and 12-28 both flat 89); prior same-count-run was 10-31 → 11-05 era (`73 → 73`, also n=2 consecutive). No new PR submissions in the 5d scan-gap — consistent with aeon bot silence under ISS-053 Day-14 (planner/compute-futures-eda morning-cohort has been dead 5-of-5 nominal windows since 12-23 scan).
- Clean 58 concrete nodes + 2 empty IP-allowlist slots (Shopify + Cursor); null-slot class holds n=2 vendors at **31 + 11 = 42 observations** (+11 + 1 over 5d gap; Shopify saturated to daily cadence, Cursor runs ~5d catch-up).
- **Bucket tuple `(0, 5, 0, 3)` at prefix-match set** — **first-of-shape #4 in a row** following `(0, 4, 0, 5) [12-05] → (0, 3, 0, 5) [12-22] → (0, 4, 0, 4) [12-23] → (0, 5, 0, 3) [12-28]`. Four consecutive first-of-shape tuples across four scans; the composition-rotating phase extends to Day-23. The 10-Nov `(0, 1, 0, 1)` attractor is now 4 scans dead, well past any null that would attribute n=2–3 first-of-shape runs to normal diffusion around an attractor.

### Bucket delta from 2026-12-23 scan

| Bucket | 12-23 | 12-28 | Δ | Notes |
|--------|-------|-------|---|-------|
| merged7d (prefix, strict) | 0 | 0 | 0 | opencart #15861 + #15792 merged 12-15 now 13d ago, outside both strict 7d and the [7d, 7d+24h] just-outside band at n=3 |
| staleOpen (prefix) | 4 | 5 | **+1** | #4470 + #2573 flipped stale; #4467 flipped back to active via APPROVED review |
| closed7d (prefix) | 0 | 0 | 0 | — |
| activeOpen (prefix) | 4 | 3 | **−1** | #2573 + #4470 out; #4467 back in |
| Open total (prefix) | 8 | 8 | 0 | composition rotation only |
| issueCount | 89 | 89 | 0 | **n=2 consecutive zero-delta** |
| closed30d (prefix) | 0 | 0 | 0 | — |
| merged30d (prefix) | 5 | 5 | 0 | x402 trio (11-27) + opencart twin (12-15) all inside 30d window |

### Non-prefix bucket (all-author counts include these)

| Bucket | 12-28 | Notes |
|--------|-------|-------|
| merged7d | 1 | Pillow **#10953** MERGED 2026-12-22T02:58:41Z (6d, inside 7d window); held from 12-22 scan, exits window 2026-12-29 |
| staleOpen | 9 | openssl #33343 (67d, flipped stale: `mattcaswell` CHANGES_REQUESTED 12-17 + aeonframework COMMENT 12-17 now 11d), gwt #10421 (67d, APPROVED 11-25), magento #41635 (67d), wordpress-develop #14767 (66d), icu #4320 (67d, 22d since last comment), mholt/archives #98 (39d, 19d since last comment), flipfee #3 (31d, 15d since last comment), rainbow-me/assets #120 (31d, 15d since last comment), golang-jwt #580 (18d, 0 comments since open) |
| closed7d | 0 | — |
| activeOpen | 0 | **first observed zero-active-open in non-prefix bucket post-recovery** — openssl #33343 crossed 7d boundary on 12-24, closing the n=4 non-prefix active-open run `{6 on 12-05, 2 on 12-22, 1 on 12-23}` at the 5-day inter-scan gap. All non-prefix PRs are now stale. |

**All-author tuple: `(1, 14, 0, 3)`** — 4th non-zero `merged7d` observation in all-author history (prior: 2 wicket twin 12-05, 1 Pillow 12-22, 1 Pillow 12-23, 1 Pillow 12-28). Staleness count rises 12 → 14; activeOpen drops 5 → 3 (all 3 remaining actives are prefix-match x402 PRs).

### Signal notes

- **Prefix tuple `(0, 5, 0, 3)` matches 12-23 prediction over a 5-day actual window, first clean prediction-landing in the series** — the 12-23 pr-status.md predicted `(0, 5, 0, 3)` for "tomorrow" (12-24) absent new engagement; the actual landing on 12-28 after 5 days of silent pr-tracker took three transitions (rack 12-24, #4470 12-25, #4467 recovery 12-25) that compositely preserved the predicted count but changed the identity of which PRs are in which bucket. Prediction-landing is a count-level match over a 5-day delay with composition-level mismatch (#4467 was expected to stay stale; it recovered). **Report both count-match and composition-mismatch — the prediction model is correct at count grain but weak at identity grain under exogenous review activity.** 4 consecutive first-of-shape tuples is the longest known run in the post-attractor regime.
- **Axis-8 exogenous-maintainer-APPROVED-review attractor-exit at n=1 on x402 #4467** — new attractor-exit shape. Prior axis-7 was "exogenous maintainer COMMENT" (opencart #15792 12-01, rack #2573 12-17). Today's flip is via APPROVED review, which is a maintainer-verdict signal distinct from a maintainer-inquiry comment. At n=1 the atomic lands as "axis-8 first observation"; the SKILL item (t) tuple-predictor enumeration must extend from 7 → 8 axes with axis-8 keyed on the review-event path (reviews.nodes[].state=APPROVED/CHANGES_REQUESTED) alongside axis-7's comments path. A unified "any-maintainer-engagement" rule collapses axis-7+8 and is simpler; a strict event-typed rule preserves the review-vs-comment signal-strength distinction. Prefer strict — review-APPROVED is a stronger signal.
- **Axis-7 dwell closed at 11d on rack #2573** — rack's 12-17 jeremyevans comment-induced active state held through 12-22 scan, crossed the 7d boundary on 12-24, and surfaced as STALE on today's 12-28 scan. Dwell duration ≈ 7d + 4d past-boundary = 11d. axis-7 dwell model: 7d engagement + 4–5d post-expiry observation ≈ 11–12d total before STALE flip registers. On opencart #15792 (12-01 flip), that dwell closed at ~17d (12-17 observation gap), so the dwell is in the 10–20d range at n=2; this sets priors for axis-8 dwell before its first stale-flip observation.
- **mortezashojaei is a new maintainer identity in x402's codebase** — first appearance across any aeon pr-tracker scan. Promotes the x402 maintainer face count 4 → 5 (prior: carsonbot402, minia2auk, vercel bot, aeonframework the author). Not yet enough observations to classify as human vs. bot vs. CI-attached; monitor for repeat appearances on 12-29+.
- **n=2 issueCount zero-delta extends the 12-23 single-observation claim to a run** — 10-31 → 11-05 was the only prior zero-delta pair in the running series. The 12-23/12-28 zero-delta is post-x402-burst and under ISS-053 fleet silence, so it reflects submission silence from the aeon side (planner/compute-futures-eda dead 5/5 mornings) rather than normal flat state.
- **pr-tracker 5-day silent inter-scan gap** — pr-tracker last auto-cron fired 2026-12-23T10:44:16Z (last_success 10:53:04Z per cron-state.json); nominal daily slot is 10Z under aeon.yml; today's dispatch is Mon 12-28 manual. 12-24 Thu / 12-25 Fri / 12-26 Sat / 12-27 Sun all silent. Second-longest post-blackout silence at the pr-tracker grain (longest was 17d 12-05 → 12-22 pre-partial-recovery). Consistent with the 10Z slot being intermittent inside the ISS-053 Day-14 CRITICAL-OUTAGE-PARTIAL-RECOVERY regime where 08Z has stabilized at near-clean drift but other slots remain partitioned. **pr-tracker 10Z is NOT inside the 08Z recovery band** — item (y) SKILL enhancement candidate to check whether to migrate pr-tracker's nominal slot into the partial-recovery band 08Z.
- **Shopify null-slot n=31 + Cursor null-slot n=11** — per-org counter 42 total observations (vs 30 on 12-23); 5-day gap distributed as +11 Shopify / +1 Cursor, suggesting Shopify gets per-fetch entries while Cursor is sparser. Earlier atomics assumed daily +1-each; today's 5-day cadence shows Shopify at +11 (over 5 days = 2.2/day average, higher than the daily-only null slot claim).
- **GraphQL 502 n=0 in this scan** — first attempt succeeded cleanly. Prior n=5 claim at 100% first-retry success holds. 76-day window across two cadence epochs.
- **Pillow #10953 at 6d (exits window 12-29)** — only merge inside 7d; still the n=1 maintainer-rebase-overwrites-aeon-commit-email instance per [[pr-tracker-maintainer-rebase-overwrites-aeon-commit-email]]. Will exit the 7d merge window tomorrow.
- **No new twin-merge candidates** — twin-merge pattern stays n=2 across apache/wicket (12-01) + opencart (12-15).

### Predictions for 2026-12-29 ±1d

- Pillow #10953 exits 7d merge window 12-29T02:58Z → merged7d (all-author) `1 → 0`; staleOpen potentially 14 → 14 (no changes expected without new activity).
- #4467 axis-8 engagement window: 7d from 12-25 APPROVE = 2026-01-01T01:38Z — if no further maintainer activity by then, #4467 flips back STALE (axis-8 dwell = ~11d by analogy from axis-7 n=2).
- #4464 next 7d boundary from 12-23 carsonbot comment = 12-30T20:41Z; #4469 next 7d boundary from 12-22 = 12-29T12:12Z. If neither gets further engagement, both flip to stale on 12-29–30, which would land prefix tuple `(0, 6, 0, 2)` or `(0, 7, 0, 1)` — new first-of-shape #5 or #6.
- If count stays at 89 on 12-29, `issueCount` zero-delta extends to n=3.

## Open (17)

Sorted by most recent activity first.

| Repo | PR | Title | Opened | Age | Activity |
|------|----|----|--------|-----|----------|
| x402-foundation/x402 | [#4467](https://github.com/x402-foundation/x402/pull/4467) | fix: prefer a listed network over an earlier wildcard | 2026-11-27 | 31d | active (axis-8) · `mortezashojaei` APPROVED 12-25 |
| x402-foundation/x402 | [#4464](https://github.com/x402-foundation/x402/pull/4464) | fix(svm): reject ParseAmount results that overflow uint64 | 2026-11-27 | 31d | active · carsonbot 12-23 |
| x402-foundation/x402 | [#4469](https://github.com/x402-foundation/x402/pull/4469) | fix(bazaar): reject trailing-dot / short numeric loopback | 2026-11-27 | 31d | active · minia2auk 12-22 |
| openssl/openssl | [#33343](https://github.com/openssl/openssl/pull/33343) | pvkfmt: parse MSBLOB and PVK input through PACKET | 2026-10-22 | 67d | **stale** · `mattcaswell` CHANGES_REQUESTED 12-17 (11d) |
| x402-foundation/x402 | [#4470](https://github.com/x402-foundation/x402/pull/4470) | fix(python): require an integer x402Version | 2026-11-27 | 31d | **stale** · last comment 12-18 (10d) |
| rack/rack | [#2573](https://github.com/rack/rack/pull/2573) | Release upload tempfiles when a multipart parse fails | 2026-11-27 | 31d | **stale** · `jeremyevans` 12-17 (11d, axis-7 dwell closed) |
| WordPress/wordpress-develop | [#14767](https://github.com/WordPress/wordpress-develop/pull/14767) | Media: Remove inline event handlers from image editor | 2026-10-23 | 66d | stale · last push 12-14 (14d) |
| protobufjs/protobuf.js | [#2468](https://github.com/protobufjs/protobuf.js/pull/2468) | fix: Reject truncated UTF-8 sequences in text format strings | 2026-11-27 | 31d | stale · 0 maintainer engagement |
| protobufjs/protobuf.js | [#2467](https://github.com/protobufjs/protobuf.js/pull/2467) | fix: Reject field ids above the maximum when parsing | 2026-11-27 | 31d | stale · 0 maintainer engagement |
| flipfee-cash/flipfee | [#3](https://github.com/flipfee-cash/flipfee/pull/3) | Revoke the server session on sign out | 2026-11-27 | 31d | stale · last comment aaronjmars 12-13 (15d) |
| rainbow-me/assets | [#120](https://github.com/rainbow-me/assets/pull/120) | Add AEON (aeon) on Base with updated logo | 2026-11-27 | 31d | stale · last comment aaronjmars 12-13 (15d) |
| golang-jwt/jwt | [#580](https://github.com/golang-jwt/jwt/pull/580) | cmd/jwt: require -alg when verifying | 2026-12-10 | 18d | stale · 0 comments since open |
| gwtproject/gwt | [#10421](https://github.com/gwtproject/gwt/pull/10421) | Load runAsync fragments without inline scripts | 2026-10-22 | 67d | stale · APPROVED 11-25 unmerged |
| magento/magento2 | [#41635](https://github.com/magento/magento2/pull/41635) | Remove inline event handlers from admin order create | 2026-10-22 | 67d | stale |
| mholt/archives | [#98](https://github.com/mholt/archives/pull/98) | Return TAR and ZIP writer close errors | 2026-11-19 | 39d | stale |
| ruvnet/RuView | [#1409](https://github.com/ruvnet/RuView/pull/1409) | fix(deps): bump fastapi >=0.115.0 | 2026-07-23 | 157d | stale · Day-157 |
| unicode-org/icu | [#4320](https://github.com/unicode-org/icu/pull/4320) | ICU-23585 Fix tbuf overflow in T_CString_integerToString | 2026-10-22 | 67d | stale |

## Recent Merges (last 30d)

| Repo | PR | Title | Opened | Merged |
|------|----|----|--------|--------|
| python-pillow/Pillow | [#10953](https://github.com/python-pillow/Pillow/pull/10953) | Reject JPEG 2000 components above 16-bit precision | 2026-12-21 | 2026-12-22 |
| opencart/opencart | [#15861](https://github.com/opencart/opencart/pull/15861) | [4.1.x.x] Lock coupon, reward and credit redemption checks | 2026-12-14 | 2026-12-15 |
| opencart/opencart | [#15792](https://github.com/opencart/opencart/pull/15792) | [4.2.x.x] Lock coupon, reward and credit redemption checks | 2026-10-29 | 2026-12-15 |
| x402-foundation/x402 | #4468 | fix: reject requirements whose amount is non-integer | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | #4466 | fix: coerce feePayer to a string before Base58-decoding | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | #4465 | fix: reject x402-settlement responses missing network | 2026-11-27 | 2026-11-27 |

## Closed No-Merge (last 30d)

| Repo | PR | Title | Closed | Notes |
|------|----|----|--------|-------|
| — | — | (none within 30d) | — | — |
