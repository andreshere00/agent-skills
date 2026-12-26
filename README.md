# Agent skills

A marketplace of development skills that work with any agent and in any repository. Skills follow
the [Agent Skills](https://agentskills.io/specification) format.

## Skills

All of them are in the `dev-workflow` plugin.

| Skill | What it does | Adapters |
| --- | --- | --- |
| [codebase-explore](plugins/dev-workflow/skills/codebase-explore/SKILL.md) | Finds facts in code, documents and databases without changing them | PostgreSQL |
| [implementation-plan](plugins/dev-workflow/skills/implementation-plan/SKILL.md) | Writes a plan others can follow without guessing | none |
| [build](plugins/dev-workflow/skills/build/SKILL.md) | Implements the smallest complete change and verifies it | Python, FastAPI + SQLAlchemy, TypeScript, React + Next.js |
| [git-workflow](plugins/dev-workflow/skills/git-workflow/SKILL.md) | Issue, branch, atomic commits and pull request | GitHub, Jira smart commits |
| [pr-review](plugins/dev-workflow/skills/pr-review/SKILL.md) | Reviews a diff and reports only verified findings | GitHub, Python, FastAPI + SQLAlchemy, TypeScript, React + Next.js |

## Install

Claude Code:

```bash
claude plugin marketplace add andreshere00/agent-skills
claude plugin install dev-workflow@andreshere00-skills
```

Codex:

```bash
codex plugin marketplace add andreshere00/agent-skills
codex plugin add dev-workflow@andreshere00-skills
```

Any other agent: copy the folder of a skill into the place where your agent looks for skills, for
example `.agents/skills/` in a repository or `~/.agents/skills/` for your user. Each folder works on
its own.

## How a skill adapts

1. **Core** (`SKILL.md`): the procedure, with no language, tool or repository in it.
2. **Adapters** (`adapters/`): commands and rules of one stack or service. The core detects the
   stack and loads only the adapters that match, so a Python change never loads the React rules.
3. **Project**: what belongs to one repository stays in that repository, in `AGENTS.md` or
   equivalent. It always wins over the skill.

See [the project settings](docs/project-settings.md) for what a repository can declare.
[AGENTS.md](AGENTS.md) explains how to add a skill or an adapter.

## License

[MIT](LICENSE)
