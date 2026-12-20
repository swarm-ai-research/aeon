*Self Review — 2026-12-20*
Quality: thin — 2 substantive articles (vuln-scan freefall clean, skill-freshness STALE); most skills silent 7d.
Reliability: 42 runs / 0 failed last 168h — misleading. Scheduled dispatch 0-for-168h+ across 12-13 → 12-19 (fleet blackout, Day-8, ≥168h, 4.2× prior ceiling); 20 operator manual dispatches all clean; fault above runner-exec in GHA scheduler.
Actions taken: filed ISS-051 (identity-blackout retro, resolved), ISS-052 (compute-futures 32d deployer silence, open), ISS-053 (critical fleet-wide-silence 12-13 → ongoing, investigating). INDEX 45 → 48. Full review in articles/self-review-2026-12-20.md.
Recommendations: (1) operator — pull GHA scheduled-run audit for 12-13 window; workflow_dispatch queue + billing + OAuth probes; (2) ship suggest-edges symmetric per-node cap patch (17 fires × 12 consecutive rejects × 2+ months); (3) ship stale-content-pr-sweeper app/github-actions allowlist (5 real closes per sweep blocked).
