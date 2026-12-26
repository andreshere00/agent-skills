# Python adapter

## Gates

With the project's runner (`uv run`, `poetry run` or its virtual environment), and only the tools it
configures: `ruff check <paths>`, `ruff format --check <paths>`, `mypy <paths>` or `pyright <paths>`,
`pytest <tests>`.

If the project uses Ruff, these rules catch real bugs and are often off. Run them on the changed
files and keep only the hits on changed lines:

```bash
ruff check --no-fix --select ASYNC,DTZ,BLE,RUF,PT <files>
```

## What the gates miss

Check only what the diff touches. Each item is a lead to verify, not a finding.

### Input and secrets

- SQL or shell commands built with f-strings; unsafe deserialisation of external data.
- Secret in a plain type that a log, `repr` or exception message can print.
- External call without timeout.

### Async and concurrency

- Sync I/O or CPU-heavy work inside `async def`, also through a helper.
- Task created and not referenced; `gather` leaving siblings running after a failure.
- Check-then-act on shared state without a lock or a constraint.

### Errors

- `except Exception` returning an empty default: a failure looks like empty data.
- A new failure that does not map to the project's own errors.

### Tests

- Asserts only a status code, or recomputes the expected value with the production formula.
- Mock patched where defined instead of where looked up; mock without `spec`; async mock not
  asserted as awaited.
- Network access; missing failure or empty case.
