# Printing a part

**Use it when:** I need a new part, or a change to one, from idea to a print that fits.

## Steps

1. **Plan.** I say what the part has to do. The agent asks only for what's missing:
   what it fits or holds, the dimensions I measured off the real thing (with calipers
   when they matter), how strong it needs to be, how many. It reads
   [`fit-and-tolerance.md`](../system/fit-and-tolerance.md) for the clearances, then
   proposes the shape, how it sits on the bed and the parameters it will expose.
   I agree before anything is modelled. A part that takes more than one sitting gets
   a plan in `.documentation/plans/`.
2. **Design.** The agent writes `models/<part>/<name>.py` following
   [decision 0001](../decisions/0001-build123d-on-the-bed.md), and a `slice.toml` for
   the part's walls, infill and supports ([decision 0002](../decisions/0002-per-part-slice-settings.md)).
   It builds the part: `uv run python models/<part>/<name>.py`.
3. **Self-check.** `uv run python tools/self_check.py models/<part>/out/<name>.stl`
   must print `PASS`. The agent compares the size it prints with the plan's dimensions.
4. **Render.** `uv run python tools/render.py models/<part>/out/<name>.stl`. The agent
   reads the PNG: does it match the plan, sit flat on the bed, have nothing missing or
   floating? Other views (`--view front`, `side`, `top`) when a feature is hidden.
5. **Slice.** `uv run python tools/slice.py models/<part>/out/<name>.3mf` must print
   `PASS`. On an overhang warning, the agent either reorients the part or turns supports
   on in its `slice.toml`, and says which and why. On a part's first slice, and after
   any change to `printer/`, `tools/slice.py` or Bambu Studio, the agent opens the
   sliced file once and confirms it has the P2S start G-code and the part's settings:
   `PASS` only means Bambu Studio exited clean.
6. **Hand over.** The agent shows me the render, the self-check and slice output, and
   says whether the part is complex: supports on, several parts on a plate, walls or
   features under about 1 mm, or a tight fit.
7. **Manual slice, if complex.** I open `models/<part>/out/sliced/<name>.gcode.3mf` in
   Bambu Studio and check the layer preview and where the supports go.
8. **I decide whether to print,** and print it myself. The agent never sends a job.
9. **Measure.** I measure the print, try it on the real thing, and tell the agent how
   it fit.
10. **Record.** The agent updates the fit doc and tells me what it changed: a clearance
    that worked moves to *measured*; one that didn't gets the number that would have.
    If the part changes, go back to step 2.

## Done when

- `self_check.py` and `slice.py` both print `PASS` on the final version.
- The agent has read the render, and I've seen it.
- The part is printed and fits.
- The fit doc has what this print proved or disproved.

## Notes

- Slicer settings come from `printer/`, then the part's `slice.toml`, then `--set`.
  To try a setting once, use `--set` (`--set wall_loops=4`); to keep it, put it in
  `slice.toml`.
- The Bambu Studio CLI ignores a preset's `inherits` and `include` keys, so
  `tools/slice.py` resolves them. Don't call the CLI directly: it silently falls back
  to a 200 mm bed and generic start G-code.
