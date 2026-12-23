"""Slice a part headless with Bambu Studio, as a check: time, grams, supports, warnings.

    uv run python tools/slice.py models/cable-clip/out/cable-clip.3mf
    uv run python tools/slice.py part.3mf --set wall_loops=3

Settings, lowest priority first:
  1. printer/printer.json, process.json and filament.json, each a Bambu Studio
     system preset (`inherits`) plus the keys this workspace changes
  2. [settings] in the part's slice.toml (the nearest one above the input):
     walls, infill and supports for this part
  3. --set key=value on the command line, for a one-off try

Keys are Bambu Studio's own setting names. Output goes to sliced/ next to the input:
<part>.gcode.3mf (open it in Bambu Studio for the manual slice check) and <part>.json
(the settings used, time, grams and warnings). Nothing is sent to the printer.

Exits 1 if slicing fails or there's a warning: Bambu's own (e.g. "floating cantilever"),
or overhangs over 45 degrees while supports are off. Exits 2 if Bambu Studio isn't installed.

Why we resolve presets ourselves: the Bambu Studio CLI ignores a preset's `inherits`
and `include` keys, so a partial preset silently falls back to defaults: a 200 mm bed,
or generic start G-code instead of the printer's own. We resolve both and hand it
complete settings. Presets are read from the macOS app's layout.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import trimesh

from tools.mesh import overhang_area
from tools.self_check import OVERHANG_WARN_MM2

ROOT = Path(__file__).resolve().parent.parent
PRINTER_DIR = ROOT / "printer"
SCRATCH = ROOT / ".slicer-data"   # the CLI's own config folder; gitignored
MAC_APP = "/Applications/BambuStudio.app/Contents/MacOS/BambuStudio"
KINDS = {"printer": "machine", "process": "process", "filament": "filament"}   # our file -> Bambu folder


def find_slicer() -> Path:
    path = Path(os.environ.get("BAMBU_STUDIO", MAC_APP))
    if not path.exists():
        print("No slice: Bambu Studio isn't installed (or set $BAMBU_STUDIO to its binary).")
        sys.exit(2)
    return path


def system_presets(slicer: Path, kind: str) -> dict[str, Path]:
    """Bambu's own presets of one kind, by name."""
    found = {}
    for f in (slicer.parent.parent / "Resources/profiles/BBL" / kind).rglob("*.json"):
        try:
            name = json.loads(f.read_text()).get("name")
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if name:
            found[name] = f
    return found


def resolve(layer: dict, presets: dict[str, Path], where: str) -> dict:
    """One preset with everything it builds on: its parent (`inherits`), then the
    templates it pulls in (`include`, e.g. the printer's start G-code), then its own keys."""
    def load(name: str) -> dict:
        if name not in presets:
            sys.exit(f"{where}: no Bambu preset named {name!r}")
        return json.loads(presets[name].read_text())

    flat = resolve(load(layer["inherits"]), presets, where) if layer.get("inherits") else {}
    for name in layer.get("include", []):
        flat.update(resolve(load(name), presets, where))
    flat.update(layer)
    flat.pop("inherits", None)
    flat.pop("include", None)
    return flat


def flatten(slicer: Path, ours: str) -> dict:
    """printer/<ours>.json, fully resolved against Bambu's system presets."""
    own = json.loads((PRINTER_DIR / f"{ours}.json").read_text())
    flat = resolve(own, system_presets(slicer, KINDS[ours]), f"printer/{ours}.json")
    flat["name"] = own["inherits"]   # Bambu matches process to printer by these names
    flat["from"] = "system"
    return flat


def set_value(flat: dict, key: str, value) -> None:
    """Bambu stores values as strings, booleans as "1"/"0", and per-extruder values as
    lists of strings. Anything else for a boolean ("true") would silently mean off."""
    if isinstance(value, str) and value.lower() in ("true", "false", "yes", "no"):
        value = value.lower() in ("true", "yes")
    text = ("1" if value else "0") if isinstance(value, bool) else str(value)
    flat[key] = [text] * max(1, len(flat[key])) if isinstance(flat.get(key), list) else text


def part_settings(part: Path) -> tuple[dict, Path | None]:
    """[settings] from the nearest slice.toml above the part, inside this workspace."""
    for folder in part.resolve().parents:
        if folder != ROOT and ROOT not in folder.parents:
            break
        spec = folder / "slice.toml"
        if spec.exists():
            return tomllib.loads(spec.read_text()).get("settings", {}), spec
        if folder == ROOT:
            break
    return {}, None


def gcode_stats(gcode: Path) -> dict:
    stats, patterns = {}, {
        "grams": r"; total filament weight \[g\] : ([\d.]+)",
        "layers": r"; total layer number: (\d+)",
    }
    with gcode.open(errors="ignore") as fh:
        head = "".join(next(fh, "") for _ in range(80))
    for key, pattern in patterns.items():
        if m := re.search(pattern, head):
            stats[key] = float(m[1])
    return stats


def slice_part(part: Path, overrides: dict) -> dict:
    slicer = find_slicer()
    settings = {ours: flatten(slicer, ours) for ours in KINDS}
    for key, value in overrides.items():
        # put each key in the file that already has it; a key none has is a typo
        home = next((k for k in KINDS if key in settings[k]), None)
        if home is None:
            sys.exit(f"{key!r} isn't a Bambu Studio setting in any of printer/'s presets; check the name")
        set_value(settings[home], key, value)

    out_dir = part.parent / "sliced"
    out_dir.mkdir(exist_ok=True)
    SCRATCH.mkdir(exist_ok=True)
    stem = part.stem
    for old in (out_dir / f"{stem}.gcode.3mf", out_dir / f"{stem}.json"):
        old.unlink(missing_ok=True)   # never leave a stale slice to open by mistake
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for ours, flat in settings.items():
            (tmp / f"{ours}.json").write_text(json.dumps(flat, indent=1))
        cmd = [str(slicer), "--datadir", str(SCRATCH),
               "--load-settings", f"{tmp / 'printer.json'};{tmp / 'process.json'}",
               "--load-filaments", str(tmp / "filament.json"),
               "--arrange", "1", "--slice", "0", "--outputdir", str(tmp),
               "--export-3mf", f"{stem}.gcode.3mf", str(part.resolve())]
        run = subprocess.run(cmd, capture_output=True, text=True, timeout=900, cwd=tmp)  # it also drops result.json in cwd
        result = json.loads((tmp / "result.json").read_text()) if (tmp / "result.json").exists() else {}
        stats = gcode_stats(tmp / "plate_1.gcode") if (tmp / "plate_1.gcode").exists() else {}
        sliced = tmp / f"{stem}.gcode.3mf"
        ok = run.returncode == 0 and result.get("return_code", -1) == 0 and sliced.exists()
        if sliced.exists():
            shutil.move(sliced, out_dir / sliced.name)

    plate = (result.get("sliced_plates") or [{}])[0]
    supports_used = any(k.startswith("Support") and t > 0 for k, t in plate.get("feature_type_times", {}).items())
    supports_on = settings["process"].get("enable_support") == "1"
    overhang = round(overhang_area(trimesh.load(part, force="mesh")), 1)
    warnings = [w for w in [plate.get("warning_message")] if w]
    if overhang > OVERHANG_WARN_MM2 and not supports_on:
        warnings.append(f"{overhang} mm2 overhangs more than 45 deg and supports are off")
    report = {
        "part": str(part), "ok": ok,
        "error": None if ok else (result.get("error_string") or run.stderr[-500:] or run.stdout[-500:]),
        "presets": {k: PRINTER_DIR.joinpath(f"{k}.json").name for k in KINDS},
        "overrides": overrides,
        "minutes": round(plate.get("main_predication", 0) / 60, 1),
        "grams": stats.get("grams"), "layers": int(stats.get("layers", 0)),
        "supports_on": supports_on, "supports_used": supports_used,
        "overhang_mm2": overhang, "warnings": warnings,
        "sliced": str(out_dir / f"{stem}.gcode.3mf") if ok else None,
    }
    (out_dir / f"{stem}.json").write_text(json.dumps(report, indent=1))
    return report


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("part", type=Path, help="a .3mf (preferred) or .stl")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    a = ap.parse_args()
    if not a.part.exists():
        sys.exit(f"not found: {a.part}")

    overrides, spec = part_settings(a.part)
    for item in a.set:
        key, _, value = item.partition("=")
        overrides[key.strip()] = value.strip()
    rep = slice_part(a.part, overrides)

    print(a.part)
    print(f"  settings    printer/ + {spec.relative_to(ROOT) if spec else 'no slice.toml'}"
          + (f" + {overrides}" if overrides else ""))
    if rep["ok"]:
        print(f"  time        {rep['minutes']} min")
        print(f"  filament    {rep['grams']} g")
        print(f"  layers      {rep['layers']}")
        print(f"  supports    {'on' if rep['supports_on'] else 'off'}"
              f"{', used' if rep['supports_used'] else ''}")
        print(f"  sliced      {rep['sliced']}")
    else:
        print(f"  FAIL        {rep['error']}")
    for w in rep["warnings"]:
        print(f"  WARN        {w}")
    passed = rep["ok"] and not rep["warnings"]
    print("  PASS" if passed else "  FAILED")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
