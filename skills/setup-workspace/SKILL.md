---
name: setup-workspace
description: Set up a folder so a coding agent can work in it, for any kind of work (software, marketing, video, 3D printing, personal admin, managing a team). Use when starting a new workspace or adding a new area to an existing one, e.g. "set up this workspace", "make this folder agent-ready", "add an area for X", "write an AGENTS.md for this". Starts from a proven AGENTS.md template, reads the folder first, then asks only what it can't work out, one pillar at a time.
---

# Set up a workspace

A **workspace** is a folder an agent works in. It's usually a git repo, but its
contents can be anything. An **area** is a subfolder of a workspace with a purpose of
its own (`marketing/` inside a personal workspace, for example).

You set it up around five pillars. Every question you ask and every section you
write belongs to one of them:

| # | Pillar | The question it answers | Where it lives |
|---|---|---|---|
| 1 | Purpose | What is this for, and what is not here? | Top of `AGENTS.md` |
| 2 | Operating rules | How does the agent work here: tools, never-dos, when to stop and ask? | `AGENTS.md` (later, skills for repeated tasks) |
| 3 | Process | What does the owner do repeatedly, and what has been decided? | `.documentation/` |
| 4 | Verification | How do we know it's right? A spectrum from machine checks to the owner's gate | `AGENTS.md` "What done means" |
| 5 | Learn | After verification, when something new turned up, where does it go? | `AGENTS.md` "When you're corrected" |

The rule for pillar 4: **automate what you can; for the rest, decide where you'll check.**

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
- In add-area mode, read the root `AGENTS.md`: the area inherits its boundaries.

Write down what you inferred for each pillar. You'll show it in each question turn.

## 3. Interview, one pillar per turn

Go through pillars 1 to 4 in order, one per turn. Each turn:

1. Say in two or three lines what you already inferred for this pillar.
2. Ask one to three questions, each with a suggested answer the owner can accept as is.
3. Skip any question the folder already answered. End your turn after asking.

Question bank (pick, don't recite):

- **1, Purpose.** What is this workspace for, in a sentence? Who is the work for?
  What should never happen here, the things that belong somewhere else?
- **2, Operating rules.** Which tools or commands do you use for this? Beyond the
  defaults (secrets; sending, posting, buying or deleting; outside this folder), what
  must the agent never do? Where should it stop and ask you?
- **3, Process.** What do you do here again and again? Walk me through it once, step
  by step. Have you already decided anything the agent should respect?
- **4, Verification.** What could a command or script check? What do you have to look
  at yourself, and at which step? What does "done" mean here?

Pillar 5 needs no questions: the template's "When you're corrected" section is the
default. Mention it in the playback, and change it only if the owner asks.

If an answer is vague, suggest a concrete version and ask if that's it. Don't move on
with a guess.

## 4. Play it back

Before writing anything, play back the whole setup in at most ten lines: one or two
per pillar, plus the files you're about to write. Ask the owner to confirm or correct.
End your turn.

## 5. Write the files

From `templates/` next to this file:

| File | From | When |
|---|---|---|
| `AGENTS.md` | `templates/AGENTS.md` | Always |
| `CLAUDE.md` | one line: `@AGENTS.md` | Always. It makes Claude Code read `AGENTS.md`; other agents read `AGENTS.md` directly |
| `.documentation/README.md` | `templates/documentation-README.md` | Always |
| `.documentation/sop-<what-its-for>.md` | `templates/sop.md` | When the owner described a process in pillar 3 |
| Root `AGENTS.md`, "Areas" table | one row | Add-area mode only |

While you write:

- Fill every `{{placeholder}}` and remove every template comment. Delete a section
  that doesn't apply; don't leave it empty.
- Use the owner's words for things. If they call it a "draft", don't write "content
  item".
- Only list commands you saw in the folder or the owner gave you. Anything assumed
  goes under "Not checked yet".
- Don't create skills, hooks or CI. They come later, from pillar 5, once there's
  something to automate.
- Don't write outside the target folder, except the one "Areas" row in add-area mode.
- Don't commit unless the owner asks.

## 6. Check your own work

Before you hand back:

- No `{{` and no `<!--` left in any file you wrote.
- Every section in `AGENTS.md` traces to an answer or something you read in the folder.
- `AGENTS.md` is under about 120 lines. If it's longer, move procedures into
  `.documentation/` and link to them.
- Every doc in `.documentation/` has a row in its `README.md`.

## 7. Hand back

Tell the owner, briefly:

- What you wrote, with paths.
- What's under "Not checked yet".
- **The first task to try**, a small real one, e.g. "draft one post from your ideas
  list". The setup is only proven when it's used. The owner's first corrections are
  pillar 5 at work: offer to put each one where "When you're corrected" says it goes.
