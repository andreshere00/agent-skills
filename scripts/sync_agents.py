# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Check the agents and write their Codex version from the Claude Code one.

The Markdown file is the source. In the TOML file only the model and its effort are edited by hand;
the description and the instructions are generated.

Usage: uv run --script scripts/sync_agents.py
"""

import json
import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("name", "description", "model", "tools", "skills")
CODEX_NOTE = """\
Before anything else, load these skills of the `{plugin}` plugin and follow them: {skills}. If they
are not installed, say so in your answer and go on with the instructions below.
"""


def sync_agent(source: Path) -> list[str]:
    """Write the Codex version of one agent and return its problems."""
    plugin = source.parents[1]
    match = re.match(r"---\n(.*?)\n---\n\s*(.*)", source.read_text(encoding="utf-8"), re.DOTALL)
    if not match:
        return ["has no frontmatter"]
    fields, body = yaml.safe_load(match[1]), match[2]
    if missing := [f for f in REQUIRED if not fields.get(f)]:
        return [f"lacks {', '.join(missing)}"]

    problems = []
    if fields["name"] != source.stem:
        problems.append(f"name '{fields['name']}' differs from its file")
    skills = []
    for skill in fields["skills"]:
        prefix, _, name = skill.partition(":")
        skills.append(f"`{name}`")
        if prefix != plugin.name or not (plugin / "skills" / name / "SKILL.md").is_file():
            problems.append(f"skill '{skill}' does not exist")

    target = plugin / "codex-agents" / f"{source.stem}.toml"
    if not target.is_file():
        return [*problems, f"{target.relative_to(ROOT)} does not exist: create it with its model"]
    codex = tomllib.loads(target.read_text(encoding="utf-8"))
    if not codex.get("model"):
        return [*problems, f"{target.relative_to(ROOT)} has no model"]
    note = CODEX_NOTE.format(plugin=plugin.name, skills=" and ".join(skills))
    values = {
        "name": fields["name"],
        "description": fields["description"],
        "model": codex["model"],
        "model_reasoning_effort": codex.get("model_reasoning_effort", "medium"),
    }
    lines = [f"{key} = {json.dumps(value, ensure_ascii=False)}" for key, value in values.items()]
    instructions = f"{note}\n{body}"
    text = "\n".join(lines) + f"\ndeveloper_instructions = '''\n{instructions}'''\n"
    if tomllib.loads(text)["developer_instructions"] != instructions:
        return [*problems, "its text cannot be written as TOML"]
    target.write_text(text, encoding="utf-8")
    return problems


def main() -> int:
    """Sync every agent, print the problems and return the exit code."""
    problems = []
    for plugin in sorted((ROOT / "plugins").iterdir()):
        sources = sorted(plugin.glob("agents/*.md"))
        for source in sources:
            problems += [f"{source.relative_to(ROOT)}: {p}" for p in sync_agent(source)]
        orphans = {p.stem for p in plugin.glob("codex-agents/*.toml")} - {s.stem for s in sources}
        problems += [f"{plugin.name}/codex-agents/{o}.toml has no source" for o in sorted(orphans)]
    if problems:
        print("\n".join(problems))
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
