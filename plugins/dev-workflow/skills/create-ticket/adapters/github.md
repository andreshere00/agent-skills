# GitHub adapter

Needs the `gh` CLI, authenticated. Run it inside the repository, so that `{owner}` and `{repo}`
resolve on their own. `<board>` and `<owner>` are the project board number and its owner; skip every
board command if the project has no board.

## Read the tracker

```bash
gh issue list --state open --limit 200 --json number,title,labels
gh issue list --label epic --state open --json number,title,body
```

## Check labels and board fields

```bash
gh label list --limit 100 --json name -q '.[].name'
gh project field-list <board> --owner <owner> --format json \
  -q '.fields[] | select(.options) | "\(.name): \([.options[].name] | join(", "))"'
```

To create what is missing, only after the user agrees:

```bash
gh label create <name>
gh project field-create <board> --owner <owner> --name Size \
  --data-type SINGLE_SELECT --single-select-options "M,L,XL"
```

## Create the issue and its board item

```bash
gh issue create --title "<title>" --body-file <file> \
  --assignee @me --label "<label>,<label>" \
  --parent <epic> --blocked-by <N,N> --blocking <N,N>   # leave out the ones that do not apply
ITEM=$(gh project item-add <board> --owner <owner> --url <issue-url> --format json -q .id)
PROJECT=$(gh project view <board> --owner <owner> --format json -q .id)
# once per field: Status, Priority, and Size (not for an epic)
gh project item-edit --project-id "$PROJECT" --id "$ITEM" \
  --field-id <field-id> --single-select-option-id <option-id>
```

Read the field and option ids with `gh project field-list`. Do not use `item-edit --url`: it can fail
to find the item and still exit without error.

## Verify

```bash
gh issue view <N> --json title,body,assignees,labels,parent,blockedBy,blocking,url
gh project item-list <board> --owner <owner> --limit 500 --format json \
  -q '.items[] | select(.content.number == <N>) | {status, priority, size}'
```
