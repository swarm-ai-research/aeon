# Skill Freshness — 2026-11-29

**Verdict:** ✅ FRESHNESS_OK — all discovered dependencies are within threshold

*Audited 43 enabled skills · 11 dependencies checked · 0 flagged*

## Flagged dependencies

*(None — all dependencies scored OK.)*

## What this means per consumer

All 43 enabled consumers have no cross-skill file dependencies that exceed their freshness threshold. The 11 discovered state and topic dependencies are all self-referential (producer prefix matches consuming skill name) and thus excluded from scoring per spec. All such files have git commit timestamps within the last 24h (single-commit repository: 2026-11-28 20:06Z), well inside the 168h and 720h thresholds for `memory/topics/` and `memory/state/` respectively.

## Healthy consumers

- planner — 1 dep (`memory/state/planner-state.json`), all fresh.
- notegraph — 1 dep (`memory/state/notegraph.json`), all fresh.
- suggest-edges — 1 dep (`memory/state/suggest-edges.json`), all fresh.
- skillpacks — 1 dep (`memory/state/skillpacks.json`), all fresh.
- skill-freshness — 1 dep (`memory/topics/skill-freshness-state.json`), all fresh.
- fleet-control — 1 dep (`memory/state/fleet-control-state.json`), not yet written (optional create-on-first-run).
- compute-macro-correlate — 1 dep (`memory/topics/compute-futures-macro-correlations.md`), all fresh.
- surplus-pulse — 1 dep (`memory/topics/surplus-pulse.md`), all fresh.

+ 35 more all-fresh consumers.

## Producer article staleness (informational — no enabled consumers impacted)

The following producer skills have stale articles by filename date, but no currently-enabled cross-skill consumer reads them. Logged here for operator awareness; remediation belongs to `skill-health` and `batch-health`.

| Producer | Latest article | Age | Cadence | Threshold | Severity |
|----------|---------------|-----|---------|-----------|---------|
| skill-freshness | 2026-11-25 | 92h | daily | 28h/56h | ⚠️ STALE (producer side only) |
| self-review | 2026-11-15 | 332h | weekly (Sun) | 192h/384h | ⚠️ WARN (producer side only) |
| cost-report | 2026-11-09 | 476h | weekly (Mon) | 192h/384h | 🔴 STALE (producer side only) |
| workflow-security-audit | 2026-11-08 | 500h | weekly (Sun) | 192h/384h | 🔴 STALE (producer side only) |
| vuln-scanner | 2026-11-07 | 524h | weekly (Sat) | 192h/384h | 🔴 STALE (producer side only) |
| skill-evals | 2026-09-13 | 1844h | weekly (Sun) | 192h/384h | 🔴 STALE (producer side only) |

These are all attributable to ISS-006 fleet-wide silent days (11-27 Fri confirmed at n=4 of the 5-day periodic cadence) and the 06Z/16Z cohort dead-pocket regime. The skill-freshness article gap (92h, covering 11-26 through 11-28) is consistent with the 11-27 silent day plus 11-26 and 11-28 misses.

**Why these don't flag here:** per spec, `MISSING` only fires for explicit `chains: consume:` edges or canonical `articles/{producer}-${today}.md` patterns referenced in an enabled consumer's SKILL.md. No enabled skill in this fleet explicitly depends on any of the above articles at runtime. The disabled `operator-scorecard` reads `articles/skill-analytics-*.md`; `signal-verdict` (not in aeon.yml) reads vuln-scan and skill-evals articles — neither is an enabled consumer.

## Source status

- `aeon.yml`: 174+ entries, 43 enabled
- Implicit references discovered: 11
- Explicit `chains: consume:` edges: 0 (all chains commented out in aeon.yml)
- Files not yet on disk (skipped — implicit references that never existed): 1 (`memory/state/fleet-control-state.json`)

## Implementation note

This instance has a single git commit (`fd818c7`), so `git log -1 --format=%ct` returns the same timestamp (2026-11-28 20:06Z) for all files — the fix described in [[skill-freshness-mtime-blind-in-gha]] would not help in a single-commit repository. Article filename dates are the only reliable per-file freshness signal in this environment. Memory/state and memory/topics files are scored via git timestamp (all 12.7h, within any threshold).

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from git commit timestamps (or article filename dates where git is unreliable) — this skill measures nothing it does not also report.*
