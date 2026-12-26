# TypeScript adapter

## Gates

With the project's package manager, the scripts of the nearest `package.json` that only check:
usually `typecheck`, `lint`, `format:check` and `test`. Read each script first: some rewrite files.

Find out what the gates cover:

- If lint is not type-aware, unawaited promises, async callbacks where a sync one is expected, leaking
  `any` and non-exhaustive `switch` pass it. Look for them yourself.
- Some runners can be configured to pass with zero tests. Check that the tests of the change ran.

## What the gates miss

Check only what the diff touches. Each item is a lead to verify, not a finding.

- `await res.json()` or a storage read cast with `as`, without a schema or a generated type.
- New `as`, `!`, `eslint-disable` or `@ts-expect-error` without a reason.
- Hand-written type or fetcher duplicating a generated client.
- `??` or `||` default that shows unknown as a valid value.
- Sequential `await`s that could run together; `Promise.all` where one failure must not drop the rest.
- User-controlled value in a URL, a redirect, a path or a shell command.
- New logic (parsing, money, branches) without a test of the pure function. Do not request a kind of
  test the project cannot run.
