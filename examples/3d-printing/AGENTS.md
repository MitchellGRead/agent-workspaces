# 3D printing: agent guide

Everything for my 3D printing: designing parts as code, slicing them, and the printer
and filament settings the slicer uses. The agent models a part and slices it to check
its work; I print it and check the fit. Not here: printer firmware, and sending jobs
to the printer.

## Map

| Where | What's in it |
|---|---|
| `AGENTS.md` | This guide. The source of truth for how an agent works here |
| `.documentation/` | The owner's processes, decisions, plans and how things work. Index: `.documentation/README.md` |
| `.documentation/system/fit-and-tolerance.md` | Clearances for this printer, and which ones a print has proved. Read it before any fit |
| `models/<part>/` | One folder per part: `<name>.py` builds it, `slice.toml` sets its walls, infill and supports |
| `models/<part>/out/` | Exports, renders and slices. Generated and gitignored; rebuild, don't edit |
| `tools/` | `mesh.py` (watertight export), `self_check.py`, `render.py` (+ `blender_scene.py`, run inside Blender), `slice.py` |
| `printer/` | Printer, process and filament settings: a Bambu Studio system preset each, plus what we change |

## Tools and commands

Python 3.12 with uv, build123d, trimesh, Blender (renders), Bambu Studio (slicing).
Printer: Bambu Lab P2S, 0.4 mm nozzle, generic PLA. Run everything from this folder.

| Command | What it does |
|---|---|
| `uv sync` | Installs the Python environment. Run it first |
| `uv run python models/<part>/<name>.py` | Builds the part; writes `.stl`, `.3mf` and `.step` to its `out/` |
| `uv run python tools/self_check.py <stl>` | Watertight, one body, volume, size, on the bed, 45° overhang warning |
| `uv run python tools/render.py <stl>` | A PNG next to the STL. `--view iso\|front\|side\|top`. Needs Blender (`$BLENDER`, or the macOS app) |
| `uv run python tools/slice.py <3mf>` | Slices headless: time, grams, layers, supports, warnings. `--set key=value` for a one-off try. Needs Bambu Studio (`$BAMBU_STUDIO`, or the macOS app) |

## How work happens here

1. **Plan.** I say what the part must do. Ask only what's missing: what it fits or
   holds, measured dimensions, how strong, how many. Propose the shape, how it sits on
   the bed and its parameters. **Stop and ask:** nothing is modelled until I agree.
2. **Design** `models/<part>/<name>.py`, then build it.
3. **Self-check, render, slice.** Run all three; read the render.
4. **Stop and ask:** show me the render, the self-check and the slice report, and
   say whether the part is complex. I decide whether to print. If it's complex, I
   open the sliced file in Bambu Studio first.
5. **I print and measure,** then tell you how it fit. Record what we learned in the
   fit doc.

Full steps: [`.documentation/sop/printing-a-part.md`](.documentation/sop/printing-a-part.md).
A part that takes more than one sitting starts as a plan in `.documentation/plans/`.

**Stop and ask** before changing anything in `printer/` (it changes every part), adding a dependency, or
using a clearance that isn't in the fit doc yet. Explain choices in plain words.

## Boundaries

- Don't read secrets: `.env` files, keys, passwords, tokens.
- Don't send, post, publish, buy, book or delete anything without the owner saying yes
  to that one action. A yes to one does not cover the next.
- Don't change anything outside this workspace.
- Never send anything to the printer. Slicing is a check; printing is mine.
- Never export with `build123d.export_stl` or the like. Always use `tools.mesh.export`:
  it welds the mesh and refuses one that isn't watertight.
- Model every part in mm, as it sits on the bed, at z = 0. Parameters go at the top of
  the script, not as numbers inside the geometry.
- Supports are allowed. When the overhang check warns, either reorient the part or
  set `enable_support = true` in its `slice.toml`, and say which and why.

## What done means

- **Checks:** `tools/self_check.py` prints `PASS` on the part's STL, and `tools/slice.py`
  prints `PASS` on its 3MF (it fails on any slicer warning, or overhangs with supports off).
- **Self-check:** read the render. It matches the plan, sits flat on the bed, and has
  no missing or floating features. The size from the self-check matches the plan's
  dimensions.
- **Owner's gate:** I decide whether to print, from the render and the slice report.
  For a complex part I also check the layer preview and supports in Bambu Studio myself.
  Complex means: supports on, several parts on a plate, walls or features under about
  1 mm, or a tight fit. Say which of these apply.
- **Done** means printed and it fits: I've measured it and tried it on the real thing.
- **Before saying it's done:** report time and grams; the fit doc has any clearance
  we proved or disproved; the docs match what changed.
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

Each doc gets a row in the index, under a heading for its kind; add the heading if it's missing. None of them go in this file; this file links to them.
A decision that changes gets a new record that replaces the old one; the old one stays.
A system doc is the opposite: it describes now, so any change that makes it wrong updates
it in the same change. When a plan is done, its lasting choices become decision records
and its "how it works" becomes a system doc, if it's too big for the Map.

## When you're corrected

When the owner corrects you, or a check or gate catches something new, propose one
fix and where it goes, then ask before writing it:

| What it is | Where it goes |
|---|---|
| A one-off | Nowhere |
| A clearance that worked, or didn't | A row in `.documentation/system/fit-and-tolerance.md` |
| A rule for the agent | This file |
| A process | An SOP in `.documentation/sop/` |
| A decision | `.documentation/decisions/` |
| Something a command could check | A check in `tools/`, listed under "What done means" |
| A procedure done with the agent three or more times | A skill that points to its SOP |
