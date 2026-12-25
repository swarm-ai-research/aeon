## Summary

**Skill Freshness — 2026-12-25** | Status: `FRESHNESS_NO_CHANGE`

- **Audited**: 44 enabled skills, 2 implicit cross-skill article dependencies
- **Verdict**: 🔴 FRESHNESS_STALE (unchanged from yesterday)
- **Fingerprint**: `16ccb6db1f9a2fc14705c6c615508dfd32e85c87` — identical to 2026-12-24 run (1 day ago, within 7-day re-emit window) → notification suppressed

**Two chronic stale dependencies (both STALE — age > 2× weekly threshold of 192h):**

| Consumer | Producer file | Age |
|---|---|---|
| `weekly-shiplog` | `articles/skill-analytics-2026-11-25.md` | 30d (720h) — first flagged 19d ago |
| `self-review` | `articles/skill-evals-2026-12-06.md` | 19d (456h) — first flagged 5d ago |

Both producers (`skill-analytics`, `skill-evals`) have been silent since the 12-13→12-20 fleet blackout. No new flags, no cleared flags. Files written: `articles/skill-freshness-2026-12-25.md`, `memory/topics/skill-freshness-state.json`, `memory/logs/2026-12-25.md`.
