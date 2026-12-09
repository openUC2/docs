---
title: Display sidecar
sidebar_label: Display sidecar
sidebar_position: 6
draft: true
---

# Display sidecar for the FRAME side port

:::note Status (draft)
Design study from the afternoon of 6 October 2026, one CAD round. Two printed parts and an assembly, generated as
native, parametric Inventor parts by a Python script: base plate `PRT - 1065 - SIDBASPLA`, display carrier
`PRT - 1066 - SIDDISCAR`, assembly `FRAME - 6211 - Display Sidecar`. The numbers are provisional. 6211 was chosen
because `FRAME - 6210` is already used twice in the workspace, for the old sidecar mockup and for the laser safety switch.
The camera module of the same session uses PRT 1061 to 1064 and OPM 1007/1008 (see the
[camera module](./05-camera-module.md)).

Checked in the CAD up to 60° of tilt. Nothing has been printed.
:::

## The question

On 6 October we were asked to add a display sidecar to the FRAME: a **Raspberry Pi 7-inch touch display** (Touch
Display 2, with a Pi 5 on its back) in the FRAME's **side port**. A mockup existed (`FRAME - 6210 - Display Sidecar`),
and we were asked to review and improve it:
- the mockup is **not sturdy**;
- the display should be **flippable**, to change its angle;
- keep using the **screw holes** of the mockup's interfaces;
- it must be **3D printable**; the mockup needs a lot of support material;
- the **upper part blocks** the flip.

![The sidecar on the FRAME](./img/06-display-sidecar/context_iso.png)

*Figure: the new sidecar on the +x side port, with the frame parts around it in grey. Red: base plate. Blue: display
carrier. Violet: the four star knobs (two lock the base plate, two clamp the hinge). Dark: the display.*

## What was wrong with the mockup

The mockup consisted of a bar derived from a 3 × 1 top plate (`PRT-1025 TOPPLA3X1 Displaysidecar`), a 5 mm display
cover hinged to it, and two screw pieces `PRT-1029 SCWPCESID` with star knobs. It was drawn in the skeleton
coordinates of the FRAME master (`MAS-0002`), not in the FRAME frame. Mapped into the FRAME (x towards the +x port, see
the [FRAME reference](./01-frame-reference.md)), our review found (CAD):
- **The interface to the frame is sound.** The bar sits under the insertion plate (x 94 … 134); the two screw pieces
  take star knobs into the M5 taps of the FRAME-0106 pieces at (y ±89, z 112). We kept this interface.
- **Why the flip is blocked.** The hinge, D3 pins in D12 bosses, sits at z 123.8, directly under the intermediate plate
  (z 129), and 15 mm **below** the top edge of the display cover. A point at a height $a$ above a hinge axis moves
  *inward* by

  $$
  \Delta x = -a\,\sin\theta
  $$

  when the bottom swings out by $\theta$: 7.5 mm at 30° for $a$ = 15 mm. The top edge of the cover therefore runs
  into the edge of the intermediate plate as soon as the display tilts.
- **Not sturdy.** A 5 mm cover hangs on D3 pins; the bar is 5 mm thick.
- **Hard to print.** Both parts were derived from the plate masters, with features on several faces, so they need
  supports everywhere.
- The display also overlapped the star knobs in the model.

## The design idea

Put the hinge **above** everything that tilts: the hinge axis at (x 145, z 112), under the overhang of the intermediate
plate, and nothing of the tilting part higher than the knuckle around that axis (radius 10 mm). The carrier's top edge
is at z 110, the display's top edge at z 112, the axis height. When the display tilts, every point of it moves outward
or down, away from the frame (CAD).

![Section y = 0, vertical and tilted](./img/06-display-sidecar/section_y0_vertical_tilted.png)

*Figure: section y = 0 with the display vertical (left) and tilted by 45° (right). Grey: insertion plate, intermediate
plate and two ball plungers. Red: base plate with its pad under the insertion plate. Blue: display carrier (cut through
the window for the Pi). Dark: display. The cross marks the hinge axis.*

The price of a hinge that swings freely: the display glass sits at x 180.5, **27.5 mm beyond the frame's side face**
(x 153). The mockup had it 8.5 mm beyond (CAD).

When tilted, the screen faces upward: at 60° its normal points 60° above the horizontal, towards someone standing next
to the microscope and looking down.

## The FRAME interface: the side port

All coordinates are in the FRAME frame for the +x port; side modules slide in along −x (see the
[FRAME reference](./01-frame-reference.md)). Measured in the FRAME CAD (CAD):

| part | where | what matters |
|---|---|---|
| insertion plate FRAME-0105 | x 94 … 134, z 124 … 131 | underside at z 127; end rims (y beyond ±75.5) reach down to z 124; a D6.2 centre hole with a ball plunger GN 614.5, tip at z 125.4: the detent for side modules at (109, 0) |
| sideward pieces FRAME-0106 (2) | x 102 … 112, y ±78 … ±100, z 105 … 124 | M5 taps on the **outer** face (x 112) at (y ±89, z 112), axis along x; the stop for a side module |
| intermediate plate FRAME-0102 | bottom z 129, edge at x 153 | the overhang x 134 … 153 is free below z 129 |
| three more ball plungers | (145, 0) and (145, ±56) | tips at z 126.4, under the overhang |
| corner columns | y beyond ±118, x 123 … 153 | limit the module's width |
| stage base plate FRAME-0201 | z 165 and up, edge at x 155 | |
| 20 × 20 profiles | x 133 … 153, z 135 … 165, at y −66 and +76 | above the overhang |

The mockup's skeleton coordinates map as $x_\text{MAS} = y_\text{FRAME} + 123.08$ and
$x_\text{FRAME} = 128.6 - y_\text{MAS}$. The z offset is 10.3 to 12.8 mm depending on the feature it is read from
(CAD); we did not need it more precisely, because the new parts were modelled directly in the FRAME frame.

## The CAD

| part | what | printed | volume (CAD) |
|---|---|---|---|
| `PRT - 1065 - SIDBASPLA` | base plate: slides in under the insertion plate; lugs with the M5 lock holes; detent dimple; two hinge towers | FDM, upside down (pad and tower tops on the bed) | 75 cm³ |
| `PRT - 1066 - SIDDISCAR` | display carrier: plate behind the display (4 × M2.5), window for the Pi 5, two ears with knuckle and captured M5 nut | FDM, display face down | 110 cm³ |
| `FRAME - 6211 - Display Sidecar` | base, carrier, display and 4 star knobs, in the FRAME frame (+x port) | – | – |
| `FRAME - 6211 - Display Sidecar - in FRAME context` | the same with the side-port parts around it | – | – |

The display and the star knobs are referenced in place: the display vendor model from the mockup's folder, the knob
(`BUY - Star knob with threaded bolt - bolt M5x30`, D25 plastic knob) from the CAD library. The parameter `side = -1`
turns the whole module by 180° about z for the −x port.

### Base plate PRT-1065

- **Plate:** x 94 … 134 (the width of the insertion plate), y ±99, z 118 … 123.7 at the ends, 0.3 mm below the
  insertion plate's rims. Where the FRAME-0106 pieces are (y beyond ±76), the ends are notched back to x ≥ 113.
- **Pad:** for y within ±74 the plate rises to z 126.6, 0.4 mm below the insertion plate's underside. This pad is the
  vertical reference.
- **Detent:** a D6.5 × 1.5 mm dimple at (109, 0) in the pad. The frame's own ball plunger (tip at z 125.4) rides up
  1.2 mm onto the pad while the plate slides in and drops into the dimple when it is home.
- **Lock lugs:** two lugs hang from the plate ends, x 112 … 134, y ±(80 … 98), z 104 … 118. Their inner face (x 112)
  stops against the outer faces of the FRAME-0106 pieces. A D5.5 hole along x at (y ±89, z 112) takes the existing
  M5 × 30 star knob: 22 mm through the lug, 8 mm into the piece's tap. The knob heads sit under the overhang, x 134 … 153.
- **Hinge towers:** y ±(38 … 46), each a block from x 133 to 152.5 (0.5 mm short of the plate edge) and z 100 to 126.6
  (top flush with the pad), with a knuckle disc of radius 10 mm around the hinge axis (145, 112) and a D5.5 bore.
- Stiffness: the plate is 5.7 to 8.6 mm thick. It is located in the port by the pad, the end rims, the two lock bolts
  and the detent.

![Section through a lock lug](./img/06-display-sidecar/section_lock_lug.png)

*Figure: section y = 89 through a lock lug. The star knob's M5 (violet) runs through the lug (red) into the tap of the
FRAME-0106 piece (grey, x 102 … 112). Above: the insertion plate with its rim, and the intermediate plate. On the right:
the carrier (blue) and the display glass.*

### Display carrier PRT-1066

- **Plate:** x 159 … 165 (6 mm), y ±97, z −9.5 … 110, corners R6. It covers the display's whole back (189.4 × 120.24 mm,
  model); the display's own housing stiffens it further.
- **Display screws:** 4 × D2.8 holes with D5 × 3 counterbores at y ±70, z 16.52 / 87.23. They match the display's four
  M2.5 tapped holes (70.7 × 140 mm pattern, model).
- **Pi window:** y −43.8 … 26.2, z 1.4 … 82.4, the Pi 5 board on the display's back plus 2.5 mm clearance. The Pi's
  connectors face the frame, and the display cable leaves through the window.
- **Ears:** y ±(46 … 54), 8 mm thick, outside the towers. Each is a knuckle disc of radius 10 mm around the hinge axis
  with a neck down to z 100 that joins the plate. A D5.5 bore, and a hexagonal pocket (8.1 mm across flats, 4.5 mm
  deep) on the ear's outer face for a captured M5 nut.
- The plate's inner face (x 159) is 1.5 mm clear of the hinge knobs (they reach x 157.5).

### The hinge

Per side, from the inside out: star knob D25 (head at y ±19 … ±38), tower (±38 … ±46), ear (±46 … ±54), captured nut.
Tightening the knob clamps the ear against the tower: a **friction hinge**, PETG on PETG, set by hand with the two star
knobs.

The load is small. With an assumed 1 kg for the display and the Pi, and the centre of mass at the middle of the
display, the lever about the hinge axis is 28 mm when vertical and at most 66 mm, near 65° (model):

$$
T_\text{display} = m\,g\,\ell \approx 1\ \text{kg} \cdot 9.81\ \text{m/s}^2 \cdot 0.066\ \text{m} \approx 0.65\ \text{N m}
$$

The two clamped joints hold about 7 N m (estimate in the project notes; the clamp force and friction coefficient behind
it were not recorded), roughly ten times more.

![Section through a hinge tower](./img/06-display-sidecar/section_hinge_tower.png)

*Figure: section y = 42 through a hinge tower (red) with the M5 (violet) on the hinge axis. The tower block ends at
x 152.5, inside the intermediate plate's edge (153). The carrier (blue) and the display (dark) hang to the right.*

![Section through a carrier ear](./img/06-display-sidecar/section_hinge_ear.png)

*Figure: section y = 50 through a carrier ear (blue): knuckle around the axis, the hexagonal pocket for the captured
M5 nut, and the neck down to the carrier plate.*

### Printing

Both parts are flat-bottomed boxes with all features rising from one face. The base prints upside down on its pad and
tower tops; the carrier prints on its display face. All holes are horizontal or vertical, and the largest overhang is a
2.5 mm stub of the knuckle. PETG is recommended.

### Bill of materials

- printed: base plate, display carrier (FDM, PETG recommended);
- 4 × star knob with M5 × 30 bolt, D25 plastic knob (2 lock the base, 2 clamp the hinge);
- 2 × M5 hex nut (captured in the ears);
- 4 × M2.5 × 10 (carrier to display);
- Raspberry Pi Touch Display 2 with the Pi 5 on its back.

## Checks

1. **Design checks in plain Python**, run before every build; the builder refuses parameters that fail them. Among
   them:
   - the pad and the plate ends stay 0.4 and 0.3 mm below the insertion plate; the ends clear the FRAME-0106 pieces;
     the plate (y ±99) stays clear of the columns (±118);
   - the lock knob heads (to x 153) stay clear of the carrier (x 159) and of the intermediate plate;
   - the hinge knob tops (z 124.5) stay 1.9 mm below the tips of the ball plungers (z 126.4); the knuckles (top z 122)
     stay below the intermediate plate; the ears (y ±46 … ±54) pass under the plungers at y ±56 because they end
     4.4 mm lower;
   - the carrier clears the hinge knobs and, at the maximum tilt, the tower blocks;
   - an **analytic sweep**: the corners of the carrier and the display are turned about the hinge axis from 0 to 60° in
     1° steps; no point may come inboard of the plate edge (x 153) higher than 1.5 mm below the plate.
2. **Inventor interference** within the assembly: none.
3. **Tilt sweep in Inventor.** The sidecar and the side-port parts (insertion plates and their pieces, intermediate
   plate, rail and mount, 20 × 20 profiles, columns, all four ball plungers) go into a scratch assembly. The carrier and
   display are turned about the hinge axis to 0, 15, 30, 45 and 60°: **no contact** at any angle. The only overlaps are
   the two lock bolts inside their M5 taps at 0° (43.5 mm³ each), because the bolt is modelled at full diameter in the
   tapped hole.
4. **Parametric rebuild:** 6 parameter sets were changed inside the parts in Inventor; all features recomputed without
   errors.

![Tilt sweep](./img/06-display-sidecar/tilt_sweep.png)

*Figure: the tilt sweep drawn from the parameters (model): carrier (blue) and display outline at 0, 15, 30, 45 and
60°, with the frame parts (grey) and the base plate (red; the tower at y 38 … 46 dashed). At 60° the display's top
inner edge reaches x 155, z 129.3, just outboard of the plate edge, and the carrier's top inner edge comes within 1.2 mm
of the tower block.*

**How far it can go.** With the same parameters, the sweep shows the geometric limit at about **66°**: there the
carrier's top edge meets the tower blocks, and at 70° the display's top inner edge would reach under the intermediate
plate (model). No end stop was designed in: the towers would be the stop at about 66°, and the friction hinge holds any
angle below that. At 60° the bottom of the display swings out to about x 267 (model).

## Decisions

| decision | why |
|---|---|
| Hinge axis at the top, (x 145, z 112), with nothing of the tilting part above the knuckle | the only way the display can tilt under the intermediate plate's overhang; the glass moves 19 mm further out than in the mockup |
| Keep the frame interface: the FRAME-0106 M5 taps with the existing star knobs | requested; the lugs replace the PRT-1029 screw pieces |
| Keep the display interface: its four M2.5 tapped holes | requested; no change to the display |
| Locate the base by a pad under the insertion plate, the end rims, the lugs and the frame's own detent plunger | repeatable seat without new frame parts; the detent tells when the plate is home |
| Two flat-bottomed FDM parts, holes only horizontal or vertical | prints without supports |
| 6 mm carrier on the display's full back, 8 mm ears against 8 mm towers | stiffness; the display housing adds to it |
| Friction hinge with star knobs and captured nuts | adjustable by hand at any angle, one knob per side; detents can come later |
| D25 star knobs on the hinge | the same part as the lock knobs; `hinge_knob_d = 16` allows a thumb nut instead |
| Assembly number 6211 | 6210 is used twice already |
| Built for the +x port | `side = -1` mirrors the placement for the −x port |

## Open points

- **Fit under the insertion plate.** The gaps of 0.4 mm (pad) and 0.3 mm (ends) are the numbers to watch on the first
  print.
- **Detents.** The hinge holds by friction only. If fixed angles are wanted, radial serrations on the knuckle faces are
  the next step.
- **Which port.** Built for +x; `--set side=-1` builds it for −x.
- **Cables.** The display cable and the Pi's cables leave through the Pi window towards the frame; no routing or strain
  relief yet. The Pi's position on the display back is taken from the vendor model (standoffs 58 × 49 mm).
- **Mass.** 1 kg for display plus Pi is an assumption; weigh the real unit.
- **Later saves.** The carrier part and the assembly were saved again on 7 October, and the context assembly on
  10 October, outside the build script. The STL files and the build record are from 6 October. Whether anything changed
  in those saves is not recorded; re-export before printing.
- Nothing has been printed.

## Later changes

- **7 Oct 2026:** the scripts, parts and figures went into the project's first commit.
- **6 Nov 2026:** the project was reorganised into one folder per module; the sidecar moved to `display_sidecar/`, the
  shared code to `common/`. No geometry changed.
- No other changes to the design since 6 October.

## Sources

- `openuc2-frame-opm/display_sidecar/README.md`: description, numbers, bill of materials, open points
- `openuc2-frame-opm/display_sidecar/sidecar.py`: parameter table, design checks, analytic tilt sweep
- `openuc2-frame-opm/display_sidecar/build_sidecar.py`: Inventor build, interference, tilt sweep against the frame
- `openuc2-frame-opm/display_sidecar/check_sidecar.py`: figures from the STEP exports
- `openuc2-frame-opm/display_sidecar/INVENTOR/FRAME - 6211 - Display Sidecar - build.json`: build record (volumes,
  interference, tilt-sweep results)
- `openuc2-frame-opm/display_sidecar/docs/*.png`: the CAD figures on this page
- `openuc2-frame-opm/common/frame_env.py`: the FRAME parts and their poses
- git history of `openuc2-frame-opm`: first commit 7 Oct 2026, reorganisation 6 Nov 2026
- notes from the design session of 6 October 2026, including the review of the `FRAME - 6210` mockup
- the tilt-sweep figure was drawn for this page with matplotlib, from the values in `sidecar.py`
