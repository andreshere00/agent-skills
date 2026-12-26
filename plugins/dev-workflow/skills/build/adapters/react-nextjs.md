# React and Next.js adapter

Use together with [typescript.md](typescript.md). Skip the Next.js items in a plain React project.

## Components and state

- Compose the project's component library before writing a custom widget, and use its styling
  system only.
- Derive values during render instead of syncing state in effects. No fetch in an effect when the
  framework or the project's data library can load it.
- Do not memoise without a measured reason. Stable `key`s; virtualise only long lists.
- Cover the loading, empty and error states.

## Next.js

- Server Components by default. Put `"use client"` on the smallest leaf that needs interaction.
- Fetch on the server and in parallel (`Promise.all`).
- Server Actions and route handlers check authentication, ownership and arguments themselves: they
  accept direct requests.
- Pass to a Client Component only the fields it shows: all of them reach the browser.
- `next/image`, `next/font`, and `next/dynamic` for heavy widgets.

## Text and formats

- If the project is localised, no hard-coded interface text: add every key to every locale.
- Format numbers, currencies and dates with `Intl` and the active locale. Do not translate names or
  codes that come from external data.
- Output that depends on the clock, randomness or the runtime's locale data can differ between
  server and browser: make it deterministic.

## Accessibility

Native elements for actions, an accessible name on every control, keyboard and focus handling in
dialogs, sufficient contrast in every theme, and respect for `prefers-reduced-motion`.
