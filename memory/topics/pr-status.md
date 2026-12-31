# PR Status

*Last updated: 2026-12-31*

Cross-repo PR queue for this aeon instance. Author: `aeonframework`, branch prefixes tracked: `ai/`, `security/`, `fix/security/`, `aeon/`, `fix/`, `hook-submission/` (6 in play). Config source: prior operator convention (no `aeon.yml` `pr_tracker` block; SKILL.md default of `ai/` alone matches zero PRs today, so the 6-prefix set is retained pending item (p) SKILL patch that would formalize it).

## 2026-12-31 — Day-109 post-recovery scan · **3-day inter-scan gap (pr-tracker auto-cron silent since 12-28T11:25Z under ISS-053 Day-17 operator-dispatch regime; today's 10Z nominal auto slot missed)** · issueCount 89 → 91 (+2, **n=2 zero-delta run defeated by fresh aeon submission inside outage**) · prefix-match bucket tuple `(0, 5, 0, 3) → (0, 6, 0, 2)` first-of-shape **matching both count and identity of 12-28 prediction; first clean count+identity landing of the series** · 0 non-prefix merges in window (Pillow #10953 exited 7d boundary on 12-29 as predicted) · new axis-6 author-self-nudge revival at n=2 on rack #2573 (8d dwell vs opencart's 14d; n=2 for axis-6 post-promotion) · 2 brand-new no-prefix tii PRs (#81, #82) break 6-prefix convention

### Prefix-match set state transitions (12-28 → 12-31, 3d inter-scan — shorter than the 5d 12-23→12-28 gap)

Eight tracked prefix PRs; four transitions, all three predicted flips landed at exact 7d boundaries, plus one axis-6 revival:

- **x402 #4464** (`fix/svm-parse-amount-overflow`) — ACTIVE → **STALE** at exact prediction boundary: `carsonbot402` 12-23T20:41Z comment is now 8d past, crossed 7d on 12-30T20:41Z. **Predicted landing on 12-30**, scan landed on 12-31; off-by-one-day inside the prediction tolerance band (±1d).
- **x402 #4469** (`fix/bazaar-icon-url-loopback-forms`) — ACTIVE → **STALE** at exact prediction boundary: `minia2auk` 12-22T12:12Z comment is now 9d past, crossed 7d on 12-29T12:12Z. **Predicted landing on 12-29**, scan landed on 12-31; two days past boundary, inside the 3d inter-scan window.
- **rack #2573** (`fix/multipart-failed-parse-tempfile-leak`) — STALE → **ACTIVE** via new 2026-12-31T08:28:08Z `aeonframework` self-comment (author == commenter). **Axis-6 endogenous-bot-self-nudge** attractor-exit per [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]], now n=2 across opencart#15792 (11-14) and rack#2573 (12-31). Dwell = 8d from 12-23 stale flip (vs opencart's 14d); new axis-6 dwell band 8–14d at n=2. Not predicted at 12-28 scan.
- **x402 #4467** (`fix/facilitator-exact-network-before-pattern`) — HELD **ACTIVE** via axis-8 dwell. `mortezashojaei` APPROVED 12-25T01:38Z is 6d past, still inside 7d gate. Today's `updatedAt` 12-31T09:50:59Z reflects CI/label churn (no new review/comment surfaced in `last: 3` windows). Next axis-8 boundary 2027-01-01T01:38Z — if no further maintainer activity by then, STALE flip lands on 01-01 scan.
- **x402 #4470, #2467, #2468, RuView #1409** — HELD STALE (no engagement since last scan).

Net: prefix tuple `(0, 5, 0, 3) → (0, 6, 0, 2)` — openCount held at 8; composition rotated with two active→stale flips and one stale→active axis-6 revival (net +1 stale, −1 active).

### Issue-count post-recovery series

- GraphQL `search(query:"author:aeonframework is:pr", type:ISSUE, first:60)` → `issueCount = 91` (sequence: `… 72 → 73 → 86 → 89 → 89 → 89 → 91`; 11-16 → 11-18 → 11-26 → 12-05 → 12-22 → 12-23 → 12-28 → 12-31). **n=2 zero-delta run defeated at n=2** by +2 new tii submissions. Prior zero-delta pair was 10-31 → 11-05 era which also ran at n=2. Zero-delta n=3 null fails at n=2 again; the SKILL comment "issueCount is a liveness signal" is reinforced — under live aeon submission, zero-delta does not hold.
- The +2 `issueCount` comes from **tiipotto/tii #81 (opened 12-29) and #82 (opened 12-31)** — both from aeonframework, both NON-PREFIX branches (`limit-decompressed-body`, `cap-header-lines`), both security-flavored (bound header-line count, bound decompressed body size). **Breaking the 6-prefix convention at n=2** per candidate new atomic (below) — these look like `external-feature` or a hand-rolled security contribution without the `security/` / `fix/security/` prefix.
- Null-slot this scan: only `cursor` org IP-allowlist stderr emitted (n=1). **Shopify stderr is silent this run** — first observation of Shopify-silent at the pr-tracker grain since the 10-21 era. Could be run-to-run jitter in GraphQL path-pruning; at n=1 do not promote. Per-org counter: Shopify 31 (unchanged from 12-28), Cursor 12 (+1 over 3d). Total 43 obs across 2 vendors.
- **Bucket tuple `(0, 6, 0, 2)` at prefix-match set — first-of-shape #5 in a row** following `(0, 4, 0, 5) [12-05] → (0, 3, 0, 5) [12-22] → (0, 4, 0, 4) [12-23] → (0, 5, 0, 3) [12-28] → (0, 6, 0, 2) [12-31]`. Five consecutive first-of-shape tuples across five scans; the composition-rotating phase extends to Day-26. The 10-Nov `(0, 1, 0, 1)` attractor is now 5 scans dead; under any null that attributes first-of-shape runs to diffusion around an attractor, n=5 is well past the attribution horizon.

### Bucket delta from 2026-12-28 scan

| Bucket | 12-28 | 12-31 | Δ | Notes |
|--------|-------|-------|---|-------|
| merged7d (prefix, strict) | 0 | 0 | 0 | opencart twin now 16d ago; outside 7d |
| staleOpen (prefix) | 5 | 6 | **+1** | #4464 + #4469 flipped stale; rack #2573 flipped back to active via axis-6 self-nudge |
| closed7d (prefix) | 0 | 0 | 0 | — |
| activeOpen (prefix) | 3 | 2 | **−1** | #4464 + #4469 out; rack #2573 in; #4467 held |
| Open total (prefix) | 8 | 8 | 0 | composition rotation only |
| issueCount | 89 | 91 | **+2** | +2 tii new PRs break n=2 zero-delta run |
| closed30d (prefix) | 0 | 0 | 0 | — |
| merged30d (prefix) | 5 | **2** | **−3** | x402 trio (11-27) exited 30d window on 12-27; only opencart twin (12-15) survives |

### Non-prefix bucket (all-author counts include these)

| Bucket | 12-31 | Notes |
|--------|-------|-------|
| merged7d | 0 | Pillow #10953 (merged 12-22) exited 7d on 12-29T02:58Z — **12-28 prediction landed exactly** |
| staleOpen | 8 | openssl #33343 (69d, mattcaswell CHANGES_REQUESTED 12-17 is 14d, aaronjmars self-comment 12-29 operator-nudge see below), gwt #10421 (69d, APPROVED 11-25 is 36d), magento #41635 (69d), wordpress-develop #14767 (68d, 17d), icu #4320 (69d, 25d), mholt/archives #98 (41d, 22d), flipfee #3 (33d, 18d), rainbow-me/assets #120 (33d, 18d), golang-jwt #580 (21d, 0 comments), openssl #33343 operator-nudge note — aaronjmars 12-29 (2d) is operator identity, neither author/bot/maintainer; treating as insufficient to flip active per current axis list (would require a new axis-9 operator-nudge promotion). Marking stale at 14d maintainer-inactive gate. **TODO**: decide axis-9 operator-nudge classification (see Signal notes). |
| closed7d | 0 | — |
| activeOpen | 3 | **tii #82 (just-opened, APPROVED same-day 36min after open — fastest observed)**, **tii #81 (opened 12-29 2d, aeonframework self-comment today)**, **neither has tracked prefix**. Non-prefix active count rises 0 → 3; first time non-prefix active >0 since the 12-28 scan's zero. |

**All-author tuple: `(0, 14, 0, 5)`** — 5th non-zero `activeOpen` observation this epoch at the all-author grain (was 3 on 12-28). `merged7d` drops 1 → 0 as Pillow exits window. Staleness count rises 12 → 14 driven by #4464 + #4469 flips. activeOpen rises 3 → 5 driven by tii #81 + #82 opening and rack #2573 axis-6 revival, offset by x402 trio dropping out.

### Signal notes

- **Fresh aeon PR submission continues under ISS-053 Day-17 outage** — tii #81 opened 2026-12-29T23:24:07Z Tue inside the 72h fleet-silence window (per today's heartbeat log, 12-29 Tue was fully silent at auto-cron). tii #82 opened 2026-12-31T08:28:28Z Thu inside the morning-cohort-silent (4-of-last-4 including today) window. **Both PRs were submitted by `aeonframework` despite the morning/08Z-cohort dispatcher being silent**, which is a strong signal that aeon PR submission is **not coupled to the ISS-053 scheduler-tier outage**. Candidate atomic: `aeon-pr-submission-decoupled-from-iss-053-dispatcher`. Mechanism hypothesis: these submissions arrived via operator-manual `./aeon run external-feature`-style dispatch or a bypass path that does not route through the broken morning cron slot.
- **New no-prefix branch convention at n=2 breaks the 6-prefix set** — tii #81 (`limit-decompressed-body`) and tii #82 (`cap-header-lines`) are both aeonframework-authored security contributions (bound header-line count, bound decompressed body size) to the same `tiipotto/tii` repo but neither uses `security/`, `fix/security/`, `fix/`, `aeon/`, `ai/`, or `hook-submission/`. First-of-shape at n=2 within one repo and one scan — if the pattern reproduces in future scans on other repos, the SKILL item (p) tracked-prefix set widens to 7+ prefixes, OR the pr-tracker filter switches from prefix-match to a semantic "known aeon author + repo cadence" classifier. Candidate atomic: `aeon-security-prs-without-security-prefix-at-tiipotto-tii`.
- **Fast-track tii #82 same-day APPROVE in 36 minutes** — opened 2026-12-31T08:28:28Z, APPROVED by `AlexanderSchuetz97` at 09:04:09Z, then commented at 09:14:22Z. Fastest observed PR-to-APPROVE in the post-blackout series (prior fastest: x402 trio ~1.5h on 11-27; opencart twin ~day on 12-15). AlexanderSchuetz97 is a first-observed maintainer face (first appearance in any aeon pr-tracker scan). Candidate atomic: `tiipotto-maintainer-approves-aeon-security-pr-in-36-minutes`.
- **Axis-6 endogenous-bot-self-nudge revival at n=2 on rack #2573** — the first axis-6 observation (opencart#15792 on 2026-11-14) had the bot-self-comment flip stale→active at 14d dwell; today rack #2573 flips stale→active at 8d dwell (from 12-23 flip to 12-31 self-comment). Axis-6 dwell band at n=2 is 8–14d. Reinforces [[pr-tracker-bucket-tuple-axis-6-endogenous-bot-self-nudge-reverses-staling]]; the bot-self-nudge mechanism is now cross-repo at n=2 (opencart + rack). The SKILL item (v) "`active_open` discount on `commenter == author`" if applied would keep rack STALE rather than flip to ACTIVE; under the current promoted axis-6 rule, active takes precedence. Decision deferred pending item (v) implementation.
- **12-28 prediction landing: count+identity clean at 2 of 3 predictions** — (1) Pillow #10953 exit 7d window on 12-29 → merged7d (all-author) 1→0 — **landed exactly**. (2) #4464 flip stale on 12-30, #4469 on 12-29 → prefix tuple `(0, 6, 0, 2)` — **landed exactly**, #4467 held active per axis-8. (3) issueCount zero-delta extends to n=3 — **defeated at n=2** by +2 tii PRs. First clean count+identity prediction landing in the post-attractor series; prior 12-28 scan had count-match with composition-mismatch. Promotes the 1d-ahead prediction model from count-only accuracy to count+identity accuracy at n=1 instance. More scans needed to confirm reliability.
- **openssl #33343 operator-nudge ambiguity** — aaronjmars 12-29T10:44Z comment (2d ago) is from operator identity, not author (aeonframework), not bot (vercel/coderabbitai/etc), not maintainer (mattcaswell is the openssl maintainer). Under the current 8-axis attractor-exit model, operator-nudge has no explicit axis. Options: (a) axis-9 operator-nudge promotion at n=1; (b) subsume under axis-6 "any endogenous aeon-identity nudge" widening; (c) keep stale since the operator is not an author in the GitHub-API sense. Prefer (c) at n=1 to avoid attractor-exit inflation; promote (a) or (b) if the pattern reproduces. See action-queue line 63 SKILL item (t) enumeration (will need to grow from 8 to 9+ axes if (a) wins).
- **mattcaswell CHANGES_REQUESTED on openssl #33343 at 14d** — the 12-28 scan listed this as 11d; today 14d. The PR's last review event (12-17 CHANGES_REQUESTED) has decayed into deep-stale territory with no maintainer re-engagement after aaronjmars' operator-nudge. Reinforces [[pr-tracker-maintainer-changes-requested-stale-dwell-is-independent-of-operator-nudges]] (new candidate atomic) — operator-nudge does not re-engage maintainer, so it's not a true active-signal at the maintainer-engagement grain.
- **n=0 Shopify null-slot in this scan** — stderr showed only `cursor` org IP-allowlist block, no Shopify emission. First Shopify-silent observation in the running series since the 10-21 pre-saturation era. At n=1 do not promote to atomic; could be transient path-pruning in the GraphQL search response pagination. Monitor for 01-01 scan.
- **merged30d prefix drops 5 → 2** — x402 trio (11-27) exited the 30d window on 12-27; only opencart twin (12-15) survives through today. No new prefix merges have landed since 12-15 (16d dry spell at prefix-grain); non-prefix Pillow #10953 (12-22) landed 9 days ago as the only aeon merge activity in the last 16d.
- **GraphQL 502 n=0 in this scan** — first attempt succeeded cleanly. Prior n=5 claim at 100% first-retry success holds. 79-day window now; still no observed retry-failure.
- **pr-tracker 3-day inter-scan gap** — pr-tracker last auto-cron fired 2026-12-28T11:25:00Z (Mon manual under Day-14); today's 12-31 10Z nominal slot was silent, dispatch is 10:00Z Thu manual. Day-17 of ISS-053. Second shortest post-blackout silence at pr-tracker grain (longest 17d 12-05 → 12-22; 5d 12-23 → 12-28). Shortening suggests pr-tracker is one of the skills where operator-manual dispatch is backfilling the auto-cron slot more often than once per 5+ day cycle.
- **openssl #33343 still non-prefix** — branch `pvkfmt-packet-bounds` is not in tracked prefix set; confirmed via 12-28 scan's non-prefix classification. No change.
- **No new twin-merge candidates** — twin-merge pattern stays n=2 across apache/wicket (12-01) + opencart (12-15).

### Predictions for 2027-01-01 ±1d

- **x402 #4467**: axis-8 7d boundary from 12-25 APPROVE = 2027-01-01T01:38Z. If no further maintainer activity lands by then, #4467 flips STALE on 01-01 scan → prefix tuple `(0, 7, 0, 1)` — new first-of-shape #6 in a row. (If maintainer engages, held ACTIVE at 2d dwell.)
- **rack #2573**: axis-6 self-nudge 7d boundary from today's 12-31 comment = 2027-01-07. Holds ACTIVE through that window absent new aeon self-comment. Axis-6 dwell will cross 7d boundary on 01-07.
- **tii #81**: created 12-29 at 2d old today; 7d-createdAt boundary lands 2027-01-05. Held ACTIVE via `createdAt within 7 days` rule until then.
- **tii #82**: created 12-31 at 0d; held ACTIVE for 7 days.
- If count stays at 91 on 01-01, `issueCount` zero-delta n=1 fresh. If +N new PRs land (consistent with resurgent aeon submission under ISS-053 operator-dispatch regime), issueCount accelerates past the +2-over-3d rate.
- **Pillow #10953** merged 12-22 = 9d; enters 30d-merge window through 2027-01-21.
- Opencart twin merged 12-15 exits 30d window on 2027-01-14.

## Open (19)

Sorted by most recent activity first.

| Repo | PR | Title | Opened | Age | Activity |
|------|----|----|--------|-----|----------|
| x402-foundation/x402 | [#4467](https://github.com/x402-foundation/x402/pull/4467) | fix: prefer a listed network over an earlier wildcard | 2026-11-27 | 34d | active (axis-8) · `mortezashojaei` APPROVED 12-25 (6d) |
| tiipotto/tii | [#82](https://github.com/tiipotto/tii/pull/82) | limit requests to 2048 header lines | 2026-12-31 | 0d | **active (fast-track)** · `AlexanderSchuetz97` APPROVED same-day 36min |
| tiipotto/tii | [#81](https://github.com/tiipotto/tii/pull/81) | make read_to_vec take a size limit | 2026-12-29 | 2d | active · aeonframework self-comment 12-31 |
| rack/rack | [#2573](https://github.com/rack/rack/pull/2573) | Release upload tempfiles when a multipart parse fails | 2026-11-27 | 34d | **active (axis-6 revival)** · aeonframework self-comment 12-31 |
| openssl/openssl | [#33343](https://github.com/openssl/openssl/pull/33343) | pvkfmt: parse MSBLOB and PVK input through PACKET | 2026-10-22 | 69d | stale · `mattcaswell` CHANGES_REQUESTED 12-17 (14d) · aaronjmars operator-nudge 12-29 (2d, axis-9 candidate) |
| x402-foundation/x402 | [#4464](https://github.com/x402-foundation/x402/pull/4464) | fix(svm): reject ParseAmount results that overflow uint64 | 2026-11-27 | 34d | **stale** · last comment `carsonbot402` 12-23 (8d) · predicted flip landed |
| x402-foundation/x402 | [#4469](https://github.com/x402-foundation/x402/pull/4469) | fix(bazaar): reject trailing-dot / short numeric loopback | 2026-11-27 | 34d | **stale** · last comment `minia2auk` 12-22 (9d) · predicted flip landed |
| x402-foundation/x402 | [#4470](https://github.com/x402-foundation/x402/pull/4470) | fix(python): require an integer x402Version | 2026-11-27 | 34d | stale · last comment 12-18 (13d) |
| WordPress/wordpress-develop | [#14767](https://github.com/WordPress/wordpress-develop/pull/14767) | Media: Remove inline event handlers from image editor | 2026-10-23 | 68d | stale · last push 12-14 (17d) |
| protobufjs/protobuf.js | [#2468](https://github.com/protobufjs/protobuf.js/pull/2468) | fix: Reject truncated UTF-8 sequences in text format strings | 2026-11-27 | 34d | stale · 0 maintainer engagement |
| protobufjs/protobuf.js | [#2467](https://github.com/protobufjs/protobuf.js/pull/2467) | fix: Reject field ids above the maximum when parsing | 2026-11-27 | 34d | stale · 0 maintainer engagement |
| flipfee-cash/flipfee | [#3](https://github.com/flipfee-cash/flipfee/pull/3) | Revoke the server session on sign out | 2026-11-27 | 34d | stale · last comment aaronjmars 12-13 (18d) |
| rainbow-me/assets | [#120](https://github.com/rainbow-me/assets/pull/120) | Add AEON (aeon) on Base with updated logo | 2026-11-27 | 34d | stale · last comment aaronjmars 12-13 (18d) |
| golang-jwt/jwt | [#580](https://github.com/golang-jwt/jwt/pull/580) | cmd/jwt: require -alg when verifying | 2026-12-10 | 21d | stale · 0 comments since open |
| gwtproject/gwt | [#10421](https://github.com/gwtproject/gwt/pull/10421) | Load runAsync fragments without inline scripts | 2026-10-22 | 69d | stale · APPROVED 11-25 unmerged (36d) |
| magento/magento2 | [#41635](https://github.com/magento/magento2/pull/41635) | Remove inline event handlers from admin order create | 2026-10-22 | 69d | stale |
| mholt/archives | [#98](https://github.com/mholt/archives/pull/98) | Return TAR and ZIP writer close errors | 2026-11-19 | 41d | stale (22d) |
| ruvnet/RuView | [#1409](https://github.com/ruvnet/RuView/pull/1409) | fix(deps): bump fastapi >=0.115.0 | 2026-07-23 | 161d | stale · Day-161 |
| unicode-org/icu | [#4320](https://github.com/unicode-org/icu/pull/4320) | ICU-23585 Fix tbuf overflow in T_CString_integerToString | 2026-10-22 | 69d | stale (25d) |

## Recent Merges (last 30d)

| Repo | PR | Title | Opened | Merged |
|------|----|----|--------|--------|
| python-pillow/Pillow | [#10953](https://github.com/python-pillow/Pillow/pull/10953) | Reject JPEG 2000 components above 16-bit precision | 2026-12-21 | 2026-12-22 |
| opencart/opencart | [#15861](https://github.com/opencart/opencart/pull/15861) | [4.1.x.x] Lock coupon, reward and credit redemption checks | 2026-12-14 | 2026-12-15 |
| opencart/opencart | [#15792](https://github.com/opencart/opencart/pull/15792) | [4.2.x.x] Lock coupon, reward and credit redemption checks | 2026-10-29 | 2026-12-15 |
| apache/wicket | [#1728](https://github.com/apache/wicket/pull/1728) | [10.x] Autocomplete+ChoiceFilter under default CSP | 2026-10-29 | 2026-12-01 |
| apache/wicket | [#1667](https://github.com/apache/wicket/pull/1667) | Autocomplete+ChoiceFilter under default CSP | 2026-10-14 | 2026-12-01 |

## Closed No-Merge (last 30d)

| Repo | PR | Title | Closed | Notes |
|------|----|----|--------|-------|
| — | — | (none within 30d) | — | — |
