# Workflow Security Audit — 2026-12-06

**Verdict:** WORKFLOW_AUDIT_CLEAN — 0 hand-rolled findings across 8 files (scanner-level coverage DEGRADED)
**Repo:** [swarm-ai-research/aeon](https://github.com/swarm-ai-research/aeon)
**Files audited:** 8 (8 workflows, 0 composite actions)
**Findings this run:** 0 (0 critical, 0 high, 0 medium, 0 low) — hand-rolled only
**Delta vs 2026-11-29:** 0 new, 0 reintroduced, 0 unchanged, 0 resolved
**Auto-fixed:** 0

## Regressions (previously-fixed findings now present again)

None. The 2026-11-29 prior-report fingerprint trailer recorded no hand-rolled fingerprints (carried empty from 2026-11-08); no fingerprints to re-match.

## New findings

None. The five supplemental hand-rolled pattern checks defined in the skill all passed. Workflow files are byte-identical with the 2026-11-29 audit — `git log --oneline -- .github/workflows/` across all refs returns only the initial `8ea5908 chore(cron): skill-freshness success` seed commit, which does not touch `.github/workflows/`.

1. **toJson-into-shell injection** — the single `toJson(github.event.client_payload.message)` occurrence at `.github/workflows/messages.yml:667` is env-wrapped as `_CLIENT_PAYLOAD_MESSAGE` and consumed via `MESSAGE=$(printf '%s' "$_CLIENT_PAYLOAD_MESSAGE" | jq -r '.')` on line 671, matching the skill's AFTER template verbatim. The historical `messages.yml:577` injection called out in the skill's hand-rolled catalog ("the pattern April 11 missed") remains fixed.
2. **`persist-credentials: true` + attacker-controlled `ref:`** — no `persist-credentials:` key present on any `actions/checkout` step in the audited set. No `pull_request_target` or `workflow_run` trigger pairs the pattern with `ref: ${{ github.event.pull_request.head.* }}`. The only trigger-plus-user-controlled-ref combinations in the repo are `workflow_dispatch` inputs handled as env vars.
3. **`GITHUB_ENV` / `GITHUB_OUTPUT` writes with user-controlled data** — no `>> "$GITHUB_ENV"` or `>> "$GITHUB_OUTPUT"` write directly interpolates `${{ github.event.* }}` into its right-hand side. The only `github.event.*` interpolation feeding `GITHUB_OUTPUT` appears at `messages.yml:668` as `_EVENT_ACTION: ${{ github.event.action }}` — already env-wrapped before any `$GITHUB_OUTPUT` write, and `github.event.action` is restricted to the `repository_dispatch` types enum at `messages.yml:32` (`telegram-message`, `discord-message`, `slack-message`, `cron-tick`).
4. **Fleet-specific `inputs.*` → shell/`gh workflow run` direct passthrough** — every `${{ inputs.* }}` interpolation outside `run-name`/`concurrency.group` (both display-string sinks, not shell) is env-wrapped before entering any `run:` body. `chain-runner.yml` wraps `inputs.chain` through `_CHAIN` env on lines 41 and 289. `aeon.yml` wraps `inputs.skill` through `INPUT_SKILL` env on line 96 and validates against `^[A-Za-z0-9_-]+$` before any downstream consumption; `inputs.var` goes through `SKILL_VAR` env on lines 187, 219, 282; `inputs.chain_context_file` through `CHAIN_CONTEXT_FILE` env on line 284; `inputs.model` through `_INPUT_MODEL` env on line 285. `fleet-runner.yml` wraps `inputs.mode/agent/poll` through `MODE/AGENT/POLL` env on lines 289-291. `messages.yml` wraps `inputs.message/source` through `_INPUT_MESSAGE/_INPUT_SOURCE` env on lines 665-666. `gitlawb-repo-bootstrap.yml` wraps `inputs.name/description` through `REPO_NAME/REPO_DESC` env on lines 91-92. All `gh workflow run …` invocations (chain-runner.yml:58, messages.yml:379/501/504/638) interpolate shell variables (`"$CH"`, `"$SKILL"`, `"$SOURCE"`, `"$TEXT"`), never raw `${{ inputs.* }}`.
5. **Mutable ref on third-party action** — all non-first-party actions in use are SHA-pinned or `actions`-org-pinned. The unpinned refs are three `actions/*` at `aeon.yml:85` (`actions/checkout@v4.4.0`), `aeon.yml:121` (`actions/checkout@v4.4.0`), and `aeon.yml:133` (`actions/setup-node@v5`). `actions` is on the skill's trusted-owner allowlist for the hand-rolled supply-chain check (`actions`, `github`, `docker`, `aws-actions`), so these are classified below the hand-rolled Medium threshold. (The scanner-level `ref-version-mismatch` check that catches SHA-comment drift — e.g. the `lint.yml:33/71/92` + `sync-aeon-public-results.yml:29` + `sync-upstream.yml:23` `# v4` comments on a SHA that other workflows annotate as `# v5` — is unavailable this run; see Source status.)

## Carried over (unchanged)

None. Prior-audit fingerprint trailers from 2026-11-08 and 2026-11-29 both carry zero hand-rolled fingerprints, so the UNCHANGED carry-over bucket is structurally empty until a non-degraded run commits a non-empty fingerprint set. The scanner-level inventory (`secrets-outside-env` on `fleet-runner.yml:157-163` clustering six fleet-manager PEM/UCAN secrets in a single `Restore fleet identities` step via inline `${{ secrets.* }}` echo, `zizmor/artipacked` Mediums on checkout steps, `ref-version-mismatch` SHA-comment drift on several `# v4`/`# v5` annotations, and the broader workflow-security-audit backlog from the 2026-09-06 scanner baseline / PR #63) referenced in `memory/MEMORY.md`'s "Address workflow-security-audit findings" action-queue item remains undetectable under the degraded hand-rolled scope.

## Resolved since 2026-11-29

- No tracked fingerprints from 2026-11-29 (empty trailer), so no RESOLVED entries can be emitted under strict skill semantics. The `messages.yml:577` toJson-into-shell injection flagged in the April-11 catalog was recorded as resolved in both the 2026-11-08 and 2026-11-29 reports and remains resolved at `messages.yml:662-682`.

## Source status

- zizmor: **fail** — binary present at `.audit-bin/zizmor` (24 MB x86_64 ELF, mtime 2026-12-06T17:57) but execution blocked by the current sandbox session's approval policy. Direct invocation, `bash -c` wrappers, and `PATH`-prefixed calls were all denied at the permission layer. `pipx install zizmor==1.25.2` and `python3 -m pip install --user zizmor==1.25.2` were not attempted this run (committed binary was the primary source per the skill's ordering). No SARIF produced.
- actionlint: **fail** — binary present at `.audit-bin/actionlint` (6 MB x86_64 ELF, mtime 2026-12-06T17:57) but execution blocked by the same sandbox approval policy. No JSON produced.
- hand-rolled: **ok** — five supplemental checks completed via `Grep`/`Read` over `.github/workflows/*.yml`. No `.github/actions/` composite-action targets exist (the `find .github/actions …` enumeration returned empty).

**WORKFLOW_AUDIT_TOOL_DEGRADED** — scanner-level findings (template-injection with high confidence beyond the hand-rolled catalog, excessive-permissions beyond the already-minimized `permissions: {}` defaults, artipacked, ref-version-mismatch SHA-comment drift, dangerous-triggers, secrets-outside-env beyond the specific `github.event.*`-into-`GITHUB_ENV` sub-pattern checked by hand) are not covered by this run. Re-run with sandbox-approved execution of `.audit-bin/zizmor` and `.audit-bin/actionlint` to restore full coverage. The MEMORY.md action-queue item "Address workflow-security-audit findings (153 total, 09-06 baseline; PR #63)" remains the authoritative scanner-level backlog until a non-degraded run can refresh the delta. Because 2026-11-29 was likewise scanner-degraded and the workflow files are byte-identical in this single-commit repo, the hand-rolled CLEAN verdict is a stable carry-over, not a regression.

<!--
workflow-security-audit-fingerprints
(no findings recorded under hand-rolled checks on 2026-12-06; scanner scope degraded — carry-over from 2026-11-29 empty trailer)
-->
