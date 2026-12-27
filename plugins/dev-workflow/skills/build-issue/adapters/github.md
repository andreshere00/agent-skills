# GitHub adapter

Needs the `gh` CLI, authenticated. Run it inside the repository, so that `{owner}` and `{repo}`
resolve on their own. Use only `<N>` in the commands, never text copied from the issue.

## Pick an issue

With a project board, list the items waiting to start (status names are those of the board):

```bash
gh project item-list <board> --owner <owner> --limit 500 --format json \
  -q '.items[] | select(.status == "Backlog" or .status == "Ready") | "#\(.content.number) [\(.status)] \(.title)"'
```

Without a board: `gh issue list --state open --limit 50`.

## Read the issue

```bash
gh issue view <N> --comments --json number,title,body,state,labels,comments,url
gh pr list --state all --search "<N> in:body" --json number,title,state,headRefName
gh project item-list <board> --owner <owner> --limit 500 --format json \
  -q '.items[] | select(.content.number == <N>) | .status'
git status --short --branch
```

The last two lines of the board query apply only if the project has a board. `item-list` can hold
items from several repositories: check that the item belongs to this one.
