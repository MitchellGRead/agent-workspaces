# How fits work on this printer

**Updated:** 2026-12-22.

## What it does

The clearances to design with on this printer (Bambu Lab P2S, 0.4 mm nozzle, generic
PLA, the settings in `printer/`). Every part with a fit reads it in its plan, and every
print that tests a fit updates it.

## Clearances

Per side unless it says otherwise. **Untested** means a common FDM starting point,
not yet proved here. **Measured** means a print on this printer proved it.

| Fit | Clearance | Status | Used by |
|---|---|---|---|
| Slip fit, straight walls | 0.20–0.30 mm | Untested | |
| Press fit | 0.05–0.10 mm | Untested | |
| Cable in a snap ring | 0.25 mm, opening 0.8 × cable diameter | Untested | `cable-clip` |
| Screw clearance hole, M3 or #4 | 3.4–3.5 mm diameter | Untested | `cable-clip` |
| Hole printed sideways | Teardrop, 45° roof | Untested | `cable-clip` |
| Bed-edge chamfer, against elephant's foot | 0.4–0.6 mm | Untested | `cable-clip` (cable seat) |

## How they connect

The plan picks a row and names it. The part's script turns it into a parameter
(the cable clip's `CLEARANCE = 0.25`). After the print, I measure and try the fit:

- It fit: the row becomes *measured*, with the part that proved it.
- It didn't: the row gets the number that would have fit, still *untested* until a
  print proves it.

## What must stay true

- A part uses a clearance from this table, or the agent asks first.
- Only a print changes a row to *measured*. A render or a slice can't.
- A different printer, nozzle or filament needs its own numbers. When `printer/` changes,
  every *measured* row goes back to *untested*.
