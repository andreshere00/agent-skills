# Agent skills

Marketplace of skills that must work with any agent and in any repository, and of the agents that use
them. Everything here is written in English.

## Structure

```text
.claude-plugin/marketplace.json     Claude Code catalog
.agents/plugins/marketplace.json    Codex catalog
plugins/<plugin>/
  .claude-plugin/plugin.json
  .codex-plugin/plugin.json
  agents/<agent>.md                 Claude Code agent, and source of the Codex one
  codex-agents/<agent>.toml         Codex agent: edit only its model and effort by hand
  skills/<skill>/
    SKILL.md                        core: procedure and adapter table
    adapters/<stack>.md             commands and rules of one stack or service
    references/<topic>.md           topic that applies to any stack
    scripts/                        tools the skill runs
```

## Rules for skills

- **Agent-agnostic.** Only frontmatter fields of the
  [specification](https://agentskills.io/specification). Name actions ("ask the user"), not the tools
  of one agent. No hooks, model names or agent folders.
- **Repository-agnostic.** No project names, paths, keys or boards. If a value depends on the
  repository, the skill says how to detect it, its default, and that the repository wins.
- **Self-contained.** Installers copy one plugin or one skill folder, so a skill never links outside
  its own folder. Repeat a short rule rather than share it across skills.
- **Core or adapter.** If a line names a language, framework or service, it goes in an adapter.
  Detection tables are the exception, and so is `git`.
- `SKILL.md` links to every adapter and reference, with the signal that makes it apply.
- The description says what the skill does and when to use it: agents choose by it.

## Add an adapter

1. Create `adapters/<stack>.md` with how to detect the tools, the commands and the rules.
2. Add its row to the table in `SKILL.md`, and name the stack in the description.
3. Update the table in [README.md](README.md).

`build` and `pr-review` cover the same stacks: add the adapter to both.

## Agents

An agent is a model, its tools, its skills and short instructions with its role and limits.

- Procedures, adapters and references go in a skill, never in the agent.
- The instructions follow the rules for skills: no tools of one agent and no project data. What is
  specific to Claude Code goes in the frontmatter.
- In the frontmatter, name skills and agents with the plugin prefix (`dev-workflow:build`).
- Keep `Skill` in `tools`: an agent run as the main one can start without its skills loaded.
- Claude Code ignores `hooks`, `mcpServers` and `permissionMode` in the agents of a plugin.
- To add one, create both files, the TOML with only `model` and `model_reasoning_effort`, and run
  `uv run --script scripts/sync_agents.py`, which writes the rest. Pre-commit runs it too. Update the
  table in [README.md](README.md).

## Add a plugin

Create the folder with both manifests and list it in both catalogs.

## Release

Claude Code takes the commit as the version. Codex uses `version` in `.codex-plugin/plugin.json`:
raise it in every change to a skill of the plugin. Codex agents are not part of the plugin: users copy
them again.

## Before committing

```bash
pre-commit run --all-files
```
