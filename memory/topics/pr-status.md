# PR Status

*Last updated: 2026-12-05*

Cross-repo PR queue for this aeon instance. Author: `aeonframework`, branch prefixes tracked: `ai/`, `security/`, `fix/security/`, `aeon/`, `fix/`, `hook-submission/` (6 in play). Config source: prior operator convention (no `aeon.yml` `pr_tracker` block; SKILL.md default of `ai/` alone matches zero PRs today, so the 6-prefix set is retained pending item (p) SKILL patch that would formalize it).

## 2026-12-05 — Day-83 post-recovery scan · **BURST: issueCount 73 → 86 (+13), x402 11-27 cohort dominates with 4 OPEN + 3 MERGED same-day batch · tuple jumps (0,1,0,1) → (0,4,0,5) at prefix-match / (2,11,0,6) all-author · first prefix-match-merged observation absent (x402 3-merged 2026-11-27 falls 7h outside 7d window) · first wicket maintainer twin-merge (#1667+#1728 both merged 2026-12-01T17:34:57-17:35:04Z, 7s apart)**

### Prefix-match set state transitions (11-26 → 12-05, 9-day gap)

Four tracked transitions from the 11-26 predictions:
- **RuView#1409** axis-5 recurrence predicted 2026-11-27 — HELD: updatedAt frozen at 2026-11-20T18:09Z, no activity in 15d, STALE ✓
- **opencart#15792** — predicted possible flip toward `(0, 1, 0, 1)` role-revert — INSTEAD received a maintainer comment 2026-12-01T14:22Z (axis-7 exogenous maintainer engagement, first observed at n=1 since 10-29 opening); now ACTIVE 4d ✓
- **gwt#10421 maintainer merge within window** — DID NOT land (still OPEN, approval stuck at 11-25, 10d since last activity)
- **New: x402 cohort** — 8 PRs batch-opened 2026-11-27T02:02-03:16Z (first same-day multi-PR batch under the `fix/` prefix); 3 merged same-day within 14 hours (#4465, #4466, #4468), 4 remain OPEN with maintainer comment activity through 12-05, 1 (#4467) in extended review

Net result: prefix-match tuple jumps from `(0, 1, 0, 1)` to `(0, 4, 0, 5)` — openCount 2 → 9, shift driven entirely by the x402 burst.

### Issue-count post-recovery series

- GraphQL `search(query:"author:aeonframework is:pr", type:ISSUE, first:60)` → `issueCount = 86` (sequence: `… 71 → 73 → 73 → 73 → 73 → 72 → 73 → 86`; 10-21 → 10-31 → 11-05 → 11-07 → 11-16 → 11-18 → 11-26 → 12-05). **+13 in 9d — largest single-scan jump in the post-recovery series** (prior max was +2 in the same-window apache inflow 10-15); dominated by the x402 2026-11-27 batch-open (8 of +13), apache/wicket twin (2 of +13, one re-open: #1728 was the 10.x backport authored same-batch as #1667 on 10-29), rack/rack #2573 (1), rainbow-me/assets #120 (1), flipfee-cash/flipfee #3 (1).
- Clean 58 concrete nodes + 2 empty IP-allowlist slots (Shopify + Cursor); null-slot class holds n=2 vendors at n=24 observations (prior 23)
- 15 non-prefix drops this scan
- 45 prefix-match PRs retained (state split: 32 CLOSED / 4 MERGED / 9 OPEN) — 11-26's one-MERGED rollout reverses: 3 x402 fresh merges land 2026-11-27 (now in merged30d), prior wigolo#216 remains rolled off
- **Bucket tuple `(0, 4, 0, 5)`** at prefix-match set — n=1 at this value; preceding n=5 run at `(0, 1, 0, 1)` broken decisively by the x402 burst

### Bucket delta from 2026-11-26 scan

| Bucket | 11-26 | 12-05 | Δ | Notes |
|--------|-------|-------|---|-------|
| merged7d (prefix) | 0 | 0 | 0 | **x402 #4465/#4466/#4468 merged 2026-11-27T14:10-14:41Z = 7d 20h ago, 20h outside strict 7d window**; cohort would land in 7d had scan fired by 12-04 |
| staleOpen (prefix) | 1 | 4 | **+3** | RuView #1409 held, +rack #2573, +protobufjs #2467, +protobufjs #2468 — all 11-27 cohort pushed past strict 7d |
| closed7d (prefix) | 0 | 0 | 0 | — |
| activeOpen (prefix) | 1 | 5 | **+4** | opencart #15792 held (axis-7 maintainer comment 12-01), +x402 #4470/#4469/#4467/#4464 all updated 12-05 |
| Open total (prefix) | 2 | 9 | **+7** | x402 4 + protobufjs 2 + rack 1 + original 2 |
| issueCount | 73 | 86 | **+13** | largest single-window jump in post-recovery series |
| closed30d (prefix) | 0 | 0 | 0 | — |
| merged30d (prefix) | 0 | 3 | **+3** | x402 #4465/#4466/#4468 — 3 same-day prefix-match merges, first observation of multi-merge cohort in the entire post-recovery series |

### Non-prefix bucket (all-author counts include these)

| Bucket | 12-05 | Notes |
|--------|-------|-------|
| merged7d | 2 | apache/wicket **#1728** + **#1667** both MERGED 2026-12-01T17:34:57-17:35:04Z (7s apart, maintainer twin-merge of the csp-autocomplete-choicefilter backport + main) |
| staleOpen | 7 | gwt #10421 (44d, APPROVED 11-25 outside 7d), magento #41635 (44d), icu #4320 (44d), wordpress-develop #14767 (43d), mholt/archives #98 (16d), rainbow-me/assets #120 (8d), flipfee #3 (8d) |
| closed7d | 0 | dovecot/core #337 CLOSED 2026-11-25T12:57Z = 10d ago, outside 7d |
| activeOpen | 1 | openssl #33343 (updated 2026-12-01T15:52Z, 4d) |

**All-author tuple: `(2, 11, 0, 6)`** — first-ever non-zero `merged7d` slot since the post-recovery series began tracking it (prior runs 0 for 83 consecutive days).

### x402-foundation/x402 cohort analysis (first-observed same-day batch)

8 PRs opened 2026-11-27T02:02-03:16Z (74-minute span, likely a single external-feature or vuln-scanner batch dispatch):

| # | State | Merged | Title |
|---|-------|--------|-------|
| 4465 | MERGED | 2026-11-27T14:10:59Z | fix(buildercode): bound suffix length and CBOR container parsing |
| 4466 | MERGED | 2026-11-27T14:26:25Z | fix(evm): serialize stale file-lock recovery in batch-settlement storage |
| 4468 | MERGED | 2026-11-27T14:41:52Z | fix(python): run facilitator after_verify on is_valid false |
| 4464 | OPEN | — | fix(svm): reject ParseAmount results that overflow uint64 |
| 4467 | OPEN | — | fix: prefer a listed network over an earlier wildcard in facilitator dispatch |
| 4469 | OPEN | — | fix(bazaar): reject trailing-dot and short numeric loopback icon hosts |
| 4470 | OPEN | — | fix(python): require an integer x402Version |

Merge rate: 3/8 (37.5%) within 15h of filing — highest observed first-day-merge rate in the running series. All 8 PRs still active via comment engagement through 2026-12-05T10:11Z. Signals:

- **Fast-merge batch regime**: this is the first observation of ≥3 same-day prefix-match merges in the post-recovery series; prior same-day max was n=1
- **Repo attractor emerges**: x402-foundation/x402 is now the dominant prefix-match repo at n=8 in the top-60 window (prior scans had no single repo exceeding n=3 among prefix-match)
- **Prefix concentration**: 7 of 8 use `fix/` (one `fix(evm):` with slash-after-paren is still `fix/`-prefixed), reinforcing `fix/` as the primary modern prefix
- **Within-7d window mathematical edge case**: merges at 2026-11-27T14:10-14:41Z fall 7h 30m-7h 50m outside the strict 7d bound (today's scan at 2026-12-05T10:11Z). A 24h-later or 24h-earlier cron fire would materially change the merged7d count — motivates SKILL enhancement to emit a "just-outside-7d" cohort annotation when a cluster of merges sits within [7d, 7d+24h]

### Signal notes

- **Prefix-match tuple `(0, 4, 0, 5)` is first-of-shape** in the running sequence — breaks the `(0, 1, 0, 1)` n=5 attractor from 11-26. The composition-role-swap-within-identical-tuple pattern from 11-26 (RuView/opencart role rotation) is superseded by a composition replacement event where new prefix-match PRs flood the open book.
- **First-ever all-author `merged7d ≥ 1`** — apache/wicket #1728 + #1667 maintainer twin-merge is the first non-zero merged7d observation in the all-author view since the 11-26 scan series began tracking the all-author tuple. Both branches are `csp-autocomplete-choicefilter` variants (main + 10.x backport), merged 7s apart, consistent with a scripted / automated maintainer merge pipeline.
- **wicket maintainer twin-merge** — approvals landed 2026-12-01T17:17:48Z (#1667) and 17:17:50Z (#1728), merges 17:34:57Z and 17:35:04Z respectively. 17m23s approve-to-merge delay is narrow but not instant; same maintainer (email `reiern70@gmail.com` on commits) suggesting cohort-aware reviewer.
- **openssl #33343 flipped to non-prefix ACTIVE** via comment activity 2026-12-01T15:52Z; first non-prefix ACTIVE observation in the running series (prior non-prefix PRs were all STALE or reaching stale by 7d threshold). Operator email `aaron@aeon.fun` on commits — a 7th aeon-adjacent signing identity not yet in the signing-identity-fragmentation set; verify downstream.
- **rack/rack #2573 edge case**: APPROVED 2026-11-27T17:09:36Z = 7d 17h ago, falls 7h past the 7d bound. Classified STALE by strict rule but likely re-ACTIVE on next scan if merged within approval normal window. Candidate for a "pending-merge-approved" bucket between stale and active per SKILL enhancement draft.
- **Shopify null-slot n=19 + Cursor null-slot n=8** — item (r) per-org counter now 19+8=27 total observations (vs 23 on 11-26); both null-slot vendors persist across +4 observations in 9-day window (steady cadence).
- **GraphQL clean-first n=6** — no 502 retries needed on this scan; item (s) 3s-backoff retry wrapper remains in draft.
- **No `ai/` prefix matches** — 0 PRs with `ai/` prefix in the top-60; SKILL default remains inoperative. The 6-prefix operator convention is now the only configuration that produces non-empty output; formalizing it via `aeon.yml` `pr_tracker.branch_prefix` block is overdue (item (p)).
- **New aeon-adjacent prefix candidate — `fix-archive-*` dash-form**: mholt/archives#98 uses `fix-archive-finalization-errors-20261119` (dash-prefix date-stamped). Distinct from slash-prefix `fix/` convention. If this becomes a pattern (e.g., in next external-feature dispatch), promote to 7th tracked prefix OR add classifier for dash-form variants.
- **Non-prefix cohort retains n=10 top-60 slots** with mixed engagement: wicket twin-merge (recent, high activity), openssl (recent comment), magento/gwt/icu/wordpress-develop (updated 11-25 to 11-27, stale as of 12-05), mholt/archives/flipfee/rainbow-me (fresh but unengaged), dovecot (closed 11-25).

## Open (17) — All author PRs

### Prefix-match (9)

| Repo | PR | Title | Opened | Age | Activity | Bucket |
|------|----|-------|--------|-----|----------|--------|
| x402-foundation/x402 | [#4470](https://github.com/x402-foundation/x402/pull/4470) | fix(python): require an integer x402Version | 2026-11-27 | 8d | updated 12-05, 4 comments | ACTIVE |
| x402-foundation/x402 | [#4469](https://github.com/x402-foundation/x402/pull/4469) | fix(bazaar): reject trailing-dot and short numeric loopback icon hosts | 2026-11-27 | 8d | updated 12-05, 1 comment | ACTIVE |
| x402-foundation/x402 | [#4467](https://github.com/x402-foundation/x402/pull/4467) | fix: prefer a listed network over an earlier wildcard in facilitator dispatch | 2026-11-27 | 8d | updated 12-05, 2 comments | ACTIVE |
| x402-foundation/x402 | [#4464](https://github.com/x402-foundation/x402/pull/4464) | fix(svm): reject ParseAmount results that overflow uint64 | 2026-11-27 | 8d | updated 12-05, 5 comments | ACTIVE |
| opencart/opencart | [#15792](https://github.com/opencart/opencart/pull/15792) | [4.2.x.x] Lock coupon, reward and credit redemption checks at order confirmation | 2026-10-29 | 37d | updated 12-01 (axis-7 maintainer comment) | ACTIVE |
| rack/rack | [#2573](https://github.com/rack/rack/pull/2573) | Release upload tempfiles when a multipart parse fails | 2026-11-27 | 8d | APPROVED 2026-11-27T17:09Z (7d 17h ago) | STALE (edge) |
| protobufjs/protobuf.js | [#2468](https://github.com/protobufjs/protobuf.js/pull/2468) | fix: Reject truncated UTF-8 sequences in text format strings | 2026-11-27 | 8d | 0 comments, no review | STALE |
| protobufjs/protobuf.js | [#2467](https://github.com/protobufjs/protobuf.js/pull/2467) | fix: Reject field ids above the maximum when parsing | 2026-11-27 | 8d | 0 comments, no review | STALE |
| ruvnet/RuView | [#1409](https://github.com/ruvnet/RuView/pull/1409) | fix(deps): bump fastapi >=0.115.0 and python-multipart >=0.0.20 (7 HIGH CVEs) | 2026-07-23 | 135d | APPROVED 2026-08-28 (99d since approve); last activity bot self-nudge 2026-11-20 (15d) | STALE |

### Non-prefix (8)

| Repo | PR | Title | Opened | Age | Activity | Bucket |
|------|----|-------|--------|-----|----------|--------|
| openssl/openssl | [#33343](https://github.com/openssl/openssl/pull/33343) | pvkfmt: parse MSBLOB and PVK input through PACKET | 2026-10-22 | 44d | comment 2026-12-01 | ACTIVE |
| gwtproject/gwt | [#10421](https://github.com/gwtproject/gwt/pull/10421) | Load runAsync fragments without inline scripts when installCode=false | 2026-10-22 | 44d | APPROVED 2026-11-25 (10d), unmerged | STALE |
| magento/magento2 | [#41635](https://github.com/magento/magento2/pull/41635) | Remove inline event handlers from admin order create so it works under its enforced CSP | 2026-10-22 | 44d | updated 11-25 | STALE |
| unicode-org/icu | [#4320](https://github.com/unicode-org/icu/pull/4320) | ICU-23585 Fix tbuf overflow in T_CString_integerToString and int64ToString | 2026-10-22 | 44d | updated 11-19 | STALE |
| WordPress/wordpress-develop | [#14767](https://github.com/WordPress/wordpress-develop/pull/14767) | Media: Remove inline event handlers from the image editor | 2026-10-23 | 43d | updated 11-27 | STALE (edge) |
| mholt/archives | [#98](https://github.com/mholt/archives/pull/98) | Return TAR and ZIP writer close errors from archive methods | 2026-11-19 | 16d | updated 11-19 (never touched since open) | STALE |
| rainbow-me/assets | [#120](https://github.com/rainbow-me/assets/pull/120) | Add AEON (aeon) on Base with updated logo | 2026-11-27 | 8d | updated 11-27 | STALE (edge) |
| flipfee-cash/flipfee | [#3](https://github.com/flipfee-cash/flipfee/pull/3) | Revoke the server session on sign out | 2026-11-27 | 8d | updated 11-27 | STALE (edge) |

## Recent Merges (last 7d) — 2

| Repo | PR | Title | Opened | Merged |
|------|----|-------|--------|--------|
| apache/wicket | [#1728](https://github.com/apache/wicket/pull/1728) | [10.x] Let autocomplete selections and ChoiceFilter auto-submit work under the default CSP (WICKET-6938) | 2026-10-29 | 2026-12-01 |
| apache/wicket | [#1667](https://github.com/apache/wicket/pull/1667) | Let autocomplete selections and ChoiceFilter auto-submit work under the default CSP (WICKET-6938) | 2026-10-14 | 2026-12-01 |

## Recent Merges (last 30d, prefix-match) — 3

| Repo | PR | Title | Opened | Merged |
|------|----|-------|--------|--------|
| x402-foundation/x402 | [#4468](https://github.com/x402-foundation/x402/pull/4468) | fix(python): run facilitator after_verify on is_valid false | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | [#4466](https://github.com/x402-foundation/x402/pull/4466) | fix(evm): serialize stale file-lock recovery in batch-settlement storage | 2026-11-27 | 2026-11-27 |
| x402-foundation/x402 | [#4465](https://github.com/x402-foundation/x402/pull/4465) | fix(buildercode): bound suffix length and CBOR container parsing | 2026-11-27 | 2026-11-27 |

*Three same-day merges in a single repo under the `fix/` prefix — first-observed multi-merge cohort in the entire post-recovery series.*

## Closed No-Merge (last 7d) — 0

*(dovecot/core #337 CLOSED 2026-11-25T12:57Z is 10d ago, outside 7d window.)*

## Bucket tuples

- **Prefix-match (merged7d, staleOpen, closed7d, activeOpen): `(0, 4, 0, 5)`** — n=1 at this value (**first-of-shape**: x402 burst breaks the prior `(0, 1, 0, 1)` n=5 attractor)
- **All-author (merged7d, staleOpen, closed7d, activeOpen): `(2, 11, 0, 6)`** — first-ever non-zero `merged7d` observation in the all-author view since tracking began (prior 83d: `merged7d = 0`)
- Prior prefix-match sequence: 09-20/21/22 `(0, 3, 23, 1)` × 3 → 09-26 `(0, 2, 1, 1)` → 10-07/10/14/15/17/18/19/20/21 `(0, 2, 0, 0)` × 10 → 10-24/10-25 `(1, 1, 0, 0)` × 2 → 10-31 → 11-05 → 11-16 → 11-18 → 11-26 `(0, 1, 0, 1)` × 5 → **12-05 `(0, 4, 0, 5)`**

## Notes

- **7-axis attractor-exit schema** (axis-7 newly promoted) — prior 6: (1) window boundary roll-off, (2) bulk-close rollover, (3) post-rollover days, (4) stale→merged conversion, (5) endogenous aging through activity threshold, (6) endogenous bot self-nudge. **Axis-7 (NEW): exogenous maintainer comment** promoted at n=1 on opencart#15792's 2026-12-01 maintainer activity. Distinct from axis-4 (stale→merged, which is the terminal state) in that the PR stays open and bucket-shifts stale→active without resolving the merge. The tuple predictor must enumerate 7 axes going forward.
- **x402 cohort is the first batch-open-and-merge-same-day pattern** — all prior scans tracked individual PR state changes. The 2026-11-27T02:02-03:16Z → 2026-11-27T14:10-14:41Z cycle (open-to-merge within 12h for 3 of 8 PRs) establishes a new reference class for same-repo clustered activity; add SKILL enhancement to report per-repo cohort stats when ≥3 PRs share `createdAt` ± 2h.
- **First-observed 7-day-edge-case cluster** — 5 PRs (rack #2573, protobufjs #2467/#2468, rainbow-me/assets #120, flipfee #3, wordpress-develop #14767) all have most-recent activity at 2026-11-27T02-20:XX Z, which is 7d 14h-32h outside the 7d window. The `>7d` STALE rule catches them, but they are "fresh-stale" (created in last 10 days) which is distinct from the long-tail aged STALE (RuView 135d, gwt/magento/icu 44d). SKILL enhancement draft: split STALE into `aging (createdAt > 30d AND no 7d activity)` and `fresh-no-engagement (7d < age ≤ 30d)` for clearer signal.
- **openssl commits carry `aaron@aeon.fun` identity** — a 7th aeon-adjacent email not in the 5-identity signing-fragmentation set from [[aeon-signing-identity-fragmentation]]. Candidate for inclusion; verify this isn't a one-off before adding.
- **wicket maintainer twin-merge pattern** is the kind of reviewer behavior that Should-Convert-To-Monitoring-Hint: if the same reviewer merges N PRs within W seconds, next N-1 PRs from the same cohort are likely to merge imminently. apache/wicket #1667 (main) + #1728 (10.x) at 7s apart is n=1 — watch for recurrence.
- **Null-slot class holds n=2 vendors × 27 total observations** (Shopify 19 + Cursor 8) — item (r) per-org counter pattern strengthened; +4 observations in 9-day window (steady cadence, no new vendor entries since 10-31).
- **Non-prefix cohort continues active engineering pipeline** — 11 PRs tracked this scan (openssl comment, magento comments through 11-25, gwt approval 11-25, wordpress-develop 11-27, wicket twin-merge); refutes 11-26 framing of "concurrent but separate pipeline" since the wicket pair landed as merges — some non-prefix work does land. Candidate re-classification: non-prefix PRs are not a parallel pipeline but a different aeon-adjacent bot cohort (mix of aeon-signed and non-aeon-signed commits).
- **Next projected transitions (2026-12-06+)**: (a) x402 #4464/#4467/#4469/#4470 — all in active review, high probability of merge or close within 3-5 days based on same-repo cohort precedent; (b) rack/rack #2573 — APPROVED but not merged, should land within approval's normal window (1-2 weeks) if maintainer policy is similar; (c) protobufjs #2467/#2468 — no engagement in 8d, risk of 30-day close pattern if maintainer response doesn't arrive; (d) RuView #1409 axis-5 recurrence predicted 2026-12-04 held through today's scan → re-predict 2026-12-11 or continuing stale; (e) wicket twin-merge might unlock other wicket PRs if the maintainer sweeps the queue.
