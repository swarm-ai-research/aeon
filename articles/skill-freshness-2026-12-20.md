# Skill Freshness — 2026-12-20

**Verdict:** 🔴 FRESHNESS_STALE — 2 deps flagged across 2 consumers; skill-analytics gap widens to 25 d under ISS-006 blackout

*Audited 44 enabled skills · 2 dependencies checked · 2 flagged · fingerprint changed from prior run (verdict band + dep identity shift)*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| weekly-shiplog | `articles/skill-analytics-2026-11-25.md` | articles (weekly) | 600 h (25 d) | 🔴 STALE |
| self-review | `articles/skill-evals-2026-12-06.md` | articles (weekly) | 336 h (14 d) | 🟡 WARN |

(Sorted by severity desc, then consumer name.)

## What this means per consumer

> **weekly-shiplog** — depends on `articles/skill-analytics-*.md` (most recent analytics run); latest is `skill-analytics-2026-11-25.md`, **600 h old** (threshold 192 h, class weekly-article, 2× = 384 h). The producer `skill-analytics` (Wed 18:30Z, `30 18 * * 3`) has not produced a fresh article since 2026-11-25 — a 3.1× threshold breach and the second consecutive stale reading (first seen 2026-12-06, 14 days persistent). Three Wednesdays have passed without a fresh article: 12-03 (missed), 12-10 (missed), 12-17 (missed — inside the 12-13→12-18 ≥144h fleet-wide blackout). Suggested action: Check `skill-analytics` run history with `./scripts/skill-runs --skill skill-analytics --hours 672`.

> **self-review** — depends on `articles/skill-evals-*.md` (most recent quality-eval run); latest is `skill-evals-2026-12-06.md`, **336 h old** (threshold 192 h, class weekly-article, 2× = 384 h). **Improvement from prior run**: the 09-13 article (84 d old, STALE) was superseded by `skill-evals-2026-12-06.md` after skill-evals fired on 12-06. However, the expected 12-14 Sunday run was silenced by the 12-13→12-18 fleet-wide blackout, so the article is now 2 weeks old. Suggested action: Monitor — the 2026-12-21 Sunday 09Z slot is the next expected fire; if clean the WARN will clear on the following skill-freshness run.

## Healthy consumers

- planner — 0 explicit article deps (reads daily-plan state + memory; no specific producer lock-in)
- reflect — 0 explicit article deps (reads last-7-days articles/ generically)
- skill-health — reads cron-state.json (memory/state, 30 d threshold, OK)
- batch-health — 0 article deps
- notegraph — 0 article deps
- suggest-edges — 0 article deps
- compute-futures-eda — 0 explicit article deps
- heartbeat — 0 article deps

+ 34 more all-fresh consumers.

## Source status

- `aeon.yml`: 44 entries enabled, 0 active `chains: consume:` edges (all chains commented out)
- Implicit references discovered: 2
- Explicit `chains: consume:` edges: 0
- Files not on disk (skipped — implicit refs that never existed): 0

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: ages derived from article filename date suffixes — this run uses content dates rather than on-disk mtimes to work around the GHA checkout-time mtime reset ([[skill-freshness-mtime-blind-in-gha]]).*
