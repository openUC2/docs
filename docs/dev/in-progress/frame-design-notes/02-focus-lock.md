---
title: Focus-lock slide-in (triangulation)
sidebar_label: Focus lock
sidebar_position: 2
draft: true
---

# Focus-lock slide-in for the FRAME

:::note Status (draft, not for publication yet)
Design notes from October 2026. The optics were modelled first, then three CAD rounds followed (10 and 11 October). A 3D beam-path model was added on 13 October. The module exists as native, parametric Inventor parts: `PRT - 1067 - FOCLCKBAS` (body) and `PRT - 1068 - FOCLCKLID` (lid), in the assemblies `FRAME - 6212 - Focus lock slide-in` and `FRAME - 6213 - Focus lock in cubes`. All part numbers are provisional, and nothing has been printed or tested yet.

The body file was edited again on 16 October, after the round-3 build. Its volume went from 92.0 to 87.0 cm³ with the same outer box. The figures on this page come from the 11 October export; re-export before relying on details. The user-facing description of the current focus lock is on the [focus-lock add-on page](../../../usage/pro/frame/addons/focus-lock/README.md).
:::

## In one picture

![Focus lock animation: drift, then lock on](./img/02-focus-lock/fl_animation.gif)

*Animation (schematic, z movement exaggerated): an infrared laser enters the objective off-centre and is reflected by
the coverslip. The reflection comes back on the other side and is sent by the dichroic and a small lens onto the focus
camera. Visible image light passes the dichroic on to the main camera. In the first half the stand drifts: the sample
leaves the focal plane, the returning beam tilts and the spot walks across the focus camera. In the second half the lock
is on. The Pi Zero measures the spot, and ImSwitch moves the Z stage until the spot sits at its set point again, so the
sample stays in focus while the drift goes on.*

## 1. What it does and what we asked for

A focus lock keeps the sample in focus while the stage drifts (temperature, long time-lapses), and it brings the
sample back into focus after an XY move. Our version works by **triangulation**:
1. A collimated infrared beam (850 nm, from a fibre) enters the objective's back focal plane off-axis.
2. The coverslip reflects a little of it.
3. The reflection returns through the objective on the other side of the axis.
4. A small lens images it onto a camera, where the spot moves sideways when the sample moves in z.

We chose triangulation over the astigmatism method because its image processing (find one peak) proved more robust.

The existing module (`M274_AC_1000 ... HIKCamera`) works, but it is long, it uses an industrial USB3 camera, and its
partially transmitting mirror sits on a kinematic mount. Its 16 mm bore also cuts the 4x objective's beam. The ask (10 October) was:
- review that module, simulate it (Optiland), and derive a compact beam path;
- build a clean version as a **flat slide-in, at most 30 mm thick**, for the slot between the FRAME's intermediate plate and
  stage base plate;
- give it a proper lock, preferably centred from below, and a larger hole for the infinity space;
- use a **Raspberry Pi Zero 2 W with a Pi camera** that computes the focus signal and talks over USB;
- analyse the whole stack (optics, mechanics, electronics, software) for robustness.

Answers given during the work (10 October):
- the 25.2 × 35.6 × 1.05 mm shortpass dichroic is the "larger filter";
- objectives 4x, 10x and 20x for now;
- keep the existing fibre collimator (beam about 1.5 mm);
- the hole in the stage base plate above becomes a parameter (23 mm planned);
- lock from below;
- the Pi Zero sits inside the module with the USB cable led out;
- Pi camera v2 NoIR;
- keep a variant that sits in three cubes for debugging, with the infinity path centred on the cube axis.

## 2. How triangulation measures focus

![Triangulation principle, unfolded](./img/02-focus-lock/fl_principle.png)

*Figure: the focus lock unfolded (thin lenses; the dichroic fold and the reflection at the sample are drawn straight).
Top: moving the sample tilts the returning beam, and the tube lens turns that tilt into a spot shift. Bottom: a laser that
enters slightly tilted moves the spot in exactly the same way, so the lock cannot tell it from defocus.*

The laser enters the infinity space **parallel to the axis at a height h** (in the back focal plane). The objective
focuses it onto the axis at the focal plane, at an angle $\theta$ with $\tan\theta = h / f_{obj}$.
- **Sample in focus:** the coverslip acts as a mirror in the focal plane (a "cat's eye"). The beam returns parallel to the axis at $-h$.
- **Sample moved by $dz$:** the reflection point moves off the axis by $2\,dz\tan\theta$ in the focal plane, so the returning beam leaves the objective tilted by

$$
\alpha = \frac{2\,h\,dz}{f_{obj}^2}.
$$

The small lens in front of the camera (here called the tube lens, $f_{tl}$) converts that angle into a position:

$$
\Delta = f_{tl}\,\alpha = S\,dz, \qquad S = \frac{2\,h\,f_{tl}}{f_{obj}^2} = 2\,M\sin\theta \quad (M = f_{tl}/f_{obj}).
$$

Consequences that shaped the whole design:
- **Laser in and return out are 2h apart in the infinity space.** If $h$ is set across the fold plane, the laser can be
  injected by a tiny mirror beside the return beam, so the module needs **no beam splitter**. The old module's
  partially transmitting plate, with its kinematic mount, its 75 % light loss in the double pass and the ghost beam from
  its uncoated back face, is not needed any more.
- **S grows with the square of the magnification** (through $f_{obj}^2$): the lock is coarse at 4x and fine at 20x.
- **The two faces of the coverslip give two spots.** The top-face reflection sits $t/n$ (0.17 mm / 1.51 = 112 µm of z)
  behind the bottom face. On the sensor the two spots are $S\,t/n$ apart.
- **A tilt of the incoming laser by $\beta$ moves the spot by $f_{tl}\,\beta$** whatever the objective (figure, bottom).
  The lock reads this as a defocus of $f_{obj}^2\,\beta / (2h)$. This is the most important error source (section 4).

## 3. The numbers

As built: $h$ = 4.25 mm, a plano-convex f25 lens (LA1560-B type, f 25.3 mm at 850 nm, back focal distance 21.9 mm), Pi
camera v2 NoIR (IMX219, 1.12 µm pixels, 3.68 × 2.76 mm sensor; the 3.68 mm side runs along the spot motion). The values below are
from the thin-lens formula above (model). The 3D path model of the folded module (section 9) gives the same 2.151 mm/mm
at 20x.

| objective (Nikon, f = 200 / M) | $\theta$ | $h$ / pupil radius | S (mm/mm) | z per pixel | capture range (±1.84 mm on the sensor) | two coverslip spots on the sensor | z error per mrad of laser tilt |
|---|---|---|---|---|---|---|---|
| 4x / 0.20 (f 50) | 4.9° | 0.43 | 0.086 | 13 µm | ±21 mm (not the limit) | 9.6 µm = 9 px, **unresolved** (spot about 26 px wide) | 290 µm |
| 10x / 0.30 (f 20) | 12.0° | 0.71 | 0.54 | 2.1 µm | ±3.4 mm | 60 µm = 54 px | 47 µm |
| 20x / 0.75 (f 10) | 23.0° | 0.57 | 2.15 | 0.52 µm | ±0.86 mm | 240 µm = 215 px | 12 µm |

- **Resolution.** A peak fit to 0.1 px gives about 1.3 / 0.2 / 0.05 µm of z at 4x / 10x / 20x. The Pi camera behind f25 has
  the same z per pixel as the industrial camera (2.4 µm pixels) behind f50, at a fraction of the size.
- **Faster modes.** 2 × 2 binning (1640 × 1232 at 41 fps) halves the resolution and keeps the full width. A 640 × 480
  sensor mode at about 90 fps reads a 1.43 mm wide field, which is still ±0.33 mm of z at 20x.
- **Spot.** The Airy radius is $1.22\,\lambda f_{tl}/D$ = 17 µm for the 1.5 mm beam. The plano-convex lens adds spherical
  aberration when the beam passes it off its axis. That is why it sits centred on the return beam in the module.
- **What the unfolded Optiland model says.** It uses a paraxial objective, a real f25 plano-convex lens centred on the
  objective's axis, and the coverslip as reflector. In it the return beam passes the lens 4.25 mm off its axis, so the
  short lens's spherical aberration lowers S by 15-25 % at 10x and 20x (0.43 and 1.63 instead of 0.54 and 2.15) and
  blurs the spot (rms 46 µm). With an f50 lens the trace agrees with the formula within 3 %. In the module the lens sits
  on the return beam, so the thin-lens numbers apply. In any case the lock is **calibrated** with a z sweep (as described
  on the add-on page), so the exact S is measured on each unit.
- **Linearity.** In the Optiland model the response deviates from a straight line by 0.1 µm at 4x (over ±1 mm) and by up
  to 4 µm at 20x (over ±0.1 mm), the latter caused by the off-axis f25 lens (1.2 µm with f50). A calibrated straight line, or a
  low-order polynomial for large ranges, handles it.

![Sensitivity from the Optiland model](./img/02-focus-lock/fl_sensitivity_h425.png)

*Figure: Optiland model at h = 4.25 mm. Left: spot position against sample defocus for five objectives (slope = S).
Middle: S per objective. The traced f25 line falls below the formula because the lens is used off-axis in this unfolded
model. Right: how much apparent z one milliradian of laser tilt produces. It falls with the square of the focal length.*

## 4. What moves the spot without the sample moving

Ranked by size, from the model:

1. **Laser pointing** (the big one). A tilt $\beta$ of the beam entering the pupil reads as
   $f_{obj}^2\,\beta / (2h)$: 12 µm per mrad at 20x, 290 µm per mrad at 4x (h 4.25). 10 µrad of drift, which is typical for a
   kinematic mount over a few kelvin, means 0.12 µm at 20x and 3 µm at 4x. The design follows from this:
   - a short, stiff laser path in one printed body;
   - **no kinematic mount** in that path;
   - $h$ as large as the smallest pupil allows.
2. **Drift of the laser offset h** changes S (the calibration), not the zero point.
3. **Sample tilt.** The beam walks in the pupil by $2\beta f_{obj}$ (0.35 mm per degree at 20x), but the spot moves only
   16-25 µm per degree at focus. That is about 1 µm of z per mrad of tilt, 14x less than laser pointing.
4. **Which surface reflects.**
   - Air/glass reflects 4.3 %, glass/water 0.4 %, oil/glass almost nothing.
   - With water above the coverslip, the bottom-face spot is ten times stronger than the top-face spot.
   - With oil immersion the bottom face disappears.
   - The software must therefore not simply take "the left of the two strongest peaks" (section 10).
5. **Defocus of the return beam in the pupil**: negligible inside the ranges above. Only a 40x/0.75 would clip (its pupil is
   small; there h must stay ≤ 2.8 mm).

The printed body's tolerances matter less than one would think:
- ±0.2 mm on h (SLA) is ±5 % on S, and nothing on the zero point.
- A printed bore that points ±0.5° off moves the spot ±0.2 mm on the sensor, which the region of interest absorbs.

## 5. The module we started from

Measured in the CAD of the existing module, as placed in the FRAME:

| part | where | remark |
|---|---|---|
| two base halves | 29.7 mm thick, 165 mm long | fits the 30 mm slot with 0.3 mm to spare |
| dichroic 30 × 30 × 1 mm (800 nm) | on the axis at 45° | 21 mm clear aperture across the beam |
| bore through the bases | D16 | **the real limit**: the 4x pupil is D20 and the imaging beam at the module is D22-23 |
| beam splitter plate 40 × 30 × 1 mm on an SM05 kinematic mount | beside the axis | the thickest, heaviest part; 75 % loss in the double pass; ghost beam about 0.9 mm beside the laser from its uncoated back face |
| fibre collimator D12 × 23 mm | sticks out of the slab sideways | |
| cylindrical lens f100, tilted 3.3° | left over from the astigmatism version | only smears the spot |
| plano-convex f48 lens | | |
| industrial camera (IMX178) | sensor about 125 mm from the axis | in the CAD the sensor sits 38.5 mm behind the lens, the focus is at 47.5 mm: probably not as built |

So the path works, but three things hold it back:
- the D16 bore cuts the 4x beam;
- the kinematic splitter mount is bulky, and it couples the laser offset to the spot position;
- the length (156 mm) comes from the f50 lens plus a C-mount camera.

## 6. Where it goes in the FRAME

![The FRAME along the optical axis](./img/01-frame-reference/frame_axis_stack.png)

*Figure: the FRAME (FR110 CAD) along the optical axis. The focus lock slides into the 30 mm slot between the intermediate
plate FRAME-0102 and the stage base plate FRAME-0201, directly under the objective changer. Red marks show openings
smaller than the 4x imaging beam. More in [FRAME reference](./01-frame-reference.md).*

- **The slot** is exactly 30.0 mm: z 135 (top of FRAME-0102, 6 mm, D20 axis hole) to z 165 (underside of FRAME-0201).
  The objective shoulder is at z 190, nose up.
- The module enters **from the -x side** over the insertion plate. The corner columns start at |y| ≥ 118 mm, so a module up
  to about 100 mm wide can be as long as needed. The guide mount FRAME-0222 occupies the slot at y below -28, |x| below 15.
- **Aperture.** The 4x pupil is D20 at the shoulder. The imaging beam at the module, 40-55 mm lower, is D22-23 with the
  IMX178 field (D24 with a 13 mm sensor). A 45° plate of clear length L takes L·cos 45° of height, so in a 30 mm slab
  the largest clear aperture is about 26 mm. The 25.2 × 35.6 × 1.05 mm shortpass dichroic (a DMSP805-size plate:
  transmits below 750 nm, reflects 850 nm) gives 25.2 × 25.2 mm and stands 25.2 mm tall. Anything bigger would need a
  shallower angle and a second fold.
- **Consequences for the FRAME:**
  - FRAME-0102's axis hole grows from D20 to D30 (the reworked copy is `FRAME - 0102 - Intermediate plate - FL rew`);
  - FRAME-0201's hole above must also open up (23 mm planned; a parameter in the layout, not yet modelled);
  - the objective changer's D14 holes limit the 4x more than anything in the module does.

## 7. The compact path (round 1)

![Round 1 concept](./img/02-focus-lock/fl_layout_round1.png)

*Figure: the first compact path (10 October, concept). Top view: the laser enters at y = +3.5 over a 5 mm fold mirror, the
return leaves at y = -3.5 through an IR longpass and the f25 lens to the Pi camera, and the Pi Zero lies flat in the tail.
Side view: the module in the slot, with the hollow-screw lock proposed at the time (dropped later, see section 8.4).*

Everything lies in one plane at mid-height of the slot, and $h$ is realised **across** the fold plane:
- the laser goes in at y = +h and the return comes out at y = -h, both in the beam plane;
- a small fold mirror sits in the laser line and nothing sits in the return line;
- the return line holds an IR longpass (blocks room light and fluorescence), the f25 lens and the sensor at its back focus;
- the length to the sensor drops from about 125 mm to about 50 mm;
- the Pi Zero lies flat behind the camera, and the whole module is about 160 mm long.

Rounds 2 and 3 turned this into a part. Section 11 lists what changed and why.

## 8. The module as built (round 3)

![The module, closed and see-through](./img/02-focus-lock/fl_module_views.png)

*Figure: rendering of the module STEP of 11 October. Left: closed. Right: body see-through, lid hidden. From the right:
dichroic (blue) in the D26 bore; IR longpass (orange) and f25 lens; collimator (dark) with the mirror strip (violet) in the
side block; Pi camera standing landscape; Pi Zero 2 W in the tail. The camera model's straight ribbon cable is not drawn.*

![Sections through the module](./img/02-focus-lock/fl_sections_round3.png)

*Figure: sections through the module STEP with the beam lines (red). Top left: the beam plane (laser in at y = +4.25,
return at y = -4.25). Bottom left: along the return beam (cradles, camera slot, Pi bay). Right: the collimator block and
the dichroic in its slot, with the rim under the body.*

### 8.1 Frames and outline

**Module frame:** origin on the FRAME axis at the beam plane, z up, x along the arm (the open end at -x), y across.
Seated in the FRAME, the beam plane is at **FRAME z 149.1**.

- Body: x -146 … +22, y ±16.8 (**33.6 mm wide**), z -14.1 … +14.7 (28.8 mm). A side block runs to y +41.5 for the
  collimator.
- The width comes from the cube variant. A row of V4 cubes is a 34 × 34 mm tunnel between the corner posts (their inner
  faces are at ±17 mm), so the module must stay below 34 mm.
- Under the body there is a **rim D29.7 × 0.8 mm** (0.4 mm chamfer).
- Body plus rim is 29.6 mm in the 30 mm slot, and the top stays 1.2 mm under FRAME-0201.

### 8.2 Where the optics sit and how each is held

Every optic sits in a closed seat. Nothing hangs in a bore, and nothing needs adjusting.

| element | position (module frame) | how it is held |
|---|---|---|
| dichroic 35.6 × 25.2 × 1.05 mm, shortpass | centred on the axis, 45° about y, coating towards -x/+z, in a D26 bore | dropped in from the top along its own 45° plane, resting on the slot's lower end; the slot runs out of the top face at x 13-15.6; the stage base plate (1.2 mm above) keeps it in, on the bench the cube lid does |
| fibre collimator (D12 × 23 mm, FC) | along -y at x -43.5, output face y 14, FC stub to y 37.2 | bore in a 20 × 25 mm full-height side block (x -53.5 … -33.5, to y 41.5); the fibre leaves at the block end |
| fold mirror M2, 21 × 5 × 1 mm first-surface strip | at x -43.5, y +4.25, 45° in plan | slid in from the +y face at 45° onto an end stop 1.2 mm beyond the beam; about 1.5 mm stays out to pull it |
| laser line | along +x at y +4.25 | closed D2.6 bores collimator → M2 → dichroic |
| return line | along -x at y -4.25 | a 13 × 6 mm channel to the lens (the beam walks along y with defocus), then 9 × 6 mm to the sensor |
| IR longpass D12.7 × 1.5 mm | x -20 … -21.5 | half-cylinder cradle, dropped in from the top, held down by a lid finger |
| f25 plano-convex lens D12.7 | vertex x -24, flat face x -29.1, convex towards the dichroic, centred on the return line | cradle with lips, lid finger |
| Pi camera v2 NoIR, lens unscrewed, **landscape** | sensor plane x -51.0 (flat face minus back focal distance 21.9), board front x -52.2; board y -16.75 … +8.25, z -9.45 … +14.55 | dropped into a slot from the top, screwed to the front wall through its 4 holes (M2 pilots); the board edge shows in a window of the -y wall, the top edge goes through a slot in the lid |
| ribbon cable | from the connector at the board's bottom edge | folds in a cable chamber (x -69.75 … -53.4) on its way to the Pi |
| Pi Zero 2 W | flat in the bay x -136.75 … -69.75, underside z -3 on four pads | M2.5 pilots; components face up into the space under the lid (vent slots); SD card looks out of the end wall, the USB plugs out of a window in the -y wall (x -98 … -76), mini-HDMI window for debugging |
| lid PRT-1068 | from x -16.5 to the end wall, 4 mm | 4 × M3 × 8 into heat-set inserts; fingers hold the filter and the lens; slot for the camera's top edge; vents over the Pi |

Why the laser offset is 4.25 mm and the collimator sits at x -43.5:
- **The mirror moved out of the bore.** In round 2 the fold mirror sat 10.6 mm from the axis, inside the D26 imaging bore.
  Nothing could hold it there, and it would have clipped the 4x imaging beam. It has to sit at r ≥ 13.5 mm.
- **The collimator moved down the arm.** In the cube variant it cannot sit in the first cube, whose corner posts are at
  |x| ≥ 17 mm. So mirror and collimator went into the second cube's +y opening (x -43.5), as in the original module.
- **h followed from that.** The laser now runs past the return lens (D12.7), which needs 2h ≥ 8.5 mm. That gives
  h = 4.25 mm, and S rises by 21 % compared with round 1's 3.5 mm.

**Camera turned to landscape** (round 3, on request):
- The board's 25 mm side, and with it the sensor's 3.68 mm side, now lies along y, the direction in which the spot moves.
- That gives 33 % more capture range, and the spot travels along the sensor rows, so a narrow band of rows can be read fast.
- The resolution per pixel does not change.
- The board then no longer fits inside the 28.8 mm body height with its connector at the side. The connector moved to the
  bottom edge, and the ribbon cable folds in the chamber.

### 8.3 Electronics inside the module

The Pi Zero 2 W dissipates 1-2 W. It sits at the far end of the module, away from the laser path, with vent slots in the
lid. One USB cable (power and data) leaves through the -y wall and runs along the module's side to the frame edge.

### 8.4 Locking and centring

![Why not a hollow screw - and the rim](./img/02-focus-lock/fl_lock_sketch.png)

*Figure: left and middle: a thread ring around the bore, as a hollow screw from below would need, has to sit exactly where
the dichroic's lower end is (1.3 mm above the underside). A ring there cuts the plate over 90° of its circumference.
Right: the rim sits below the body, so the dichroic is not in its way. It drops into the enlarged plate hole and centres
the module, and four M3 screws from below set the rotation and clamp it.*

The first idea was a **hollow screw from below**:
- shank D34 in the plate hole, bore D26, M30 × 1 thread into the module's underside, flange D44;
- it would centre the module through its thread and pull it onto the plate;
- it was dropped because the dichroic's lower corners sweep through r 13 … 17.7 mm just above the underside, exactly where
  any ring around the bore would be, threaded or bayonet;
- Inventor found the overlap on the first build;
- in addition, the flange would have needed 2.5 mm under the plate, where the OPM module's plate sits (z 128).

Round 2 used **two M4 studs** screwed into the plate's existing taps at (±7.5, 44). They ran into a U-slot in the module's
foot, set y and rotation as the module was pushed in, and the slot's end was the x stop. They were dropped because those
taps hold FRAME-0103, the OPM latch block underneath.

Round 3, as built:
- the **rim** rides over the plate while the module slides in (its chamfer lifts it over edges);
- when the module arrives, the rim drops into FRAME-0102's axis hole, enlarged from D20 to **D30**, and centres the module;
- the only other plate holes it passes on the way are a D6 at x -145 and the D8 plunger seat at x -109;
- **four M3 × 12 from below** at (17.5, ±9.5) and (-33, ±12) go through D3.4 holes in the plate, with D6.5 × 3.5 mm
  counterbores in its underside, into heat-set inserts in the body;
- the screws set the rotation and clamp the module;
- they are reached from the OPM bay, so the OPM module has to be out to fasten them.

### 8.5 The cube variant (bench)

`FRAME - 6213 - Focus lock in cubes` places the same module in three V4 cubes (ASS-2000) at x 0, -50 and -100:
- the 33.6 mm slab runs through the cubes' 34 mm tunnel;
- the dichroic sits on the first cube's axis, so the infinity path is centred on the cube's optical axis;
- the collimator block leaves the second cube through its +y opening;
- with a cube-mounted objective above cube 1, the whole path can be aligned and debugged on the bench.

## 9. The beam path in 3D

![3D beam path, 20x](./img/02-focus-lock/fl_raypath3d_20x.png)

*Figure: the folded path traced in the module frame for the 20x/0.75 objective. Left: whole path up to the sample.
Middle: inside the module (red laser, blue return for the sample at focus and ±0.1 mm). Right: the spot on the
3.68 × 2.76 mm sensor for the three sample positions. The beam was also exported as STEP solids for the CAD
(`FRAME - 6212 - Focus lock beam path - 20x dz…`).*

The folded model (paraxial objective and lenses, real mirror geometry) confirms the layout:
- **all aperture margins exceed 0.2 mm**;
- **S along y is 2.151 mm/mm** at 20x, equal to the formula.

It also shows one small detail worth fixing:
- **The dichroic's coated face is not on the axis.** The plate is centred on the axis, so its coated face sits half a
  thickness to the side: 0.525 mm · √2 = **0.74 mm** along x.
- The laser therefore reaches the pupil at (x, y) = (-0.74, +4.25) instead of (0, +4.25).
- The return line leaves the dichroic at z +1.5, while the lens axis is at -0.15.
- The spot then moves partly along z on the sensor, 0.38 mm per mm against 2.15 along y: a slope of 0.18.
- This is harmless, because the camera reads a band of rows and the calibration absorbs it.
- It disappears if the dichroic slot is shifted by 0.74 mm so that the coated face passes through the axis, or if the
  laser line and the return channel are raised to match.

## 10. Electronics and software

- **Camera.**
  - Pi camera v2 NoIR (IMX219). Quantum efficiency is about 10 % at 850 nm. The Bayer filters are transparent there, so the
    luma plane is a monochrome image.
  - It needs the NoIR variant (the normal v2 has an IR-cut filter) and the lens unscrewed.
  - The Pi Zero takes the 22-pin mini cable. A 15-to-22-pin "Zero" cable folded twice needs about 60 mm.
- **Modes.**
  - 1640 × 1232 binned at 41 fps (full width), or 640 × 480 at about 90 fps.
  - Cropping the ISP output (`ScalerCrop`) does not raise the frame rate, which comes from the sensor mode. The backend
    should switch to the small mode once the spots are known.
- **Compute and link.**
  - Peak finding takes about 0.8 ms per frame on the Pi Zero 2 W, and the result is a few kB/s.
  - USB with the Pi as a network gadget (CDC-ECM), plus HTTP/WebSocket, is the right transport: one cable, no driver,
    and the debug image on the same link. Latency to ImSwitch is 2-5 ms.
  - A webcam (UVC) mode would add the most fragile part of the stack for a stream nobody consumes.
  - CAN comes later, when the control loop moves to the motor board.
  - The loop bandwidth is set by the stage, not by the sensor.
- **Peak tracking.**
  - The current code (ImSwitch's peak metric and the Pi port) takes the two strongest peaks and reports the left one.
  - With oil, or a sample that reflects only one face, the second spot comes and goes, and the value then jumps by the
    separation (about 240 µm on the sensor at 20x).
  - Safer: track the peak nearest to the last position, fall back to the strongest, and use the known separation
    ($S\,t/n$) as a health check.
  - The minimum peak distance must scale with the objective, because it is constant in z (112 µm), not in pixels.
- **Imaging path.** The shortpass dichroic leaks a few percent of 850 nm towards the main camera, which is enough for a
  visible spot on long exposures. An IR-blocking filter belongs in the imaging path.
- **Laser safety.** 850 nm is invisible. Keep the power at the sample ≤ 1 mW, which is class 1 after the objective at
  these NAs. A 1.5 mm beam at 4 % reflection still gives thousands of counts in 1 ms.

## 11. How the design changed

| round | date | what | why |
|---|---|---|---|
| review | 10 Oct | measured the old module; Optiland study (S, spot, two spots, capture range, pointing, tilt) | find the limits before drawing |
| 1 | 10 Oct | compact concept: laser and return at y = ±3.5 across the fold plane, no beam splitter, 5 mm fold mirror at x -15, sensor's long side along the spot motion, hollow screw from below | removes the bulky kinematic splitter and halves the length |
| 2 | 10-11 Oct | first parts: two halves split at the beam plane (provisional `FOCLCKBASLOW` / `FOCLCKBASUPP`), 33.6 mm wide for the cube tunnel, camera board portrait (its long side would have reached 0.2 mm under the slab top), M4 studs into the plate taps, 3 × M3 from below, D26 plate hole | first buildable version; frame check clean |
| 3 | 11 Oct | one body + lid; mirror as a side-loaded strip; collimator moved to x -43.5 (second cube); h 4.25; rim D29.7 into a D30 plate hole + 4 × M3 from below; camera landscape with a cable chamber; closed laser bores | review: the mirror hung in the bore, the laser hole was open, the side needed more material, the studs used the latch-block taps, more pixels along the motion |
| path | 13 Oct | folded 3D path model and beam STEP | check margins in the real geometry; found the 0.74 mm coated-face offset |
| edit | 16 Oct | body file changed after round 3 (volume 92.0 → 87.0 cm³, same outer box) | not documented here; re-export and compare before printing |

## 12. Checks that were run

- **Design checks (Python, before Inventor):**
  - the M2 slot clears the bore;
  - the camera board stays in the body;
  - lid screws stay inside the pocket wall (|y| ≤ 11.8 mm);
  - the M2 slot clears the cable chamber (chamber edge at y 10.5);
  - all were positional: computed between the features that can actually meet.
- **Inventor interference, module:** none except the camera model's ribbon cable, which the vendor model draws straight down through
  the floor. It was classified as an artefact by its position (17.5 mm³, entirely below the board).
- **Inventor interference, cubes:** the same cable against cube 2 (57 mm³, below the body), nothing else.
- **Against the FRAME parts:** no contact seated (beam plane z 149.1), nor at five positions on the way out (-10 … -150 mm),
  riding on the rim.
- **On the exported STEP (CadQuery point sampling):** the laser line, the return line and a D24 imaging cylinder through
  the bore and the rim are clear of body and lid, and the rim is solid all round.

## 13. Open points

1. The sensor plane's distance from the camera board with the lens removed is assumed to be 1.2 mm (`cam_sensor_off`). Measure it.
2. The dichroic and the mirror strip have no clamp yet (gravity and friction; glue for the first test).
3. The collimator's pointing is fixed by its bore; there are no trim screws. Two M2 trim screws on the sleeve (±1°) are the fallback if
   the bore is off.
4. The 0.74 mm coated-face offset (section 9): shift the dichroic slot or accept it.
5. FRAME-0201's axis hole above the module (23 mm planned) is not yet in the model or the frame check.
6. The body file changed on 16 October: review the change, re-export STEP/STL, rerun the checks.
7. The ribbon-cable length and fold, and which Pi Zero cable to use.
8. The four bottom screws need the OPM module out; decide whether that is acceptable or a side clamp is wanted.
9. Laser power and class at the sample; the IR blocking filter in the imaging path.

## Sources

- `openuc2-frame-opm/focus_lock/`:
  - `focuslock_optics.py` (Optiland and 3D path);
  - `focuslock_layout.py` (round 1 drawing);
  - `focuslock_module.py` (parameters, layout rows, design checks);
  - `build_focuslock.py` (Inventor build);
  - `check_focuslock.py` (STEP checks and sections);
  - `focuslock_lock_sketch.py`;
  - `docs/focuslock.md` (the original design note).
- `openuc2-frame-opm/focus_lock/INVENTOR/`: `FRAME - 6212 - Focus lock slide-in` (module, build report, FRAME context),
  `FRAME - 6213 - Focus lock in cubes`, `PRT - 1067 - FOCLCKBAS`, `PRT - 1068 - FOCLCKLID`, the BUY placeholders, the
  reworked `FRAME - 0102 - Intermediate plate - FL rew`.
- `openuc2-frame-opm/INVENTOR/focuslock/`: the original module (`M274_AC_1000 …`).
- Software: `openuc2-pi-focussensor` (the Pi Zero sensor), ImSwitch `FocusLockController`.
