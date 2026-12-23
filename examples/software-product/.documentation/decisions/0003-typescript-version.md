# 0003: TypeScript stays on 6.0 for now

**Date:** 2026-12-22. **Status:** accepted.

## Decision

- The project uses TypeScript 6.0, although version 7 is out.
- It moves to 7 once `typescript-eslint` supports it.

## Example

`package.json` has `"typescript": "~6.0.3"`. The `~` allows 6.0.4 but not 6.1 or 7.

## Why

- `pnpm lint` uses `typescript-eslint`, which supports TypeScript only below 6.1.

## What it costs

- The example misses what's new in TypeScript 7 until then.
- Someone has to notice when support arrives. To check, run
  `npm view typescript-eslint peerDependencies`.

## What follows from it

Don't accept a TypeScript upgrade on its own. Upgrade it together with
`typescript-eslint`, in a new decision record that replaces this one.
