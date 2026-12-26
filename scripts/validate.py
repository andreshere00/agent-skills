# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Check that every skill is portable and that every marketplace lists the same plugins.

Usage: uv run --script scripts/validate.py
"""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Text that only works in one agent. Naming an instructions file such as CLAUDE.md is fine.
AGENT_ONLY = re.compile(
    r"\$ARGUMENTS|\$\{?CLAUDE_|\.claude/|\.codex/|\bsubagent_type\b|\bAskUserQuestion\b"
)


def check_skill(folder: Path) -> list[str]:
    """Return the problems of one skill folder."""
    main = folder / "SKILL.md"
    if not main.is_file():
        return ["has no SKILL.md"]
    text = main.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return ["SKILL.md has no frontmatter"]
    try:
        fields = yaml.safe_load(match[1])
    except yaml.YAMLError as error:
        return [f"frontmatter is not valid YAML: {error}"]
    if not isinstance(fields, dict):
        return ["frontmatter is not a mapping"]

    problems = [f"field '{f}' is not in the Agent Skills spec" for f in fields.keys() - SPEC_FIELDS]
    name, description = str(fields.get("name", "")), str(fields.get("description") or "")
    if name != folder.name:
        problems.append(f"name '{name}' differs from its folder")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        problems.append(f"name '{name}' is not valid")
    if not 1 <= len(description) <= 1024:
        problems.append(f"description has {len(description)} characters; allowed 1 to 1024")
    if len(text.splitlines()) > 500:
        problems.append("SKILL.md has over 500 lines")

    linked = {(folder / target).resolve() for target in LINK.findall(text)}
    for file in sorted(folder.rglob("*.md")):
        body = file.read_text(encoding="utf-8")
        place = file.relative_to(folder)
        if found := AGENT_ONLY.search(body):
            problems.append(f"{place}: '{found[0]}' only works in one agent")
        for target in LINK.findall(body):
            if target.startswith(("http://", "https://")):
                continue
            path = (file.parent / target).resolve()
            if not path.is_relative_to(folder.resolve()):
                problems.append(f"{place}: link '{target}' leaves the skill folder")
            elif not path.exists():
                problems.append(f"{place}: link '{target}' does not exist")
        if file != main and file.resolve() not in linked:
            problems.append(f"{place}: SKILL.md does not link to it")
    return problems


def read_json(path: str) -> dict:
    """Return the content of a JSON file of the repository."""
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def main() -> int:
    """Print every problem and return the exit code."""
    problems: list[str] = []
    plugins = {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}
    for catalog in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        listed = set()
        for entry in read_json(catalog)["plugins"]:
            listed.add(entry["name"])
            source = entry["source"]
            path = source if isinstance(source, str) else source["path"]
            if path != f"./plugins/{entry['name']}":
                problems.append(f"{catalog}: '{entry['name']}' has source '{path}'")
        if listed != plugins:
            problems.append(
                f"{catalog}: lists {sorted(listed)}, but plugins/ has {sorted(plugins)}"
            )

    count = 0
    for plugin in sorted(plugins):
        for manifest in (".claude-plugin", ".codex-plugin"):
            path = f"plugins/{plugin}/{manifest}/plugin.json"
            if not (ROOT / path).is_file():
                problems.append(f"{path} does not exist")
            elif read_json(path)["name"] != plugin:
                problems.append(f"{path}: name differs from its folder")
        for agent in sorted((ROOT / "plugins" / plugin / "agents").glob("*.md")):
            body = agent.read_text(encoding="utf-8").split("\n---\n", 1)[-1]
            if found := AGENT_ONLY.search(body):
                problems.append(f"{plugin}/{agent.name}: '{found[0]}' only works in one agent")
        for folder in sorted((ROOT / "plugins" / plugin / "skills").iterdir()):
            if folder.is_dir():
                count += 1
                problems += [f"{plugin}/{folder.name}: {p}" for p in check_skill(folder)]

    print("\n".join(problems) or f"{count} skills in {len(plugins)} plugins are valid")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
