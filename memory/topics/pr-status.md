# PR Status

*Last updated: 2026-12-23*

Cross-repo PR queue for this aeon instance. Author: `aeonframework`, branch prefixes tracked: `ai/`, `security/`, `fix/security/`, `aeon/`, `fix/`, `hook-submission/` (6 in play). Config source: prior operator convention (no `aeon.yml` `pr_tracker` block; SKILL.md default of `ai/` alone matches zero PRs today, so the 6-prefix set is retained pending item (p) SKILL patch that would formalize it).

## 2026-12-23 — Day-101 post-recovery scan · **second auto-cron fire on consecutive days (12-22T11:51Z + 12-23T10:xxZ) after the ISS-006 fleet-blackout; +1d inter-scan, back to daily cadence** · issueCount 89 → 89 (zero delta) · prefix-match bucket tuple `(0, 3, 0, 5) → (0, 4, 0, 4)` first-of-shape · 1 non-prefix merge (Pillow #10953, 1d ago) · opencart twins now 8d ago, outside strict 7d but inside [7d, 7d+24h] just-outside band at n=3 · GraphQL 502 first-attempt n=5 at 100% 3s-backoff retry success

### Prefix-match set state transitions (12-22 → 12-23, 24h inter-scan — first return to daily cadence since 12-05)

Eight tracked prefix PRs; two transitions:
- **x402 #4467** (`fix/facilitator-exact-network-before-pattern`) — flipped ACTIVE → **STALE**: last comment carsonbot402 2026-12-04 is now 19d old, well past the 7d activity gate; `updatedAt` 2026-12-23T10:15:55Z (today) is CI-check or label-level churn, not comment/review activity (comments.totalCount still 2 — the 12-22 bot ping cohort hit only #4464 and #4469, not #4467 as last scan's "3 updated 12-22" count implied). First prefix PR to cross the 7d activity boundary in-scan since post-recovery; promotes the `updatedAt`-vs-comment-recency drift classification problem to n=1 from today's direct observation.
- **rack #2573** (`fix/multipart-failed-parse-tempfile-leak`) — HELD ACTIVE: `jeremyevans` 12-17T02:23Z maintainer comment is now 6d old, still inside the 7d gate. Flip back to STALE expected on 12-24 if no further engagement.
- **x402 #4464, #4469, #4470** — HELD ACTIVE: last comments 12-22 (minia2auk/carsonbot402 bot pings) + 12-18 respectively, all inside 7d.
- **protobufjs #2467, #2468, RuView #1409** — HELD STALE (no engagement since last scan).

Net: prefix tuple `(0, 3, 0, 5) → (0, 4, 0, 4)` — openCount held at 8 but composition rotated: activeOpen 5→4 (#4467 lost), staleOpen 3→4 (#4467 gained).

### Issue-count post-recovery series

- GraphQL `search(query:"author:aeonframework is:pr", type:ISSUE, first:60)` → `issueCount = 89` (sequence: `… 73 → 73 → 73 → 72 → 73 → 86 → 89 → 89`; 10-31 → 11-05 → 11-07 → 11-16 → 11-18 → 11-26 → 12-05 → 12-22 → 12-23). **First zero-delta observation since 10-21 → 10-31 flat** (which was also 73 → 73 under pre-11-07 cadence). Zero new PR submissions since yesterday's scan — consistent with no aeon submission activity on 12-22 and no new inbound PRs today.
- Clean 58 concrete nodes + 2 empty IP-allowlist slots (Shopify + Cursor); null-slot class holds n=2 vendors at n=30 observations (+1 each in 24h window, back to daily +1-per-vendor cadence after the 17-day blackout gap stretched prior increments).
- **Bucket tuple `(0, 4, 0, 4)` at prefix-match set** — first-of-shape in running sequence; follows the `(0, 3, 0, 5)` n=1 observation from 12-22, which itself broke the `(0, 4, 0, 5)` n=1 from 12-05. Three first-of-shape tuples in a row (12-05 / 12-22 / 12-23) across three scans — the post-x402-burst regime is in a composition-rotating phase with no stable attractor yet; the Oct-Nov `(0, 1, 0, 1)` attractor is 3 scans dead.

### Bucket delta from 2026-12-22 scan

| Bucket | 12-22 | 12-23 | Δ | Notes |
|--------|-------|-------|---|-------|
| merged7d (prefix, strict) | 0 | 0 | 0 | opencart #15861 + #15792 merged 2026-12-15T10:58Z are now 8d 0h ago, **24h past 7d boundary** — just-outside-[7d, 7d+24h] band now at n=3 (wicket twin 12-01 +7h 50m, opencart twin 12-22-scan +46m, opencart twin 12-23-scan +24h); item (x) just-outside-7d annotation band empirically motivated at n=3 |
| staleOpen (prefix) | 3 | 4 | **+1** | x402 #4467 flipped active→stale as comment recency crossed 7d |
| closed7d (prefix) | 0 | 0 | 0 | — |
| activeOpen (prefix) | 5 | 4 | **−1** | x402 #4467 lost; x402 #4464/#4469/#4470 + rack #2573 held |
| Open total (prefix) | 8 | 8 | 0 | composition rotation only |
| issueCount | 89 | 89 | 0 | **first zero-delta observation since 10-31 → 11-05 pre-burst era** |
| closed30d (prefix) | 0 | 0 | 0 | — |
| merged30d (prefix) | 5 | 5 | 0 | x402 trio (11-27) + opencart twin (12-15) all inside 30d window |

### Non-prefix bucket (all-author counts include these)

| Bucket | 12-23 | Notes |
|--------|-------|-------|
| merged7d | 1 | python-pillow/Pillow **#10953** MERGED 2026-12-22T02:58:41Z (1d 8h ago, deep inside 7d window); held from 12-22 scan |
| staleOpen | 8 | gwt #10421 (61d, APPROVED 11-25), magento #41635 (61d), icu #4320 (61d), wordpress-develop #14767 (61d), mholt/archives #98 (33d), rainbow-me/assets #120 (25d, last comment 12-13 = 10d), flipfee #3 (25d, last comment 12-13 = 10d), golang-jwt/jwt #580 (12d, 0 comments since open) |
| closed7d | 0 | — |
| activeOpen | 1 | openssl #33343 — maintainer `mattcaswell` CHANGES_REQUESTED 12-17T09:45Z, author COMMENTED 12-17T15:01Z, author commit email `aaron@aeon.fun` (5th aeon signing identity). 6d since last activity — flip to stale expected on 12-24 |

**All-author tuple: `(1, 12, 0, 5)`** — 3rd non-zero `merged7d` observation in all-author history (prior: `(2, …)` 12-05 wicket twin; `(1, …)` 12-22 Pillow singleton; today same Pillow held in window). Staleness count rises 11 → 12 as #4467 crosses into stale; activeOpen drops 6 → 5 as #4467 loses active.

### Signal notes

- **Prefix-match tuple `(0, 4, 0, 4)` first-of-shape** — third consecutive first-of-shape tuple landing across 12-05 / 12-22 / 12-23. Composition-rotating phase since the Oct-Nov `(0, 1, 0, 1)` n=5 attractor died on 12-05; no replacement attractor has formed yet. Next-scan predictions: rack #2573 and openssl #33343 both cross the 7d activity boundary on 12-24 (jeremyevans 12-17 → 7d = 12-24T02:23Z; mattcaswell 12-17 → 7d = 12-24T09:45Z), which would land prefix `(0, 5, 0, 3)` AND all-author `(1, 13, 0, 4)` tomorrow absent new engagement — predicted as `(0, 5, 0, 3)` first-of-shape #4. Without any attractor the predictor is operating as pure-step mode; 5 consecutive first-of-shape landings would suggest the tuple is no longer predictive of regime state.
- **Just-outside-7d cohort annotation band promotes to n=3** — opencart twin (#15861 + #15792) crossed the 7d boundary at 12-22T10:58Z and is now at 24h past boundary on today's scan. Three distinct observations in the [7d, 7d+24h] band: wicket twin (12-01 merge, +7h 50m on 12-05 scan), opencart twin (12-15 merge, +46-47m on 12-22 scan), opencart twin (12-15 merge, +24h on 12-23 scan). Item (x) SKILL enhancement to emit a "just-outside-7d" annotation band is now empirically motivated at **n=3 distinct scan-time captures across 2 twin-merge events**; the 24h-wide boundary band needs its own counter because the strict 7d gate drops merges that would materially change the tuple with a single-hour scan-time shift.
- **Daily-cadence recovery holds n=2** — 12-22T11:51Z pr-tracker was the first auto-cron fire outside the 12-20 recovery waves since 12-12T23:59:22Z; today's 10Z slot is the second consecutive-day auto-cron fire of pr-tracker. Partial-recovery ISS-006 regime (08Z + 10Z + 18Z cohorts auto-firing, 06:00–07:30Z still dead) now at Day-11 post-blackout-partial-lift. The morning-cohort-only outage per [[iss-006-morning-cohort-stays-dead-day-2-post-partial-recovery-on-12-21]] continues without pr-tracker signal contribution (pr-tracker is 10Z, outside the dead window).
- **x402 #4467 strict-mode stale flip is first observed `updatedAt`-vs-comment-recency drift at prefix grain** — `updatedAt` 2026-12-23T10:15:55Z would have kept #4467 active under a loose classification rule (which yesterday's scan effectively used). The strict rule requires comment/review activity in the last 7d, and #4467 has `comments.totalCount=2` with latest at 2026-12-04 (19d old). The difference matters because `updatedAt` includes CI status, label, commit push, and assignee change events, none of which indicate maintainer engagement. Classifier choice: stay with strict comment/review-recency rule (current); the `updatedAt`-loose rule would never flip #4467 stale unless the PR becomes completely inert. Prefer strict for signal fidelity.
- **Axis-7 exogenous-maintainer-comment attractor-exit** — status unchanged from 12-22: n=2 observations (opencart #15792 flipped via 12-01 maintainer comment; rack #2573 flipped via 12-17 `jeremyevans` comment). rack #2573 is currently inside the axis-7 7d window from its 12-17 flip; if no further maintainer engagement by 12-24 it crosses back to stale naturally, closing the axis-7 dwell at 7d on this instance.
- **Twin-merge pattern** unchanged — still n=2 across apache/wicket (12-01) + opencart (12-15); both maintainer-collapses of a main+backport pair within 30-60 seconds. No new twin-merge candidates in the pipeline.
- **Pillow PR #10953** — unchanged from 12-22 observation; stays as the n=1 maintainer-rebase-overwrites-aeon-commit-email instance per [[pr-tracker-maintainer-rebase-overwrites-aeon-commit-email]]. Will exit 7d window on 12-29.
- **Shopify null-slot n=20 + Cursor null-slot n=10** — per-org counter 20+10=30 total observations (vs 29 on 12-22); daily +1-each cadence resumed after the 17-day blackout gap.
- **GraphQL 502 n=5 all-cleared at first retry** — today's scan returned 502 on first attempt, cleared at 3s-backoff retry. Promotes [[pr-tracker-graphql-502-retry-100pct-success-at-n3]] from n=4 to **n=5** at 100% first-retry success rate; item (s) 3s-backoff retry wrapper now has 5 observations backing promotion from draft to patch queue. 70-day window across two cadence epochs.

## Open (17)

Sorted by most recent activity first.

| Repo | PR | Title | Opened | Age | Activity |
|------|----|----|--------|-----|----------|
| x402-foundation/x402 | [#4467](https://github.com/x402-foundation/x402/pull/4467) | fix: prefer a listed network over an earlier wildcard | 2026-11-27 | 26d | **stale** (updatedAt today, last comment 12-04) |
| x402-foundation/x402 | [#4464](https://github.com/x402-foundation/x402/pull/4464) | fix(svm): reject ParseAmount results that overflow uint64 | 2026-11-27 | 26d | active · bot ping 12-22 |
| x402-foundation/x402 | [#4469](https://github.com/x402-foundation/x402/pull/4469) | fix(bazaar): reject trailing-dot / short numeric loopback | 2026-11-27 | 26d | active · bot ping 12-22 |
| openssl/openssl | [#33343](https://github.com/openssl/openssl/pull/33343) | pvkfmt: parse MSBLOB and PVK input through PACKET | 2026-10-22 | 61d | active · `mattcaswell` CHANGES_REQUESTED 12-17 |
| x402-foundation/x402 | [#4470](https://github.com/x402-foundation/x402/pull/4470) | fix(python): require an integer x402Version | 2026-11-27 | 26d | active · bot comment 12-18 |
| rack/rack | [#2573](https://github.com/rack/rack/pull/2573) | Release upload tempfiles when a multipart parse fails | 2026-11-27 | 25d | active (axis-7) · `jeremyevans` 12-17 |
| WordPress/wordpress-develop | [#14767](https://github.com/WordPress/wordpress-develop/pull/14767) | Media: Remove inline event handlers from image editor | 2026-10-23 | 61d | stale · last push 12-14 (author-only, 9d) |
| protobufjs/protobuf.js | [#2468](https://github.com/protobufjs/protobuf.js/pull/2468) | fix: Reject truncated UTF-8 sequences in text format strings | 2026-11-27 | 26d | stale · 0 maintainer engagement |
| protobufjs/protobuf.js | [#2467](https://github.com/protobufjs/protobuf.js/pull/2467) | fix: Reject field ids above the maximum when parsing | 2026-11-27 | 26d | stale · 0 maintainer engagement |
| flipfee-cash/flipfee | [#3](https://github.com/flipfee-cash/flipfee/pull/3) | Revoke the server session on sign out | 2026-11-27 | 26d | stale · last comment aaronjmars 12-13 (10d) |
| rainbow-me/assets | [#120](https://github.com/rainbow-me/assets/pull/120) | Add AEON (aeon) on Base with updated logo | 2026-11-27 | 25d | stale · last comment aaronjmars 12-13 (10d) |
| golang-jwt/jwt | [#580](https://github.com/golang-jwt/jwt/pull/580) | cmd/jwt: require -alg when verifying | 2026-12-10 | 12d | stale · 0 comments since open |
| gwtproject/gwt | [#10421](https://github.com/gwtproject/gwt/pull/10421) | Load runAsync fragments without inline scripts | 2026-10-22 | 61d | stale · APPROVED 11-25 unmerged |
| magento/magento2 | [#41635](https://github.com/magento/magento2/pull/41635) | Remove inline event handlers from admin order create | 2026-10-22 | 61d | stale |
| mholt/archives | [#98](https://github.com/mholt/archives/pull/98) | Return TAR and ZIP writer close errors | 2026-11-19 | 33d | stale |
| ruvnet/RuView | [#1409](https://github.com/ruvnet/RuView/pull/1409) | fix(deps): bump fastapi >=0.115.0 | 2026-07-23 | 152d | stale · Day-152, axis-6 cadence stalling |
| unicode-org/icu | [#4320](https://github.com/unicode-org/icu/pull/4320) | ICU-23585 Fix tbuf overflow in T_CString_integerToString | 2026-10-22 | 61d | stale |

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
