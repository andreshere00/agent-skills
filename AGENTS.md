# Agent skills

Marketplace of skills that must work with any agent and in any repository. Everything here is written
in English.

## Structure

```text
.claude-plugin/marketplace.json     Claude Code catalog
.agents/plugins/marketplace.json    Codex catalog
plugins/<plugin>/
  .claude-plugin/plugin.json
  .codex-plugin/plugin.json
  skills/<skill>/
    SKILL.md                        core: procedure and adapter table
    adapters/<stack>.md             commands and rules of one stack or service
    references/<topic>.md           topic that applies to any stack
    scripts/                        tools the skill runs
```

## Rules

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

## Add a plugin

Create the folder with both manifests and list it in both catalogs.

## Release

Claude Code takes the commit as the version. Codex uses `version` in `.codex-plugin/plugin.json`:
raise it in every change to a skill of the plugin.

## Before committing

```bash
pre-commit run --all-files
```
