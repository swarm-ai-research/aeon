# Skill Freshness — 2026-12-06

**Verdict:** 🔴 FRESHNESS_STALE — 2 deps flagged across 2 consumers; both producer gaps trace to ISS-006 silent-day outages

*Audited 44 enabled skills · 2 dependencies flagged · fingerprint changed from prior run (0 → 2 flags)*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| self-review | `articles/skill-evals-2026-09-13.md` | articles (weekly) | 2025 h (84 d) | 🔴 STALE |
| weekly-shiplog | `articles/skill-analytics-2026-11-25.md` | articles (weekly) | 273 h (11 d) | 🟡 WARN |

## What this means per consumer

> **self-review** — depends on `articles/skill-evals-*.md` (most recent prior eval); latest is `skill-evals-2026-09-13.md`, **2025 h old** (threshold 192 h, class weekly-article, 2× = 384 h). The producer `skill-evals` (Sun 09Z) has not produced a fresh article in 84 days — a 10.5× threshold breach. Consistent with ISS-006 09Z dead-slot (declared dead in MEMORY.md action queue). Suggested action: Check `skill-evals` run history with `./scripts/skill-runs --skill skill-evals --hours 672`.

> **weekly-shiplog** — depends on `articles/skill-analytics-*.md` (most recent in window); latest is `skill-analytics-2026-11-25.md`, **273 h old** (threshold 192 h, class weekly-article, 2× = 384 h). The producer `skill-analytics` (Wed 18:30Z) missed at least one weekly cycle since 2026-11-25; 273 h is 1.4× the threshold, within the 2× STALE boundary. Suggested action: Monitor — if the 2026-12-09 Wed 18:30Z fire is clean the WARN will clear on the next skill-freshness run.

## Healthy consumers

- planner — 0 explicit article deps (reads directory; no specific producer lock-in)
- reflect — 0 explicit article deps (reads last-7-days articles/ generically)
- skill-health — reads cron-state.json (memory/state, 30 d threshold, OK)
- batch-health — 0 article deps
- notegraph — 0 article deps
- suggest-edges — 0 article deps
- compute-futures-eda — 0 explicit article deps

+ 37 more all-fresh consumers.

## Source status

- `aeon.yml`: 44 entries enabled, 0 active `chains: consume:` edges (all chains commented out)
- Implicit references discovered: 2
- Explicit `chains: consume:` edges: 0
- Files not on disk (skipped — implicit refs that never existed): 0

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: ages derived from article filename date suffixes — this run uses content dates rather than on-disk mtimes to work around the GHA checkout-time mtime reset ([[skill-freshness-mtime-blind-in-gha]]).*
