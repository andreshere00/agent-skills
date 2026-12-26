# TypeScript adapter

## Commands

Take the package manager from the `packageManager` field or the lockfile: `bun.lock` -> `bun`;
`pnpm-lock.yaml` -> `pnpm`; `yarn.lock` -> `yarn`; `package-lock.json` -> `npm`. Never mix two.

Run the scripts of the nearest `package.json` (`<manager> run <script>`), whose usual names are
`typecheck`, `lint`, `format:check` and `test`. With Bun, `bun run test` runs the script and
`bun test` runs Bun's own runner: they are not the same. If there is no type script, run the local
`tsc --noEmit`.

New project with no tools chosen: Bun, `strict` TypeScript, ESLint, Prettier and Vitest.

## Typing

- `strict: true`; prefer `noUncheckedIndexedAccess` in new projects.
- No `any`: use `unknown` and narrow. No `as` or `!` without a one-line reason; prefer type guards
  and `satisfies`.
- Annotate parameters and the return type of exported functions; infer locals.
- Model states with discriminated unions (`{ status: "ok" } | { status: "error" }`), not boolean
  flags. Use `readonly` and `as const` for fixed data.
- `type` for unions and shapes, `interface` for object contracts meant to be extended.
- Validate external data (API, files, storage) at the boundary with the project's schema library,
  and derive the types from the schema.
- If the API client is generated from a contract, regenerate it. Never hand-write types or fetchers
  that duplicate it.

## TSDoc

On every exported function, hook, component and type, without repeating types. Internal helpers get
a one-line comment only if the why is not obvious.

```ts
/**
 * Formats an amount for display.
 *
 * @param amount - Value as a decimal string.
 * @param currency - ISO 4217 code.
 * @returns The formatted string in the active locale.
 */
```
