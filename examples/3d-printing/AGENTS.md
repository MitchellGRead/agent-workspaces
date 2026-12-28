# 3D printing: agent guide

Everything for my 3D printing: parts as code, slicing, and the printer and filament
settings. The agent models a part and slices it to check its work; I print it and check
the fit. Not here: printer firmware, and sending jobs to the printer.

## Map

| Where | What's in it |
|---|---|
| `AGENTS.md` | This guide. The source of truth for how an agent works here |
| `.documentation/` | The owner's processes, decisions, plans and how things work. Index: `.documentation/README.md` |
| `.documentation/system/fit-and-tolerance.md` | Clearances for this printer, and which ones a print has proved. Read it before any fit |
| `models/<part>/` | One folder per part: `<name>.py` builds it, `slice.toml` sets its walls, infill and supports. `out/` is generated and gitignored |
| `tools/` | `mesh.py` (watertight export), `self_check.py`, `render.py` (+ `blender_scene.py`, run inside Blender), `slice.py` |
| `printer/` | Printer, process and filament settings: a Bambu Studio system preset each, plus what we change |
| `.claude/skills/prepare-print/` | Skill: build, self-check, render, slice and hand over one part (SOP steps 2–6). `.agents/skills/` links to it for Codex |

## Tools and commands

Python 3.12 with uv, build123d, trimesh, Blender (renders), Bambu Studio (slicing).
Printer: Bambu Lab P2S, 0.4 mm nozzle, generic PLA. Run everything from this folder,
after `uv sync`. Blender and Bambu Studio aren't in this folder: on macOS,
`brew install --cask blender bambu-studio` (the owner installs them; ask, don't run it).

| Command | What it does |
|---|---|
| `uv run python models/<part>/<name>.py` | Builds the part; writes `.stl`, `.3mf` and `.step` to its `out/` |
| `uv run python tools/self_check.py <stl>` | Watertight, one body, volume, size, on the bed, 45° overhang warning |
| `uv run python tools/render.py <stl>` | A PNG next to the STL. `--view iso\|front\|side\|top`. Needs Blender (`$BLENDER`, or the macOS app) |
| `uv run python tools/slice.py <3mf>` | Slices headless: time, grams, layers, supports, warnings. `--set key=value` for a one-off try. Needs Bambu Studio (`$BAMBU_STUDIO`, or the macOS app) |

## How work happens here

1. **Plan.** I say what the part must do. Ask only what's missing: what it fits or
   holds, measured dimensions, how strong, how many. Propose the shape, how it sits on
   the bed and its parameters, and wait: nothing is modelled until I agree.
2. **Design** `models/<part>/<name>.py`, then build it.
3. **Self-check, render, slice.** Run all three; read the render.
4. **Hand over** the render, self-check and slice report, and say whether the part is
   complex. I decide whether to print; if it's complex, I check the slice myself first.
5. **I print, measure and tell you how it fit.** Record what we learned in the fit doc.

Full steps: [`.documentation/sop/printing-a-part.md`](.documentation/sop/printing-a-part.md).
A part that takes more than one sitting starts as a plan in `.documentation/plans/`.
Every part is in mm, on the bed at z = 0, parameters at the top. Supports are allowed:
on an overhang warning, reorient or set `enable_support = true` in `slice.toml`, and say
which and why. Explain choices in plain words.

## Boundaries

Work without checking in. If it's easy to undo, choose, say what you chose, and keep going.

**Stop and ask** before anything hard to undo, harmful if it's wrong, or that the owner
wants to decide:

- publishing or sending anything outside this workspace
- spending money, or ordering parts or filament
- deleting or overwriting something git can't restore (`out/` folders are fine: they rebuild)
- loosening a boundary, an approval or the owner's gate in this file
- changing anything in `printer/` (it changes every part's slice), or adding a dependency
- using a clearance that isn't in the fit doc yet

A yes covers that one action, not the next one like it.

**Never:**

- read secrets: `.env` files, keys, passwords, tokens
- change anything outside this workspace, unless the owner said yes to it
- send anything to the printer. Slicing is a check; printing is mine
- export with `build123d.export_stl` or the like; use `tools.mesh.export`, which refuses a leaky mesh

## What done means

- **Checks:** `tools/self_check.py` prints `PASS` on the part's STL, and `tools/slice.py`
  prints `PASS` on its 3MF (it fails on any slicer warning, or overhangs with supports off).
- **What they miss:** `self_check` passes a part with the wrong size or a missing
  feature; only the plan and the render catch that. `slice` passes when Bambu Studio
  exits clean, even if a preset didn't apply: on a part's first slice, and after changing
  `printer/`, `slice.py` or Bambu Studio, open the sliced `.gcode.3mf` once and confirm
  its settings and P2S start G-code. Neither can tell whether it fits; only the print does.
- **Self-check:** read the render: it matches the plan, sits flat, nothing missing or
  floating. The size from the self-check matches the plan's dimensions.
- **Owner's gate:** I decide whether to print, from the render and slice report. A complex
  part (supports on, several parts on a plate, features under ~1 mm, a tight fit) I also
  check in Bambu Studio myself.
- **Before saying it's done:** report time and grams; the docs match what changed. It's
  done once it's printed and fits, and the fit doc has what that print proved.
- **Not checked yet:** render and slice run on macOS only; `slice.py` reads presets
  from the macOS app's layout. No clearance in the fit doc has been printed yet.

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
| Plan | `plans/<what>.md` | A larger piece of work: goal, scope, approach, steps, how we'll know it worked | A part or project takes more than one sitting |
| System | `system/<what>.md` | How something works now: its parts, how they connect, and what must stay true | Explaining a part takes more than a row in the Map |

Each doc gets a row in the index, under a heading for its kind; add the heading if it's
missing. None of them go in this file; this file links to them.
A decision that changes gets a new record that replaces the old one; the old one stays.
A system doc is the opposite: it describes now, so any change that makes it wrong updates
it in the same change.
A plan's status lives in the plan, not the index, worded so it stays true once the work is
handed over ("parts 1 and 2 are printed", not "waiting for approval"). Its last step,
once it's shown to have worked, is to close it: lasting choices become decision records,
"how it works" becomes a system doc if it's too big for the Map, and the status becomes done.

## When you're corrected

When the owner corrects you, or a check or gate catches something new, make one fix in
the place it belongs, and tell the owner what you added and where:

| What it is | Where it goes |
|---|---|
| A one-off | Nowhere |
| A clearance that worked, or didn't | A row in `.documentation/system/fit-and-tolerance.md` |
| A rule for the agent | This file |
| A process | An SOP in `.documentation/sop/` |
| A decision | `.documentation/decisions/` |
| Something a command could check | A check in `tools/`, listed under "What done means" |
| A procedure done with the agent three or more times | A skill that points to its SOP |
