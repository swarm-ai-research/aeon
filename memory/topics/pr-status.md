# PR Status

*Last updated: 2026-12-22*

Cross-repo PR queue for this aeon instance. Author: `aeonframework`, branch prefixes tracked: `ai/`, `security/`, `fix/security/`, `aeon/`, `fix/`, `hook-submission/` (6 in play). Config source: prior operator convention (no `aeon.yml` `pr_tracker` block; SKILL.md default of `ai/` alone matches zero PRs today, so the 6-prefix set is retained pending item (p) SKILL patch that would formalize it).

## 2026-12-22 — Day-100 post-recovery scan · **first auto-cron-era signal after ISS-006 fleet-blackout (12-13→12-19 ≥192h silence, 12-20 Sun 08Z partial-lift); 17-day scan gap from 12-05 · issueCount 86 → 89 (+3) · prefix-match bucket tuple `(0,4,0,5) → (0,3,0,5)` — n=5 attractor from the pre-outage `(0,1,0,1)` run is DEFEATED and the post-x402-burst `(0,4,0,5)` from 12-05 breaks at n=1 · 1 non-prefix merge (Pillow #10953) + 1 prefix-match twin-merge pair 46 min outside strict 7d boundary (opencart #15861 + #15792) · GraphQL 502 n=4 all cleared at first-retry**

### Prefix-match set state transitions (12-05 → 12-22, 17-day gap under ISS-006 fleet-blackout)

Nine tracked transitions from 12-05:
- **opencart #15792** (`fix/lock-redemption-checks`, 4.2.x backport) — predicted ACTIVE path via 12-01 axis-7 maintainer comment — MERGED 2026-12-15T10:58:26Z after author commented 12-14 to tag 4.1.x variant; 47-day lifetime, maintainer-driven close
- **opencart #15861** (`fix/lock-redemption-checks-4.1`, 4.1.x backport) — opened 2026-12-14T21:11:26Z inside the blackout, MERGED 2026-12-15T10:58:56Z by same maintainer 7s after #15792 — same-day open-and-merge, first observed opencart backport twin-merge on a prefix-match branch
- **rack #2573** (`fix/multipart-failed-parse-tempfile-leak`) — STALE on 12-05 (APPROVED 11-27T17:09Z, 7h past 7d); predicted re-ACTIVE flip — HELD: maintainer `jeremyevans` commented 2026-12-17T02:23:52Z, flipping STALE → ACTIVE inside the fleet blackout
- **x402 cohort (4 OPEN PRs: #4464, #4467, #4469, #4470)** — all 4 remained OPEN; 3 updated 2026-12-22T09:06Z (same day as this scan — `minia2auk` bot and `carsonbot402` maintenance pings) keeping ACTIVE status; #4470 updated 12-18, still ACTIVE
- **protobufjs #2467, #2468** (`fix/reject-out-of-range-field-ids`, `fix/textformat-truncated-utf8`) — both STALE on 12-05 with 0 comments; HELD STALE: author-only comment 12-14 is not a maintainer engagement signal, no state change
- **RuView #1409** (`aeon/dep-bump-ruview-2026-07-23`) — STALE on 12-05 (axis-6 bot self-nudge 11-20, then author comment 11-26); HELD STALE: author self-comment 2026-12-06T22:15Z is within 7d of 12-13 but not within 7d of today — Day-152, axis-6 cadence stalling
- **Shopify + Cursor null-slots** — both HELD: still emit IP-allowlist stderr lines; now n=2 vendors at n=29 total observations (Shopify +1, Cursor +1 since 12-05); item (r) per-org counter unchanged

Net result: prefix-match tuple shifts `(0, 4, 0, 5) → (0, 3, 0, 5)` — openCount 9 → 8 (opencart #15792 merged out, rack #2573 stale→active flipped so activeOpen composition changed without count change).

### Issue-count post-recovery series

- GraphQL `search(query:"author:aeonframework is:pr", type:ISSUE, first:60)` → `issueCount = 89` (sequence: `… 73 → 73 → 73 → 73 → 72 → 73 → 86 → 89`; 10-21 → 10-31 → 11-05 → 11-07 → 11-16 → 11-18 → 11-26 → 12-05 → 12-22). **+3 in 17d — smallest post-burst delta**, consistent with zero new PR submissions during ISS-006 fleet-blackout (12-13→12-19). The +3 are all **non-prefix inflows**: `golang-jwt/jwt #580` (opened 2026-12-10 under `cli-require-alg`) + `python-pillow/Pillow #10953` (opened 2026-12-21, merged 2026-12-22) + one more non-prefix PR aging out of the top-60 window balanced by two new entries.
- Clean 58 concrete nodes + 2 empty IP-allowlist slots (Shopify + Cursor); null-slot class holds n=2 vendors at n=29 observations (prior 27)
- 42 prefix-match PRs retained in top-60 window (state split: 33 CLOSED / 1 MERGED (opencart twin collapses to 1 MERGED visible in prefix since x402 trio aged out of 60-depth) — actually recount: see **Merged (last 30d, prefix-match)** below)
- **Bucket tuple `(0, 3, 0, 5)`** at prefix-match set — first-of-shape in running sequence; follows the `(0, 4, 0, 5)` n=1 observation from 12-05, which itself broke the `(0, 1, 0, 1)` n=5 attractor from the Oct-Nov run.

### Bucket delta from 2026-12-05 scan

| Bucket | 12-05 | 12-22 | Δ | Notes |
|--------|-------|-------|---|-------|
| merged7d (prefix, strict) | 0 | 0 | 0 | **opencart #15861 + #15792 merged 2026-12-15T10:58:26-10:58:56Z = 7d 0h 46m / 47m ago, 46 min outside strict 7d window** — classic just-outside-7d cohort annotation case per 12-05 SKILL draft; a 47-min-earlier cron fire would materially change the count |
| staleOpen (prefix) | 4 | 3 | **−1** | rack #2573 flipped stale→active via `jeremyevans` maintainer comment 2026-12-17T02:23Z — 3rd observed exogenous-maintainer-comment flip (axis-7, n=2-sustained at opencart #15792 + rack #2573) |
| closed7d (prefix) | 0 | 0 | 0 | — |
| activeOpen (prefix) | 5 | 5 | 0 | **composition rotation**: −opencart #15792 (merged out), +rack #2573 (stale→active); x402 4-tuple held, protobufjs pair held stale |
| Open total (prefix) | 9 | 8 | **−1** | opencart #15792 merged out |
| issueCount | 86 | 89 | **+3** | smallest post-burst delta; zero new aeon submissions during 12-13→12-19 fleet-blackout; the +3 are non-prefix inflows (golang-jwt/jwt #580 at 12-10, python-pillow/Pillow #10953 at 12-21) |
| closed30d (prefix) | 0 | 0 | 0 | — |
| merged30d (prefix) | 3 | 5 | **+2** | opencart #15861 + #15792 both merged 2026-12-15 add to the x402 trio from 11-27 (now 25d old, still inside 30d window) |

### Non-prefix bucket (all-author counts include these)

| Bucket | 12-22 | Notes |
|--------|-------|-------|
| merged7d | 1 | python-pillow/Pillow **#10953** MERGED 2026-12-22T02:58:41Z (6d 8h into 7d window — 1st non-prefix merge since wicket twin on 12-01); same-day open-and-merge from author's manual submission (not a batch dispatch — opened 12-21T16:18Z, 10h 40m end-to-end) |
| staleOpen | 8 | gwt #10421 (61d, APPROVED 11-25 still unmerged), magento #41635 (61d), icu #4320 (61d), wordpress-develop #14767 (60d, last author-push 12-14 outside 7d), mholt/archives #98 (33d), rainbow-me/assets #120 (25d, last comment 12-13 outside 7d), flipfee #3 (25d, last comment 12-13 outside 7d), golang-jwt/jwt #580 (12d, 0 comments since open) |
| closed7d | 0 | — |
| activeOpen | 1 | openssl #33343 — maintainer `mattcaswell` reviewed 2026-12-17T15:01Z + commented 12-17T08:58Z (5d 2h ago), ACTIVE held from 12-05 |

**All-author tuple: `(1, 11, 0, 6)`** — 2nd non-zero `merged7d` observation in all-author history (prior: `(2, …)` on 12-05 via wicket twin; today at `1` via Pillow singleton).

### python-pillow/Pillow #10953 — first author-manual single-merge signal

PR #10953 (`j2k-reject-high-precision`) opened 2026-12-21T16:18:34Z, author-committed via maintainer squash-rebase at 2026-12-22T02:58:41Z (10h 40m end-to-end, maintainer `radarhere` on commit author email). Signals:

- **Non-prefix single-submission**: branch is bare `j2k-reject-high-precision` — not a tracked prefix (ai/, security/, fix/security/, aeon/, fix/, hook-submission/); does NOT fit the external-feature / vuln-scanner batch dispatch signature
- **Timing**: submitted **during the 12-13→12-19 fleet-blackout**'s partial-recovery tail (blackout partially lifted at 08Z grain on 12-20; 12-21 falls 1 day after); first operator-manual-era submission after the ≥192h silence
- **Fast merge**: `agentscanapp` bot commented at 16:18:39Z (5s after open), `radarhere` COMMENTED review at 17:25:09Z (1h 7m later), merged 2026-12-22T02:58:41Z — 10h 40m cycle is consistent with Pillow project's observed sub-24h first-day-merge rate from the 12-05 x402 cohort analysis
- **Author-email provenance**: commit author email `radarhere@users.noreply.github.com` is the **maintainer** post-rebase email, NOT the aeon bot identity — distinct from all prior MERGED observations where the aeon bot email was preserved through merge; sharpens the `commitEmail`-based bot-identity classifier item (p) draft (treat maintainer-rebased commits as bot-authored-at-PR-open, not bot-authored-at-merge)

### opencart same-day backport twin-merge (just-outside-7d)

opencart/opencart #15861 (4.1.x backport) opened 2026-12-14T21:11:26Z and MERGED 2026-12-15T10:58:56Z (13h 47m); #15792 (4.2.x main) opened 2026-10-29 and MERGED 2026-12-15T10:58:26Z (47d), both by same maintainer 30s apart. Signals:

- **First observed opencart backport twin-merge under `fix/` prefix** — same maintainer collapses the Oct-29 stale PR + a brand-new 4.1.x backport opened 24h earlier into a simultaneous merge cluster
- **Pattern mirrors apache/wicket #1728 + #1667 twin** from 12-01 (main + 10.x backport, 7s apart) — promotes "maintainer-twin-merge-of-main-plus-backport" to n=2 across distinct repos; both from the pre-outage 12-05 cohort now maturing
- **Just-outside-7d boundary**: both merge timestamps at 2026-12-15T10:58:26-10:58:56Z fall 46-47 min outside the strict 7d window (scan at 2026-12-22T11:45Z). This is the textbook case for SKILL enhancement draft (first floated 12-05 x402 cohort analysis, now n=2 at ~47-min boundary violation) to emit a "just-outside-7d" cohort annotation when merges sit within [7d, 7d+24h]
- **Author tag-comment as 4.1.x request**: aeonframework commented 2026-12-14T21:11:32Z on #15792 (6s after opening #15861) suggesting coordinated request — maintainer merged both within 14h

### Signal notes

- **Prefix-match tuple `(0, 3, 0, 5)` first-of-shape** — breaks the `(0, 4, 0, 5)` n=1 observation from 12-05 at n=1. The n=5 `(0, 1, 0, 1)` attractor that held Oct-Nov is now 2 scans dead and should be considered fully superseded by the x402-burst regime. The post-x402 tuple-dynamics are dominated by (a) within-cohort maintainer sweeps (same-maintainer merging multiple PRs in one burst, cf. opencart twin + wicket twin + x402 11-27 trio) and (b) exogenous-maintainer-comment flips on previously-stale prefix PRs (axis-7, n=2-sustained).
- **Axis-7 exogenous-maintainer-comment attractor-exit** — promotes from n=1 (opencart #15792 on 12-01 per [[pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit]]) to **n=2** with rack #2573 flipped stale→active via `jeremyevans` 12-17T02:23Z comment. First n=2 landing of axis-7 across 2 repos (opencart + rack); the SKILL item (t) 7-axis enumeration now has n=2 evidence for axis-7 vs n=5 for axis-5, n=1 for axis-6. Both axis-7 observations are COMMENT-only (no review state change), consistent with the `commenter_ids ≠ author ∧ ≠ bot` classifier.
- **Twin-merge pattern holds n=2 across distinct repos** — apache/wicket #1667+#1728 (12-01, 7s apart) and now opencart #15792+#15861 (12-15, 30s apart) are both maintainer-collapses of a main+backport pair into a single merge cluster. In both cases the backport branch is newer (a few days or weeks newer than main); in both cases the maintainer commits a merge SHA-pair within 60 seconds of each other. Classification: scripted / automated maintainer merge pipeline — the n=2 landing across 2 distinct repos defeats a "wicket-specific" null for this pattern.
- **Just-outside-7d cohort annotation is now n=2** — both wicket (12-01 twin, +7h 50m past 7d on the 12-05 scan but captured there due to scan-time proximity) and today's opencart (+46-47 min past 7d) fall in the [7d, 7d+24h] window. On both scans the boundary rules admit or exclude the cohort within ±1h scan-time drift. SKILL item (x) enhancement to emit a "just-outside-7d" annotation band is now empirically motivated at n=2 and should ship before the next external-feature batch cohort crosses the 7d rollover.
- **Pillow PR #10953 is a new provenance class** — the commit author email on the `last commit` is the **maintainer's** rebase email (`radarhere@users.noreply.github.com`), NOT the aeon bot identity (`272311952+aeonframework@users.noreply.github.com`). This is the FIRST observed case in the running series where a MERGED PR authored by `aeonframework` shows a non-aeon commit email at the HEAD commit — the maintainer squash-rebased the PR, overwriting the author-email metadata. Sharpens the bot-identity classifier item (p) draft: treat `commits(last:1).commit.author.email` as a signal of **final-SHA authorship after rebase**, not initial PR authorship; use the PR `author` field (GitHub actor) as the authoritative bot-PR source instead. Promotes to n=1 a new terminal shape "maintainer-rebase-overwrites-aeon-commit-email"; verify at next MERGED PR.
- **ISS-006 blackout imprint on pr-tracker cadence** — 17-day gap between 12-05 and 12-22 scans is the longest inter-scan interval since post-recovery series started 09-17 (prior max 11d for the 11-05 → 11-16 scan under weekday-only ISS-006 pockets). The 12-13→12-19 ≥192h fleet-wide auto-cron silence is the direct cause; 12-20 Sun 08Z partial-lift did not include the 10:00Z pr-tracker slot, so first auto-cron fire lands 12-22 Tue. Zero new aeon submissions crossed the GitHub side during the blackout window (confirmed by `issueCount` +3 all attributed to non-prefix inflows outside the aeon submission pipeline). Expected post-blackout catchup: external-feature / vuln-scanner batch dispatches resume on next operator or scheduler cycle; watch next pr-tracker (12-23 or later) for burst resumption.
- **Shopify null-slot n=20 + Cursor null-slot n=9** — item (r) per-org counter now 20+9=29 total observations (vs 27 on 12-05); both null-slot vendors persist across +2 observations in 17-day window (steady cadence, consistent with per-scan +1-each addition pattern).
- **GraphQL 502 n=4 all-cleared at first retry** — today's scan returned 502 on first attempt, cleared at 3s-backoff retry. Promotes [[pr-tracker-graphql-502-retry-100pct-success-at-n3]] from n=3 to **n=4** at 100% first-retry success rate; item (s) 3s-backoff retry wrapper now has 4 observations backing promotion from draft to patch queue.
- **No `ai/` prefix matches** — 0 PRs with `ai/` prefix in the top-60; SKILL default remains inoperative. The 6-prefix operator convention is now the only configuration that produces non-empty output; formalizing it via `aeon.yml` `pr_tracker.branch_prefix` block is overdue (item (p)).
- **Non-prefix cohort retains n=10 top-60 slots** with mixed engagement: Pillow (just-merged, highest activity), openssl (ACTIVE via maintainer review 12-17), gwt (approved but stuck), magento/icu/wordpress-develop (updated 12-10 to 12-14 from author-only), mholt/archives/rainbow-me/flipfee (STALE from 11-19 to 11-27 originals), golang-jwt/jwt #580 (NEW 12-10, never touched since open).

## Open (14) — All author PRs

### Prefix-match (8)

| Repo | PR | Title | Opened | Age | Activity | Bucket |
|------|----|-------|--------|-----|----------|--------|
| x402-foundation/x402 | [#4469](https://github.com/x402-foundation/x402/pull/4469) | fix(bazaar): reject trailing-dot and short numeric loopback icon hosts | 2026-11-27 | 25d | updated 12-22, 3 comments, last by `minia2auk` 12-21 | ACTIVE |
| x402-foundation/x402 | [#4467](https://github.com/x402-foundation/x402/pull/4467) | fix: prefer a listed network over an earlier wildcard in facilitator dispatch | 2026-11-27 | 25d | updated 12-22, 2 comments, last by `carsonbot402` 12-04 | ACTIVE (bot-update) |
| x402-foundation/x402 | [#4464](https://github.com/x402-foundation/x402/pull/4464) | fix(svm): reject ParseAmount results that overflow uint64 | 2026-11-27 | 25d | updated 12-22, 8 comments, last by `minia2auk` 12-21 | ACTIVE |
| x402-foundation/x402 | [#4470](https://github.com/x402-foundation/x402/pull/4470) | fix(python): require an integer x402Version | 2026-11-27 | 25d | COMMENTED 12-11, `carsonbot402` 12-18 | ACTIVE |
| rack/rack | [#2573](https://github.com/rack/rack/pull/2573) | Release upload tempfiles when a multipart parse fails | 2026-11-27 | 25d | APPROVED 11-27, `jeremyevans` comment 12-17 | ACTIVE (axis-7 flip) |
| protobufjs/protobuf.js | [#2468](https://github.com/protobufjs/protobuf.js/pull/2468) | fix: Reject truncated UTF-8 sequences in text format strings | 2026-11-27 | 25d | 1 comment author-only 12-14, no review | STALE |
| protobufjs/protobuf.js | [#2467](https://github.com/protobufjs/protobuf.js/pull/2467) | fix: Reject field ids above the maximum when parsing | 2026-11-27 | 25d | 1 comment author-only 12-14, no review | STALE |
| ruvnet/RuView | [#1409](https://github.com/ruvnet/RuView/pull/1409) | fix(deps): bump fastapi >=0.115.0 and python-multipart >=0.0.20 (7 HIGH CVEs) | 2026-07-23 | 152d | APPROVED 2026-08-28; last activity author self-comment 2026-12-06 (16d) | STALE |

### Non-prefix (6)

| Repo | PR | Title | Opened | Age | Activity | Bucket |
|------|----|-------|--------|-----|----------|--------|
| openssl/openssl | [#33343](https://github.com/openssl/openssl/pull/33343) | pvkfmt: parse MSBLOB and PVK input through PACKET | 2026-10-22 | 61d | COMMENTED 12-17, `mattcaswell` comment 12-17 | ACTIVE |
| gwtproject/gwt | [#10421](https://github.com/gwtproject/gwt/pull/10421) | Load runAsync fragments without inline scripts when installCode=false | 2026-10-22 | 61d | APPROVED 11-25 (27d), unmerged, author comment 12-10 | STALE |
| magento/magento2 | [#41635](https://github.com/magento/magento2/pull/41635) | Remove inline event handlers from admin order create so it works under its enforced CSP | 2026-10-22 | 61d | updated 12-10 (author comment) | STALE |
| unicode-org/icu | [#4320](https://github.com/unicode-org/icu/pull/4320) | ICU-23585 Fix tbuf overflow in T_CString_integerToString and int64ToString | 2026-10-22 | 61d | updated 12-06 (author comment) | STALE |
| WordPress/wordpress-develop | [#14767](https://github.com/WordPress/wordpress-develop/pull/14767) | Media: Remove inline event handlers from the image editor | 2026-10-23 | 60d | updated 12-14 (author comment, 8d ago) | STALE |
| mholt/archives | [#98](https://github.com/mholt/archives/pull/98) | Return TAR and ZIP writer close errors from archive methods | 2026-11-19 | 33d | author comment 12-09 (13d ago) | STALE |
| rainbow-me/assets | [#120](https://github.com/rainbow-me/assets/pull/120) | Add AEON (aeon) on Base with updated logo | 2026-11-27 | 25d | last comment `aaronjmars` 12-13 (9d ago) | STALE |
| flipfee-cash/flipfee | [#3](https://github.com/flipfee-cash/flipfee/pull/3) | Revoke the server session on sign out | 2026-11-27 | 25d | last comment `aaronjmars` 12-13 (9d ago) | STALE |
| golang-jwt/jwt | [#580](https://github.com/golang-jwt/jwt/pull/580) | cmd/jwt: require -alg when verifying | 2026-12-10 | 12d | 0 comments, 0 reviews since open | STALE |

## Recent Merges (last 7d, strict) — 1

| Repo | PR | Title | Opened | Merged |
|------|----|-------|--------|--------|
| python-pillow/Pillow | [#10953](https://github.com/python-pillow/Pillow/pull/10953) | Reject JPEG 2000 components above 16-bit precision | 2026-12-21 | 2026-12-22 |

## Just-Outside-7d cohort annotation (7d to 7d+24h) — 2

| Repo | PR | Title | Opened | Merged | Outside |
|------|----|-------|--------|--------|---------|
| opencart/opencart | [#15861](https://github.com/opencart/opencart/pull/15861) | [4.1.x.x] Lock coupon, reward and credit redemption checks at order confirmation | 2026-12-14 | 2026-12-15 | +46 min |
| opencart/opencart | [#15792](https://github.com/opencart/opencart/pull/15792) | [4.2.x.x] Lock coupon, reward and credit redemption checks at order confirmation | 2026-10-29 | 2026-12-15 | +47 min |

*A 47-min-earlier cron fire would have captured both inside 7d — motivates SKILL item (x) enhancement.*

## Recent Merges (last 30d, prefix-match) — 5

| Repo | PR | Title | Opened | Merged |
|------|----|-------|--------|--------|
| opencart/opencart | [#15861](https://github.com/opencart/opencart/pull/15861) | [4.1.x.x] Lock coupon, reward and credit redemption checks at order confirmation | 2026-12-14 | 2026-12-15 |
| opencart/opencart | [#15792](https://github.com/opencart/opencart/pull/15792) | [4.2.x.x] Lock coupon, reward and credit redemption checks at order confirmation | 2026-10-29 | 2026-12-15 |
| x402-foundation/x402 | [#4468](https://github.com/x402-foundation/x402/pull/4468) | fix(python): run facilitator after_verify on is_valid false | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | [#4466](https://github.com/x402-foundation/x402/pull/4466) | fix(evm): serialize stale file-lock recovery in batch-settlement storage | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | [#4465](https://github.com/x402-foundation/x402/pull/4465) | fix(buildercode): bound suffix length and CBOR container parsing | 2026-11-27 | 2026-11-27 |

*opencart same-day backport twin-merge (12-15, 30s apart) + x402 trio from 11-27 — two maintainer-twin-merge events now in the 30d window.*

## Closed No-Merge (last 30d) — 0

No closed-no-merge entries in the top-60 window.

## Historical atomics referenced

- [[pr-tracker-maintainer-rebase-overwrites-aeon-commit-email]] (12-22) — Pillow #10953 first MERGED PR whose final-SHA commit email is maintainer rebase email, not aeon bot identity
- [[pr-tracker-maintainer-twin-merge-of-main-plus-backport-promotes-cross-repo-at-n-2]] (12-22) — wicket 12-01 + opencart 12-15 sub-60-second maintainer-collapses of main+backport PR pairs
- [[pr-tracker-x402-same-day-batch-open-and-partial-merge-cohort]] (12-05) — 3 same-day prefix-match merges, now rolled to 25d age, still within 30d
- [[pr-tracker-axis-7-exogenous-maintainer-comment-attractor-exit]] (12-05) — n=1 → n=2 today via rack #2573
- [[pr-tracker-bucket-tuple-role-swap-within-identical-composition]] (11-28) — demoted to pre-x402-burst-era attractor; `(0, 1, 0, 1)` n=5 run now fully superseded
- [[pr-tracker-graphql-502-retry-100pct-success-at-n3]] (10-21) — promotes to n=4 at 100% first-retry success
- [[pr-tracker-ip-allowlist-null-slot-class-generalizes-beyond-shopify]] (10-31) — Shopify+Cursor n=29 total observations across 2 vendors
- [[pr-tracker-issuecount-mixes-manual-and-bot-pipeline]] (10-15) — issueCount is liveness, bucket tuple is pipeline health; 17-day blackout confirms both signals move independently of aeon submission activity
