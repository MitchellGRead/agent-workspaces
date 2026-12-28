# Agent workspaces

Coding agents (Claude Code, Codex and others) can do far more than code, if the
folder they work in tells them what it's for, how to work there and what "done"
means. This repo holds a skill that sets up such a folder, a **workspace**, for any
kind of work, and three example workspaces made with it.

## The five pillars

| # | Pillar | The question it answers |
|---|---|---|
| 1 | Purpose | What is this workspace for, and what is not here? |
| 2 | Operating rules | How does the agent work here: tools, never-dos, when to stop and ask? |
| 3 | Process | What do you do repeatedly, and what have you decided? |
| 4 | Verification | How do you know it's right? |
| 5 | Learn | When verification turns up something new, where does it go? |

**Verification is a spectrum.** Software can be checked almost entirely by a machine.
Writing and taste-led work need you to look. Most work is a mix. The rule:
**automate what you can; for the rest, decide where you'll check.**

**Boundaries are for what's hard to undo.** The agent stops before it sends, publishes,
spends or deletes for good, unless you approved that step in advance. For anything easy to undo, it makes a reasonable choice, tells
you, and keeps going.

**Where things live:**

| | `AGENTS.md` | `.documentation/` | Skills |
|---|---|---|---|
| Read by | The agent, every session | You, and the agent when pointed there | The agent, when a task matches |
| Holds | The map: purpose, rules, where things are, what "done" means | Your processes (SOPs), decisions, plans for larger work, and how the system works | A repeated procedure, packaged |
| Rule | Short: a map, not a manual | The source of truth | Points to the docs; never the other way round |

## Use the skill

Copy `skills/setup-workspace/` into your agent's skills folder:

- Claude Code: `~/.claude/skills/setup-workspace/`
- Codex: `~/.agents/skills/setup-workspace/`

Then open the folder you want to set up and ask: *"set up this workspace"*, or
*"add an area for marketing"* in a workspace that already has an `AGENTS.md`.

The agent reads the folder and asks how you do the work today. Then a sub-agent
researches how this kind of work is done well (the usual flows, and the tools that
help), and the agent talks through ideas with you. It asks only what's still open,
plays the setup back, and writes `AGENTS.md`, `CLAUDE.md` (one line that points Claude
Code at `AGENTS.md`) and `.documentation/`. Then it suggests a first real task. Your
corrections on that task are what make the workspace good.

## Examples

Built with the skill; they land in `examples/` as they're finished.

| Workspace | What it does | Where on the verification spectrum |
|---|---|---|
| [`examples/software-product/`](examples/software-product/) | A small habit-streak API | Machine-checked: tests and CI |
| [`examples/3d-printing/`](examples/3d-printing/) | Designing, slicing and printing parts | Mixed: self-checks, renders and slices, then the physical print |
| [`examples/marketing/`](examples/marketing/) | Drafting LinkedIn posts. For now only an ideas file: the skill sets it up on camera | Owner's gate: you approve every post |

To try one, copy it out of this repo first. Agents also read `AGENTS.md` and
`CLAUDE.md` from parent folders, so a nested copy picks up this repo's files too.

## Licence

MIT. Copy the skill, change it, share it.
