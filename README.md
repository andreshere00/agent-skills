# Agent skills

A marketplace of development skills that work with any agent and in any repository, and of three
agents that use them. Skills follow the [Agent Skills](https://agentskills.io/specification) format.

## Skills

All of them are in the `dev-workflow` plugin.

| Skill | What it does | Adapters |
| --- | --- | --- |
| [codebase-explore](plugins/dev-workflow/skills/codebase-explore/SKILL.md) | Finds facts in code, documents and databases without changing them | PostgreSQL |
| [implementation-plan](plugins/dev-workflow/skills/implementation-plan/SKILL.md) | Writes a plan others can follow without guessing | none |
| [build](plugins/dev-workflow/skills/build/SKILL.md) | Implements the smallest complete change and verifies it | Python, FastAPI + SQLAlchemy, TypeScript, React + Next.js |
| [create-ticket](plugins/dev-workflow/skills/create-ticket/SKILL.md) | Creates a ticket or epic from a spec or a description, asking more or less by granularity | GitHub |
| [build-issue](plugins/dev-workflow/skills/build-issue/SKILL.md) | Takes an issue to a pull request with the planner, explorer and builder agents | GitHub |
| [git-workflow](plugins/dev-workflow/skills/git-workflow/SKILL.md) | Issue, branch, atomic commits and pull request | GitHub, Jira smart commits |
| [pr-review](plugins/dev-workflow/skills/pr-review/SKILL.md) | Reviews a diff, with the agents if available, and reports only verified findings in a table | GitHub, Python, FastAPI + SQLAlchemy, TypeScript, React + Next.js |

## Agents

Each agent joins a model, its limits and the skills it needs. Adapters and references come from those
skills, so there is one copy of each rule.

| Agent | Role | Skills | Claude Code | Codex |
| --- | --- | --- | --- | --- |
| [planner](plugins/dev-workflow/agents/planner.md) | Plans, delegates to the other two and checks their work. Never edits | `implementation-plan` | `opus` | `gpt-6.3-astra`, high |
| [builder](plugins/dev-workflow/agents/builder.md) | Implements exact steps, runs the checks and handles git | `build`, `git-workflow` | `sonnet` | `gpt-6.2-sol`, medium |
| [explorer](plugins/dev-workflow/agents/explorer.md) | Finds facts in code, documents and databases. Only reads | `codebase-explore` | `haiku` | `gpt-6-luna`, high |

In Claude Code, start with the planner as the main agent:

```bash
claude --agent dev-workflow:planner
```

The adapters live in the plugin folder, outside your project, so Claude Code can ask for permission to
read them. To avoid it, which non-interactive runs need, add this to `permissions.allow` in your
settings:

```json
"Read(~/.claude/plugins/cache/andreshere00-skills/**)"
```

The limits are instructions, not a sandbox: `explorer` has a shell and is told to use it only to read.
Claude Code ignores `hooks` in plugin agents, so the plugin ships no guard. A project that wants one adds
its own hook to its settings, and its own database wrapper if `codebase-explore`'s `db_query.sh` does not fit.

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

Codex plugins cannot include agents, so copy them apart. `-n` keeps any agent of yours with the same
file name:

```bash
git clone https://github.com/andreshere00/agent-skills.git
mkdir -p ~/.codex/agents
cp -n agent-skills/plugins/dev-workflow/codex-agents/*.toml ~/.codex/agents/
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
[AGENTS.md](AGENTS.md) explains how to add a skill, an adapter or an agent.

## License

[MIT](LICENSE)
