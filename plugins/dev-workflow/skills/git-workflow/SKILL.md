---
name: git-workflow
description: >-
  Take work from issue to pull request in any repository - branch names, atomic commits, pre-commit
  checks, issue and board status, and pull request title and body. Use when creating a branch,
  committing, pushing, or opening or updating an issue or a pull request. Has adapters for GitHub
  and for Jira smart commits.
---

# Git workflow

## 1. Read the project settings

Look for each value in this order, and stop at the first that gives it: the user, the repository's
agent instructions (`AGENTS.md`, `CLAUDE.md` or equivalent), hooks and templates
(`.pre-commit-config.yaml`, commit linters, pull request template), then recent history
(`git log`, `git branch -r`). Use the default only if none does.

| Setting | Default |
| --- | --- |
| Base branch | the remote's default branch |
| Branch name | `{type}/{concept}`, or `{type}/{KEY}-{number}_{concept}` with a project key |
| Commit types | `feat`, `fix`, `hotfix`, `docs`, `style`, `test`, `chore`, `misc` |
| Pull request title | `<type>(<domain>): <description>` |
| Issue required before the branch | no |
| Project board and its statuses | none |

Never invent a project key, an issue number or a board.

## 2. Load the adapters

| Signal | Read |
| --- | --- |
| GitHub remote and the work needs an issue, a board or a pull request | [adapters/github.md](adapters/github.md) |
| The project uses Jira or Atlassian smart commits | [adapters/smart-commits.md](adapters/smart-commits.md) |

On another forge, apply the same steps with its CLI and say that no adapter applied.

## 3. Permission

Commit, push, and create or edit issues and pull requests only if the user asked for it. Otherwise
leave the changes in the working tree and say so. Never push to the base branch, force-push a shared
branch, merge or delete a branch unless the user asked for exactly that.

## 4. Branch

- Look at `git status` first. Never include, move or discard changes that are not yours.
- Branch before the first commit; do not commit on the base branch.
- `concept`: 1 to 10 lowercase English words, imperative, joined by `-`.

## 5. Commits

- One logical change per commit. Commit at each milestone, not once at the end.
- Message: `<type>(<domain>): <description>`. The domain is the module touched; the description is
  English, imperative, lowercase, with no trailing period.
  Example: `feat(orders): read the pending orders`.
- Stage files by name. Include the documentation, generated files and changelog the change
  requires.
- Before each commit, run the project's hooks. With pre-commit, `pre-commit run --all-files`
  through the project's runner. Review what the hooks changed, stage it again and repeat until it
  passes. Never use `--no-verify`.
- Sign with the configured git identity. Never change it.

## 6. No agent attribution

No `Co-Authored-By` for an agent, no "Generated with" line and no mention of an AI in commits,
branches, pull requests, issues, comments or labels. Check the text before sending it.

## 7. Push and pull request

Push when the change is complete and its checks pass: `git push -u origin HEAD`. In the pull
request, fill in the repository's template and link the issue. Without a template: summary, how to
test, notes.

## 8. Report

Branch, commits, issue and pull request with their links, checks run with their result, and
anything left uncommitted.
