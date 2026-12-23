# 0002: Walls, infill and supports are set per part, on top of shared printer settings

**Date:** 2026-12-22. **Status:** accepted.

## Decision

- `printer/` holds three files: printer, process and filament. Each names a Bambu
  Studio system preset (`inherits`) and lists only what this workspace changes.
  The agent asks before changing any of them.
- Each part's `slice.toml` sets what that part needs: wall loops, infill density and
  pattern, supports. It can set any Bambu Studio setting, by Bambu's own name.
- `tools/slice.py` applies them in that order, then any `--set` from the command line.

## Example

The cable clip's ring has to flex to let the cable in, so its `slice.toml` asks for
3 walls and 40% gyroid infill instead of the shared 2 walls and 15% grid. Supports stay
off: it lies flat and its holes are teardrops.

## Why

The agent's reading, not confirmed:

- Strength and supports depend on the part; the printer and filament don't.
- A per-part file means a re-slice months later uses the same settings for that part.
- Supports are a choice per part, made in the open, instead of a global default that
  hides an overhang.

## What it costs

- A part's settings live in two places, `printer/` and `slice.toml`. The slice report
  (`sliced/<part>.json`) shows what was used.
- A change in `printer/` changes every part's slice, which is why it's a stop-and-ask.
- The keys are Bambu Studio's. Moving to another slicer means renaming them.
- The presets come from whichever Bambu Studio is installed, so an update to it can
  change a slice without any change here.
