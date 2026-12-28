---
name: prepare-print
description: Get a modelled part ready for the owner's print decision in this 3D-printing workspace. Builds it, self-checks, renders and reads the render, slices, opens the sliced file, then hands over the report the owner's gate needs. Use when asked to "get this part ready to print", "check and slice <part>", "is <part> ready to print?", "re-slice <part>", or after any change to a part's script or slice.toml. Never sends anything to the printer.
---

# Prepare a print

The runnable form of steps 2 to 6 (build, self-check, render, slice, hand over) of
[`.documentation/sop/printing-a-part.md`](../../../.documentation/sop/printing-a-part.md).
The SOP is the source of truth: if they disagree, follow the SOP and fix this file.
Start once the plan is agreed and the part's script exists. Run everything from the
workspace folder, after `uv sync`. Below, `<out>` is the name the build writes under
(`cable-clip` for `models/cable-clip/clip.py`), and `O=models/<part>/out`.

## Steps

1. **Build.** `uv run python models/<part>/<script>.py` prints a `wrote` line for the
   `.stl`, `.3mf` and `.step`. "Not watertight" means fix the model, never export
   another way. Faces that meet exactly on an edge often cause it: overlap them a little.
2. **Self-check.** `uv run python tools/self_check.py $O/<out>.stl` must print `PASS`.
   Compare `size` with the plan's dimensions. On an overhang `WARN`, find which faces
   first: engraved text or facets can trip it. For a real overhang, reorient the part
   or set `enable_support = true` in its `slice.toml`, and say which and why.
   *Misses:* a wrong-size part or a missing feature.
3. **Render, then read it.** `uv run python tools/render.py $O/<out>.stl`, then open
   the PNG it wrote. Does it match the plan, sit flat, have nothing missing or
   floating? A feature you can't see: `--view front|side|top`. A bad render (washed
   out, cropped) gets fixed, not skipped. Exit 2 means no Blender: say so.
   *Misses:* anything inside the part, and size: a render has no scale.
4. **Slice.** `uv run python tools/slice.py $O/<out>.3mf` must print `PASS`. Read the
   `settings` line (the `slice.toml` values), time, filament and supports. A slicer
   warning is a design problem: fix the model. A big jump in time or grams since the
   last slice needs a reason. *Misses:* a preset that didn't apply: `PASS` only means
   Bambu Studio exited clean.
5. **Open the sliced file.** On a part's first slice, and after any change to
   `printer/`, `tools/slice.py` or Bambu Studio, run both:
   - `unzip -p $O/sliced/<out>.gcode.3mf Metadata/plate_1.gcode | grep -c "P2S start gcode"`
     prints 1 or more. 0 means generic start G-code: stop, don't hand over.
   - `unzip -p $O/sliced/<out>.gcode.3mf Metadata/project_settings.config | grep -E '"(printer_settings_id|wall_loops|sparse_infill_density|sparse_infill_pattern|enable_support)"'`
     shows the P2S and the `slice.toml` values (booleans show as `"0"` or `"1"`).

A step fails: fix it and run again from step 1, so everything handed over comes from
one build.

## Rules

- Read the output; don't trust an exit code. Clean exits have hidden a 200 mm bed,
  generic start G-code and unsupported overhangs.
- Read the render. Generating it checks nothing.
- No clearance that isn't in `.documentation/system/fit-and-tolerance.md`: stop and
  ask. For an untested one, offer a small test print of just that fit first.
- Export only through `tools.mesh.export`.
- Never send anything to the printer. Slicing is a check; printing is the owner's.
- Don't loosen a check to get through it, and ask before changing `printer/`.

## Hand over

Show the render image, then:

```
<part>: ready for your decision | not ready: <why>
Render:      <png>, read: <what you checked>
Self-check:  PASS, <x> x <y> x <z> mm (plan: <dims>), overhang <n> mm2
Slice:       PASS, <min> min, <g> g, supports <off | on: why>
Sliced file: $O/sliced/<out>.gcode.3mf, P2S start G-code <checked | not rechecked>
Complex:     <no | yes: supports on, several parts on a plate, features under ~1 mm, tight fit>
Untested:    <each fit-doc row this part relies on that no print has proved>
```

Then stop. The owner decides whether to print. If the part is complex, they open the
sliced file in Bambu Studio first (SOP step 7).
