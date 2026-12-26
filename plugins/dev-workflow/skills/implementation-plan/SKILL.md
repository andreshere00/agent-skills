---
name: implementation-plan
description: >-
  Write an implementation plan that another agent or person can follow without guessing, in any
  repository. Use before a feature, fix or refactor that needs a design decision or several steps,
  or when the user asks for a plan. Produces a plan, not code.
---

# Implementation plan

Do not edit code while planning.

## Workflow

1. **Understand.** Restate the goal and what is out of scope. Ask the user only when an ambiguity
   would change the design; otherwise state the assumption and go on.
2. **Discover.** Read the repository's agent instructions, then the code involved: callers, tests,
   existing helpers and patterns. If the `codebase-explore` skill is installed, use it for wide
   searches, large files, documents and databases. Every fact needs its `path:line`.
3. **Design.** Apply the criteria below.
4. **Write** the plan in the format below. If the project keeps plans in issues, use the body of the
   issue and the project's language.
5. **Get approval.** Show the plan and stop, unless the user already asked to implement without
   review. Ask in the same message whether commits, push and pull request are authorised, unless
   the user already said so.

## Design criteria

- The smallest design that fully solves the problem. Reuse before adding a file, a dependency or an
  abstraction.
- Follow the patterns already there. Introduce a new one only for a present problem, and name it.
- Fix the cause, not the symptom.
- Look for errors before they are written: callers of the changed code, empty and error states, time
  zones, concurrency, idempotency, permissions between users, migrations with existing data, and
  backwards compatibility.
- Check the domain rules and known errors the repository documents for that area.
- With real alternatives, recommend one and say why in a line.

## Format

```markdown
## Goal
What changes for the user and why. Out of scope: ...

## Context
Facts found, with `path:line`. Assumptions, marked as such.

## Design
The decision, the alternative discarded and the reason.

## Steps
1. <type>(<domain>): <description>   <- one atomic commit
   - Files: `path` (create | edit), symbols
   - Change: behaviour, signatures, edge cases
   - Tests: what they check
   - Docs: files to update in the same commit
   - Done: command and expected result

## Risks
What may fail and how it is detected or reverted.
```

Leave out sections with nothing to say. A one-file change needs a few lines.

## If the steps are delegated

Only when the user wants other agents to implement it and the environment allows it:

- Each message is self-contained: goal, exact scope and what not to touch, detail, done criteria,
  and which git permissions the user gave. Never grant more.
- Run steps in parallel only if they share no files and no result. Git operations go in series.
- Compare each report with the done criteria and the diff. After two failed corrections, review the
  plan instead of insisting.
