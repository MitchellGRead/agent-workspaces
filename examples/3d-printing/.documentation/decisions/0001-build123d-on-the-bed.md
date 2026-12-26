# 0001: Parts are build123d code, in mm, modelled as they sit on the bed

**Date:** 2026-12-22. **Status:** accepted.

## Decision

- Every part is a Python script using build123d. No mesh editing, no GUI CAD files as
  the source.
- Units are mm. Dimensions are parameters at the top of the script.
- The part is modelled in its print orientation: lowest point at z = 0, sitting the
  way it will on the bed. No rotating it in the slicer.
- Exports go through `tools/mesh.py`, which writes STL, 3MF and STEP.

## Example

The cable clip's C-shaped profile is drawn flat and extruded upward by its width.
The ring prints as stacked circles with no overhang. Its screw holes run sideways,
so they're drawn as teardrops: a round hole lying on its side would sag at the top.

## Why

The agent's reading, not confirmed:

- A script is something the agent can read, change and re-run, and a diff shows what
  changed.
- Parameters make a fit a one-number change: "make the clearance 0.3" is one edit.
- Modelling on the bed means the overhang check and the render show what the printer
  will do, and orientation is a design choice, made once, in the plan.

## What it costs

- Organic or sculpted shapes are hard in build123d. They'd need another tool, and a
  new decision.
- Orientation is fixed at design time. Printing a part another way, for strength
  along a different axis, means changing the model, not clicking in the slicer.
- STEP export needs the exact solid, so every part must build as a valid solid, which
  sometimes takes work (some edges won't chamfer, for example).
