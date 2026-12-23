## Merge-gate verdict: **APPROVE** — Confidence **5/5**

**PR**: swarm-ai-research/swarm#670 — "Learned coalition and degradation detectors (heavy + lite), plus opt-in benchmark hardening" @ `79bcd00e`

**Evidence**
- **Passed** (all 23 relevant checks green): lint · type-check (mypy swarm/) · pytest 3.10/3.11/3.12 (full + compatibility) · invariants · quality-gate · agentgit-gate · kb-graph-check · core-import · viz · render-verify · Memory Tests + Baseline · CodeQL python + js-ts
- **Missing/failing**: none for the touched surface

**Merge-gate analysis**
- Only one production file changed: `swarm/detection/degradation.py`. New `StreamConfig` knobs are RNG-equivalent no-ops at defaults — `gaming_from_onset=False` short-circuits to the original branch, `initial_quality_std=0.0` skips the new `rng.normal` draw. The `elif not is_deg → if not is_deg` rewrite is safe (`is_deg` / `not is_deg` remain mutually exclusive after the interposed `is_deg and …` block).
- Generator hardening in `experiments/graph_structural_roc.py` is strictly additive at defaults 0.0; new RNG draws and `params` keys appear only when a knob fires. PR body claims (and tests assert) default samples are bit-identical to `main`.
- `tpr_min_at_ov40` filter change (`==` → `.endswith("k3_s5_ov40")`) preserves default-panel semantics while correctly extending to the hard panel's `hard_k3_s5_ov40` cell.
- New tests cover each new generator knob and `StreamConfig` option plus full lite-detector suites (`test_coalition_ml_lite.py` +82, `test_degradation_ml_lite.py` +59).
- `experiments/coalition_ml/` and `experiments/degradation_ml/` live outside `swarm/`; no production import path depends on them.

**Post status**: `gh pr review` returned 403 `Resource not accessible by integration` — Aeon GitHub App still lacks `pull_requests: write` on swarm-ai-research/swarm (known carryover, 36th consecutive full-skip-post cycle). Verdict logged to `memory/logs/2026-12-23.md` and reported here only; no inline comments needed (no CRITICAL/ISSUE findings).

## Summary
- Reviewed swarm-ai-research/swarm#670 under the operator merge-gate policy; skipped #671 (dependabot bot).
- **Verdict: APPROVE, 5/5** — risk is low, evidence is sufficient. One production file; opt-in knobs preserve RNG; all type-check / lint / test / build gates green; new tests cover every new option.
- Files created: `memory/logs/2026-12-23.md`.
- Follow-up: install the Aeon GitHub App with `pull_requests: write` on `swarm-ai-research/swarm`, or document swarm as report-only, to clear the 36-cycle write-block.
