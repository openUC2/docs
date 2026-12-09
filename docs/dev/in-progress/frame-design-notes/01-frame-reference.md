---
title: FRAME geometry used by the modules
sidebar_label: FRAME reference
sidebar_position: 1
draft: true
---

# FRAME geometry used by the modules

:::note Status (draft)
These are the FRAME facts the modules in these notes were designed against. They were measured in October 2026 in the
FRAME_V1.0 CAD (FR110, the units with the small axis bores), through the Inventor API, with Apprentice, and in scratch
assemblies. Treat them as CAD values: check against a real unit before machining anything. A later FRAME revision
changes several of them, the axis bores above all.
:::

## Coordinates

All pages use the **FRAME frame**:
- z points up and the optical axis is x = y = 0;
- +y points into the frame;
- units are mm, and z = 0 is the top of the FRAME base plate.

Modules in the 30 mm slot under the objective (the focus lock) enter from the -x side. Modules in the OPM bay (the
camera module, the OPM) hang from the sled and roll along the rail in y: they enter from -y and move along +y. Modules
in the side port enter from +x and move along -x.
Each module also has its own frame (origin on the axis at its beam plane), stated on its page.

![The FRAME along the optical axis](./img/01-frame-reference/frame_axis_stack.png)

*Figure: the FRAME along the optical axis, with every plate the light passes and its axis opening. The orange
cone is the 4x imaging bundle: D20 pupil plus the field of a 1/1.8-inch sensor behind an f180 tube lens. Red marks
openings smaller than that bundle.*

## Along the axis

| part | z | what matters |
|---|---|---|
| FRAME-0101 base plate | -10 … 0 | 306 × 306 mm, D30 axis hole; 6 floor ball plungers (GN 614.5) at (±56, -118 / -68 / -18), balls at z 2.6 |
| OPM base layer (`SUB - 0055 - BASLAY3X3`) | placed at (0, 0, +2) | the complete base layer: PRT-1021 top plate (193 × 161 × 5 with wings) with a D35 port plus a D36 × 1 recess at the objective cell, a rolling sled (MNTROL + SGB10) in a pocket, a stop block, two PRT-1036 screw blocks with star knobs, M3 × 115 tie rods, PRT-1022 base plate |
| OPM cube levels | centres at z 37 and z 92 | cells at x -50 / 0 / 50 and y -100 / -50 / 0; the objective cell is (0, 0); plate face to cube centre 30 mm |
| PRT-1021 top plate | 122 … 127 | D35 port on the axis; the sled's bottom (MNTROL) sits at 122.1 |
| FRAME-0102 intermediate plate | 129 … 135 | 6 mm aluminium; **D20 axis hole**; a 28 mm slot (x ±14.1, y -148 … -20); M4 taps at (±7.5, 44) that hold FRAME-0103 (the OPM latch block below the plate, x ±15, y 38 … 50, z 117 … 129); D8.4 holes at (±9.9, -24.2); D10 holes at (±23, 33.5); a D8 plunger seat at x -109 |
| **the slot** | **135 … 165** | exactly 30.0 mm; the guide mount FRAME-0222 occupies it at y below -28, abs(x) below 15; item profiles 20 × 20 at x ±143 |
| FRAME-0201 stage base plate | 165 … 177 | 12 mm; an axis hole of about D15.5 below z 171.5 (the CAD shows a D15 feature 1.5 mm off the axis), a 64 × 70 mm pocket above |
| objective changer FRAME-0263 | 177.5 … 183.8 | rides on an MGN9 guide along x (rail bottom z 170); **two D14 holes** at x ±14.9 |
| kinematic objective mount FRAME-0401 | 185 … 190 | M25 seat D24.2 at local x -14.9, RMS seat D21 at +14.9 |
| objective shoulder | 190 | objective nose up; sample plane about z 250 (Nikon 4x, parfocal 60); stage cover plate z 244 |

## The axis openings decide the usable NA

The imaging beam leaves the objective's pupil and widens with the field on its way down. For the Nikon 4x/0.20 (D20
pupil) with a 1/1.8-inch sensor behind an f180 tube lens it is about D22.7 at z 135 and D23 at z 129.

| opening | D (mm) | z | effect on the 4x |
|---|---|---|---|
| FRAME-0401 seat | 24.2 | 185 … 190 | passes |
| FRAME-0263 changer | **14** | 177.5 … 183.8 | **limits the Nikon 4x to NA 0.139** (instead of 0.20): excitation and detection each about halved |
| FRAME-0201 stage base plate | 15.5 | 165 … 171.5 | also below the beam |
| FRAME-0102 intermediate plate | 20 | 129 … 135 | below the beam |
| PRT-1021 OPM top plate | 35 | 122 … 127 | passes |

Recommended for the 4x: D22 / D22 / D24 at the plates and the changer. The focus-lock module already needs FRAME-0102's
hole at D30. The planned FRAME-0201 hole is 23 mm.

## The OPM bay: rail, sled and locking

The OPM module hangs from a rolling sled on a rail under FRAME-0102:
- **Rail FRAME-0241**, z 131 … 145, y -138 … -28. A U-profile open **downward**: web at 140.5 … 145, walls at ±8.45 … 14 with
  inward ridges at about z 135.
- **Sled engagement.** The sled assembly's origin must sit at **z 130.9** to run without interference. This was found by
  sweeping the interference in a scratch assembly; it is 7.4 mm below where the sled had first been placed.
- **Mounting plate (MNTROL).** Its bottom is at z 122.1 = the plate top. Its M3 pattern of 18 × 42 is countersunk from above.
- **Locking.** Two screw blocks PRT-1036 (block top z 118, M4 taps at (±96, -118 / -128)) are pushed against the front
  mounting pieces **FRAME-0110** (x ±78 … 100, y -112 … -102, z 104 … 129). The M5 tap at (±89, z 112), facing -y, is
  their stop.

## The side port (+x)

Side modules (for example the [display sidecar](./06-display-sidecar.md)) slide in along -x:
- **Insertion plate FRAME-0105**, x 94 … 134, z 124 … 131. Its underside is at 127, its rims at |y| above 75.5 reach down to 124, and a D6.2 centre hole holds a ball plunger (GN 614.5) whose tip at z 125.4 gives a detent at (109, 0).
- **Pieces FRAME-0106**, x 102 … 112, |y| 78 … 100, z 105 … 124, with M5 taps on the **outer** face at (±89, z 112).
  The lugs of a side module stop there, and star knobs M5 × 30 sit under the overhang at x 134 … 153.
- The intermediate plate's edge is at x 153. Three more plungers have their tips at z 126.4, at (145, 0 / ±56).
- The corner columns (R30) occupy |x| 123 … 153 and |y| ≥ 118, so a slide-in can be up to about 100 mm wide.

## V4 cube facts the modules rely on

| fact | value |
|---|---|
| grid | 50 mm in x and y, 55 mm per level in z |
| cube | ASS-2000 = two PRT-1003 halves, body 49.8 mm, pins up |
| inside | cavity 49.4 × 34 mm; full inserts stay within ±17 mm of the cube centre; round printed parts within ±18.6 mm |
| a row of cubes | a 34 × 34 mm tunnel between the corner posts (their inner faces at ±17 mm); the 45° chamfers open to 36.2 mm only at the corners |
| ports | a 34 mm square port in every face |
| corner bosses | 1.9 mm high, 12.1 … 23.1 mm from the centre; a stage base plate resting on them overhangs its cell by 4.2 mm |
| orientation | never lay a cube on its side (its puzzle studs hit the neighbours); turn the insert stack inside the upright cube instead |

## How these numbers were obtained

- Positions come from the FRAME #0010 assembly tree and the FRAME_V1.0 workspaces, read through the Inventor API without
  loading the large documents in full.
- Part internals come from Apprentice probes (planes, cylinders, ranges).
- Fits and heights come from scratch assemblies with interference sweeps.
- A list of the frame parts and their poses (`frame_env.py`) is used by every module's "slide in" check. The module
  is moved along its entry direction in several steps and checked against each frame part.

## Sources

- `openuc2-frame-opm/common/frame_env.py` (frame parts and poses);
- the design notes of the camera module, fluorescence OPM, focus lock and display sidecar in `openuc2-frame-opm`;
- the FRAME CAD: `TechnicalDocs-openUC2-FRAME`, `Production_Files/CAD_Files/FRAME_V1.0/`.
