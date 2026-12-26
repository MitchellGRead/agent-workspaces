"""Turn a build123d part into a printable mesh, and measure it.

Every part exports through here, never through build123d.export_stl: OCCT meshes
each face on its own and can leave tiny gaps between faces (at a sphere's poles,
for example). We weld them shut and refuse to write a mesh that isn't watertight.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import trimesh

CHORD_TOL = 0.01    # mm: how far a facet may sit from the true surface
ANGULAR_TOL = 0.1   # rad: largest angle between neighbouring facets
OVERHANG_DEG = 45.0  # steeper than this from vertical needs support on most FDM printers


def to_mesh(shape) -> trimesh.Trimesh:
    """Tessellate a build123d shape into one closed triangle mesh, or raise."""
    verts, tris = shape.tessellate(CHORD_TOL, ANGULAR_TOL)
    v = np.round(np.array([tuple(p) for p in verts]), 5)   # weld vertices closer than 0.00001 mm
    m = trimesh.Trimesh(v, np.array(tris), process=True)
    m.update_faces(m.nondegenerate_faces())
    m.remove_unreferenced_vertices()
    m.fix_normals()
    if not m.is_watertight:
        raise RuntimeError("the mesh is not watertight; fix the model before exporting")
    return m


def export(shape, out_dir: Path, name: str) -> list[Path]:
    """Write <name>.stl, <name>.3mf (mesh, in mm) and <name>.step (exact) to out_dir."""
    from build123d import export_step

    out_dir.mkdir(parents=True, exist_ok=True)
    mesh = to_mesh(shape)
    paths = [out_dir / f"{name}.stl", out_dir / f"{name}.3mf", out_dir / f"{name}.step"]
    mesh.export(paths[0])
    mesh.export(paths[1])
    export_step(shape, str(paths[2]))
    return paths


def overhang_area(m: trimesh.Trimesh, max_deg: float = OVERHANG_DEG, tol_deg: float = 1.0) -> float:
    """Area in mm2 of downward faces flatter than max_deg, not counting the face on the bed.

    tol_deg lets a feature designed at exactly 45 degrees pass despite facet noise.
    """
    limit = -np.cos(np.radians(max_deg - tol_deg))
    above_bed = m.triangles_center[:, 2] > m.bounds[0][2] + 0.05
    down = m.face_normals[:, 2] < limit
    return float(m.area_faces[down & above_bed].sum())
