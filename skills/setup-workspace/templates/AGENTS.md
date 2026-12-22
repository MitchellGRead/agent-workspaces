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
| `.documentation/` | The owner's processes and decisions. Index: `.documentation/README.md` |
| {{folder}} | {{what lives there}} |

<!-- Add-area mode: the workspace root's AGENTS.md also gets an "Areas" table with one row
per area folder ("Folder | What | Its guide"). An area's own guide skips anything the
root already says, such as shared boundaries. -->

## Tools and commands

| Command or tool | What it does |
|---|---|
| {{command}} | {{what it does, and when to run it}} |

<!-- Pillar 2, operating rules. List only commands seen in the folder or given by the owner.
No commands at all (a writing workspace, for example) → delete this section. -->

## How work happens here

1. {{First step, e.g. "Read the idea in notes/ideas.md and ask which one, if unclear."}}
2. {{Next step}}
3. **Stop and ask:** {{the point where the owner decides, e.g. "show the draft; wait for approval"}}
4. {{Last step, e.g. "Move the approved post to posted/ once the owner says it went out."}}

Plan first when the work is more than a small change: show the steps, then ask only
what is the owner's call. Explain choices in plain words.

<!-- Pillars 2 and 3. The steps are the short version. The full procedure goes in an SOP in
.documentation/, and this section links to it. -->

## Boundaries

- Don't read secrets: `.env` files, keys, passwords, tokens.
- Don't send, post, publish, buy, book or delete anything without the owner saying yes
  to that one action. A yes to one does not cover the next.
- Don't change anything outside this workspace.
- {{Workspace-specific never-do, e.g. "Never name a client or a colleague in a post."}}

<!-- Pillar 2. Keep the defaults unless the owner removes one. Add what is specific to this work. -->

## What done means

- **Checks:** {{command that must pass, e.g. `npm run check`}} <!-- or: "None yet." -->
- **Self-check:** {{what the agent looks at itself before handing back, e.g. "print the part's volume and bounding box; read the render"}}
- **Owner's gate:** {{who looks at what, and when, e.g. "the owner approves every draft before it is posted"}}
- **Before saying it's done:** {{a short checklist, e.g. "one idea per post; under 200 words; no client names"}}
- **Not checked yet:** {{anything assumed but not verified}} <!-- delete if empty -->

Don't loosen a check to get through it. If a check is wrong, say so and fix it as
its own change.

<!-- Pillar 4, verification. It's a spectrum: automate what you can, and for the rest,
decide where you'll check. Software sits near "checks". Writing and taste-led work
sit near "owner's gate". Most work is a mix. -->

## Docs

`.documentation/` holds the owner's processes (SOPs), decisions and reference notes,
written for a person to follow. Its `README.md` lists them. A new process gets a file
there, named by what it's for (`sop-drafting-a-post.md`), and a row in the index. It
does not go in this file; this file links to it.

## When you're corrected

When the owner corrects you, or a check or gate catches something new, propose one
fix and where it goes, then ask before writing it:

| What it is | Where it goes |
|---|---|
| A one-off | Nowhere |
| A rule for the agent | This file |
| A process or a decision | `.documentation/` |
| Something a command could check | A check, listed under "What done means" |
| A procedure done with the agent three or more times | A skill that points to its SOP |

<!-- Pillar 5, learn. It comes after verification and only when something new turned up. -->
