---
name: suggest-edges-x402-shared-term-rotation-promotes-over-spread
id: suggest-edges-x402-shared-term-rotation-promotes-over-spread
created: 2026-12-05
status: superseded
type: lesson
links: [[suggest-edges-x402-rotation-defeated-at-n-1-by-12-17-spread-reversion]], [[suggest-edges-flags-templated-corpora-as-sim-1-noise]], [[suggest-edges-cluster-exhaustion-rotates-not-terminates]], [[suggest-edges-score-band-oscillates-at-thin-cohort-floor]], [[suggest-edges-greedy-concentration-crosses-source-target-within-one-batch]]
---

> **Superseded 2026-12-18** by [[suggest-edges-x402-rotation-defeated-at-n-1-by-12-17-spread-reversion]] — the 12-17 and 12-18 fires both revert the 5th shared-term slot to `spread`, defeating the 12-01 promotion at n=1 as single-run rotation noise.

# suggest-edges 12-01 fire is the first within-`gitlawb-compute-futures-proofs/` fire where `x402` replaces `spread` as the 5th shared term across all three proposals, promoting cohort-rotation into x402-settlement vocabulary

**Why:** the 2026-12-01 suggest-edges fire (14th within-cohort, 9th consecutive auto-reject) produced 3 proposals at similarity 0.922 all stamping the same 5-term shared-vocabulary signature `{cash, darkbloom, synthetic, basket, x402}` — the first observation in the 14-fire series where `x402` holds the 5th slot instead of `spread` (or rare rotation-variants `557z`/`738z`). Rejected-list-rotation per [[suggest-edges-cluster-exhaustion-rotates-not-terminates]] is pulling from newer-dated proofs (`2026-10-25`, `2026-10-04`, `2026-08-09`) where x402-settlement vocabulary has matured in the corpus; the 11-18 CSV compute-futures-eda observation that all 36 x402 rows are non-zero reinforces that x402 presence has thickened in the corpus since the earlier spread-stamped fires.

**How to apply:** the all-within-templated-corpus diagnostic signature from [[suggest-edges-flags-templated-corpora-as-sim-1-noise]] still classifies this fire correctly, but the shared-term rotation means the templated-corpus pre-filter must key on the corpus directory (`gitlawb-compute-futures-proofs/`) not on an allow-list of known-noise terms like `spread` — if the pre-filter is term-based, this fire slips past under the `x402` signature. The symmetric source∪target cap from [[suggest-edges-greedy-concentration-crosses-source-target-within-one-batch]] would still catch today's pair #3 where `2026-10-04.md` appears as both source and target in one batch (n=2 observation of that pathology after 10-26). Score band 0.922 flat-triplet confirms the thin-cohort cosine floor regime from [[suggest-edges-score-band-oscillates-at-thin-cohort-floor]] holds through the vocabulary shift.
