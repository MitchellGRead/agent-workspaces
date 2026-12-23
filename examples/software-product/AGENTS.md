# Habit streaks: agent guide

A small API that tracks habit streaks. It's for people trying an agent-ready setup,
so clear beats clever. It is not a real product: no auth, no hosting.

## Map

| Where | What's in it |
|---|---|
| `AGENTS.md` | This guide. The source of truth for how an agent works here |
| `.documentation/` | The owner's processes, decisions, plans and how things work. Index: `.documentation/README.md` |
| `.documentation/decisions/` | What has been decided and why. Read the streak rule before touching streak logic |
| `.documentation/plans/` | Larger work, planned, in progress or done. `habit-streaks-api.md` has the first version's endpoints, with examples |
| `src/` | The API. `app.ts` has the routes, `dates.ts` the check-in date rules, `streaks.ts` the streak calculation, `database.ts` the tables; `server.ts` starts it all |
| `test/` | Tests. They call the app directly, with an in-memory database and a date the test picks |
| `.github/workflows/check.yml` | CI. Runs `pnpm check` once this folder is its own repo |

## Tools and commands

Stack: Node 24, pnpm, TypeScript, Hono (HTTP), SQLite (storage), Vitest (tests).

| Command | What it does |
|---|---|
| `pnpm install` | Installs dependencies. Run it first |
| `pnpm check` | Typecheck, lint and tests in one go. Run it before every PR |
| `pnpm dev` | Runs the API at `http://localhost:3000` and restarts on changes. Set `PORT` to change the port. Data goes in `habits.db`, which git ignores; delete it to start again |
| `pnpm test` | Tests only |
| `pnpm typecheck` | Types only |
| `pnpm lint` | Lint only |

## How work happens here

1. **Plan.** Say what behaviour is wanted, with an example request and response.
2. **Write the failing test first.** Run it and see it fail for the right reason.
3. **Write the code.** The smallest change that passes.
4. **Run `pnpm check`.**
5. **Open a PR,** then have an agent with fresh context review it.

Full steps: [`.documentation/sop/change-the-api.md`](.documentation/sop/change-the-api.md).
Show the plan, then start. Ask first only if a step is on the "Stop and ask" list, or the
request could mean two quite different things. Explain choices in plain words.

## Boundaries

Work without checking in. If it's easy to undo, choose, say what you chose, and keep going.

**Stop and ask** before anything hard to undo, harmful if it's wrong, or that the owner
wants to decide:

- publishing or sending anything outside this repo's pull requests
- spending money or signing up for something
- deleting or overwriting something git can't restore (`habits.db` is fine to delete)
- loosening a boundary, an approval or the owner's gate in this file
- adding a dependency beyond the stack above
- changing the database schema, or an existing endpoint's request or response
- changing the streak rule

A yes covers that one action, not the next one like it.

**Already approved,** no need to ask each time: pushing a work branch and opening its PR.

**Never:**

- read secrets: `.env` files, keys, passwords, tokens
- change anything outside this workspace, unless the owner said yes to it
- add auth, hosting or deploy config
- skip, delete or weaken a test to make the checks pass
- commit straight to `main`, or merge a PR

## What done means

- **Checks:** `pnpm check` passes locally, and CI passes running the same command.
- **Tests cover:** success and bad input for every endpoint. For streaks: a gap, a
  duplicate day, a backfill that joins two streaks, the 7-day limit, and month and
  year boundaries.
- **Review:** an agent with fresh context, not the one that wrote the code, reviews
  the PR, and breaks a throwaway copy to see whether the tests notice. Its findings are
  fixed or answered before the owner sees it.
- **Owner's gate:** the owner reviews and merges every PR.
- **Before saying it's done:** the new test was seen failing first; the docs,
  including any system doc, match the behaviour; the PR includes the `pnpm check` output.

Don't loosen a check to get through it. If a check is wrong, say so and fix it as
its own change.

## Docs

`.documentation/` holds the owner's docs, written for a person to read. Its
`README.md` lists them. There are four kinds, one folder each, and every file is named
by what it's for. Nothing else goes at the top level of `.documentation/` besides
`README.md`:

| Kind | File | Holds | Written when |
|---|---|---|---|
| Process (SOP) | `sop/<what>.md` | The steps of a job done again and again | A job repeats |
| Decision | `decisions/NNNN-<what>.md`, next free number | One decision: what, an example, why, what it costs | Something is decided that the agent must respect |
| Plan | `plans/<what>.md` | A larger piece of work: goal, scope, approach, steps, how we'll know it worked | Work spans more than one PR |
| System | `system/<what>.md` | How the API works now: its parts, how they connect, and what must stay true | Explaining a part takes more than a row in the Map |

Each doc gets a row in the index, under a heading for its kind; add the heading if it's
missing. None of them go in this file; this file links to them.
A decision that changes gets a new record that replaces the old one; the old one stays.
A system doc is the opposite: it describes now, so any change that makes it wrong updates
it in the same change.
A plan's status lives in the plan, not the index, worded so it stays true once the work is
handed over ("steps 1 and 2 are built", not "waiting for approval"). Its last step,
once it's shown to have worked, is to close it: lasting choices become decision records, "how it works" becomes a
system doc if it's too big for the Map, and the status becomes done.

## When you're corrected

When the owner corrects you, or a check or gate catches something new, make one fix in
the place it belongs, and tell the owner what you added and where:

| What it is | Where it goes |
|---|---|
| A one-off | Nowhere |
| A rule for the agent | This file |
| A process | An SOP in `.documentation/sop/` |
| A decision | `.documentation/decisions/` |
| Something a command could check | A check, run by `pnpm check` and listed under "What done means" |
| A procedure done with the agent three or more times | A skill that points to its SOP |
