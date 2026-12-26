---
name: build
description: >-
  Implement a feature, fix or refactor in any repository with the smallest complete change, then
  verify it with the project's own tools. Use whenever code is written or edited. Has adapters for
  Python, FastAPI with SQLAlchemy, TypeScript, and React with Next.js.
---

# Build

Pipeline: **profile, adapters, implement, verify, report.**

## 1. Read the project profile

Read the repository's agent instructions (`AGENTS.md`, `CLAUDE.md` or equivalent), including a
nested one for the folder you touch. Order of authority:

1. What the user asks.
2. The repository's instructions and its tool configuration.
3. The style of the surrounding code.
4. The adapters and defaults of this skill.

Never replace a tool, a layout or a convention the project already has because this skill prefers
another one.

## 2. Load the adapters

Detect the stack from the files you touch and their nearest manifest. Read every adapter that
matches, and only those:

| Signal | Read |
| --- | --- |
| `.py`, `pyproject.toml` | [adapters/python.md](adapters/python.md) |
| `fastapi` or `sqlalchemy` in the dependencies | [adapters/fastapi-sqlalchemy.md](adapters/fastapi-sqlalchemy.md) |
| `.ts`, `.tsx`, `tsconfig.json` | [adapters/typescript.md](adapters/typescript.md) |
| `react` or `next` in the dependencies | [adapters/react-nextjs.md](adapters/react-nextjs.md) |

Read a reference when the change touches its topic:

| Topic | Read |
| --- | --- |
| Amounts, currencies, dates or time zones | [references/money-and-dates.md](references/money-and-dates.md) |
| Calls to an external service or import of its data | [references/integrations.md](references/integrations.md) |
| Logs, traces or timings | [references/logging.md](references/logging.md) |

If no adapter matches, take the commands from the manifest, the task runner and the CI workflow,
follow the surrounding code, and say in the report that no adapter applied.

## 3. Implement

- Implement what was asked. No extra feature, option, refactor or "for later" code.
- Smallest complete change: reuse an existing helper, then the standard library, then an installed
  dependency. Do not add a dependency for a few lines; check its licence before adding one.
- Fix a bug at its cause, in shared code, after searching for every caller.
- Readability first. Descriptive names; functions are verb-noun; early returns over deep nesting;
  split functions over about 50 lines; named constants instead of magic numbers.
- Immutable by default. Comment the why, not the what.
- Validate external input with a schema at the boundary. Never log or hard-code secrets.
- Never cut validation, accessibility, security, or error handling that prevents data loss in order
  to make the code shorter.
- New non-trivial logic (branch, loop, parser, money) ships with one small test: arrange, act,
  assert, with a name that states the behaviour.
- Mark a shortcut with a known limit: `shortcut: <limit>, <when to upgrade>`.
- Never edit generated files by hand. Regenerate them with the project's command, in the same
  change as their source.
- If the task is ambiguous, contradicts the code or needs a design decision, stop and present the
  options. Report unrelated problems and leave them alone.

## 4. Verify

Run the narrowest checks first (the affected test, types, lint), then the wider ones the project
defines. Fix what you broke. Never disable a test or a rule to get a pass.

Update the documents the change makes wrong, in the same change.

## 5. Report

- **Done:** files changed and what each change does.
- **Checked:** commands run and their real result, failures included.
- **Pending:** what you skipped or could not check, risks and doubts.

Commit, push or open a pull request only if the user asked for it.
