# Plan: the habit streaks API

**Status:** done. Every step is built. **Updated:** 2026-12-22.

## Goal

Build the first working version of the API, so people trying this setup have real code,
tests and CI to look at, not only the docs around them.

## Scope

- **In:** create a habit, check in for a day, read a habit's streaks, a health check,
  `pnpm check`, and CI that runs it.
- **Not in:** auth, hosting, a frontend. Also not in this version: listing, renaming or
  deleting habits, and undoing a check-in.

## Approach

Hono handles HTTP and SQLite stores habits and check-in dates. Streaks are worked out
from the stored dates on each read, by a function that takes the dates and today's date
and touches neither HTTP nor the database. That keeps the streak tests small, and
follows [0001 (what counts as a streak)](../decisions/0001-streak-rule.md). The
database driver is `better-sqlite3`: see [0002](../decisions/0002-sqlite-driver.md).

"Today" is passed in, not read from the clock inside the logic, so tests can fix the
date. HTTP tests call the app directly with Hono's `app.request()`, with no server running.

Packages beyond the stack: `@hono/node-server` (the adapter that runs Hono on Node),
`typescript`, `@types/node`, and ESLint with `typescript-eslint`. TypeScript stays on 6.0:
see [0003](../decisions/0003-typescript-version.md).

CI is one workflow in this folder, for when it is its own repo. The repo that holds this
example has a second one at its root, because GitHub ignores workflows in subfolders.

### Endpoints

In these examples, today is 2026-03-10 (UTC). The errors
listed here all look like `{ "error": "<what was wrong>" }`. Both `POST` endpoints also
return a 400 if the body isn't a JSON object.

| Endpoint | Does | Success | Errors |
|---|---|---|---|
| `GET /health` | Says the API is up | 200 | none |
| `POST /habits` | Creates a habit. Spaces around the name are removed | 201 | 400: name missing or blank |
| `POST /habits/:id/check-ins` | Records a day | 201, or 200 if that day was already recorded | 400: not a real `YYYY-MM-DD` date, over 7 days old, or in the future. 404: no such habit |
| `GET /habits/:id/streak` | Returns both streaks | 200 | 404: no such habit |

**`GET /health`**

```
200  { "status": "ok" }
```

**`POST /habits`**

```
     { "name": "Read" }
201  { "id": 1, "name": "Read" }
```

**`POST /habits/1/check-ins`**

```
     { "date": "2026-03-08" }
201  { "habitId": 1, "date": "2026-03-08" }

     { "date": "2026-03-02" }
400  { "error": "date must be within the last 7 days" }
```

**`GET /habits/1/streak`**, with check-ins on 6, 7, 8, 9 and 10 March

```
200  { "habitId": 1, "current": 5, "longest": 5 }
```

### Data

| Table | Columns | Rule |
|---|---|---|
| `habits` | `id`, `name` | |
| `check_ins` | `habit_id`, `date` | One row per habit and day, so a duplicate can't be stored |

## Steps

Steps 1 to 3 are one PR each and follow [the SOP](../sop/change-the-api.md).

1. **Skeleton:** project setup, `GET /health` with its test, `pnpm check`, and CI.
2. **Check-ins:** the database, `POST /habits` and `POST /habits/:id/check-ins`.
3. **Streaks:** the streak function and `GET /habits/:id/streak`.
4. **Close the plan:** its lasting choices are decisions 0001 to 0003. The API is small
   enough for the Map in `AGENTS.md`, so it has no system doc.

## How we'll know it worked

- `pnpm check` passes locally and in CI on every PR.
- Every case under "Tests cover" in [`AGENTS.md`](../../AGENTS.md) has a test.
- The example in decision 0001 passes as a test, including the 8 March backfill.
- A fresh copy of this folder passes `pnpm install` and `pnpm check` on Node 24.
- The owner has merged all three PRs.

## Open questions

None. The owner approved the endpoints, tables, packages and CI setup on 2026-12-22.
