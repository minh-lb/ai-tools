---
name: git-workflow
description: Handle Git inspection, branches, commits, pushes, PR/MRs, merges, conflicts, releases, and worktrees. Require explicit permission for commits and pushes.
metadata:
  author: Minh Luu
---

# Git Workflow

Use this skill for Git operations in any repository. Follow the repository's documented model for branches, merges, and releases.

## When To Use

When using this skill, keep these instructions in context before Git actions, including read-only commands and operations through scripts, IDEs, MCP, `gh`, or `glab`. Use the current checkout when required by the task. Respect any explicit restrictions on worktrees or changes to Git history. If the host requires this skill before all Git operations, follow that preflight. The skill's metadata cannot enforce host-wide loading.

- **Inspection:** inspect the working tree, staged changes, history, refs, or remotes.
- **Commit:** commit, amend, review a commit message, prepare a squash message, or split staged changes.
- **Branch:** create, name, sync, or validate a branch.
- **PR / merge:** prepare or open a PR/MR, respond to review comments, review merge readiness, or handle integration conventions.
- **Release:** cut, stabilize, finalize, or roll back a release.
- **Conflict:** resolve a merge conflict.
- **Worktree:** create, list, use, or remove a worktree.

For commit tasks, read `references/commit-convention.md` before acting. For PR/MR title, description, or creation tasks, read `references/merge-strategy.md` and use the repository's template when one exists. For a squash message, also read `references/commit-convention.md`.

## Branch Model

Confirm branch roles and repository policy before applying a recipe. Follow GitFlow only when documented; do not apply its recipes verbatim to trunk-based repositories or repositories that release directly from production. In a fork, distinguish the upstream fetch remote from the fork push remote. If local policy conflicts with a requested operation, stop and clarify.

## Safety And Authorization

- Never create a commit or push without explicit user permission for that action and scope. “Review,” “fix,” “prepare a commit,” “create a PR/MR,” or release/conflict work is not implicit commit or push permission. Commit permission does not authorize push. This applies to tags, amendments, auto-committing merges/reverts/cherry-picks, continuation commands, and tools that commit or push indirectly.
- Before committing, inspect branch suitability, staged diff scope, and intent. Follow the repository's message format and history; do not impose a scope, syntax, or length rule the project does not use.
- Prefer a task branch when a new branch is in scope and permitted. If the user or active workflow requires the current branch and checkout, do not create/switch branches. Before creating a code commit on a verified production or integration branch, ask for explicit confirmation. Confirmation does not bypass branch protection or separate push/merge policies.
- Never force-push. Before a push, run `git remote get-url --push --all <push-remote>` and proceed only with exactly one approved destination. Stop if the command fails, returns none or multiple destinations, or the project is unclear. Recheck immediately before the push. This applies to source-branch preparation for PR/MR creation too; see `references/principles.md`.
- Follow repository policy for branch updates. Do not rewrite history or run `git reset --hard`. Do not discard uncommitted or untracked work with `git clean`, `git checkout -- <path>`, `git restore <path>` without `--staged`, or forced worktree removal. Do not auto-stash or change the staged set when intent is unclear.
- Before merging, confirm the working tree is clean and no operation is active. Respect branch protection. Never use `git worktree remove --force` to discard a dirty worktree.

Example: “Prepare a PR” allows review and drafting, not commit or push.

## Commit Task Contract

For an explicitly authorized commit, read [commit and PR contracts](references/commit-pr-contracts.md) and [commit convention](references/commit-convention.md). Verify the staged scope and checks; do not commit or stage without the required authorization.

## PR / MR Preparation

For PR/MR drafting or creation, read [commit and PR contracts](references/commit-pr-contracts.md) and [merge strategy](references/merge-strategy.md). Preview the full diff-backed title, description and endpoints; obtain required approvals before remote writes.

## PR / MR Comments and Replies

Apply to GitHub PRs and GitLab MRs, including inline replies and automated or delegated workflows. Use the following three concise reply templates in the user's preferred language (Vietnamese by default); replace placeholders with verified facts, and omit irrelevant fields.

**Fixed**

```markdown
✅ **Đã xử lý**

- Thay đổi: [What changed]
- Xác minh: [Actual check and result]
- Commit: [Commit SHA]
```

Use only after the fix is verified. Include a real commit SHA when available and screenshot/video evidence for UI changes where applicable. Never invent evidence or claim a check passed if it was not run.

**Not applied**

```markdown
**Không áp dụng:** [Reason and technical evidence]
```

**Clarification needed**

```markdown
**Cần làm rõ:** [Specific question]
```

Do not repeat the reviewer's comment or post routine progress updates. For unresolved issues without sufficient evidence, report the gap to the user rather than mislabeling the reply as fixed.

Before posting ANY comment or reply:

1. Preview the exact complete text of each proposed comment/reply, the PR/MR link, and its intended thread or inline location. Multiple replies may be previewed together.
2. Wait for explicit user confirmation of the previewed content and targets. A request to fix or review, prior approval, or silence is not publication consent. Do not post until confirmed.
3. Recheck the target, thread, and relevant revision. If content, destination, or relevant review snapshot changes, preview again and obtain fresh confirmation.
4. Post only the confirmed content. Resolving threads or approving a PR/MR requires separate explicit permission. Verify the published text and location; report failures or unposted drafts accurately.

When the reviewer skill is involved, also follow its publication consent requirements.

## Scope Boundaries

This skill covers Git workflow mechanics. Branch protection configuration, CI/CD policy, tag signing, database migration safety, deployment checklists, changelog authoring, access control, versioning decisions, and incident-response governance are handled by the team or platform.

## Reference Index

Read only references needed for the operation. Basic read-only Git inspection needs this SKILL.md alone; consult [purpose](references/purpose.md) and [principles](references/principles.md) for consequential branch/history changes. The optional [operations index](references/operations.md) routes advanced tasks.

| Task | Reference |
|---|---|
| Understand scope and assumptions | [purpose.md](references/purpose.md) |
| Baseline safeguards | [principles.md](references/principles.md) |
| Commit message, intent, and split | [commit-convention.md](references/commit-convention.md) |
| Branch create, name, sync, or hotfix flow | [branch-strategy.md](references/branch-strategy.md) |
| PR readiness, title, and merge mode | [merge-strategy.md](references/merge-strategy.md) |
| Parallel work and worktree isolation | [worktree-usage.md](references/worktree-usage.md) |
| Merge conflict resolution | [conflict-resolution.md](references/conflict-resolution.md) |
| Release cut, stabilize, finalize, or rollback | [release-process.md](references/release-process.md) |
| Frequent Git commands | [common-commands.md](references/common-commands.md) |
| Failure recovery and edge cases | [troubleshooting.md](references/troubleshooting.md) |

For errors, load `troubleshooting.md` only when needed. Do not load every reference by default.
