"""A snap-in cable clip that screws to the underside of a desk.

    uv run python models/cable-clip/clip.py

Writes cable-clip.stl, .3mf and .step to models/cable-clip/out/.

Modelled as it sits on the bed: the C-shaped profile lies flat and is extruded
up by WIDTH, so the ring prints with no overhangs. The screw holes run sideways
through the base tab, so they're teardrops: a 45-degree roof instead of a round
top that would sag.
"""
from pathlib import Path

from build123d import (
    Axis, Circle, GeomType, Plane, Pos, Rectangle, Rot, chamfer, extrude,
)

from tools.mesh import export

# --- parameters (mm) ---------------------------------------------------------
CABLE_D = 5.0          # measured cable diameter
CLEARANCE = 0.25       # per side, between cable and ring: see the fit doc
OPENING = 0.8          # snap opening, as a fraction of CABLE_D
WALL = 2.0             # ring wall
WIDTH = 10.0           # along the cable; the height on the bed
TAB_LENGTH = 30.0
TAB_T = 2.5            # base tab thickness, screw side to desk side
HOLE_D = 3.5           # clearance for an M3 or #4 wood screw
HOLE_INSET = 5.0       # hole centre from the tab's end
BED_CHAMFER = 0.4      # on the cable seat's bed edge, absorbs elephant's foot

OUT = Path(__file__).parent / "out"


def teardrop(d: float):
    """A hole profile that prints sideways without support: a circle with a 45-degree roof."""
    r = d / 2
    return Circle(r) + Pos(0, r * 2**0.5 / 2) * Rot(0, 0, 45) * Rectangle(r, r)


def build():
    r_in = CABLE_D / 2 + CLEARANCE
    r_out = r_in + WALL
    ring_y = TAB_T + r_in                    # the cable rests on the tab

    tab = Pos(0, TAB_T / 2) * Rectangle(TAB_LENGTH, TAB_T)
    ring = Pos(0, ring_y) * (Circle(r_out) - Circle(r_in))
    opening = Pos(0, ring_y + r_out) * Rectangle(CABLE_D * OPENING, 2 * r_out)
    profile = tab + ring - opening

    part = extrude(profile, amount=WIDTH)

    # chamfer the cable's path on the bed face, where elephant's foot would narrow it.
    # Only there: OCCT can't chamfer the outer arcs where they meet the tab.
    bed_edges = part.edges().group_by(Axis.Z)[0]
    seat = [e for e in bed_edges
            if (e.geom_type == GeomType.CIRCLE and abs(e.radius - r_in) < 1e-6)
            or (e.geom_type == GeomType.LINE and e.center().Y > TAB_T)]
    part = chamfer(seat, length=BED_CHAMFER)

    # screw holes: teardrop drawn on the XZ plane, pushed through the tab along Y
    for x in (-1, 1):
        x_pos = x * (TAB_LENGTH / 2 - HOLE_INSET)
        hole = extrude(Plane.XZ * Pos(x_pos, WIDTH / 2) * teardrop(HOLE_D), amount=TAB_T * 3, both=True)
        part -= hole
    return part


if __name__ == "__main__":
    part = build()
    for path in export(part, OUT, "cable-clip"):
        print(f"wrote {path}")
