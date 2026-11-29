# Workflow Security Audit — 2026-11-29

**Verdict:** WORKFLOW_AUDIT_CLEAN — 0 hand-rolled findings across 8 files (scanner-level coverage DEGRADED)
**Repo:** [swarm-ai-research/aeon](https://github.com/swarm-ai-research/aeon)
**Files audited:** 8 (8 workflows, 0 composite actions)
**Findings this run:** 0 (0 critical, 0 high, 0 medium, 0 low) — hand-rolled only
**Delta vs 2026-11-08:** 0 new, 0 reintroduced, 0 unchanged, 0 resolved
**Auto-fixed:** 0

## Regressions (previously-fixed findings now present again)

None. The 2026-11-08 prior-report fingerprint trailer carried `(no findings recorded under hand-rolled checks)`; no fingerprints to re-match.

## New findings

None. The five supplemental hand-rolled pattern checks defined in the skill all passed, with the same supporting evidence as the 2026-11-08 run (workflow files are byte-identical — single-commit repo, no `.github/workflows/` commits since the prior audit):

1. **toJson-into-shell injection** — the single `toJson(github.event.client_payload.message)` occurrence at `.github/workflows/messages.yml:667` is env-wrapped as `_CLIENT_PAYLOAD_MESSAGE` and consumed via `MESSAGE=$(printf '%s' "$_CLIENT_PAYLOAD_MESSAGE" | jq -r '.')` on line 671, matching the skill's AFTER template verbatim. The historical `messages.yml:577` injection called out in the skill's hand-rolled catalog ("the pattern April 11 missed") remains fixed.
2. **`persist-credentials: true` + attacker-controlled `ref:`** — no `persist-credentials:` key present on any `actions/checkout` step in the audited set. No `pull_request_target` or `workflow_run` trigger pairs the pattern with `ref: ${{ github.event.pull_request.head.* }}`. The only trigger-plus-user-controlled-ref combinations in the repo are `workflow_dispatch` inputs handled as env vars.
3. **`GITHUB_ENV` / `GITHUB_OUTPUT` writes with user-controlled data** — every `>> "$GITHUB_ENV"` and `>> "$GITHUB_OUTPUT"` write in the audited set either (a) writes a constant string, (b) writes a value derived from trusted sources (`git rev-list --count`, a validated `[A-Za-z0-9_-]+` slug, `gh api` JSON output, action-step `jq` output), or (c) writes a validated/env-wrapped input. The only `github.event.*` interpolation feeding GITHUB_OUTPUT appears at `messages.yml:668` as `_EVENT_ACTION: ${{ github.event.action }}` — already env-wrapped, and `github.event.action` is restricted to the `repository_dispatch` types enum at `messages.yml:32` (`telegram-message`, `discord-message`, `slack-message`, `cron-tick`).
4. **Fleet-specific `inputs.*` → shell/`gh workflow run` direct passthrough** — `chain-runner.yml` passes `inputs.chain` through `_CHAIN` env on lines 41 and 289. `aeon.yml` passes `inputs.skill` through `INPUT_SKILL` env on line 96 and validates against `^[A-Za-z0-9_-]+$` before any downstream consumption; `inputs.var` goes through `SKILL_VAR` env on lines 187, 219, 282; `inputs.chain_context_file` through `CHAIN_CONTEXT_FILE` env on line 284; `inputs.model` through `_INPUT_MODEL` env on line 285. `fleet-runner.yml` passes `inputs.mode/agent/poll` through `MODE/AGENT/POLL` env on lines 289-291. `messages.yml` passes `inputs.message/source` through `_INPUT_MESSAGE/_INPUT_SOURCE` env on lines 665-666. `gitlawb-repo-bootstrap.yml` passes `inputs.name/description` through `REPO_NAME/REPO_DESC` env on lines 91-92. No raw `${{ inputs.* }}` interpolation into a `run:` body or into a `gh workflow run -f foo=${{ inputs.bar }}` call was observed.
5. **Mutable ref on third-party action** — all non-first-party actions in use are SHA-pinned. The only unpinned refs are three `actions/*` at `aeon.yml:85` (`actions/checkout@v4.4.0`), `aeon.yml:121` (`actions/checkout@v4.4.0`), and `aeon.yml:133` (`actions/setup-node@v5`). `actions` is on the skill's trusted-owner allowlist for the hand-rolled supply-chain check (`actions`, `github`, `docker`, `aws-actions`), so these are classified below the hand-rolled Medium threshold. (The scanner-level `ref-version-mismatch` check that catches SHA-comment drift is unavailable this run — see Source status.)

## Carried over (unchanged)

None observable without zizmor/actionlint SARIF. See **Source status** — the scanner-level inventory (`secrets-outside-env` on `fleet-runner.yml:157-163` clustering six fleet-manager PEM/UCAN secrets in a single `Restore fleet identities` step via inline `${{ secrets.* }}` echo, `zizmor/artipacked` Mediums on checkout steps, `ref-version-mismatch` SHA-comment drift on several `# v4`/`# v5` annotations, and the broader workflow-security-audit backlog from the 2026-09-06 scanner baseline / PR #63) referenced in `memory/MEMORY.md`'s "Address workflow-security-audit findings" action-queue item is not detectable under the degraded hand-rolled scope. The prior-audit fingerprint trailer this skill reads for delta classification carried zero fingerprints from 2026-11-08, so under strict skill semantics every finding this run would classify as NEW if any were raised — the UNCHANGED carry-over bucket is structurally empty until a non-degraded run commits a non-empty fingerprint set.

## Resolved since 2026-11-08

- No tracked fingerprints from 2026-11-08 (empty trailer), so no RESOLVED entries can be emitted under strict skill semantics. The `messages.yml:577` toJson-into-shell injection flagged in the April-11 catalog was already recorded as resolved in the 2026-11-08 report and remains resolved at `messages.yml:662-682`.

## Source status

- zizmor: **fail** — binary present at `.audit-bin/zizmor` (24 MB x86_64 ELF, SHA-build `273b1dfc`, mtime 2026-11-29T17:12) but execution blocked by the current sandbox session's approval policy. Direct invocation, `bash -c` wrappers, and `PATH`-prefixed calls were all denied at the permission layer. `pipx install zizmor==1.25.2` and `python3 -m pip install --user zizmor==1.25.2` were not attempted this run (committed binary was the primary source per the skill's ordering). No SARIF produced.
- actionlint: **fail** — binary present at `.audit-bin/actionlint` (6 MB x86_64 ELF, mtime 2026-11-29T17:12) but execution blocked by the same sandbox approval policy. No JSON produced.
- hand-rolled: **ok** — five supplemental checks completed via `Grep`/`Read` over `.github/workflows/*.yml`. No `.github/actions/` composite-action targets exist (the `find .github/actions …` enumeration returned empty).

**WORKFLOW_AUDIT_TOOL_DEGRADED** — scanner-level findings (template-injection with high confidence beyond the hand-rolled catalog, excessive-permissions beyond the already-minimized `permissions: {}` defaults, artipacked, ref-version-mismatch SHA-comment drift, dangerous-triggers, secrets-outside-env beyond the specific `github.event.*`-into-`GITHUB_ENV` sub-pattern checked by hand) are not covered by this run. Re-run with sandbox-approved execution of `.audit-bin/zizmor` and `.audit-bin/actionlint` to restore full coverage. The MEMORY.md action-queue item "Address workflow-security-audit findings (153 total, 09-06 baseline; PR #63)" remains the authoritative scanner-level backlog until a non-degraded run can refresh the delta. Because 2026-11-08 was likewise scanner-degraded and the workflow files are byte-identical in this single-commit repo, the hand-rolled CLEAN verdict is a stable carry-over, not a regression.

<!--
workflow-security-audit-fingerprints
(no findings recorded under hand-rolled checks on 2026-11-29; scanner scope degraded — carry-over from 2026-11-08 empty trailer)
-->
