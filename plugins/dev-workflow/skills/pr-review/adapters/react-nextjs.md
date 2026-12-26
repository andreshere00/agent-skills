# React and Next.js adapter

Use together with [typescript.md](typescript.md). Each item is a lead to verify, not a finding.

## Server and client boundary (Next.js)

- Server Action, route handler or middleware/proxy file without its own authentication and ownership
  check. An action accepts direct POST requests even if no button calls it.
- Action arguments not validated; returns more than the interface needs.
- Whole user, account or config object passed to a Client Component: every field reaches the browser.
  Server-only module without `server-only`.
- Data hidden with styles or state that the browser should not have received.
- `"use client"` higher in the tree than needed; secret behind `NEXT_PUBLIC_`.
- User-controlled URL in `href` or `redirect`; `dangerouslySetInnerHTML`.

## React

- Effect used for derived state, event logic, POSTs or chained updates.
- Fetch in an effect without cancelling stale responses.
- Hydration risk: `new Date()`, random values, `window` or locale-dependent `Intl` during render.
- Unstable or index `key` in a list that reorders.
- Missing loading, empty or error state.

## Text and accessibility

- In a localised project: hard-coded interface text, key missing in one locale, format that ignores
  the active locale.
- Clickable non-button; control without accessible name; `role` without its keyboard behaviour;
  focus lost in dialogs; meaning carried by colour alone.
