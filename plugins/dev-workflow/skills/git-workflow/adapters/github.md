# GitHub adapter

Needs the `gh` CLI, authenticated. Run it inside the repository, so that `{owner}` and `{repo}`
resolve on their own.

## Issues

If the project keeps its plans in issues, create the issue before the branch, with goal, steps and
done criteria, and edit it when the plan changes:

```bash
gh issue create --title "<type>(<domain>): <description>" --body-file <plan.md>
gh issue edit <N> --body-file <plan.md>
```

Add `--project "<board>"` only if the project has a board.

## Branch numbered after the pull request

Only if the project's branch pattern uses the pull request number. Issues and pull requests share
one sequence, so the next number is the highest one plus one:

```bash
gh api 'repos/{owner}/{repo}/issues?state=all&per_page=1' --jq '.[0].number'
```

Look it up after creating the issue, which takes a number itself. Open the pull request right after
the first push; if the number was taken meanwhile, rename the branch.

## Pull request

`gh pr create --body` skips the template: read it (`.github/pull_request_template.md` or similar),
fill it in and pass it.

```bash
gh pr create --title "<title>" --body-file <body.md>
gh pr checks
```

Link the issue with `Closes #<N>` so that the merge closes it.

## Project board

Only if the project names a board. Keep its status in step with the work. Default mapping, unless
the project gives another:

| Moment | Status |
| --- | --- |
| Plan agreed | `Backlog` |
| Branch created | `Ready` |
| First commit | `In progress` |
| Pull request opened | `In review` |
| Merged | `Done`, usually set by the board's own workflows: check before doing it by hand |

Read the ids, never hard-code them:

```bash
gh project view <board> --owner <owner> --format json -q .id
gh project field-list <board> --owner <owner> --format json
gh project item-list <board> --owner <owner> --limit 500 --format json \
  -q '.items[] | select(.content.number == <N>) | .id'
gh project item-edit --project-id <project-id> --id <item-id> \
  --field-id <status-field-id> --single-select-option-id <option-id>
```

`item-list` can hold items from several repositories: check that the item belongs to this one. If a
status is missing on the board, stop and tell the user; do not pick another.
