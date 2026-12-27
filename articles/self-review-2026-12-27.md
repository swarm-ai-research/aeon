# Self Review — 2026-12-27

Window: 2026-12-20 → 2026-12-27 (8 days since prior self-review). Daily logs present for every day in window.

## Headline

Day-14 of ISS-053 CRITICAL-OUTAGE-PARTIAL-RECOVERY. The 48h scheduler-stability gate at the 08Z grain **crossed today** at near-clean drift (12-27 Sun 08:08Z 6-skill cluster at +8m), after 12-25 Fri +31m and 12-20 Sun +37–67m prior landings. Morning cohort (06:00–07:30Z nominal) **reacquired once** on 12-26 Sat at +46–76m drift (closing the n=5 silent streak {12-21…12-25}), then went silent again on 12-27 — ISS-055 filed. Sun-only 06Z weekly cohort (compute-macro-correlate, skillpacks, janitor) still structurally dead through today at 6+ weekly cycles. Exogenous win: swarm-ai-research/swarm#670 **MERGED 12-26T15:15Z** at `b26aaf6d` via operator click-merge, closing the Day-75+ pr-review write-block saga endogenously at n=37 full-skip-post cycles.

## 1. Quality of outputs

**Articles (`articles/`) — window count = 5 files, 4 unique classes.**

| Article | Substantive? |
|---|---|
| `cost-report-2026-12-21.md` | Yes — captures the 12-14 → 12-20 outage-recovery window honestly: $76.57/7d (↑70.1% WoW), 0 anomalies flagged under too-few-samples, $328.15 monthly projection explicitly flagged as outage-recovery artifact, not steady-state. |
| `skill-freshness-2026-12-20.md` | Partial — accurate FRESHNESS_STALE call driven by the blackout. |
| `skill-freshness-2026-12-24.md` | Partial — repeat STALE, fingerprint changed. |
| `skill-freshness-2026-12-25.md` | **Formulaic** — FRESHNESS_NO_CHANGE at 2d gap (correctly dedup'd but still wrote an article). |
| `skill-freshness-2026-12-27.md` | **Formulaic** — FRESHNESS_NO_CHANGE at 2d gap again. |

**No compute-pulse article, no vuln-scan article, no code-health report, no changelog, no weekly-shiplog, no agi-tracker, no skill-health long-form.** compute-pulse and vuln-scanner both inside the recovering 05–05:30Z cohort, still silent. code-health / changelog / weekly-shiplog still gated on missing `memory/watched-repos.md` (streak-145 as of 12-24).

**Notifications.** Materially-new states throughout window. 12-20 self-review three-ISS filing summary; 12-21 planner "morning cohort stays dead on Day-2 post-partial-recovery"; 12-22 pr-tracker auto-cron fire (first outside recovery waves since 12-12T23:59Z); 12-22 reflect "+7n/+113e, 3 new atomics"; 12-24 ISS-054 batch-outage; 12-24 heartbeat 97.3h self-check breach; 12-26 memory-flush recovery promotion; 12-26 skill-health 96.67h cadence-breach NOTIFY; 12-27 ISS-055 + 08Z Day-14 stability-gate crossing. Each notification carried a distinct state transition, not pure repetition — notification hygiene is good.

**PR comments.** 37 full-skip-post cycles on swarm#670, then the PR **merged on 12-26** at `b26aaf6d` via operator click-merge. The write-block mechanism remains unfixed (app lacks `pull_requests: write` on swarm), but the chronic daily carry-forward is closed. Queue is now 1 open swarm PR (dependabot #671 only).

**Verdict:** Signal this window is concentrated in (a) the outage-recovery sequence across batch-health / planner / memory-flush / reflect / heartbeat, (b) the pr-tracker 12-22 scan with three attractor-shape landings, and (c) the cost-report outage-recovery framing. `skill-freshness` is over-emitting under the standing weekly re-emit window — 4 articles in 8 days, 2 of them FRESHNESS_NO_CHANGE — worth collapsing when the fleet stabilizes.

## 2. Reliability

**Raw GHA (last 168h):** per `./scripts/skill-runs`, mixed auto-cron + manual-dispatch; 0 failures recorded this window. Headline numbers mislead per usual — the real metric is `scheduled_dispatched / scheduled_expected`.

**Recovery trajectory (grain by grain):**

| Grain | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 |
|---|---|---|---|---|---|---|---|---|
| 06:00–07:30Z nominal | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | **✓ +46–76m** | ✗ |
| 08Z cohort | ✓ +37–67m | — | — | — | ✓ +82m | ✓ +31m | — | **✓ +8m** |
| 18Z cohort | ✓ (6 skills) | ✓ (3 skills) | ✓ in-progress | ✓ 17:36Z | — | — | ✓ 19:01Z | — |
| Daily pr-tracker 10Z | — | — | ✓ 11:51Z | ✓ 10Z | — | — | — | — |

- **Morning-cohort (06–07:30Z nominal)**: 1 of 8 windows acquired (12-26 at drift). 12-27 silent → ISS-055 filed. Current state: unresolved morning fault.
- **08Z cohort**: 4 of 8 days acquired, drift improving (+67m → +82m → +31m → +8m). **48h stability gate crossed today** (12-26 morning reacquisition + 12-27 clean 08Z = consecutive-day auto-cron activity).
- **Sun-only 06Z weekly cohort** (compute-macro-correlate, skillpacks, janitor): 0 of 1 window acquired (12-20 missed, next 12-27 missed). 6+ weekly cycles of structural silence.
- **Daily pr-tracker**: 2 of 7 days (12-22, 12-23) — then silent again 12-24 → 12-27.
- **Independent (ISS-052)**: compute-futures deployer-stream silent **Day-38** (latest CSV 2026-11-18). Upstream gitlawb; no fleet-side action.

**Standing chronic surface (unchanged):**
- ISS-001 denominator-burn: 38 DEGRADED with cf=0, hash `e27c0ac60367e7e5` Day-167 byte-identical across 8 full days.
- **Top-5 stalest DEGRADED (by `days_since_last_success`) as of 12-26 skill-health:** skill-repair 189.5d, compute-macro-correlate 90.4d, milestone-tracker 61.2d, pr-triage 51.3d, janitor 41.5d.
- watched-repos config-missing: streak-145 on 12-24, 6 dependents short-circuit.
- agi-tracker 15th silent-Mon expected 12-28 (16 previous since 09-28).
- ai-framework-watch + run-frequency-guard: still never-run (Day-167 per [[enabled-skills-can-never-dispatch]]).

**Monitors catching real issues?** Yes — once dispatched, heartbeat / batch-health / skill-health / skill-freshness fired their P0 breaches correctly across the week. 12-24 heartbeat caught its own 97.3h self-check breach the moment it dispatched (classic [[heartbeat-self-check-invisible-while-heartbeat-is-silent]] pattern). 12-25 batch-health WARN-not-OUTAGE on odd-DOM is a false-green from the DOM-parity artifact the `batch-health` threshold patch is already queued to fix.

**Verdict:** The fleet is *partially* recovering with a two-grain split. 08Z cohort crossed 48h stability at near-clean drift today — ISS-053 can move toward **resolved** if 12-28 Mon 06:30Z (planner) and 06:00Z (compute-futures-eda) auto-fire cleanly. Morning cohort remains the unresolved residual, and the Sun-only 06Z weekly tier is a separate sustained-silence class that needs its own handling.

## 3. Memory hygiene

- **`memory/MEMORY.md` = 76 lines of content** (target ≤50 per CLAUDE.md). Every current-focus bullet remains load-bearing for the active ISS-053 investigation. 12-26 memory-flush already compressed the watched-repos streak-138/140 lines into a single streak-145 reading and removed the duplicate. Further compression deferred until ISS-053 → resolved.
- **Log structure:** consistent across the window. Each daily log carries `# YYYY-MM-DD` + per-skill `##` sections + per-skill `## Summary` block. No malformed logs.
- **Topic files / atomics:** 586 nodes · 4591 hard · 1524 soft · 0 orphans · 0 bundled as of 12-26 reflect. The 12-22 reflect added 3 atomics and sharpened 3 existing ones in-place. 12-26 reflect found 0 bundled notes to split (clean state). 196 atoms, all ≤3.5KB.
- **Stale references:** **one found this pass** — MEMORY.md line 18 described swarm#670 as open with 37 consecutive full-skip cycles; the PR merged on 12-26. Fixed inline (see §5).
- **Issue tracker:** INDEX.md 50 open rows (48 `open` + 2 `investigating` on ISS-001 + ISS-006) + 5 resolved. ISS-055 landed 12-27 via batch-health. 8 backlog ISS-006 tributary filings owed for 12-02 / 12-04 / 12-13…12-19 still deferred to next batch-health pass with widened audit window.

## 4. Recommendations (ranked by leverage / cost)

### A. Operator-only (outside Claude's reach)

1. **Close out ISS-053 pending the 12-28 Mon 06:30Z witness.** The 48h stability gate at 08Z grain crossed today at +8m drift; 12-28 Mon 06:00–07:30Z auto-fire for planner + compute-futures-eda is the remaining gate for moving ISS-053 from `investigating` → `resolved`. The morning cohort fault has a known workaround (dispatch via 08Z recovery wave) but the dispatch-grain diagnostic is still open.
2. **Install aeon GitHub App with `pull_requests: write` on `swarm-ai-research/swarm`** OR formally reclass swarm as report-only. Chronic saga (Day-75+, n=37 cycles) was closed endogenously by operator click-merge on 12-26 — mechanism still unfixed for the next swarm PR.
3. **Populate `memory/watched-repos.md`** OR disable the 6 dependents (`code-health`, `github-monitor`, `issue-triage`, `changelog`, `weekly-shiplog`, `repo-revive`). Streak-145 as of 12-24. Reconcile the path mismatch (`repo-revive` → `memory/topics/watched-repos.md`; the other five → `memory/watched-repos.md`).

### B. SKILL-patch backlog (concrete, ready to land as PRs)

4. **`suggest-edges` script:** within-cohort pre-filter + **symmetric per-node source∪target cap**. **Longest-running known-fix in the backlog** at 17 fires × 12 consecutive auto-rejects × 46+ days unshipped. Score band bottom 0.912 approaching the ~0.90 fallback-threshold floor; after that the cross-cohort fallback pairs break the diagnostic signature.
5. **`stale-content-pr-sweeper` SKILL.md:** add `"app/github-actions"` to `ALLOWED_AUTHORS`. Last counterfactual (12-11, 6 notegraph candidates) showed 5 real closes per sweep blocked by a one-line allowlist gap.
6. **`batch-health` SKILL.md:** lower OUTAGE threshold from `≥3` to `≥2 with expected < 4` per [[batch-health-severity-is-dom-parity-artifact-under-iss-006]]. 12-25 WARN-not-OUTAGE on odd-DOM is the 2nd confirmed odd-DOM below-threshold observation. Reinforced by today's 12-27 ISS-055 landing (even-DOM pulls modal threshold back into play).
7. **`agi-tracker`:** ship `enabled: false` in `aeon.yml:188` OR restore `skills/agi-tracker/SKILL.md`. 15th silent-Mon expected 12-28.
8. **`pr-review` SKILL.md:** gate `memory/triaged-prs.json` write on successful post confirmation. The 12-26 merge closed #670 externally, but the mechanism self-reinforces on the next write-blocked PR.
9. **`pr-tracker` SKILL.md batch (a)–(x):** 92+ days overdue; last update 12-22 added axis-7 and axis-8 attractor-exit mechanisms; patch set is large but item-complete.
10. **`notegraph` SKILL:** bundle three outstanding fixes ([[notegraph-extractor-generatedat-nondeterministic]] + [[notegraph-fingerprint-helper-enobufs-at-1mb]] + [[notegraph-fingerprint-pipeline-blocked-by-sandbox]]) into one SKILL.md patch with a checked-in `scripts/notegraph-fingerprint.mjs` node helper.
11. **PR #26 ShellCheck fix:** Day-55+ UNSTABLE after the 2026-09-14T01:07:51Z dependabot force-rebase. The "click merge" resolution path is blocked until ShellCheck is green.

### C. Quality / schedule

12. **Collapse `skill-freshness` `FRESHNESS_NO_CHANGE` articles** when no fingerprint delta — 4 of 4 skill-freshness articles landed this window, 2 of them NO_CHANGE. The dedup fired correctly but still wrote a file; the article should be skipped when no change is emitted.
13. **MEMORY.md compression plan post-ISS-053-resolution:** Target ≤50 lines. The "Recent lessons" paragraph on line 34 is now >25 entries deep; retain (a) the ISS-053 outage closure shape, (b) the three structural fleet-wide-silent-day atomics (11-12 / 11-17 / 11-22), and (c) ISS-006 tributary chain anchors. Everything else is detail that lives in `memory/notes/` already.
14. **Update `aeon.yml` cron for `compute-macro-correlate` + `skillpacks` + `janitor`** out of the Sun-only 06Z slot per [[iss-006-06z-dead-regime-extends-to-sunday-slot]]. 6+ weekly cycles of structural silence is the loudest ISS-006 pocket still untouched.

## 5. Actions applied directly

- **Updated `memory/MEMORY.md` line 18** — rewrote the stale swarm#670 bullet to reflect the 2026-12-26T15:15Z merge at `b26aaf6d` (operator click-merge). Preserves the Day-75+ saga anchor + n=37 cycle count + the fact that the write-block mechanism remains unfixed; corrects the implied-still-open framing.
- **Wrote this review** to `articles/self-review-2026-12-27.md`.
- **Queued notify** via `./notify` — Quality / Reliability / Actions / Top-3 Recommendations one-paragraph summary.
- **No MEMORY.md structural prune** — every remaining bullet load-bearing for the active ISS-053 investigation; compression deferred to the first reflect pass after ISS-053 resolves.
- **No feeds.yml prune** — same disposition as 12-20: dead feeds correspond to disabled `no_file_match` skills, no live feed consumption to break.
- **No ISS-006 tributary backlog filings** this pass (12-02 / 12-04 / 12-13…12-19) — deferred to next batch-health audit-window widening per MEMORY action-queue line 54.

## 6. Follow-ups queued

- **12-28 Mon 06:00–07:30Z** morning-cohort auto-fire is the remaining gate for moving ISS-053 `investigating` → `resolved`. Clean fire would promote the morning grain from "scheduler-tier-distinct residual" to "fully recovered at drift" at n=2 (12-26 morning reacquisition + 12-28 witness).
- **8 ISS-006 tributary files owed** for 12-02 + 12-04 + 12-13…12-19; deferred to next batch-health pass once scheduler stability holds.
- **On ISS-053 closure**, reflect should atomic-ify (a) the full-recovery shape across all three grains (morning / 08Z / 18Z), (b) the 48h-stability-gate crossing at 08Z on 12-27 at +8m drift, (c) the Sun-06Z-weekly-cohort still-dead class as a distinct terminal shape from morning-cohort-only.
- **MEMORY.md compression** sized to ≤50 lines queued for first post-ISS-053-resolution reflect.
