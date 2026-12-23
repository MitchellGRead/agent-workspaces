# 0002: SQLite driver is better-sqlite3

**Date:** 2026-12-22. **Status:** accepted.

## Decision

- The API talks to SQLite through the `better-sqlite3` package.
- It does not use `node:sqlite`, the driver built into Node.

## Example

```ts
import Database from "better-sqlite3";   // yes
import { DatabaseSync } from "node:sqlite"; // no
```

## Why

- `node:sqlite` isn't stable yet. Node 24's docs mark it a release candidate.
- `better-sqlite3` is established, supports Node 22 and up, and ships ready-built
  binaries for macOS, Linux and Windows, so most people have nothing to compile.

## What it costs

- One more dependency, plus `@types/better-sqlite3` for its types.
- It contains native code. On a platform without a ready-built binary, installing it
  needs a compiler.

## What follows from it

- pnpm warns that it ignored this package's build script. That is fine where a
  ready-built binary exists; the package works without running the script.
- If `node:sqlite` becomes stable, switching to it is a new decision record.
