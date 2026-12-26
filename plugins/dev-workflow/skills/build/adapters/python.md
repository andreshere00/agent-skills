# Python adapter

## Commands

Use the first runner the project shows: `uv.lock` -> `uv run`; `poetry.lock` -> `poetry run`;
`Pipfile.lock` -> `pipenv run`; otherwise the project's virtual environment. In a monorepo, run
from the folder with the manifest or pass it (`uv run --project <dir>`).

| Step | Detect | Command (with the runner) |
| --- | --- | --- |
| Lint | `[tool.ruff]`, `ruff.toml` | `ruff check <paths>` |
| Format | same | `ruff format <paths>` |
| Types | `[tool.mypy]`, `mypy.ini` | `mypy <paths>` |
| Types | `[tool.pyright]`, `pyrightconfig.json` | `pyright <paths>` |
| Tests | `[tool.pytest]`, `pytest.ini`, `tests/` | `pytest <test file>` first, then `pytest` |

Black, Flake8, isort or unittest: use them if the project does. Add dependencies with the manager
(`uv add`, `poetry add`), never by editing the lockfile.

New project with no tools chosen: `uv`, Ruff (rules `E,F,I,UP,B,S,ANN,D`, Google docstrings), mypy
in `strict` mode and Pytest.

## Typing

- Annotate every parameter and return type, `-> None` included.
- Modern syntax if the minimum Python version allows it: `list[str]`, `X | None`.
- No bare `Any` and no `# type: ignore` without a one-line reason. Prefer `Protocol`, `TypedDict`
  and `Literal`.

## Docstrings

On every public function, method and class; on private helpers, a one-line comment only if the why
is not obvious. Use the project's style. Default is Google: an imperative summary line ending in a
period, then `Args`, `Returns`, `Yields`, `Raises`, without repeating types.

```python
def convert(amount: Decimal, currency: str, rate_date: date) -> Decimal:
    """Convert an amount to EUR using the reference rate of the given day.

    Args:
        amount: Value in the source currency.
        currency: ISO 4217 code of the source currency.
        rate_date: Day whose reference rate is used.

    Returns:
        The amount in EUR, rounded to 2 decimals.

    Raises:
        RateNotFoundError: If no rate exists for that day.
    """
```

## Errors and tests

- Raise exceptions of the project's own hierarchy. Never `except Exception: pass`.
- Test names state the behaviour: `test_{method}_{state}_{expected}`.
- Unit tests never reach the network.
- Tests that share a database schema run in series.
