"""Render a part to a PNG the agent can read, with Blender running headless.

    uv run python tools/render.py models/cable-clip/out/cable-clip.stl
    uv run python tools/render.py part.stl --view front -o front.png

The PNG goes next to the first STL unless -o is given. Blender is found through
$BLENDER, then the macOS app, then `blender` on PATH. Without Blender there's no
render: the script says so and exits 2, and the owner looks at the part in the
slicer instead.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SCENE = Path(__file__).with_name("blender_scene.py")
MAC_APP = "/Applications/Blender.app/Contents/MacOS/Blender"


def find_blender() -> str | None:
    for cand in (os.environ.get("BLENDER"), MAC_APP, shutil.which("blender")):
        if cand and Path(cand).exists():
            return cand
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path, help="STL files; several are laid out side by side")
    ap.add_argument("-o", "--out", type=Path)
    ap.add_argument("--view", choices=["iso", "front", "side", "top"], default="iso")
    ap.add_argument("--res", nargs=2, type=int, default=[1200, 900], metavar=("W", "H"))
    a = ap.parse_args()

    blender = find_blender()
    if not blender:
        print("No render: Blender isn't installed (or set $BLENDER to its path). "
              "Look at the part in the slicer instead.")
        sys.exit(2)

    out = (a.out or a.files[0].with_name(f"{a.files[0].stem}-{a.view}.png")).resolve()
    cfg = {"files": [str(f.resolve()) for f in a.files], "out": str(out), "view": a.view, "res": a.res}
    cmd = [blender, "-b", "--factory-startup", "-P", str(SCENE), "--", json.dumps(cfg)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        sys.stderr.write(r.stdout[-2000:] + r.stderr[-2000:])
        sys.exit(f"Blender render failed (exit {r.returncode})")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
