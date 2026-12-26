# Project settings

The skills work without configuration: they detect the stack and follow the conventions they find.
Declare in the repository's `AGENTS.md` only what cannot be detected. There is no fixed format; this
is a starting point. Delete the lines you do not need.

```markdown
## Development settings

- Languages: chat and docs in <language>; code, branches and commits in English.
- Branches: `{type}/{KEY}-{number}_{concept}`, with key `<KEY>`; the number is that of the pull request.
- Every plan has an issue, on the board `<board>` (number `<N>`, owner `<owner>`).
- Pull request title: `[<KEY>-XXX] - [{TYPE}] - {Summary}`.
- Commits use Atlassian smart commits.
- Checks: `<command>` for `<folder>/`; `<command>` for `<folder>/`.
- Generated files, never edited by hand: `<path>`, regenerated with `<command>`.
- Tests that cannot run in parallel: `<which and why>`.

## Domain rules and known errors

- <Rule that a future change could break, with a link to its issue.>
```
