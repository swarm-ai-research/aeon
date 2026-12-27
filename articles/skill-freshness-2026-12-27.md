# Skill Freshness — 2026-12-27

**Verdict:** 🔴 FRESHNESS_STALE — 2 deps stale across 2 enabled consumers; both chronic (skill-evals silent 21d, skill-analytics silent 32d)

*Audited 44 enabled skills · 2 dependencies checked · 2 flagged*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| weekly-shiplog | `articles/skill-analytics-2026-11-25.md` | articles/weekly | 32d (768h) | 🔴 STALE |
| self-review | `articles/skill-evals-2026-12-06.md` | articles/weekly | 21d (504h) | 🔴 STALE |

(Sorted by severity desc, then consumer name. Omitting OK rows.)

## What this means per consumer

> **self-review** — depends on 1 file; 1 flagged. Worst: `articles/skill-evals-2026-12-06.md` last updated 21d ago (threshold 192h, class articles/weekly). The producer `skill-evals` last successful run: 2026-12-06. Chronic stale — first flagged 2026-12-20 (7d ago). Suggested action: Check `skill-evals` run history with `./scripts/skill-runs --skill skill-evals --hours 168`.

> **weekly-shiplog** — depends on 1 file; 1 flagged. Worst: `articles/skill-analytics-2026-11-25.md` last updated 32d ago (threshold 192h, class articles/weekly). The producer `skill-analytics` last successful run: 2026-11-25. Chronic stale — first flagged 2026-12-06 (21d ago). Both producers have been silent through the 12-13→12-20 fleet blackout and partial-recovery period. Suggested action: Check `skill-analytics` run history with `./scripts/skill-runs --skill skill-analytics --hours 168`.

## Healthy consumers

- planner — 0 cross-skill article deps discovered, all fresh.
- batch-health — 0 cross-skill article deps discovered, all fresh.
- skill-health — 0 cross-skill article deps discovered, all fresh.
- reflect — 0 cross-skill article deps discovered, all fresh.
- heartbeat — 0 cross-skill article deps discovered, all fresh.
- skill-evals — 0 cross-skill article deps discovered, all fresh.
- skill-analytics — 0 cross-skill article deps discovered, all fresh.
- cost-report — 0 cross-skill article deps discovered, all fresh.

+ 34 more all-fresh consumers.

## Source status

- `aeon.yml`: 44 entries enabled, 44 audited
- Implicit references discovered: 2 (cross-skill article deps matching `articles/{producer}-{date}.md` pattern)
- Explicit `chains: consume:` edges: 0 (all chain definitions commented out)
- Files not yet on disk (skipped — implicit refs that never existed): 0

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from filename dates (on-disk mtimes are checkout-time homogenous in GH Actions) — this skill measures nothing it does not also report.*
