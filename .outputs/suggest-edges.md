## Summary

Ran `node scripts/suggest-edges.mjs` per `skills/suggest-edges/SKILL.md`.

**Result: 17th within-cohort fire, 12th consecutive auto-reject.**

All 3 proposals were within-cohort `gitlawb-compute-futures-proofs/` templated-corpus matches with the canonical noise signature `[cash, darkbloom, synthetic, basket, spread]`:
- `2026-09-13 → 2026-10-25` (0.916)
- `2026-10-11 → 2026-10-25` (0.916)
- `2026-08-16 → 2026-09-24` (0.912)

**Actions taken** (consistent with 11-15 / 12-01 / 12-17 / 12-18 precedent):
- Reverted source-note edits on all 3 files via `git checkout`
- Moved 3 entries from `applied` → `rejected` in `memory/state/suggest-edges.json` (applied 6→3, rejected 54→57)
- Logged to `memory/logs/2026-12-19.md` (merged with pre-existing compute-futures-eda entry)
- Committed `188883c` and pushed to main
- **No PR, no notify** per templated-corpus-noise auto-reject pattern

**New observations this fire:**
- `spread` 5th-term signature promoted from n=2 → n=3 stable (12-17 + 12-18 + 12-19), 12-01 x402 rotation now 3:1 against at 3-run horizon — demoted to isolated anomaly
- Target `2026-10-25.md` 2× concentration = 4th target-side observation (10-25 + 10-26 + 12-18 + 12-19)
- Top-sim 3rd consecutive −0.003 tick down (0.922 → 0.919 → 0.917 → 0.916); band bottom 0.912 is lowest-ever in-band observation

**Follow-up (unchanged):** pre-filter within-cohort pairs + symmetric per-node source∪target cap in `scripts/suggest-edges.mjs` per MEMORY.md action-queue line 69 — 17 fires × 12 consecutive auto-rejects × 2+ months unshipped.
