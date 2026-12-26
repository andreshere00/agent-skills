"""Print the source tree of a git repository with sizes, symbols and import dependencies.

Usage: python3 codebase_map.py [path ...]

Run it inside the repository. With paths relative to its root, print only the files under them.
"""

import ast
import re
import subprocess
import sys
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path, PurePosixPath
from posixpath import normpath

TS_SUFFIXES = (".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs")
TS_IMPORT = re.compile(r"""(?:from\s+|import\s*\(\s*|import\s+)["']([^"']+)["']""")
TS_SYMBOL = re.compile(
    r"^export\s+(?:default\s+)?(?:async\s+)?"
    r"(?:function|const|class|interface|type|enum)\s+([A-Za-z_$][\w$]*)",
    re.MULTILINE,
)
MANIFESTS = {"pyproject.toml", "setup.py", "package.json", "tsconfig.json"}
MAX_SYMBOLS = 12

Entry = tuple[str, list[str], set[str]]


def run_git(*args: str) -> str:
    """Return the output of a git command."""
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def find_first(candidates: Iterable[str], files: set[str]) -> str | None:
    """Return the first candidate path that is a source file of the repository."""
    return next((c for c in map(normpath, candidates) if c in files), None)


def order_roots(path: str, roots: set[str]) -> list[str]:
    """Return the import roots, those that contain the file first and the deepest before."""
    folder = PurePosixPath(path).parent
    return sorted(roots, key=lambda r: (not folder.is_relative_to(r), -len(r), r))


def read_python(path: str, text: str, files: set[str], roots: set[str]) -> Entry:
    """Return the summary, symbols and imported files of a Python module."""
    tree = ast.parse(text)
    summary = (ast.get_docstring(tree) or "").split("\n")[0]
    kinds = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
    symbols = [f"{n.name}:{n.lineno}" for n in tree.body if isinstance(n, kinds)]
    folder = str(PurePosixPath(path).parent)
    bases = [f"{r}{s}" for r in order_roots(path, roots) for s in ("/src", "")] + [folder]

    def resolve(module: str, places: list[str]) -> str | None:
        stem = module.replace(".", "/")
        return find_first(
            (f"{p}/{stem}{end}" for p in places for end in (".py", "/__init__.py")), files
        )

    uses: set[str | None] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            uses.update(
                resolve(a.name, bases)
                for a in node.names
                if a.name.split(".")[0] not in sys.stdlib_module_names
            )
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if not node.level and module.split(".")[0] in sys.stdlib_module_names:
                continue
            places = [folder + "/.." * (node.level - 1)] if node.level else bases
            # "from package import module" depends on the module; otherwise on the package.
            for alias in node.names:
                name = f"{module}.{alias.name}".lstrip(".")
                uses.add(resolve(name, places) or resolve(module, places))
    return summary, symbols, {u for u in uses if u}


def read_typescript(path: str, text: str, files: set[str], roots: set[str]) -> Entry:
    """Return the summary, exports and imported files of a TypeScript or JavaScript module."""
    comment = re.match(r"""(?:["']use \w+["'];?\s*)?/\*\*?\s*\*?\s*([^\n*]+)""", text)
    symbols = [f"{m[1]}:{text.count(chr(10), 0, m.start()) + 1}" for m in TS_SYMBOL.finditer(text)]
    ends = ("", *TS_SUFFIXES, *(f"/index{s}" for s in TS_SUFFIXES))
    uses: set[str | None] = set()
    for target in TS_IMPORT.findall(text):
        if target.startswith("."):
            stems = [f"{PurePosixPath(path).parent}/{target}"]
        elif target.startswith(("@/", "~/")):
            stems = [f"{r}{s}/{target[2:]}" for r in order_roots(path, roots) for s in ("/src", "")]
        else:
            continue
        # An ESM import names the compiled file: "./a.js" is "./a.ts" in the source.
        stems += [re.sub(r"\.([cm]?)jsx?$", "", s) for s in stems]
        uses.add(find_first((s + e for s in stems for e in ends), files))
    return comment[1].strip() if comment else "", symbols, {u for u in uses if u}


def build_map(root: Path, scopes: list[str]) -> str:
    """Return the Markdown tree for the files under the scopes, or for all of them."""
    listed = run_git("-C", str(root), "ls-files", "-z", "-co", "--exclude-standard").split("\0")
    tracked = sorted({f for f in listed if f and (root / f).is_file()})
    paths = [f for f in tracked if f.endswith((".py", *TS_SUFFIXES))]
    files = set(paths)
    roots = {str(PurePosixPath(f).parent) for f in tracked if PurePosixPath(f).name in MANIFESTS}
    roots.add(".")

    entries: dict[str, tuple[int, Entry]] = {}
    users: defaultdict[str, set[str]] = defaultdict(set)
    for path in paths:
        text = (root / path).read_text(encoding="utf-8", errors="replace")
        reader = read_python if path.endswith(".py") else read_typescript
        try:
            summary, symbols, uses = reader(path, text, files, roots)
        except SyntaxError as error:
            summary, symbols, uses = f"(does not parse: line {error.lineno})", [], set()
        uses.discard(path)
        entries[path] = len(text.splitlines()), (summary, symbols, uses)
        for used in uses:
            users[used].add(path)

    lines = ["`(N)` lines · `name:line` symbols · `→` imports · `←` imported by", ""]
    shown: tuple[str, ...] = ()
    for path in paths:
        if scopes and not any(path == s or path.startswith(s + "/") for s in scopes):
            continue
        folders = PurePosixPath(path).parts[:-1]
        common = 0
        while common < min(len(shown), len(folders)) and shown[common] == folders[common]:
            common += 1
        for depth in range(common, len(folders)):
            lines.append(f"{'  ' * depth}- **{folders[depth]}/**")
        shown = folders
        size, (summary, symbols, uses) = entries[path]
        line = f"{'  ' * len(folders)}- `{PurePosixPath(path).name}` ({size})"
        if summary:
            line += f" {summary}"
        if symbols:
            hidden = len(symbols) - MAX_SYMBOLS
            line += f" · {', '.join(symbols[:MAX_SYMBOLS])}{f' +{hidden}' if hidden > 0 else ''}"
        if uses:
            line += f" → {', '.join(sorted(uses))}"
        if users[path]:
            line += f" ← {', '.join(sorted(users[path]))}"
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    selected = [normpath(s) for s in sys.argv[1:] if normpath(s) != "."]
    print(build_map(Path(run_git("rev-parse", "--show-toplevel").strip()), selected))
