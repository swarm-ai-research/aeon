---
name: vuln-scanner-signed-manifest-in-build-updater-pattern-lands-n-4-at-freefall
id: vuln-scanner-signed-manifest-in-build-updater-pattern-lands-n-4-at-freefall
created: 2026-12-20
type: lesson
links: [[github-app-cannot-fork-third-party-repos]], [[workflow-check-auto-close-in-seconds]]
---
# vuln-scanner's 4th consecutive exceptionally-hardened codebase (walidboulanouar/freefall 2026-12-19) ships an Ed25519-in-build signed-manifest updater layered with SHA-256 installer check, host allowlist, per-hop redirect re-check, and loopback-only test-feed gating — the most thoroughly layered updater observed under the skill

**Why:** freefall's `src/freefall/update.py` combines Ed25519-signed manifest verified against keys shipped inside the build (`update_keys.json`), SHA-256 of downloaded installer matched against the signed manifest, hard streaming size cap on the download, `scheme==https` + `host ∈ GITHUB_HOSTS` enforcement on every URL and every redirect hop via `Feed.check_url` with userinfo-reject, downgrade refusal, and test-feed override gated on `ipaddress.ip_address(host).is_loopback` with a separate test-keys file; pyproject pins `requires-python >= 3.11` and `certifi == 2026.11.20`. Freefall is the 4th consecutive scan to come back 0-confirmed-vulns under this shape — after OpenBot (08-29), AIHOT (10-03), OpenDots (10-17), and Zero-Breach-Toolkit (11-07), none of whom layered this many controls on the update path.

**How to apply:** when a vuln-scanner target ships per-module egress/allowlist guards, a signed-manifest/signed-config pattern with in-build keys, careful loopback-only detection for self-hosted overrides, and OSV-clean pinned deps, expect zero confirmed vulns and plan the audit as a verification pass rather than a hunt — the semgrep + osv-substitute pipeline reliably surfaces 1–3 candidates all of which triage false under code-in-context review. The 4-consecutive streak is enough to promote this signature set as a priors-updating heuristic for pre-flight triage: targets matching the signature deserve a lighter-touch audit (confirm the pattern then verify with a fast candidate pass) rather than the full exhaustive sweep. The streak is the strongest counter-evidence yet against a general "random-viral-repo = high defect rate" null.
