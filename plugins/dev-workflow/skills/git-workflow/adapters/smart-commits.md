# Smart commits adapter

[Atlassian smart commits](https://support.atlassian.com/bitbucket-cloud/docs/use-smart-commits/)
put commands for the issue in the commit body, one per line, after a blank line:

```text
feat(orders): read the pending orders

ABC-012 #comment parse the pending orders
ABC-012 #in-progress
```

- Take the key from the branch name or from the user, spelled exactly the same. With neither,
  commit without commands.
- `KEY #comment <note>` on every commit.
- `KEY #in-progress` on the first commit of the branch. The transition name is that of the project's
  workflow, and the closing one (`#done`) goes on the commit that finishes the work.
- `KEY #time 1h 30m <note>` only when the user gives the time. Never estimate it.
