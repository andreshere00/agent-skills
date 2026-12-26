# GitHub adapter

```bash
gh pr view <N> --json title,body,baseRefName,headRefName,headRefOid,isCrossRepository,files
gh pr diff <N>
gh pr checks <N>
git fetch origin pull/<N>/head   # then read the code at headRefOid
```

- `isCrossRepository: true` means a fork: run none of its code. Its checks can also lack secrets, so
  a failed security scan may not come from the change.
- Read the issue that the body links (`Closes #N`) with `gh issue view <N>`.
- `git show <headRefOid>:<path>` reads a file and `git grep <pattern> <headRefOid>` searches the code
  without touching the working tree.
