<!--
Starter AGENTS.md. The setup-workspace skill fills every {{placeholder}} and removes
every comment, including this one. A section that does not apply is deleted, not left
empty. Aim for under ~120 lines: this file is loaded in every session, so it is a map,
not a manual. Long procedures go in .documentation/.
-->

# {{Workspace name}}: agent guide

{{One paragraph. What this workspace is for, who the work is for, and what is not
here. Example: "Drafts my LinkedIn posts about what I build. I review and post every
one myself. Not for replying to comments or messaging people."}}

<!-- Pillar 1, purpose. Keep the "not here" part: it stops the agent drifting. -->

## Map

| Where | What's in it |
|---|---|
| `AGENTS.md` | This guide. The source of truth for how an agent works here |
| `.documentation/` | The owner's processes, decisions, plans and how things work. Index: `.documentation/README.md` |
| {{folder}} | {{what lives there}} |

<!-- Add-area mode: the workspace root's AGENTS.md also gets an "Areas" table with one row
per area folder ("Folder | What | Its guide"). An area's own guide skips anything the
root already says, such as shared boundaries. -->

## Tools and commands

| Command or tool | What it does |
|---|---|
| {{command}} | {{what it does, and when to run it}} |

<!-- Pillar 2, operating rules. List only commands seen in the folder or given by the owner.
For a tool that isn't in the folder, say where it comes from: an app or CLI to install,
and how the agent finds it. No commands at all (a writing workspace, for example) →
delete this section. -->

## How work happens here

1. {{First step, e.g. "Read the idea in notes/ideas.md and ask which one, if unclear."}}
2. {{Next step}}
3. {{The owner's gate, if there is one, e.g. "Show the draft and wait for approval before it is posted."}}
4. {{Last step, e.g. "Move the approved post to posted/ once the owner says it went out."}}

Plan first when the work is more than a small change: show the steps, then start. Ask first
only if a step is on the "Stop and ask" list, or the request could mean two quite different
things. Work that spans more than one sitting or change starts as a plan in
`.documentation/plans/`. Explain choices in plain words.

<!-- Pillars 2 and 3. The steps are the short version. The full procedure goes in an SOP in
.documentation/, and this section links to it. -->

## Boundaries

Work without checking in. When something is easy to undo, make a reasonable choice, say
what you chose, and keep going.

**Stop and ask** before anything hard to undo, or harmful if it's wrong:

- sending, posting or publishing something other people will see
- spending money, or booking or signing up for something
- deleting or overwriting something that can't be restored; if there's no version history,
  keep a copy first and carry on
- loosening a boundary, an approval or the owner's gate in this file
- {{workspace-specific, e.g. "starting a print that runs overnight"}}

A yes covers that one action, not the next one like it.

**Already approved,** no need to ask each time: {{steps in the process that reach outside
the workspace, e.g. "pushing a work branch and opening its pull request"}}

**Never:**

- read secrets: `.env` files, keys, passwords, tokens
- change anything outside this workspace, unless it's approved above or the owner said yes to it
- {{workspace-specific never-do, e.g. "name a client or a colleague in a post"}}

<!-- Pillar 2. The test for a stop: would this be hard to undo, or do harm if it's wrong?
If not, leave it out. Move a stop to "Never" if the owner always does it themselves, such
as posting. "Already approved" holds only what the owner clearly said yes to: delete it, and
the words "it's approved above or", if there's nothing in it. -->

## What done means

- **Checks:** {{command that must pass, e.g. `npm run check`}} <!-- or: "None yet." -->
- **Self-check:** {{what the agent looks at itself before handing back, e.g. "print the part's volume and bounding box; read the render"}}
- **Review:** {{who else looks before the owner, e.g. "an agent with fresh context reviews the PR, and breaks a throwaway copy of the code to see whether the tests notice"}} <!-- delete if none -->
- **Owner's gate:** {{who looks at what, and when, e.g. "the owner approves every draft before it is posted"}}
- **Before saying it's done:** the docs, including any system doc, match what changed; {{a short checklist, e.g. "one idea per post; under 200 words; no client names"}}
- **Not checked yet:** {{anything assumed but not verified}} <!-- delete if empty -->

Don't loosen a check to get through it. If a check is wrong, say so and fix it as
its own change.

<!-- Pillar 4, verification. It's a spectrum: automate what you can, and for the rest,
decide where you'll check. Software sits near "checks". Writing and taste-led work
sit near "owner's gate". Most work is a mix. "Checks" lists only commands that exist
and have been run; a check still to build goes under "Not checked yet". -->

## Docs

`.documentation/` holds the owner's docs, written for a person to read. Its
`README.md` lists them. There are four kinds, one folder each, and every file is named
by what it's for. Nothing else goes at the top level of `.documentation/` besides
`README.md`:

| Kind | File | Holds | Written when |
|---|---|---|---|
| Process (SOP) | `sop/<what>.md` | The steps of a job done again and again | A job repeats |
| Decision | `decisions/NNNN-<what>.md`, numbered from `0001` | One decision: what, an example, why, what it costs | Something is decided that the agent must respect |
| Plan | `plans/<what>.md` | A larger piece of work: goal, scope, approach, steps, how we'll know it worked | Work spans more than one sitting or change |
| System | `system/<what>.md` | How the thing works now: its parts, how they connect, and what must stay true | Explaining a part takes more than a row in the Map |

Each doc gets a row in the index, under a heading for its kind; add the heading if it's
missing. None of them go in this file; this file links to them.
A decision that changes gets a new record that replaces the old one; the old one stays.
A system doc is the opposite: it describes now, so any change that makes it wrong updates
it in the same change.
A plan's status lives in the plan, not the index, worded so it stays true once the work is
handed over ("steps 1 and 2 are built", not "waiting for approval"). Its last step,
once it's shown to have worked, is to close it: lasting choices become decision records, "how it works" becomes a
system doc if it's too big for the Map, and the status becomes done.

<!-- Keep all four rows even before a doc of that kind exists: they are the naming rules
the agent follows when it writes the first one. -->

## When you're corrected

When the owner corrects you, or a check or gate catches something new, make one fix in
the place it belongs, and tell the owner what you added and where:

| What it is | Where it goes |
|---|---|
| A one-off | Nowhere |
| A rule for the agent | This file |
| A process | An SOP in `.documentation/sop/` |
| A decision | A record in `.documentation/decisions/` |
| Something a command could check | A check, listed under "What done means" |
| A procedure done with the agent three or more times | A skill that points to its SOP |

<!-- Pillar 5, learn. It comes after verification and only when something new turned up. -->
