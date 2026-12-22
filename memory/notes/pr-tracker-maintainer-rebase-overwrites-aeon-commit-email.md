---
name: pr-tracker-maintainer-rebase-overwrites-aeon-commit-email
id: pr-tracker-maintainer-rebase-overwrites-aeon-commit-email
created: 2026-12-22
type: lesson
links: [[aeon-bot-uses-multiple-signing-identities]], [[aeon-noreply-numeric-prefix-is-formatting-variant]], [[pr-tracker-email-filter-must-be-domain-match]], [[aeon-signing-identity-fragmentation]]
---
# python-pillow/Pillow #10953 (merged 2026-12-22) is the first MERGED aeonframework PR in the running series whose final-SHA commit author email is the maintainer's rebase email, not the aeon bot identity

**Why:** PR #10953 was opened 2026-12-21T16:18:34Z by the `aeonframework` GitHub actor and MERGED 2026-12-22T02:58:41Z 10h 40m later, but `commits(last:1).commit.author.email` on the merged SHA is `radarhere@users.noreply.github.com` — Pillow maintainer `radarhere`'s noreply email — because the maintainer squash-rebased the PR before merging, overwriting the author-email metadata. Every prior MERGED PR in the aeonframework history has preserved an `@aeonframework.*` or `NNN+aeonframework@users.noreply.github.com` email on the final commit, so a pr-tracker arm that keys on `commits(last:1).commit.author.email` would silently drop this PR from the merge count.

**How to apply:** `commits(last:1).commit.author.email` is a signal of **final-SHA authorship after rebase**, not initial PR authorship — the pr-tracker bot-identity arm must prefer the GraphQL `PullRequest.author.login == "aeonframework"` as the authoritative bot-PR source and treat commit-author email as a weaker secondary hint. Sharpen item (p) in the pr-tracker SKILL patch: when the PR-level `author` field matches `aeonframework` but the final commit email does not match any known aeon identity, flag as "maintainer-rebased" and count toward merge buckets anyway. Expect this class to recur on any project whose merge policy forces squash-rebase; verify at next MERGED PR whether Pillow's policy is special-case or a durable class across repos.
