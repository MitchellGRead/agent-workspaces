"""Check an exported part before it's rendered or sliced.

    uv run python tools/self_check.py models/cable-clip/out/cable-clip.stl

Fails (exit 1) if the mesh isn't watertight, isn't exactly one body, has no
volume, or doesn't sit on the bed at z = 0. Reports volume and bounding box, so a
wrong size shows. Warns about overhangs steeper than 45 degrees off the bed; a
warning doesn't fail the check, but the slice step fails on it unless the part's
slice.toml turns supports on.
"""
from __future__ import annotations

import sys
from pathlib import Path

import trimesh

from tools.mesh import OVERHANG_DEG, overhang_area

OVERHANG_WARN_MM2 = 10.0   # below this, it's facet noise or a tiny bridge the printer handles


def check(path: Path) -> bool:
    if not path.exists():
        print(f"{path}\n  FAIL        file not found")
        return False
    m = trimesh.load(path, force="mesh")
    lo, hi = m.bounds
    size = hi - lo
    overhang = overhang_area(m)
    failures = []
    if not m.is_watertight:
        failures.append("not watertight")
    if m.body_count != 1:
        failures.append(f"{m.body_count} bodies, expected 1")
    if m.volume <= 0:
        failures.append(f"volume is {m.volume:.1f} mm3")

    print(path)
    print(f"  watertight  {m.is_watertight}")
    print(f"  bodies      {m.body_count}")
    print(f"  volume      {m.volume:.1f} mm3")
    print(f"  size        {size[0]:.2f} x {size[1]:.2f} x {size[2]:.2f} mm (x, y, z)")
    print(f"  on the bed  z from {lo[2]:.2f} to {hi[2]:.2f}")
    print(f"  overhang    {overhang:.1f} mm2 steeper than {OVERHANG_DEG:.0f} deg")
    if abs(lo[2]) > 0.01:
        failures.append(f"lowest point is z={lo[2]:.2f}, not on the bed (z=0)")
    if overhang > OVERHANG_WARN_MM2:
        print(f"  WARN        overhang over {OVERHANG_WARN_MM2:.0f} mm2: reorient the part, "
              "or turn supports on in its slice.toml")
    for f in failures:
        print(f"  FAIL        {f}")
    print("  PASS" if not failures else "  FAILED")
    return not failures


def main() -> None:
    paths = [Path(p) for p in sys.argv[1:]]
    if not paths:
        sys.exit(__doc__)
    results = [check(p) for p in paths]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
