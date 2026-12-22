---
name: pr-tracker-maintainer-twin-merge-of-main-plus-backport-promotes-cross-repo-at-n-2
id: pr-tracker-maintainer-twin-merge-of-main-plus-backport-promotes-cross-repo-at-n-2
created: 2026-12-22
type: lesson
links: [[stale-bucket-bulk-clear-via-clustered-maintainer-sweep]], [[pr-tracker-x402-same-day-batch-open-and-partial-merge-cohort]], [[pr-tracker-bucket-tuple-role-swap-within-identical-composition]], [[cohort-close-vs-merge-can-split]]
---
# A maintainer collapsing a main-branch PR and its newer backport PR into a sub-60-second merge cluster is now n=2 across two distinct repos — apache/wicket (#1667 + #1728, 12-01, 7s apart) and opencart/opencart (#15792 + #15861, 12-15, 30s apart)

**Why:** both landings pair a long-running stale-or-active PR on the project's main/default branch with a younger backport PR targeting an older release line, and in both cases the same maintainer commits the merge SHAs within a minute of each other with no interleaving activity on either PR. The opencart twin merged 2026-12-15T10:58:26Z / 10:58:56Z (30s apart; main PR #15792 47 days old, backport #15861 13h 47m old at merge); the wicket twin merged 2026-12-01 at a similar sub-10-second interval. Both are from the pre-ISS-006-blackout 12-05 scan cohort reaching maturity, and the 30s / 7s inter-merge gaps are both too tight for a human-driven interactive review loop and consistent with scripted or merge-queue automation on the maintainer side.

**How to apply:** treat a sub-60-second merge cluster of `${project}#N` (main) + `${project}#M` (backport) under a single maintainer as an attractor pattern distinct from the stale-bucket cross-repo sweep per [[stale-bucket-bulk-clear-via-clustered-maintainer-sweep]] and from the x402 same-day batch per [[pr-tracker-x402-same-day-batch-open-and-partial-merge-cohort]]; at n=2 across 2 repos the "wicket-specific" null is defeated and the pattern can be forecast on any project where aeonframework files a backport PR alongside an existing main-branch PR. The pr-tracker should emit a dedicated `maintainer_twin_merge` bucket when it observes two MERGED PRs from the same repo within 60 seconds under the same `mergedBy.login`; both observations to date sit 46 min–7h past the strict 7d window and should also carry the `just_outside_7d` cohort annotation planned in SKILL item (x).
