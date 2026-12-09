---
title: Three-LED combiner cube
sidebar_label: Three-LED combiner
sidebar_position: 4
draft: true
---

:::note[Status on 24 Nov 2026]
Work in progress, not reviewed. This page collects what a design discussion on 9 Oct 2026 and its
revision on 17 Oct 2026 found and built: one cube that joins three LED stars into a multicolour
excitation source for FRAME fluorescence.

- **Built in CAD** (Inventor, in the openUC2-CAD-new library, provisional part numbers):
  - the first version on 9 Oct: `ASS - 9409 - CUBLED3+DICSPL16X24+LENF35 - V04` with the body
    PRT-9410, the lid PRT-9411 and the clamp bar PRT-9412;
  - after hands-on edits of that body in Inventor (13 Oct), **revision A** on 17 Oct:
    `ASS - 9409 - CUBLED3+DICSPL24X35+LENF35 - V04 - A` with body, lid and three brackets
    (PRT-9410 to PRT-9414). Rev A is the current design. The V04 files were left untouched.
- **Checked in CAD:** no interference over 114 part pairs; rays traced from each die through the
  exported STEP body and lid.
- **Traced in the FRAME** (21 Oct): field fill and alignment next to critical and Köhler illumination.
- **Not milled, no optical test yet.** The published [status page](../multicolour-led/README.md) says
  rev A followed a first print and its review. The design sources do not record that print or any
  measurement on it.
:::

The cube puts three single-die LED stars on three faces of one UC2 cube. Two longpass dichroic
plates in a row fold the two side LEDs onto the axis of the third, and one f 35 mm collector lens
sends all three colours out of the fourth face. Every die sits in the collector's front focal plane
for its own colour, so the dies are imaged onto the sample (critical illumination), as the
[LED fluorescence analysis](./03-led-fluorescence.md) recommends.

![Rev A of the three-LED combiner in Inventor](./img/04-three-led-combiner/cad-render-rev-a.png)

*Figure: Rev A (ASS-9409) in Inventor. Orange: the SLA body; dark grey: the PUZ11 puzzle pieces
above and below; black: the printed brackets that press the D28 cooling stars (silver fins) onto
their seats. The light leaves through the face hidden at the back left.*

## 1. The question

On 9 Oct 2026 we were asked to build a small cube-compatible adapter that joins three LEDs of
different wavelengths into one multicolour LED assembly:

- the LEDs come in the 20 mm star format; the dichroic filters in stock are 16 × 24 × 1 mm;
- behind the dichroics the optical path length must be the same for all three colours;
- there is no X-cube yet, so the dichroics go in a row, the way the eduWOSM light engine does it;
- it will be milled eventually, but the first try is an SLA print to test the mechanics;
- think about the mounting, in particular about electrical conductivity;
- build it in Inventor in the CAD-new library, from parts that are already there.

On 17 Oct, after the V04 body had been edited by hand in Inventor, a second list asked for a
revision:

- dichroics of 24 × 35 × 1.2 mm, slid in from the top;
- the printed cube pins replaced by M5 × 10 grub screws in Ø4.6 mm holes; puzzle pieces on both faces;
- the LED stars on D28 cooling stars; the two folded LEDs should move a little across their axes
  before a screw and a bracket clamp them; the axial LED needs no adjustment;
- a rectangular cut-out above the lens, so the lens can be changed;
- keep the hand edits: no posts for the threaded inserts (easier to print) and larger pads.

**Why a combiner cube.** The illumination analysis found that the FRAME gets the most light from
critical illumination: one single-die LED per colour, each die in the focal plane of its condenser.
Multi-die LED packages put the colours side by side on the sample instead of on top of each other.
The eduWOSM engine also combines single LEDs with dichroics in a row, but it images the LEDs into the
objective's back focal plane (Köhler); in the FRAME that would deliver only 6–13 % of the achievable
light at 4x (model). So we copied the block idea and kept critical illumination.

## 2. Optical layout and ray path

All coordinates are in the cube's own frame: origin at the cube centre, light leaving along +y on
the cube axis, z up. The three LEDs and both plates lie in the plane z = 0, the fold plane.

| LED | colour (assumed) | face | path | adjustment | die position (model) |
|---|---|---|---|---|---|
| A | red 630 nm | −y, on the axis | through D1 and D2 | none | y −20.27 mm |
| B | green 530 nm | −x | reflected by D1 (LP567), through D2 | ±0.75 mm across its axis | x −12.86 mm, at y −6.52 |
| C | blue 470 nm | +x | reflected by D2 (LP505) | ±0.75 mm across its axis | x +22.60 mm, at y +3.98 |

**Why this order.** A longpass dichroic reflects light below its edge and transmits light above it.
The axial LED crosses both plates, so it has the longest wavelength. D1, edge near 567 nm, reflects
green in from −x and passes red. D2, edge near 505 nm and nearer to the collector, reflects blue in
from +x and passes red and green. The edges fall along the chain. Colours and edges are placeholders
(assumed) for the stars and plates in stock; the scripts place the dies anew for other colours
(`python fluo_trileds.py --colours 625 530 455`).

**The plates (CAD).** D1's coated face crosses the axis at y −6.52 mm, D2's at y +3.98 mm, 10.5 mm
apart. Each 24 mm plate stands on its slot floor at z −17.5 mm, so its 35 mm height is centred on the
fold plane. Along its own plane, measured from the axis, D1 reaches from −19.27 to +4.73 mm and D2
from −7.93 to +16.07 mm. The plates were slid along their planes so that they do not cross: D1 ends
0.7 mm in front of D2's back face, and D2's end near the collector stays 0.7 mm short of the
collector seat. In plan they form a T, not an X.

**The collector (model).** One N-BK7 plano-convex lens, f 35 mm at 587.6 nm, Ø25.4 mm: convex radius
18.09 mm, centre thickness 7.01 mm, edge 1.8 mm. It is a placeholder; any 1-inch lens up to 10 mm
thick fits the seat. Its flat face lies at y = 11 mm and faces the LEDs. That is the usual way round
for collimating a point source: the curved side faces the parallel beam, which keeps spherical
aberration low.

**What it does in the FRAME.** The collector collimates each die's light. The FRAME's f 180 mm tube
lens and the objective then image the die onto the sample. On the camera a die appears
die × 180/35 wide: 5.1 mm for a 1 mm die (model), against a sensor 7.37 mm wide (datasheet,
1/1.8-inch camera). Section 4 shows what that means for the field.

![Plan view of the combiner with traced rays, and the die distances per colour](./img/04-three-led-combiner/ray-path-and-die-distances.png)

*Figure: Left, the fold plane seen from the top, with fans of real rays traced through the plates and
the collector by `fluo_trileds.trace`. Each fan spans the aperture measured on the STEP (section 3).
Grey: the D28 cooling stars; yellow: the star boards. Right, how far each die sits in front of the
collector's flat face, and why the three distances differ.*

### 2.1 "The same optical path behind the dichroics"

What has to be equal is not the geometric distance but the focus. Each die must sit in the
collector's front focal plane for its own colour. Then all three beams leave collimated and all three
dies are imaged onto the same plane in the sample. Three effects move that plane, and the ray trace
in `fluo_trileds.py` includes all of them.

**1. Dispersion of the collector.** N-BK7 has n = 1.5152 at 630 nm, 1.5196 at 530 nm and 1.5236 at
470 nm (model, Schott Sellmeier). The focal length $f = R/(n-1)$ is 35.11, 34.81 and 34.55 mm. With the
flat side towards the LED, the paraxial front focal distance measured from the flat face is

$$
s_F = \frac{R}{n-1} - \frac{t_c}{n}
$$

with $t_c$ the centre thickness: 30.48, 30.20 and 29.95 mm.

**2. The plates a beam crosses.** A plane-parallel plate in a diverging beam makes the source look
farther away. At normal incidence the shift is $t\,(1 - 1/n)$, about 0.34 mm per mm of glass. At 45°
the two fan directions differ: about 0.34 mm per mm across the fold plane and about 0.60 mm per mm in
the fold plane (model, our trace of a 45° N-BK7 plate). The ray trace takes the best focus between
them: +1.11 mm for A's two 1.2 mm plates (0.46 mm per mm of glass) and +0.50 mm for B's one plate
(0.42 mm per mm). A reflection only folds the path and does not move the focus, so B's reflection at
D1 and C's at D2 add nothing. The difference between the two fan directions is astigmatism, about
0.6 mm for A's 2.4 mm of glass; the field-fill trace (section 4) shows that 0.5 mm of defocus costs
only a few per cent of the light at 4x.

**3. Spherical aberration of the singlet.** Steeper rays focus shorter. For the ±0.12 NA fan used in
the focus search the best focus moves 0.32 mm towards the lens (model).

| LED | paraxial focus (dispersion) | + plates at 45° | + spherical | die → collector flat face, folded (model) |
|---|---|---|---|---|
| A 630 nm | 30.48 mm | +1.11 mm (two plates) | −0.32 mm | **31.27 mm** |
| B 530 nm | 30.20 mm | +0.50 mm (one plate) | −0.32 mm | **30.38 mm** |
| C 470 nm | 29.95 mm | 0 | −0.32 mm | **29.62 mm** |

So A's die sits 1.65 mm farther from the collector than C's, *because* the optical paths are equal.
The script finds each distance by tracing real rays from the die through its plates and the singlet
and searching for the die position at which the fan leaves most nearly parallel. In the cube frame
that places the dies at A y −20.27, B x −12.86 and C x +22.60 mm.

**Sideways shift.** A tilted plate also displaces a transmitted beam sideways, by

$$
\delta = t \sin\theta \left(1 - \frac{\cos\theta}{\sqrt{n^2 - \sin^2\theta}}\right)
$$

which is about 0.40 mm for a 1.2 mm plate at 45° (model). A crosses D1 and D2, which are tilted the
opposite ways, so the two shifts cancel. C crosses no plate. B crosses only D2, so its beam is
displaced by about 0.4 mm and nothing cancels it. Section 4 shows the effect and the correction.

## 3. Aperture: how much of each die's light gets through

A ray gets out when it reaches the collector inside its rim without touching a wall. The limits are
the walls of the light channels and, for the folded LEDs, the ends of the reflecting plate.

**A plate is a stop only where it reflects.** A ray that misses a plate it should only cross still
reaches the collector through air (in practice the channel walls stop it first). A ray that misses
the plate that should reflect it is not folded towards the collector and is lost. Because the plate
is tilted by 45°, its two ends are at different distances from the die, and the two sides of the cone
are cut differently.

Let $d$ be the distance from the die to the point where the LED axis meets the coated face, and
$h_\pm$ the offsets of the two plate ends across the LED axis (end distance along the plate × cos 45°).
The end on the + side leans away from the die, the end on the − side towards it. A ray leaving at a
slope $k = \tan\alpha$ reaches an end when

$$
k_+ = \frac{h_+}{d + h_+}, \qquad k_- = \frac{h_-}{d - h_-}, \qquad \mathrm{NA} = \sin(\arctan k)
$$

For B: $d$ = 12.86 mm and the end towards the collector is $h_+$ = 4.73 × 0.707 = 3.34 mm away from
the axis, so $k_+$ = 0.206 and NA = 0.20. The other end of D1 ($h_-$ = 13.6 mm) lies behind the die
and stops nothing. For C, D2's end towards the collector gives NA 0.195 in the same way.

**The channels.** The shared path from A's star to the collector is a funnel, 12 mm wide at the star,
18 mm wide at the collector and 22 mm tall. The side channels are 12 mm wide and 22 mm tall, and the
exit bore is Ø24 mm (CAD). On the sides where no plate end limits the cone, the funnel's 9 mm half
width at the collector sets the limit: 9 mm over the die distance, NA 0.28–0.29. Along z, the 22 mm
channel height at the collector sets it: NA 0.33–0.35.

| LED | fold plane − (model / STEP) | fold plane + (model / STEP) | along z ± (model / STEP) | limited by | share of a Lambertian die (STEP) |
|---|---|---|---|---|---|
| A | 0.277 / 0.272 | 0.277 / 0.291 | 0.332 / 0.343 | funnel on both sides; channel height | 12 % |
| B | 0.284 / 0.286 | 0.202 / 0.202 | 0.340 / 0.348 | −: funnel; +: D1's end towards the collector | 11 % |
| C | 0.291 / 0.293 | 0.195 / 0.195 | 0.348 / 0.351 | −: funnel; +: D2's end towards the collector | 11 % |

"−" and "+" mean towards −x and +x for A, towards −y and +y for B and C. The STEP values come from
`check_fluo_trileds.py`, which finds, side by side, the steepest ray that still gets out of the
exported body and lid. Model and CAD agree within 0.015 on every side, and every ray of a fan inside
these limits gets out.

The share of a Lambertian die is the projected solid angle of the passed cone. With $a$ and $b$ the
half widths of the cone in direction sines (the mean of the two fold-plane sides, and along z):

$$
\eta \approx \frac{4ab}{\pi}
$$

For A: 4 × 0.28 × 0.343 / π = 12 %. The light that reaches the sample is limited further by the
FRAME's étendue (field × NA²), which section 4 and the
[LED fluorescence page](./03-led-fluorescence.md) treat.

**What changed from V04.** In V04 B reached 0.285 on its + side. Rev A moved D1 from y −9 to −6.52 mm
to make room for the D28 cooling stars, which shortened the part of D1 that can reflect on that side;
B now matches C. The one-sided cut leaves the green and blue cones slightly oblique in the pupil.
The first V04 build also clipped A and B at a straight 12 mm channel and a Ø22 mm exit bore; the
funnel and the Ø24 bore replaced them.

## 4. In the FRAME: field fill and alignment

On 21 Oct the rev A cube was traced in the FRAME (`fluo_illumination.ipynb`). The combiner sits in
cell (0, −50) of the upper layer of the optics module, in front of the kinematic dichroic cube under
the objective. Its rays go through its real plates and collector, are limited by the apertures
measured on the STEP, and continue through the dichroic cube, the FRAME's openings and the objective.
All numbers are for a uniform 1 mm Lambertian die (model).

**Light in the field.** The combiner puts 75–90 % of the étendue ceiling into the sensor field:

| objective | red A | green B | blue C |
|---|---|---|---|
| 4x / 0.20 | 77 % | 76 % | 76 % |
| 10x / 0.30 | 84 % | 84 % | 85 % |
| 20x / 0.40 | 86 % | 88 % | 90 % |

**But the field is not filled.** The f 35 collector images a 1 mm die only 5.1 mm wide on the
camera, 70 % of the sensor's 7.37 mm width. The result is a flat band with dark ends: at 4x the
corners get 0.20–0.25 of the centre.

- **The fix is a larger die.** A die of 1.4 mm or more fills the field: corners equal the centre, at
  99 % of the ceiling.
- **Defocus is a poor fix.** At 4x, moving the die 3 mm away from the collector costs 47 % of the
  light and still leaves the corners at 0.42.
- **A shorter collector** would also fill the field, but the two dichroics leave no room for one.

![Field fill against die size and defocus](./img/04-three-led-combiner/field-fill-die-size-defocus.png)

*Figure: The combiner in the FRAME (model). Left: light in the field (per watt, relative to a 1 mm
die) and corners against the centre, for dies of different size. Right: the same against moving the
die away from the collector.*

**Alignment.** As built, D2's plate shifts B's illuminated patch by about 0.7 mm at 4x, a third of the
field (model). Uncorrected, B reaches only 55–67 % of the ceiling. The trace finds the die shifts that
centre each colour's patch: B −0.36 mm, C +0.06 mm, A none. All of that lies inside the ±0.75 mm
adjustment. B's offset could also be built into its seat. Once aligned, the three colours overlap;
only the band edges differ slightly.

**Irradiance.** With placeholder LED fluxes (blue 400 mW) the blue channel gives a mean of 4.5, 24
and 44 mW/mm² at 4x, 10x and 20x, against 6.3, 32 and 62 mW/mm² for the single-LED critical cube
(model). Scale by the real flux once the datasheets are in.

## 5. Mechanics and CAD arrangement (rev A)

![Sections through LED A and LED B, from the STEP](./img/04-three-led-combiner/step-sections-a-and-b.png)

*Figure: Sections through the exported rev A assembly. Left: the plane x = 0 through LED A (side
view, y to the right, z up): cooling star and bracket at the left, both plates standing in their
slots, the lid with its fingers on top, the collector at the right. Right: the plane y = −6.52 through
LED B, seen from +y: B's unit, its bracket with two M3 screws, D1 and D2 in their slots, a lid screw
in its insert, and at the right the fins of C's cooling star. Beige: the PUZ11 puzzle pieces above and
below.*

### 5.1 Parts

| file | what |
|---|---|
| `ASS - 9409 - CUBLED3+DICSPL24X35+LENF35 - V04 - A` | the cube: 56 parts in the cube frame |
| `PRT - 9410 - CUBLED3BODY - V04 - A` | SLA body, 49.8 mm cube, 75 129 mm³ (CAD), with STL |
| `PRT - 9411 - LIDLED3 - V04 - A` | lid, 5 mm thick, 4 689 mm³ (CAD), with STL |
| `PRT - 9412 - CLPLED3 - V04 - A`, `PRT - 9413 - CLPLED3B - V04`, `PRT - 9414 - CLPLED3C - V04` | brackets for LEDs A, B and C, with STL |
| `BUY - Dichroic filter - 24x35x1.2 LP567` and `... LP505` | placeholders for the plates in stock |

Reused from CAD-new: the f 35 collector (`BUY - Lens - f35 D25.4 sI7.0 R18.09 pl-cx`), the NewEnergy
LED stars LST-01H06-GRE1-01 and BLU1-01 (no red star model exists, so A uses the blue star's
geometry), `BUY - Cooling star D28`, ISO 1207 M2 × 8 polyamide screws, Ruthex RX-M3Sx4.0 inserts,
ISO 4762 M3 × 8, × 20 and × 30, ISO 4026 M5 grub screws and two `PRT - 1004 - PUZ11 - V04 - A`.

### 5.2 LED units and their seats

Each LED unit is built as the library's LED unit SUB-0046: the star board sits on the front of a D28
cooling star (Ø28.1 × 20 mm, 16 fins). Two ISO 1207 M2 × 8 polyamide screws go through the star's
slots into the cooling star; their heads (Ø3.8 × 1.4 mm) sit on the board front at r 9.5 mm (CAD).

- **Shoulder.** The cooling star's front face rests on a flat shoulder in the body. That shoulder
  fixes the die's axial position: die = shoulder + 1.7 mm board + 0.6 mm LED (CAD).
- **Pocket.** In front of the shoulder a pocket 3.7 mm deep (1.7 mm board + 2.0 mm for the screw heads)
  clears the board and the M2 heads: r 11.73 mm for A, 12.48 mm for B and C. Nothing touches the board
  front.
- **Bore.** Behind the shoulder, a Ø28.6 mm bore about 2.3 mm deep centres A's cooling star; B's
  bore is Ø30.1 mm, 9.7 mm deep. C's cooling star sits entirely outside, on the +x face.
- **Adjustment.** B and C shift ±0.75 mm across their axes before they are clamped. After the f 35
  collector that steers their beams by ±1.2° (model), enough for the slot play and the board
  placement. At full shift a cooling star still rests on 0.8 mm of shoulder; centred, on 1.6 mm.
- **Seat positions** (cooling-star front faces, CAD): A y −22.57, B x −15.16, C x +24.90 mm, the last
  exactly on the +x face. D2 was placed so that this holds.

A's and B's pockets open into each other at one small corner. That is air to air; no part touches.

### 5.3 Brackets

Each bracket is a cross bar with a Ø10 × 0.5 mm pad that presses the cooling star's hub (the D28 hub
is 12.9 mm across), plus two 6 × 8 mm legs that stand on the cube face. The legs clear the cooling star
by 0.6 mm even at full adjustment. The brackets are printed lying flat. The cross bar's thickness is
chosen so that a stock M3 screw engages 6 mm in the Ruthex insert in the face:

| LED | legs | cross bar | screws | screws at | beyond the face (bracket + heads) |
|---|---|---|---|---|---|
| A | 18.2 mm | 5.8 mm | 2 × M3 × 30 | z ±17.65 mm | 27 mm |
| B | 10.8 mm | 3.2 mm | 2 × M3 × 20 | z ±18.4 mm | 17 mm |
| C | 20.5 mm | 3.5 mm | 2 × M3 × 30 | z ±18.4 mm | 27 mm |

They replace the V04 clamp bars: the 2.5 mm pad of the edited V04 could no longer reach a 20 mm long
cooling star from the face. Only friction under the pad holds B and C after adjustment.

### 5.4 Dichroic slots, collector seat and lid

- **Slots.** 25.5 × 1.3 mm in plan (0.75 mm beyond each plate end, 0.05 mm beside each face), cut from
  the top face down to the floor at z −17.5 mm, 42.4 mm deep (CAD).
- **Collector seat.** A Ø26 × 10 mm round seat from the hand edits, its axis raised 0.3 mm so that a
  Ø25.4 mm lens lying in it is centred on the optical axis. Above it, a rectangular shaft (x ±13 mm,
  8 mm along the axis) lets the lens be dropped in and changed from the top. The shaft's back corners
  are cut by 2.5 mm: the edited shaft touched the pin holes at (±14.5, 20.65), and the lid needs a wall
  there.
- **Lid (PRT-9411).** 5 mm thick, flush in a top pocket. Fingers 0.8 mm wide press the plates' top
  edges, a 6 mm finger presses the collector's rim. Four M3 × 8 screws go into Ruthex inserts at
  (−10.5, −12.5), (5.5, −8.0), (−10.0, 7.0) and (9.5, 8.0) mm, heads counterbored Ø6 × 3.2 mm. The
  script picks these positions on a 0.5 mm grid, clear of every cut below. The lid outline is the
  convex hull of the slots and the lens shaft plus 0.8 mm; the script computes it, so it is the one
  outline that is not an Inventor parameter.

### 5.5 Pins, puzzle pieces and tie rods

- **Pins.** Ø4.6 × 10 mm holes, top and bottom, for M5 grub screws that stand 2 mm out (the V04 pin
  height), on the grid (±20.65, ±14.5) and (±14.5, ±20.65) mm. The hole at (−14.5, −20.65) is left out
  on both faces because D1 runs through it, so each face keeps 7 of 8 pins (14 in all). CAD-new has no
  ISO 4026 M5 × 10, so the assembly shows the M5 × 8 model standing 2 mm out.
- **Puzzle pieces.** One PUZ11 (PRT-1004) above and one below, so the cube sits in a puzzle layer on
  either side.
- **Tie rods.** Ø3 mm corner holes at (±20.5, ±20.5) mm with Ø5.1 × 4 mm counterbores; the one at
  (−20.5, −20.5) is left out because it would cut B's bore.

### 5.6 Electrical insulation and heat

- **Pads and wires.** The star's pads, its wires and the M2 heads are on the board front, in air inside
  the 3.7 mm pocket. The M2 screws are polyamide. Each wire leaves through a 3 mm groove from the
  pocket past the cooling star, 1 mm deeper than the bore: A towards +x, B towards +y, C towards −y.
- **Bracket side.** The cooling stars, brackets, M3 screws and inserts touch only the star's aluminium
  back, which the board's dielectric isolates from the pads. The brackets are printed, so they
  insulate as well.
- **Heat.** SLA resin barely conducts heat, so the cooling stars are the only heat path. In rev A
  they are mostly outside the body: A 17.7 of 20 mm, C all of it, B 10.3 mm. That is better for the
  resin than V04, where B's smaller cooling star sat in a closed bore. The V04 note advised running
  the test print at low current.
- **Milled aluminium version** (V04 note, still valid): the body becomes the heat sink. Keep the
  pocket and the wire grooves and line them with Kapton, because anodising is thin and wears through
  at edges. Keep the clamping parts insulating or put a washer under the pad.

### 5.7 Footprint on the grid

The light leaves through +y. The brackets and screw heads stand 27 mm beyond −y, 17 mm beyond −x and
27 mm beyond +x, so the three neighbouring cells on those sides are partly taken. The cube is a light
source for the edge of the grid.

### 5.8 Part frames of the library parts (measured in CAD)

| part | frame and sizes (CAD) |
|---|---|
| NewEnergy LED star LST-01H06-… | front face at z 0; a hexagon with clipped tips reaching r 10.64 mm; board 1.7 mm; emitter 0.6 mm above the front; pads on the front |
| `BUY - Cooling star D28` | axis +y from 0 to 20 mm, star side (front) at y 20; Ø28.1 mm, 16 fins, hub r 6.45, tips r 14.05 mm; two M2 holes at x ±9.55 mm from the front, 10 mm deep |
| ISO 1207 M2 × 8 PA | axis +y, tip at y 0, head from y 8 to 9.4, Ø3.8 mm |
| ISO 4026 M5 × 8 grub screw | axis +x, cone at x 0, socket at x 8 |
| PRT-1004 PUZ11 | from z −30 to −25 (the bottom piece); the top piece is the same part turned 180° about x |
| Ruthex RX-M3Sx4.0 | 4 mm long; the body has Ø4.0 mm holes for it |
| ISO 4762 M3 (STD) | 8, 10, 12, 16, 20, 25 and 30 mm in the library; there is no ISO 4026 M5 × 10 |

### 5.9 From V04 to rev A

| | V04 (9 Oct) | rev A (17 Oct) | why |
|---|---|---|---|
| plates | 16 × 24 × 1 mm, dropped in, floors at z −12 | 24 × 35 × 1.2 mm from the top, floors at z −17.5 | requested |
| plates on the axis | D1 y −9, D2 y 4 (13 mm apart) | D1 y −6.52, D2 y 3.98 (10.5 mm) | A's and B's D28 stars would collide |
| cooling stars | D25 × 10 in Ø25.4 bores | D28 × 20 on shoulders (SUB-0046 unit) | requested |
| LED seat | board front on a shoulder with a 17.4 × 19 × 1.5 mm relief for the pads | cooling star on a shoulder, 3.7 mm pocket for board and screw heads | the D28 unit |
| adjustment | none | B and C ±0.75 mm | requested |
| clamping | clamp bar + 2 × M3 × 8 on posts (A 8 mm, C 10.5 mm, B in a 1.8 mm recess) | brackets with legs, M3 × 30 / 20 / 30, no posts | posts removed for printing; the pad could not reach a 20 mm cooling star |
| cube pins | printed nobs Ø4.9 × 2 mm, 8 per face | M5 grub screws in Ø4.6 × 10 mm holes, 7 per face | requested |
| collector | cradle following the lens's plan outline | Ø26 × 10 mm seat and a shaft from the top | hand edit and request |
| dies (model) | A y −20.09, B x −10.30, C x 22.62 | A y −20.27, B x −12.86, C x 22.60 | thicker plates, D1 moved |
| aperture fold −/+, z (STEP) | A 0.27/0.29, 0.34; B 0.29/0.28, 0.35; C 0.29/0.20, 0.35 | A 0.27/0.29, 0.34; B 0.29/0.20, 0.35; C 0.29/0.20, 0.35 | D1 moved |
| cooling star outside the body | A 7.5, B 0, C 10 mm | A 17.7, B 10.3, C 20 mm | better for the resin |
| interference check | 65 pairs, none | 114 pairs, none | |

The hand edits of 13 Oct, which rev A took over or answered: the nobs replaced by Ø4.7 × 10 mm
holes, the cooling-star diameter parameter set to 28.3 mm, slots of 25.5 × 1.3 mm shifted along their
planes, the Ø26 × 10 mm lens seat with a rectangular shaft (x ±13 mm), the insert posts removed and a
2.5 mm clamp pad.

## 6. Checks

![Fold plane of the exported assembly with the traced rays](./img/04-three-led-combiner/step-section-fold-plane.png)

*Figure: The fold plane z = 0 cut through the exported rev A STEP, with the rays traced through it by
`check_fluo_trileds.py` (red A, green B, blue C). Light grey: the body; mid grey: the cooling stars;
blue-grey: the brackets; yellow: the star boards; light blue: plates and collector.*

- **Design checks** (`fluo_trileds.py`): clearances of the cooling stars and pockets, the shoulder at
  full adjustment, the plate ends, at least 0.7 mm between every insert or pin hole and every other
  cut, the lid covering all openings, bracket legs clear of the cooling stars. Result: no errors; the
  left-out pin on both faces as warnings; the touching A/B pockets and the left-out tie rod as notes.
- **Inventor** (`build_fluo_trileds.py`): 56 parts, 114 part pairs, no interference. Inserts against
  their holes and grub screws against their pin holes are not checked, since they overlap by design.
  The body has 28 features and 84 user parameters; all printed parts are parametric except the lid
  outline.
- **STEP** (`check_fluo_trileds.py`): the apertures measured on the body and lid reach at least 95 %
  of the model on every side, every ray of the fans inside them gets out, the body stays inside the
  49.8 mm cube, and the assembly STEP holds 56 solids.

## 7. Decisions and reasons

- **Dichroics in a row, not an X-cube:** no X-cube was available, and the eduWOSM engine shows the
  arrangement works.
- **Critical illumination, every die at the collector's front focus for its own colour:** it gives
  the FRAME the most light per colour (illumination analysis); "same optical path" was read as "same
  focus".
- **One shared collector behind the plates,** as in the eduWOSM block. The plates therefore sit in
  the diverging beams, and the die distances include their focal shift.
- **Longest wavelength on the axis, longpass plates with falling edges:** each plate has to pass
  everything already combined.
- **A fixed, B and C adjustable:** A crosses two plates tilted the opposite ways, so its beam is not
  displaced; B needs −0.36 mm and C +0.06 mm to centre their patches.
- **D2 placed so C's cooling star sits exactly on the +x face; D1 as far from D2 as A's and B's
  cooling stars allow;** each plate slid along its plane until it clears its neighbour. That fixed the
  T arrangement.
- **Brackets with legs instead of posts:** posts were hard to print, and a short pad could not reach
  a 20 mm cooling star. The bar thickness lets stock M3 screws engage 6 mm.
- **Pads in air, polyamide M2 screws, printed brackets:** nothing conductive touches the pads; all
  metal sits on the star's insulated back.
- **The pin at (−14.5, −20.65) left out on both faces:** D1 runs through it, and the grid stays the
  same on top and bottom for the puzzle pieces.
- **Pin holes Ø4.6 mm,** as the request said (the edited file had 4.7 mm).

## 8. Open points

- **Glass and LEDs:** the plate edges (LP567, LP505), the colours and the f 35 collector are
  placeholders. Name the plates and stars in stock and re-run with `--colours`. There is no red star
  model in the library.
- **Field fill:** a 1 mm die fills only 70 % of the sensor width; a die of 1.4 mm or more is needed for
  a flat field.
- **B's offset:** −0.36 mm could be built into B's seat instead of relying on the adjustment.
- **Holding B and C:** friction under the bracket pad only. Radial M3 set screws, as in PRT-2043,
  could be added if they creep.
- **Pin hole size:** 4.6 mm per the request, 4.7 mm in the edited file. The M5 grub screws (Ø5) press
  into PUZ11's 4.98 × 4.6 mm pin pockets; the fit is untested.
- **One pin missing** on each face at (−14.5, −20.65).
- **Ruthex inserts in SLA resin:** they are made for thermoplastics. Press them in with epoxy, or print
  2.5 mm holes and tap M3 (`insert_hole_d`).
- **Lid outline** computed by the script, not an Inventor parameter.
- **Wider funnel:** the V04 note estimated that a 22 mm funnel would bring A and B to about NA 0.33,
  roughly 17 % more light, but cut into B's wire groove. Not re-checked for rev A.
- **Milling:** a milled body cannot have 1.3 mm slots more than 40 mm deep. Split it at the fold plane
  (z 0) and cut the slot halves with a slitting saw, or hold the plates in small clamped inserts.
- **Testing:** no record of an optical test of a printed cube yet.

## 9. Later changes

- **9 Oct 2026:** question; V04 built in Inventor (16 × 24 × 1 mm plates, D25 cooling stars, printed
  nobs).
- **11 Oct:** V04 scripts and design note committed in the openuc2-frame-opm repository.
- **13 Oct:** the V04 body, clamp bar and assembly edited by hand in Inventor.
- **14 Oct:** the V04 parts committed in the CAD-new library.
- **17 Oct:** rev A built from the edits and the new list (section 5.9); committed on 19 Oct.
- **21 Oct:** traced in the FRAME next to critical and Köhler illumination (section 4); the design note
  updated and committed on 22 Oct.
- **29 Oct:** the rev A parts committed in the CAD-new library.
- **6 Nov:** the scripts moved into their own folder `three_led_combiner/` in openuc2-frame-opm.
- A short public [status page](../multicolour-led/README.md) shows the rev A render, the ray figure and
  a photo of a printed cube.

## 10. Sources

In the openuc2-frame-opm repository:

- `three_led_combiner/README.md` and `three_led_combiner/docs/fluo_trileds.md` (design note, rev A,
  updated 21 Oct);
- `three_led_combiner/fluo_trileds.py` (parameters, ray trace, focus search, apertures, checks,
  assembly layout) and its output `three_led_combiner/docs/fluo_trileds.json`;
- `three_led_combiner/build_fluo_trileds.py` (Inventor build) and the build reports
  `three_led_combiner/INVENTOR/ASS - 9409 - CUBLED3+DICSPL16X24+LENF35 - V04 - build.json` and
  `three_led_combiner/INVENTOR/ASS - 9409 - CUBLED3+DICSPL24X35+LENF35 - V04 - A - build.json`;
- `three_led_combiner/check_fluo_trileds.py`, `three_led_combiner/docs/fluo_trileds_na_measured.json`
  and `three_led_combiner/docs/fluo_trileds_section.png` (cropped here into two figures);
- the V04 design note in commit d23ee7d (`docs/fluo_trileds.md` at that time);
- `fluorescence_opm/fluo_compare.py`, `fluorescence_opm/make_fluo_illumination_notebook.py`,
  `fluorescence_opm/fluo_illumination.ipynb`, `fluorescence_opm/docs/fluo_compare_results.json` and
  `fluorescence_opm/docs/fluo_compare_combiner_fill.png` (FRAME trace, section 4);
- `fluorescence_opm/docs/fluo_diy_leds.md` (why single LEDs and the eduWOSM comparison).

In the openUC2-CAD-new library: `workspace/ASS/ASS - 9409 - ...` and `workspace/PRT/PRT - 9410 ...`
to `PRT - 9414 ...` (ipt, stp, stl).

The plan view with the die distances was drawn for this page from `fluo_trileds.trace` and the
measured apertures. The 45° plate numbers in section 2.1 (0.34 and 0.60 mm per mm, 0.40 mm sideways)
come from a separate trace of a single N-BK7 plate made for this page. The rev A render comes from
the status page.
