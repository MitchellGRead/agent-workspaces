---
name: setup-workspace
description: Set up a folder so a coding agent can work in it, for any kind of work (software, marketing, video, 3D printing, personal admin, managing a team). Use when starting a new workspace or adding a new area to an existing one, e.g. "set up this workspace", "make this folder agent-ready", "add an area for X", "write an AGENTS.md for this". Starts from a proven AGENTS.md template, reads the folder, researches how this kind of work is done well and talks it through with the owner, then settles only what's still open.
---

# Set up a workspace

A **workspace** is a folder an agent works in. It's usually a git repo, but its
contents can be anything. An **area** is a subfolder of a workspace with a purpose of
its own (`marketing/` inside a personal workspace, for example).

You understand the work first (step 3), then set the workspace up around five pillars.
Every section you write belongs to one of them:

| # | Pillar | The question it answers | Where it lives |
|---|---|---|---|
| 1 | Purpose | What is this for, and what is not here? | Top of `AGENTS.md` |
| 2 | Operating rules | How does the agent work here: tools, never-dos, when to stop and ask? | `AGENTS.md` (later, skills for repeated tasks) |
| 3 | Process | What does the owner do repeatedly, and what has been decided? | `.documentation/` |
| 4 | Verification | How do we know it's right? A spectrum from machine checks to the owner's gate | `AGENTS.md` "What done means" |
| 5 | Learn | After verification, when something new turned up, where does it go? | `AGENTS.md` "When you're corrected" |

Two rules run through all of it:

- **Verification: automate what you can; for the rest, decide where you'll check.**
- **Boundaries: stop only for what is hard to undo, or does harm if it's wrong.** Sending,
  publishing, spending and deleting for good are. Drafting, editing, restructuring and
  trying things out are not: the agent makes a reasonable choice, says what it chose, and
  keeps going. This holds for the workspace you write, and for you while you set it up.

## 1. Pick the mode

- **New workspace:** the folder has no `AGENTS.md`. You write one at its root.
- **Add an area:** the workspace root has an `AGENTS.md` and the owner names a
  subfolder (new or existing) for the area. You write the area's own `AGENTS.md` and
  add a row for it to an "Areas" table in the root's `AGENTS.md`.
- **Already set up:** the target already has an `AGENTS.md`. Don't rewrite it. Compare
  it with `templates/AGENTS.md`, list the pillars it's missing, and ask which to add.

Say which mode you're in, in one line, before anything else.

## 2. Read before you ask

Never ask what you can find out. Before the first question:

- List the folder, two levels deep. Read any `README`, notes and existing docs.
- Spot tools: `package.json`, `pyproject.toml`, `Makefile`, `scripts/`, config files,
  file types (`.stl`, `.mp4`, `.md` drafts). Note the commands you can see.
- Check for git, and for secrets that must stay unread (`.env`, key files). Note
  where they are. Don't open them.
- Check the parent folders for an `AGENTS.md` or `CLAUDE.md`. Agents read those too, so
  a workspace inside another one inherits its rules. If there is one, say so: it may be
  add-area mode, or the owner may want the workspace somewhere else.
- Note any part that takes more than a row in the Map to explain. Propose a system doc
  for it in the playback.
- In add-area mode, read the root `AGENTS.md`: the area inherits its boundaries.

Write down what you inferred. You'll use it in the next two steps.

## 3. Understand the work

Don't open with the pillars, and don't name them yet. First work out what the owner is
trying to do and what doing it well looks like. A workspace built on a thin picture of
the work ends up generic.

1. **Get the picture.** Before any research, ask what they're trying to do, how they
   do it today (the steps and tools, even if it's rough or only in their head), and
   what would make this workspace worth having. Skip what the folder and the request
   already tell you. Follow what they say. End your turn after asking.
2. **Research it, in a sub-agent.** If you can start a sub-agent, hand the research to
   one: its searching stays out of the setup conversation and you keep only what it
   found. Brief it with the work and how the owner does it today, in a few lines,
   without their private details (names, clients, paths). Ask for a short report that
   builds on what they already do, with a source or "my judgement" for each item:
   - **Practices:** how people who do this work well go about it, common mistakes, and
     what can be checked and how.
   - **Flows:** the steps people in this work repeat, from idea to finished, and which
     of them the owner's current way leaves out.
   - **Tools:** what would help this workspace: what each does, free or paid, how to
     install it, and whether it's already on this machine (on the `PATH`, or where the
     system keeps installed apps).

   Tell it to prefer people who do the work over pages selling a tool, and that two or
   three searches per area are plenty. With no sub-agent, do the same yourself. If you
   can't search at all, say that you're working from what you already know.

   Treat the work as new. If the owner points you to something they already have, such
   as another folder, repo or set of scripts, read it: borrow its patterns, never its
   personal content, and keep the new workspace working on its own.
3. **Bring back ideas.** In one short message:
   - the work as you now understand it, in two or three lines
   - steps their current way leaves out that are worth adding, and why
   - the tools worth having: which are already here, which to install, and how
   - three to five practices worth building in, each with why it matters *for this
     owner*, and its source or "my judgement"
   - where there's a real choice in how the workspace could run, two or three options
     and the one you'd pick
   - what you'd leave out for now

   Then ask what fits, what doesn't and what's missing. End your turn.

Match the effort to the work: one round is enough for a small or familiar job. Go round
again only if the answer changes the picture. Leave out practices the
owner turned down. If they agreed in general ("mostly fits"), keep the ones they didn't
mention, and list those as not confirmed in the playback.

## 4. Settle what's still open

Draft all four pillars yourself from the folder, the conversation and the research. Then
ask only about what's missing and would change what you write. Group the questions, at
most three per turn, across pillars if that's natural, each with a suggested answer the
owner can accept as is. If nothing is open, go straight to the playback.

Two things you never assume, so ask unless the owner has already said: which steps are
approved in advance, and who reviews the work.

What each pillar needs (a checklist for your draft, not a script to read out):

- **1, Purpose.** What the workspace is for, in a sentence. Who the work is for. What
  belongs somewhere else.
- **2, Operating rules.** The tools and commands, and where each one comes from: the
  folder, the machine, or an install the owner has to do. Installing software changes
  the machine outside the workspace, so suggest the command; don't run it without a yes.
  What in this work is hard to undo or does harm if it's wrong, so the agent must stop
  and ask. What it must never do. Don't collect stops for things that are easy to undo;
  if the owner wants one, that's their call.
- **3, Process.** What gets done again and again, step by step. **Which of those steps
  reach outside the workspace but are fine without asking each time**, such as opening a
  pull request. Only the owner's clear yes puts a step on that list. What has been decided
  already, and why. A decision gets a record if someone might later question or undo it; a
  plain rule goes in `AGENTS.md`. Any larger piece of work coming up that needs a plan.
- **4, Verification.** What a command or script can check. What the owner has to look at,
  and at which step. **Who reviews the work before it reaches the owner:** when a machine
  can check most of it, suggest an agent with fresh context, told to break a
  throwaway copy of the work and see whether the checks notice. When it can't, the owner
  may be the only reviewer, and that's fine. What "done" means.
  **What each check would miss:** for every automated check, name one wrong result it
  would still pass. A check that drives another program (a slicer, an exporter, a build
  tool) usually passes on that program's exit code, so open its output once and confirm
  it holds what it should. A check the owner wants that doesn't exist yet goes under
  "Not checked yet", and building it becomes the first task.

Pillar 5 needs no questions: the template's "When you're corrected" section is the
default. Mention it in the playback, and change it only if the owner asks.

If an answer is vague on something that matters, suggest a concrete version. If part of
your question went unanswered, or two answers disagree, don't quietly pick one: carry it
into the playback.

## 5. Play it back

Play back the whole setup in at most ten lines: one or two per pillar, plus the files
you'll write. Below that, and outside the ten lines, list:

- **Not confirmed:** anything you drafted that the owner hasn't seen or agreed to,
  including reasons you supplied for a decision they made. Word each one as what you'll do
  unless they object, so that a plain "looks good" settles it.
- **Contradictions:** answers that disagree, and which one you'd go with

End your turn and wait if there's a contradiction, or if something unconfirmed would be
hard to undo or do harm if it's wrong: a step approved in advance, a "never", the owner's
gate. Otherwise write the files in the same turn, and repeat the unconfirmed list in the
hand back. They're easy to change.

## 6. Write the files

From `templates/` next to this file:

| File | From | When |
|---|---|---|
| `AGENTS.md` | `templates/AGENTS.md` | Always |
| `CLAUDE.md` | one line: `@AGENTS.md` | Always. It makes Claude Code read `AGENTS.md`; other agents read `AGENTS.md` directly |
| `.documentation/README.md` | `templates/documentation-README.md` | Always |
| `.documentation/sop/<what-its-for>.md` | `templates/sop.md` | When the owner described a process in pillar 3 |
| `.documentation/decisions/NNNN-<what>.md` | `templates/decision.md` | One per decision that needs a record (see pillar 3), numbered from `0001` |
| `.documentation/plans/<what>.md` | `templates/plan.md` | Only when the owner described a larger piece of work coming up |
| `.documentation/system/<what>.md` | `templates/system.md` | Only when the folder already holds something too complex for a row in the Map |
| Folders and starter files the process needs, e.g. `drafts/` | no template | When the playback listed them. Git drops empty folders, so put a short `README.md` in each |
| `.gitignore` | no template | When the work makes files a command can rebuild (builds, exports, renders, caches such as `__pycache__/`) or keeps local state. Those are made on each machine, never committed; the Map row for their folder says "generated, gitignored" |
| Root `AGENTS.md`, "Areas" table | one row | Add-area mode only |

`system/` docs describe how something works **now**: its parts, how they connect, and
what must stay true. Decisions say why; plans say what's next. Write one when explaining
a part takes more than a row in the Map, e.g. `system/streak-calculation.md`. An
empty folder has nothing to describe yet, so it gets none at setup; a folder with a lot
already in it may need one, even in new-workspace mode. Any change that
makes a system doc wrong updates it in the same change. When a plan is done, its "how it
works" moves into a system doc, if it's too big for the Map.

While you write:

- Never replace a file that's already there. Add to it instead (put `@AGENTS.md` at the top
  of an existing `CLAUDE.md`, for example), and say so in the hand back.
- Fill every `{{placeholder}}` and remove every template comment. Delete a section
  that doesn't apply; don't leave it empty.
- In a decision record, give the owner's reason. If they never gave one and didn't confirm
  yours, write "The agent's reading, not confirmed:" in front of it.
- Use the owner's words for things. If they call it a "draft", don't write "content
  item".
- Only list commands you saw in the folder or the owner gave you. Anything assumed
  goes under "Not checked yet".
- Don't create scripts, skills, hooks or CI. They come later, from pillar 5, once there's
  something to automate. If a check would be easy to automate, say so in the hand back.
  If the owner wants a check that doesn't exist yet, list it under "Not checked yet",
  not under "Checks".
- Don't write outside the target folder, except the one "Areas" row in add-area mode.
- Don't commit unless the owner asks.

## 7. Check your own work

Before you hand back:

- No `{{` and no `<!--` left in any file you wrote.
- Every section in `AGENTS.md` traces to an answer, something you read in the folder, or a
  practice the owner agreed to.
- Every command under "Checks" exists and you've run it. Anything else is under "Not
  checked yet".
- Nothing depends on a file outside the workspace, including any folder or repo the
  owner pointed you to. Tools that live on the machine are named, with how to get them.
- After running the checks, `git status` shows nothing they generated: outputs and caches
  are gitignored.
- Every "stop and ask" is for something hard to undo or harmful if wrong, or the owner
  asked for it. No boundary forbids a step the process needs.
- Everything under "Already approved" has the owner's clear yes behind it.
- `AGENTS.md` is under about 120 lines. If it's longer, move procedures into
  `.documentation/` and link to them.
- Every doc in `.documentation/` sits in its kind's folder (`sop/`, `decisions/`, `plans/`,
  `system/`) and has a row in its `README.md`, under its kind. Only `README.md` sits at
  the top level.
- Every decision record states its cost, not only its benefits.
- Every system doc describes what exists now, checked against the folder, not what's planned.

## 8. Hand back

Tell the owner, briefly:

- What you wrote, with paths.
- What's under "Not checked yet", and every choice you made that they didn't confirm.
- Any tool they still need to install, with the command.
- **The first task to try**, a small real one, e.g. "draft one post from your ideas
  list". If a check they want doesn't exist yet, building it comes first. The setup is
  only proven when it's used. The owner's first corrections are pillar 5 at work: put
  each one where "When you're corrected" says it goes.
