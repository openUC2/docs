---
title: LED fluorescence illumination for the FRAME OPM
sidebar_label: LED fluorescence
sidebar_position: 3
draft: true
---

:::note[Status on 13 Oct 2026]
Work in progress, not reviewed. This page collects what a design discussion between 5 and 13 Oct 2026
found about LED-based fluorescence excitation in the FRAME's optics module (the exchangeable cube
module with the part prefix OPM that slides into the FRAME's base; here "OPM" is that module, not
oblique-plane microscopy).

- **Built in CAD** (Inventor, in openUC2-CAD-new, provisional part numbers): the two-colour module
  `OPM - 9005 - Fluorescence 2xLED FRAME` with five new cube assemblies, two printed parts (lens holder
  and retainer, as ipt/stp/stl) and placeholders for the filters. It was checked for interference
  inside the FRAME. The sources report no print and no measurement.
- **Analysis only, no CAD**: the "best setup" design study (LEDs, tube lenses, cameras, SNR), a
  multiband LED engine with a liquid light guide, and DIY options for three or four colours.
- **One correction after the build** (8 Oct): the LED die should sit 7.5 mm in front of the condenser,
  not 8.5 mm as built. The holder has not been reprinted (section 3).
- All light numbers are ray traces with a uniform 1 mm Lambertian die and an ideal thin-lens objective.
  Ratios between arrangements are more reliable than absolute values.
:::

## 1. The question

On 7 Oct 2026 we were asked to "check our design for the optical module when it comes to LED based
fluorescence". The existing module is simple: a Cree-type star power LED, an aspheric condenser
(Thorlabs ACL25416U-A, believed to be f = 40 mm), a "tube lens", the dichroic mirror and the objective.
The parts come from the fluorescence box kit `KIT FLUOBOXLEDBLUE`. The ask had several parts:

- Can the existing parts be arranged better, based on an Optiland simulation?
- Today there is one layer with one LED. How do we extend it to several colours with a simple dichroic
  between them? Is it advisable to put both LEDs in one cube?
- For brightfield the beam is folded in the lower layer by two mirrors towards the camera. Reuse the
  CAD-new modules, rearrange them, and build the whole module as an assembly, with the brightfield
  module `OPM - 0003` as the reference.
- Do we need apertures for proper Köhler illumination?

The same day came a correction that changed the optics: the objective "is actually much higher than in
your drawings. It's in the FRAME body on a linear slide". The objective sits on the FRAME's objective
changer, about 98 mm above the dichroic, not in the module.

Three follow-up questions were analysis only:

- 7 Oct evening: what is the best optical setup under the constraints of the cubes and the objective
  position? Free choice of LEDs, lenses and distances. Use the ToupTek camera instead of the HIK for a
  high SNR. No CAD, an improved optical sketch and a first quantitative result. Low cost and compact,
  "Etaluma-like".
- 8 Oct: what if we had a multiband LED light engine with a liquid light guide with a 4 mm core?
- 8 Oct: are there better DIY alternatives, for example an eduWOSM-style block with several LEDs and
  dichroics, or X-cubes from projectors, with three or even four LEDs? (The ask already noted that four
  dies on one LED package is not smart because of the angular offset.)

## 2. How the light gets to the sample

### The path, unfolded

In the built module the excitation light runs like this (distances along the beam, CAD):

```text
LED die --8.5 mm (7.5 recommended)--> ACL25416U-A condenser (14 mm thick, R70 face towards the die)
        --36.2 mm--> combiner cube (LP505 dichroic)
        --50 mm-->   kinematic dichroic cube (z 92, reflects the light upwards)
        --98 mm-->   objective shoulder on the FRAME objective changer (z 190)
        --f_obj-->   sample (z about 250)
```

Along the way the beam passes the module's top plate and three FRAME plates (section 4). The emission
comes back through the objective, passes the dichroic and the emission filter, and is folded in the
lower layer to an f = 180 mm tube lens and the camera.

![Schematic side view of the proposed excitation and detection path, with cube plans](./img/03-led-fluorescence/proposed-path-sketch.png)

*Figure: the excitation path from the design study (7 Oct). Left: side view, unfolded only where it
helps (LED A straight through, LED B via the LP505 combiner, the multiband dichroic sends both up to the
objective on the FRAME changer). The red labels are the proposed wider FRAME openings. Right: the cube
plans of the two layers for two colours, three colours (X-cube) and an external cooled camera. The label
"8.5 mm" predates the 8 Oct correction; use 7.5 mm.*

### Critical illumination: the die is imaged onto the sample

The condenser is the Thorlabs ACL25416U-A, an aspheric lens with f = 16 mm, NA 0.79 and a back focal
length of 7.3 mm on its flat (R70) side (datasheet). The lens shape fitted from the CAD part gives an
effective focal length of 15.8 mm and a focus 7.14-7.16 mm behind the R70 face at every ray height
(model). The f = 40 mm in the question was a mix-up.

With the die in the condenser's focal plane, each point of the die becomes a parallel bundle. A point at
height $x$ on the die leaves at the angle $\theta = x / f_\mathrm{cond}$. The objective is focused on the
sample, so it turns every angle into a position, $x_\mathrm{s} = f_\mathrm{obj}\,\theta$. The die is
therefore imaged onto the sample:

$$
d_\mathrm{sample} = d_\mathrm{die}\,\frac{f_\mathrm{obj}}{f_\mathrm{cond}}
$$

For a 1 mm die and $f_\mathrm{cond} \approx 16$ mm that is 3.1 mm with the Nikon 4x (f 50), 1.25 mm with
a 10x (f 20) and 0.6 mm with a 20x (f 10). The camera sees
$D_\mathrm{sensor} f_\mathrm{obj} / f_\mathrm{tube}$ of the sample: with the HIK MV-CE060 (7.37 × 4.92 mm) and the f = 180 mm tube lens
that is 2.05 × 1.37 mm at 4x. Both sizes scale with $f_\mathrm{obj}$, so one condenser matches every
objective at once: the die image is 1.5 times the long side and 2.3 times the short side of the camera
field for all three objectives.

This is critical illumination through an infinity space:

- **The die is the field stop.** Light only arrives where the die image is, and the die's edges are
  imaged sharply. No extra field stop is needed.
- **The aperture stop is whatever clips the 25 mm wide collimated beam first.** That is the objective
  pupil (20, 12 or 8 mm for 4x, 10x and 20x) or, at 4x, the 14 mm hole in the FRAME just under the
  objective (section 4). The beam is wider than every pupil, so every pupil is filled.
- **The distance to the objective does not change the field.** The field is set by angles only. The
  distance matters only for how far off-axis bundles walk sideways before they reach an aperture: the
  bundle for the corner of the 4x field leaves at about 25 mrad (1.23 mm / 50 mm) and walks about 4.5 mm
  over the 185 mm from the condenser to the pupil (arithmetic from the numbers above). This is why large
  sensors lose excitation light in the corners (section 6).
- **The die's own structure becomes the field pattern.** In the model (a uniform die) the field over
  the sensor has min/max 0.81-0.83 and corners at 94-99 % of the centre. A real die with bond pads and
  current spreading will show more structure; this is flat-field correctable but not modelled.

### Köhler illumination: what the lens cube in the original sketch does

The original sketch had three cubes: LED + condenser, a lens cube (the f = 180 mm lens `ASS - 2068`), and
the dichroic. With the objective 98 mm above the dichroic, this second lens images the die (about
11 times enlarged, an 11 mm image) close to the objective pupil. That is Köhler illumination: every
point of the die now lights the whole field, and the field size is set by the width of the beam at the
lens:

$$
D_\mathrm{field} \approx D_\mathrm{beam}\,\frac{f_\mathrm{obj}}{f_\mathrm{lens}}
$$

The 17-22 mm beam gives a 5-6 mm field at 4x, for a 2 × 1.4 mm camera field. Most of the light lands
outside what the camera sees. Against critical illumination this costs a factor 2.8 at 4x, 2.3 at 10x and
about 1.2 at 20x (model, table in section 3). Proper Köhler would need a field stop in front of the lens
and an aperture stop at the die; it would then work, but it throws away 65-70 % of the light at 4x and
10x.

![Simulated irradiance at the sample for six arrangements with the 4x objective](./img/03-led-fluorescence/irradiance-maps-4x.png)

*Figure: irradiance at the sample, 4x/0.20, 1 mm die, 300 000 rays, through the FRAME openings (model,
corrected run of 8 Oct). Cyan: the HIK camera field. Top left: LED + ACL25416U-A in one cube (critical);
top middle: the same with an ideal asphere; top right and bottom left: the original sketch with an
f = 180 or f = 160 lens cube (Köhler, light spread far beyond the field); bottom middle: the kit
arrangement (almost nothing arrives); bottom right: a plano-convex f = 40 mm collimator (the die image
is smaller than the field, its edge is visible). Each panel has its own colour scale: compare shapes, not
brightness.*

## 3. Etendue: the ceiling and how close we get

### The ceiling

A Lambertian LED die of area $A_\mathrm{die}$ radiates into a hemisphere; its etendue is
$G_\mathrm{LED} = \pi A_\mathrm{die}$. The objective accepts light from the part of the sample the
camera sees, $A_\mathrm{fov}$, and only within its NA: $G_\mathrm{obj} = \pi A_\mathrm{fov}\,\mathrm{NA}^2$.
No arrangement of lenses can put a larger fraction of the LED's light into the camera field than

$$
\eta_\mathrm{max} = \frac{G_\mathrm{obj}}{G_\mathrm{LED}} = \frac{A_\mathrm{fov}\,\mathrm{NA}^2}{A_\mathrm{die}},
\qquad A_\mathrm{fov} = \frac{A_\mathrm{sensor}}{M^2}, \qquad M = \frac{f_\mathrm{tube}}{f_\mathrm{obj}}
$$

With the HIK sensor, the f = 180 mm tube lens and a 1 × 1 mm die (model):

| objective | M | field at the sample | pupil | $\eta_\mathrm{max}$ | through the FRAME (4x limited to NA 0.139) |
|---|---|---|---|---|---|
| Nikon CFI 4x/0.20 (f 50) | 3.6x | 2.05 × 1.37 mm | 20 mm | 11.2 % | 5.4 % |
| 10x/0.30 (f 20) | 9x | 0.82 × 0.55 mm | 12 mm | 4.0 % | 4.0 % |
| 20x/0.40 (f 10) | 18x | 0.41 × 0.27 mm | 8 mm | 1.8 % | 1.8 % |

A design is efficient when it gets close to this ceiling. Every surface only loses on top (an AR-coated
surface about 1 %, the dichroic about 5 %, the excitation filter about 10 %, assumed). A bigger die does
not help: it raises $G_\mathrm{LED}$ and the extra light lands outside the field. What counts is the
radiance $L$ of the source (power per area per solid angle). The irradiance on the sample can never
exceed

$$
E = T\,L\,\pi\,\mathrm{NA}^2, \qquad L = \frac{P}{\pi A_\mathrm{die}}
$$

with $T$ the transmission of the optics. So for a given objective the only levers are the radiance of
the LED and the NA that the FRAME lets through.

### How the arrangements compare

Optiland 0.6.1 Monte-Carlo (`fluo_optics.py`): a Lambertian 1 mm die, the real lens shapes fitted from the
CAD-new purchased parts (ACL25416U-A: vertex radius 8.818 mm, conic -0.935 plus polynomial terms,
thickness 14 mm, R70 back face; ACL2520U: R 10.5 mm, conic -0.56, thickness 12 mm), the dichroics as
45° apertures, the FRAME openings, and the objective as an ideal thin lens at its pupil 98 mm above the
dichroic. The numbers are the fraction of the FRAME-limited ceiling that lands in the camera field within
the NA (model, corrected run of 8 Oct):

| arrangement | 4x/0.20 | 10x/0.30 | 20x/0.40 | field min/max (4x) |
|---|---|---|---|---|
| LED + ACL25416U-A in one cube, die 8.0 mm before the R70 face (critical) | 100 % (5.4 % of the LED light) | at the ceiling | at the ceiling | 0.83 |
| **as built** (holder PRT-9405): die 8.5 mm | 68 % | 87 % | at the ceiling | 0.79 |
| same, ideal asphere (die 8.25 mm) | 98 % | at the ceiling | at the ceiling | 0.85 |
| original sketch: LED + ACL cube, f180 D23 lens cube (ASS-2068), dichroic | 36 % | 48 % | at the ceiling | 0.80 |
| sketch with f160 D40 (ASS-2036) | 32 % | 43 % | 93 % | 0.72 |
| sketch with f100 D40 (ASS-2022) | 17 % | 23 % | 52 % | 0.68 |
| kit FLUOBOXLEDBLUE (LED cube, ACL cube, dichroic cube) | under 0.5 % | under 0.5 % | under 1 % | - |
| green kit cube ASS-2043 (LED + ACL2520U at 5.7 mm) + f100 D40 lens | 7 % | 9 % | 13 % | 0.50 |
| plano-convex f = 40 mm collimator, die at its focus | 42 % | 53 % | 72 % | 0.01 (die edge in the field) |

"At the ceiling" means 100-120 % in the model. Values above 100 % are an artefact of the ideal thin
lens, which does not obey the sine condition (about +20 % at NA 0.4). The comparison between
arrangements is not affected.

What the table says:

- **The kit layout is several hundred to a thousand times below the ceiling.** In the kit the condenser
  sits in its own cube, 47-57 mm from the LED (depending on which way round the lens is mounted). At that
  distance the 25 mm lens collects only about 7 % of the LED's light, and it forms a die image in front of
  the dichroic instead of a parallel beam.
- **LED + ACL25416U-A in one cube reaches the ceiling.** With the die at the condenser's focus (7-8 mm
  from the R70 face) the condenser collects most of the hemisphere (NA 0.79) and the 25 mm parallel beam
  fills every pupil.
- **The lens cube of the sketch turns it into Köhler** and loses a factor 2-3 at 4x and 10x (previous
  section).
- **An f = 40 mm condenser** would give a 1.25 mm die image at 4x, smaller than the 2.05 mm field, and
  about half the light.
- **The green kit cube** has a different asphere (ACL2520U, f 20) only 5.7 mm from the die, far from its
  focus.

![Bar chart of the flux into the camera field for each arrangement and objective](./img/03-led-fluorescence/efficiency-by-arrangement.png)

*Figure: flux into the camera field within the objective NA, in % of the nominal-NA ceiling (not the
FRAME-limited one, so the 4x bars top out near 48 %). "proposed" is the die at 8.0 mm; "+0.5 mm" is the
as-built 8.5 mm; the kit, the green cube, the Köhler variants, the f = 40 mm collimator and the sketch
variants follow (model, corrected run of 8 Oct).*

### The die distance, and a bug found on 8 Oct

The first runs (7 Oct) placed the optimum at 9.0 mm and showed the CAD lens with about 2.5 mm of focal
shift between the centre and the edge. We took that as a simplified asphere in the CAD and built the
holder for 8.5 mm, between the "CAD shape" optimum (9.0) and the ideal asphere (8.25), at 93 % of the
ceiling.

On 8 Oct this turned out to be a bug in our script: the fitted profile stores the polynomial terms for
$r^4, r^6, \ldots$, and the script passed them to Optiland's even-asphere list, which starts at $r^2$.
That modelled a near-paraboloid. With the terms in the right place the CAD asphere is almost ideal: a
parallel beam focuses 7.14-7.16 mm behind the R70 face at every ray height, and the best point-source
distance is 7.1 mm (model).

The corrected scan at 4x through the FRAME (model, relative to the plateau):

| die → R70 face | 6.5 mm | 7.0 mm | 7.5 mm | 8.0 mm | 8.25 mm | 8.5 mm (as built) | 9.0 mm | 9.5 mm |
|---|---|---|---|---|---|---|---|---|
| light in the 4x field | 83 % | 97 % | 100 % | 100 % | 86 % | 68 % | 42 % | 27 % |

There is a plateau from 7.0 to 8.0 mm and a steep drop beyond it. A paraxial estimate explains the steep
side: with the die a distance $\Delta$ beyond the focal point, the condenser forms a real die image at
$f^2/\Delta$ behind its rear focal point. At 8.5 mm ($\Delta \approx 1.35$ mm) that is about 185 mm, close
to the objective pupil, so the illumination drifts towards Köhler and the light spreads beyond the field.

**Recommendation:** reprint the holder `PRT - 9405` with `die_to_r70` = 7.5 mm, the middle of the plateau
(`python fluo_opm.py --set die_to_r70=7.5`, then `build_fluo_opm.py --only parts`). Then ±0.5 mm costs
less than 3 %. If the real LED package height differs from the CAD (0.6 mm), print the lip lower or
higher. On 13 Oct the parameter in `fluo_opm.py` still defaults to 8.5 mm and the holder has not been
reprinted.

The die size changes the ceiling as $1/A_\mathrm{die}$; the built layout stays at 60-100 % of it for
0.7-1.4 mm dies (model, an earlier run made before the 8 Oct correction and not repeated).

## 4. The FRAME limits the NA at 4x

The light has to pass five openings between the module and the objective (CAD, measured as
point-containment maps of the FRAME parts):

| opening | part | z (FRAME) | below the objective shoulder | diameter |
|---|---|---|---|---|
| module top-plate port | PRT-1021 | 122-127 | 63-68 mm | 35 mm |
| intermediate plate | FRAME-0102 | 129-135 | 55-61 mm | 20 mm |
| stage base plate | FRAME-0201 | 165-171.5 | 18.5-25 mm | about 15.5 mm |
| objective base plate, under each seat | FRAME-0263 | 177.5-183.8 | 6-12.5 mm | **14 mm** |
| kinematic objective mount, M25 seat | FRAME-0401 | 185-190 | 0-5 mm | 24.2 mm |

The Nikon CFI 4x/0.20 has a 20 mm pupil. The 14 mm hole right under it cuts the usable NA to

$$
\mathrm{NA}_\mathrm{eff} = \sin\left(\arctan\frac{7\ \mathrm{mm}}{50\ \mathrm{mm}}\right) = 0.139
$$

That halves the excitation ceiling at 4x (11.2 % → 5.4 %) and it halves the detection as well: the
emission cone of the 4x reaches the sensor to 93 % (centre) and 76 % (corner) with the module alone, but
to a flat 48 % through the FRAME (model). The fluorescence signal at 4x is therefore about three times
lower than the optics allow. The 10x and 20x pupils (12 and 8 mm) pass unaffected. The same 14 mm hole
limits the Toupcam camera module's 1:1 relay (two Nikon 4x objectives) to NA 0.14.

**Recommendation (a FRAME change, not a module change):** FRAME-0263 seat holes 14 → 22 mm, FRAME-0201
axis hole 15.5 → 22 mm, FRAME-0102 20 → 24 mm. The bundles for the corner of the 4x field walk 1.5 mm
sideways over 60 mm, which is why the lower plate needs the larger hole. In the design study this is the
single biggest gain at 4x: the SNR doubles (section 6).

![Section through the module and the FRAME along the excitation and detection path](./img/03-led-fluorescence/opm-section-in-frame.png)

*Figure: sections of OPM-9005 in the FRAME (CAD). Left, x = 0: the LED cube with the ACL25416U-A at
y -100 (z 92), the combiner, the kinematic dichroic cube under the objective, the vertical fold mirror and
the f180 tube lens in the lower layer (z 37), and above them the FRAME plates with their openings and the
objective on the changer (dark, z 190-230). Right, x = 50: the second fold mirror, the tube holder, the
C-mount tube and the HIK camera.*

## 5. The built module in cubes (CAD)

### Frame of reference

FRAME coordinates: z up, +y into the FRAME, the objective axis at x = y = 0. The module hangs from the
FRAME base layer `SUB - 0055 - BASLAY3X3` (base plate z 2-7; top plate PRT-1021 at z 122-127 with the
rail sled; a stop block against the FRAME's spring-loaded ball screw; two lock pieces with star knobs at
the front). Cube centres: lower layer z 37, upper layer z 92; cells at x -50 / 0 / 50 and y -100 / -50 /
0. Nothing rises above the top plate: the beam leaves through the plate's 35 mm port at (0, 0) and the
intermediate plate's 20 mm hole to the objective on the FRAME's changer (CAD).

Inventor's API refused to add SUB-0055 as a sub-assembly because two of its screw files are unresolved
(M3 × 115 and M2 × 6 references to an old path). The module therefore carries the sub-assembly's 52
resolved parts one by one at their poses. Once the references are repaired they can be replaced by the
sub-assembly.

### Upper layer (excitation, z 92)

| cell | module | orientation |
|---|---|---|
| (0, 0) | `ASS - 9404 - CUBKINDICSPL+EMIFIL_DB488-561`: the ASS-2032 kinematic holder with a ZJB-0.5-3 mount, a dual-band dichroic 25.2 × 35.6 mm and a dual-band emission filter D25 | rotated 180° about z: excitation in from -y, reflected up to the objective, emission down through the filter |
| (0, -50) | `ASS - 9403 - CUBDICSPL+2EXCFIL_LP505`: the ASS-2065 inserts and pins, an LP505 dichroic, the blue excitation filter in the +x port, the green/lime filter in the +y port | rotated 180° about z: green LED straight through from -y, blue LED reflected from -x, output towards +y |
| (0, -100) | `ASS - 9402 - CUBFLULEDGRE+ACL25416`: green star module SUB-0046 with its cooling star and the PRT-2043 insert, ACL25416U-A on the new holder | fires +y; the cooling star sticks out of the -y face to y -131 |
| (-50, -50) | `ASS - 9401 - CUBFLULEDBLU+ACL25416`: blue 488 nm star module SUB-0044-B, same holder | fires +x; the cooling star sticks out of the -x face to x -81 |
| the other five | `ASS - 2000 - CUB - V04` | structural |

### Lower layer (detection, z 37; the brightfield path is the same)

| cell | module | orientation |
|---|---|---|
| (0, 0) | `ASS - 9408 - CUBMIR45°TH3VER`: the ASS-2026 mirror insert SUB-0028 turned inside an upright cube | folds the beam coming down from the dichroic into -y |
| (0, -50) | `ASS - 2068 - CUBLEND23F180` | as is, convex side towards the mirror |
| (0, -100) | `ASS - 2026 - CUBMIR45°TH3` | rotated +90° about z: -y → +x |
| (50, -100) | `ASS - 2026` | rotated 180° about z: +x → +y |
| (50, -50) | `ASS - 2058 - CUBTBSHOLD28.5` | clamps the C-mount tube |
| (50, 0) | `ASS - 2000` | the HIK body sits inside, USB cable out of the +y port |
| (-50, all three) | `ASS - 2000` | structural, room for the two LED driver boards |

The f180 lens's plano face sits at y -55.96. Its back focal distance (175.6 mm) runs 44 mm along -y,
50 mm along +x and 81.5 mm along +y, so the HIK MV-CE060 sensor ends up at (50, -18.5, 37) and its
C-mount flange at y -36.1. A standard 40 mm C-mount extension tube runs from the flange through the tube
clamp and ends 1 mm inside the mirror cube's port funnel. Focus by sliding the tube in the clamp: the real
"f180" lens may be 180-194 mm (the CAD radius of 100 mm would give 193 mm). The tube lens images the
objective's infinity space, so its distance to the objective (about 200 mm unfolded) does not change the
focus (CAD).

**Why all cubes stand upright.** A first build turned whole cubes on their side for the horizontal beams.
Their 2 mm puzzle studs then poked 220-330 mm³ into every neighbour in the same layer (CAD). The final
build keeps every cube upright and turns only the insert stack inside, like SUB-0075 in ASS-2068.

![Plan views of the upper and lower layer with the beam paths](./img/03-led-fluorescence/opm-layers.png)

*Figure: plan views of OPM-9005 (CAD). Left, upper layer z 92: the blue LED cube at (-50, -50) fires
+x into the LP505 combiner at (0, -50), the green LED cube at (0, -100) fires +y straight through it, and
the kinematic dichroic cube at (0, 0) sends both up to the objective. Right, lower layer z 37: the
vertical fold mirror at (0, 0), the f180 tube lens at (0, -50), two flat mirrors at y -100, and the
C-mount tube and the HIK camera at x 50.*

![Isometric view of the module in the FRAME](./img/03-led-fluorescence/opm-iso-in-frame.png)

*Figure: OPM-9005 in the FRAME context (CAD; module in colour, FRAME transparent grey). The objective
sits on the FRAME's objective changer above the module; the module slides in under it on the FRAME's
rail.*

### Beam path budget

| stretch | length (CAD) |
|---|---|
| LED emitter → R70 face of the condenser | 8.5 mm as built (7.5 mm recommended) |
| condenser thickness | 14 mm |
| asphere vertex → combiner centre | 36.2 mm |
| combiner → kinematic dichroic | 50 mm |
| dichroic → objective shoulder | 98 mm |
| objective → dichroic → fold mirror → tube lens (detection) | about 200 mm |

The collimated beam is 25 mm wide. The combiner's 25 × 25 mm plate at 45° leaves a 24 × 17 mm clear
aperture; the kinematic cube's 35.6 × 25.2 mm plate, with its long side across the fold plane, leaves
34.6 × 17 mm. Turning that plate by 90° in a different holder would open it to 25 × 25 mm; that is only
worth it once the FRAME's 14 mm holes are opened.

Vertical budget (CAD): objective shoulder z 190 on the changer, stage base plate 165-177, intermediate
plate 129-135, module top plate 122-127, upper cubes 67-117, lower cubes 12-62, module base plate 2-7,
FRAME base plate at 0 with six floor plungers whose balls sit at z 2.6.

### New parts (provisional numbers)

- `PRT - 9405 - INSLENACL25416BFL` (FDM): lens holder. A disc with the outline of the CAD-new inserts
  (the PRT-2086 profile with its corner slots and side reliefs, 0.12 mm clearance per side), z -7 to +1.6
  in the cube, sitting on the PRT-2043 LED insert with pockets for its bushings and screw heads. A
  23.8 mm lip opening carries the lens's R70 rim; 25.8 mm seat bore; three pilot holes for M2.5 thread
  formers. Parametric: `die_to_r70`. The kit's three warning stickers sit on the face the holder covers;
  they have to move to the cube.
- `PRT - 9406 - RETLENACL25416` (FDM): retainer, same outline, fills the cavity from z 1.6 to the cube
  floor. A 24.4 mm foot bore with a 1.5 × 45° chamfer meets the asphere at r 12.4 mm; three counterbored
  M2.5 × 6 screws into the holder; a 7 mm wire channel to the +x port for the LED cables.
- `ASS - 9401` to `ASS - 9404`, `ASS - 9408`: the cube assemblies in the tables above.
- `OPM - 9005 - Fluorescence 2xLED FRAME`: the module.
- Placeholders for the catalogue parts that still have to be chosen: dichroic 25 × 25 × 1 LP505,
  dual-band dichroic 35.6 × 25.2 × 1.1, emission filter D25 × 1, mounted excitation filter D25.4 × 4,
  and the 40 mm C-mount tube.
- `PRT - 9407 - ADPOBJ35M25`: an objective adapter for the top plate, made before the correction that
  the objective sits in the FRAME. **No longer used**; the file is still in CAD-new.
- Not in the CAD: the two USB driver boards for the star LEDs and the FRAME-side camera cable.

All CAD-new modules keep their names and numbers; new parts got provisional 94xx numbers to be renumbered
later.

### Checks (Inventor interference analysis)

- **Inside the new cubes:** only expected contacts below 2.5 mm³ (the lens on its lip and under the
  retainer chamfer, holder and retainer in the cube cavity, the retainer screws). The turned mirror insert
  of ASS-9408 fits with no interference. Pre-existing in the CAD-new modules: the ASS-2032 kinematic
  holder's upper jaw overlaps the 25.2 × 35.6 mm dichroic by 268 mm³ (same as in the original module);
  the star modules overlap the cube halves by 4-30 mm³ as in the kits.
- **Between the 72 occurrences of the module:** only the straight cable models of the LED modules and the
  tube end 1 mm inside the mirror cube's funnel.
- **Against 39 FRAME parts, parked and slid out by 5, 15, 30, 60 and 90 mm:** the module body is clear.
  The listed contacts are intended or not real: the star-knob screws in their tapped holes, the floor
  plunger balls pressing 0.6 mm into the base plate, and the straight 25 cm LED cable models.

### Answers to the original questions

- **f = 40 mm?** The kit and the CAD part are the ACL25416U-A, f = 16 mm. An f = 40 mm condenser gives
  a 1.25 mm die image at 4x with the die edge inside the field and about half the light.
- **Köhler apertures?** Not needed. With critical illumination the die is the field stop and the FRAME's
  14 mm hole is the aperture stop. Useful instead: a black beam dump on the fourth port of the dichroic
  cube, and the excitation filters in the LED arms.
- **Both LEDs in one cube?** Not advisable. Two stars with two condensers do not fit one cube (each
  condenser must sit 7-8 mm from its die and is 14 mm thick). A multi-die RGB star works only with Köhler
  optics: in critical illumination the dies are imaged to different spots, a few mm apart at 4x. Two LED
  cubes and a combiner cube are the clean solution; the ASS-2065 insert pair already is a combiner (a
  dichroic at 45° and filter slots in both inputs).
- **Second colour.** With a dual-band FITC/TRITC set (a 25.2 × 35.6 mm dichroic reflecting 470-495 and
  540-565 nm, a dual-band emission filter 505-535 / 575-650 nm, for example Semrock FF493/574-Di01 with
  FF01-512/630 or Chroma 59022) the second LED should emit at 540-560 nm (a lime or amber star), not the
  525 nm of the green kit. The CAD uses the green kit module SUB-0046 as a stand-in; the holder is the
  same. The cheapest alternative is single-band kinematic cubes, swapped by hand. Three colours: an RGB
  X-cube (section 8).
- **Is the topology right?** Yes. LED → condenser → dichroic → objective is the right chain; the losses
  were in the distances (kit), in the extra lens cube (Köhler overfill) and in the FRAME's 14 mm holes.

## 6. Design study: the best setup under the cube constraints

The 7 Oct evening question, analysed without CAD (`fluo_design_study.py`, `fluo_design_sketch.py`).

### What sets the design

- The objective pupil is 98 mm above the dichroic cube and about 200 mm (unfolded) above the tube lens.
  Between them are the openings of section 4.
- Cubes on a 50 mm grid in two layers (z 37 and z 92) in a 3 × 3 footprint. Anything outside the 3 × 3
  sits in front of the FRAME.
- Critical illumination with the LED and the ACL25416U-A in one cube already reaches the etendue
  ceiling. The irradiance on the sample is then only $E = T\,L\,\pi\,\mathrm{NA}^2$: LED radiance and NA,
  nothing else. Distances change neither the field nor the irradiance; they only decide how far off-axis
  bundles walk before an aperture.

### Model

- Sample: a dim cell layer, 1 µM fluorescein-equivalent, 10 µm thick (absorbs 1.75 × 10⁻⁴) (assumed).
- Transmission 0.62 for the excitation optics and 0.63 for the detection optics (filters, dichroic,
  mirrors, lenses), 65 % of the emission in the band (assumed).
- Detection: collected fraction $(1 - \cos(\arcsin \mathrm{NA}))/2$, camera QE, sample pixel = pixel /
  M, shot noise, dark current and read noise (datasheet or typical sensor values).
- Vignetting is ray-traced through every opening, for detection (FRAME, dichroic, emission filter,
  mirror, tube lens, camera mount) and for excitation (FRAME, dichroic, combiner, condenser).
- "SNR" is per pixel at the field centre at 100 ms. Oversampled cases are binned to Nyquist.
- Critical illumination is taken at 93 % of the ceiling. That was the value of the first (uncorrected)
  run for the 8.5 mm holder. After the 8 Oct correction it is about 100 % with the die at 7.5 mm and 68 %
  as built at 8.5 mm. Because the signal is mostly shot-noise limited, that changes the SNR values below
  by roughly +4 % or -15 % (our estimate, the model was not rerun).

### The LED die must cover the camera field

The die image on the sample, $d_\mathrm{die} f_\mathrm{obj}/f_\mathrm{cond}$, has to cover the camera
field $D_\mathrm{sensor} f_\mathrm{obj}/f_\mathrm{tube}$. The objective cancels out:

$$
d_\mathrm{die} \ \ge\ D_\mathrm{sensor}\,\frac{f_\mathrm{cond}}{f_\mathrm{tube}}
$$

with $D_\mathrm{sensor}$ the sensor diagonal. For the HIK (8.9 mm diagonal), f 15.8 and f 180 that is
0.78 mm, so a 1 mm die is enough. For a 1" square sensor (16 mm diagonal) with an f = 160 mm tube lens
it is 1.6 mm, so a 4 mm² die class. A larger die than needed lowers the radiance (larger LED classes
have about 85 % (4 mm²) and 75 % (9 mm²) of the 1 mm² radiance, assumed) and therefore the light in
the field.

### Results (Nikon 4x/0.20 and a 20x/0.40)

| step | 4x SNR (100 ms) | 20x SNR | what changes |
|---|---|---|---|
| baseline: the built module with a kit-like 3 W star, HIK camera, FRAME as is | 7 | 25 (2 × 2 binned) | 57 e⁻ per pixel at 4x; 0.7 s for SNR 20 |
| LED: Luminus SST-10-SB class, 470-480 nm, 1 mm², 1 A | 13 | 45 | radiance 0.12 → 0.32 W/(mm²·sr) |
| FRAME openings 14 / 15.5 / 20 → 22 / 22 / 24 mm | 28 | 45 | 4x NA 0.14 → 0.20, both directions; 20x unaffected |
| compact uncooled BSI mono camera (IMX585 class) in a cube | 34 | 55 | QE 0.85, read noise 1.5 e⁻, 2.9 µm pixels |
| or cooled ToupTek IMX533M + f160 D40 tube lens + 4 mm² LED | 50 | 41 | 3.76 µm pixels: coarser sampling at 4x (1.17 µm vs 0.69 µm Nyquist) |
| or Tucsen Libra 22 + f200 D31.5 tube lens | 81 | 66 | 7.52 µm pixels: 2.7x undersampled at 4x |

(model; each row keeps the changes of the rows above it; the last two rows are alternatives to the
compact camera)

Where the camera matters: for a ten times dimmer sample (4x, FRAME opened, 100 ms) the HIK gives SNR 8,
the compact BSI camera 11 and the ToupTek IMX533 16 (baseline: 1.5). With a bright sample every camera is
shot-noise limited and they differ only by QE (×1.1-1.3 at the same sample pixel). Low read noise counts
for dim samples and short exposures; cooling only for exposures of seconds. Below about 1 s the dark
current is under 0.5 e⁻ per frame even uncooled.

LEDs (HIK, as built, 4x): the kit-like star (0.12 W/(mm²·sr)) gives SNR 7; the SST-10-SB class (0.32)
13. A Cree XP-E2 royal blue at 450 nm has more power (0.38) but GFP/FITC absorbs only about 40 % there:
6.8. A 4 mm² die (SST-40 / CBT-40 class): 10.4, needed only for larger sensor fields. A phosphor-converted
lime LED at 565 nm for TRITC/mCherry: 7.5, the weaker channel. Strobing the LEDs with the camera exposure
at 1-1.5 A pulses gives about another ×1.3 (not in the numbers).

Field: the long infinity space and the FRAME openings limit the usable field. Sensors from 1/1.8" to
1/1.2" stay above 90 % usable everywhere. A 1" square sensor loses its corners with the 23 mm tube lens
(corner 0.6) and works best with f160 D40 or f200 D31.5. APS-C is wasted (35-65 % usable at best). The
excitation corners also drop (0.6-0.7 for 1" sensors) because those bundles walk off in the combiner and
condenser apertures 150-190 mm from the pupil. Putting the tube lens at the first fold (the existing
mirror + f180 cube ASS-2088) shortens the infinity space by 27 mm, lifts the corners a few percent and
moves the sensor into the 3 × 3.

![Centre-pixel SNR at 4x for six cameras, FRAME openings as is and opened](./img/03-led-fluorescence/snr-cameras-4x.png)

*Figure: centre-pixel SNR at 100 ms with the Nikon 4x, an SST-10-class LED at 1 A and the f180 tube lens
at the first fold, for the FRAME openings as they are (blue) and opened (orange) (model, 7 Oct, with the
93 % critical-illumination factor). Dashed: the baseline (SNR 7). The table above uses each camera's best
tube lens, so its numbers differ slightly from the bars.*

### Recommendations

**A: compact and low cost (Etaluma-like).**

- Excitation as built: each LED in its own cube with the ACL25416U-A at its focus (holder reprinted for
  7.5 mm). An SST-10-SB-class 470-480 nm LED for GFP/FITC and a phosphor lime 565 nm LED for TRITC/mCherry,
  combined by the LP505 cube, excitation filters in the combiner ports, strobed. Three colours: an RGB
  X-cube in the combiner cell and a 630 nm LED at (50, -50).
- Multiband dichroic and multiband emission filter in the kinematic cube.
- Detection: ASS-2088 (mirror + f180) at the first fold, lower (0, 0); two flat mirrors at (0, -100) and
  (50, -100); a compact mono BSI camera (IMX585 / IMX533 class, 30-40 mm housing) with its sensor at
  (50, -54) inside the 3 × 3. No C-mount tube, one cell freed.
- FRAME: open the 14 / 15.5 / 20 mm holes (×2 SNR at 4x).
- Expected: 4x SNR 7 → 34 (×5), 20x 25 → 55 (×2.2), everything inside the module.

**B: highest SNR for weak samples.** A cooled ToupTek MTR3CMOS with an IMX533M (1", 3.76 µm), an f160
D40 tube lens and LEDs with 4 mm² dies: 4x SNR 50, ×1.5 over A for dim samples. Its 80 × 80 × 100 mm body
does not fit the 3 × 3: it would sit in front of the FRAME (sensor at y -196 with the f180) or need its
own camera sled. Skip the APS-C version (IMX571): the FRAME optics cannot fill it.

**Not recommended:** a Köhler lens cube (3.5x less at 4x in the first run, 2.8x after the 8 Oct
correction); royal-blue 450 nm LEDs for GFP; large-die LEDs with a small sensor (lower radiance); a
colour (Bayer) camera for SNR. A mono camera
with LEDs switched in sequence collects about three times more per channel. Etaluma's colour-camera
variants trade that for one-shot multicolour.

**Not modelled:** background and autofluorescence, filter leakage, LED heating at 1 A, rolling-shutter
strobe timing, the real pupil position of the Nikon 4x, the real focal length of the f180 D23 lens, and
which compact BSI cameras actually come in a cube-sized housing.

## 7. A multiband LED engine with a liquid light guide

The 8 Oct question, analysed without CAD (`fluo_llg_study.py`, `fluo_llg_summary.py`,
`fluo_llg_sketch.py`).

### Radiance decides

With the NA and the camera field fixed, the irradiance on the sample can never exceed
$E = T\,L\,\pi\,\mathrm{NA}^2$. The exit face of a light guide is the source, with

$$
L_\mathrm{guide} = \frac{P}{A_\mathrm{core}\,\pi\,\mathrm{NA}_\mathrm{guide}^2}
$$

| source | radiance, W/(mm²·sr) |
|---|---|
| 4 mm guide, NA 0.59, 0.4 W per band | 0.029 (flat far field) to about 0.06 (centre-peaked) |
| 4 mm guide, 0.7 W per band (best bands) | 0.051 to about 0.10 |
| 3 mm guide, same power | ×1.8 |
| the kit's LED star, directly in the cube | 0.12 |
| SST-10-class 1 mm² LED at 1 A, directly in the cube | 0.32 |

Engines of this class deliver about 0.1-0.7 W per band at the guide exit (manufacturer data, Lumencor and
CoolLED class). They are built to fill large fields at high magnification. The FRAME module needs a tiny
etendue: camera field × NA² is 40-80 times smaller than the guide's. More than 95 % of the guide light is
necessarily discarded whatever the optics, and only the radiance counts. A larger core does not help: at
the same power a 4 mm core has 0.56 times the radiance of a 3 mm core.

### Best coupling (ray-traced)

- **Critical illumination of the guide face (recommended).** An achromatic doublet with the guide face in
  its focal plane, in the cube next to the dichroic. The face is imaged onto the sample at
  $d_\mathrm{core} f_\mathrm{obj}/f_\mathrm{c}$. Choose
  $f_\mathrm{c} = d_\mathrm{core} f_\mathrm{tube}/D_\mathrm{sensor}$ (the same rule as for the LED die),
  which works for every objective at once: for a 4 mm core f 81 mm (HIK), 56 mm (IMX585, 1/1.2") or 45 mm
  (IMX533, 1"). This reaches 86-98 % of the radiance limit at 4x with a field min/max of 0.80-0.86. A guide
  scrambles the light, so its face is uniform and, unlike a bare LED die, critical illumination gives a
  flat field.
- **A rectangular mask on the guide face** is a field stop: it lights only the camera field. Without it
  the round image puts about 40 % of the light on the sample outside the field. The mask cuts bleaching and
  stray light and loses nothing in the field.
- **Köhler** (one lens imaging the guide face into the objective pupil, f about 22-30 mm): the same
  irradiance with the current FRAME openings (95-98 %), 71-77 % with the openings widened, and it floods a
  field several times larger than the camera's. No advantage here.
- **Use an achromat.** A singlet's focal shift (about f/64 across 400-650 nm) would defocus the guide
  image differently for each band.
- The guide holder sits one cube further out ((0, -100) for f 50-60 mm) and the guide enters from the
  front of the module, outside the FRAME. One excitation cube replaces three (two LEDs and a combiner).

![Schematic of the light-guide engine coupled by critical illumination, with the cube plan](./img/03-led-fluorescence/llg-critical-coupling.png)

*Figure: the light-guide option (model, 8 Oct). The guide face (4 mm core, NA 0.59, with a rectangular
mask) sits in the focal plane of an f = 56 mm achromat in the cube next to the multiband dichroic; the
guide enters the upper layer from the front. The box lists the SNR estimates of the table below.*

### Result (Nikon 4x, dim cell layer, SNR per pixel at 100 ms; irradiance in mW/mm²)

| source | current FRAME, HIK | FRAME opened, compact BSI camera |
|---|---|---|
| baseline: kit LED directly in the cube | 7 (3.5) | - |
| SST-10-class LED directly in the cube, 1 A | 13 (9.3) | 34 (16.5) |
| engine 0.4 W, 4 mm guide | 4-6 (1.2-2.5) | 13-18 (2.5-5.0) |
| engine 0.7 W, 4 mm guide | 6-9 (2.2-4.4) | 17-24 (4.3-8.7) |
| engine 0.7 W, 3 mm guide | 8-12 (4.0-8.1) | 23-32 (7.6-15.2) |

(model; ranges are a flat versus a centre-peaked far field of the guide. The small angles used here sit
in the centre of the guide's 0.59 NA, so measuring the far field would pin this down. The 20x behaves the
same way: the guide stays a factor 3-10 below the direct LED.)

### Assessment

- In this module a typical engine on a 4 mm guide puts **less light on the sample than today's kit LED**,
  and 4-8 times less than a direct SST-10-class LED in the cube. Only the brightest bands on a 3 mm guide
  with a peaked far field reach the direct LED.
- What the engine does buy: 4-8 bands in one cube with microsecond TTL switching and stable output
  (quantitative multicolour time-lapse), a flat and sharp-edged field (critical illumination of a
  scrambled face, with a free rectangular field stop), no heat or drivers in the module, and the shortest
  excitation path. It is also far more expensive than LED cubes.
- If an engine is used: critical coupling as above, a 3 mm guide rather than 4 mm, the engine's matched
  multiband filter set, the FRAME openings widened (×2 at 4x), and a low-read-noise camera because the
  signal is lower.
- A hybrid is worth considering: a direct high-radiance LED cube for the weakest channel (for example the
  blue/GFP band) and the engine through the combiner for the other colours.

## 8. DIY options for three or four colours

The second 8 Oct question, analysed without CAD (`fluo_diy_sketch.py`, numbers from the design study and
the light-guide study).

### What eduWOSM actually does

eduWOSM's light engine does not use a multi-die LED (literature, as read on 8 Oct, not checked again). Four
single high-power LEDs (385-410, 460-490, 545-570 and 625-645 nm) are combined by three dichroics in a
machined heat-sink block, and one f = 19 mm achromat images the LEDs five times enlarged into the
objective's back focal plane (Köhler), driven at 0-700 mA with microsecond switching. That suits its
40x-100x objectives, whose 5 mm pupils sit right above the dichroic.

In the FRAME the objective pupil is 98 mm above the dichroic and 14-20 mm wide at 4x. A 5x image of a
1 mm die fills only a third of the pupil diameter: 6-13 % of the achievable light at 4x and 39 % at 20x;
with 2 mm dies 25-51 % at 4x and 100 % at 20x (model). Copy the concept (single LEDs, dichroics, one
block), not the Köhler optics.

### Rules for every option

- Light on the sample per colour = die radiance × π NA² (critical illumination, die in the condenser's
  focal plane). One die per colour, high radiance, strobed with the camera (TTL).
- **Overfill by about 2x.** Make the die image ($d_\mathrm{die} f_\mathrm{obj}/f_\mathrm{cond}$) about
  twice the camera field. Then a die may sit ±0.25 mm off centre and a combiner may be tilted by ±0.4°.
  If the image only just covers the field, the tolerances shrink to ±0.09 mm and ±0.17° (model). The
  overfill costs no light in the field, because the extra light falls outside it anyway.
- **No multi-die packages.** In critical illumination the dies are imaged side by side: the colours land
  3-6 mm apart on the sample at 4x (depending on the die pitch). Behind a light pipe that mixes them, each
  colour fills only 1/6 to 1/9 of the pipe face, so its radiance drops to 0.1-0.16 of a single LED.
- **At most three single LEDs fit the 3 × 3 grid** when the dichroic is in an edge cell. Every combiner
  adds one side input, and the axial input at the end of the chain lies outside the 3 × 3. A fourth LED
  goes into a cube in front of the module (y -150, outside the FRAME, good for heat and access) or into a
  compact multi-LED block.

### Options

| option | colours | light per colour (vs one LED cube) | alignment |
|---|---|---|---|
| A: LED cubes + 25 mm dichroic combiners (ASS-2065 inserts) | 2-3 in the 3 × 3, 4th in front | 0.85-0.95 | LED centring + combiner tilt |
| B: LED cubes + projector X-cube | 3 in the 3 × 3, +1 in front | 0.7-0.9 (X-cube coatings are made for polarised light) | LED centring only; the prism fixes the angles |
| C: compact 4-LED block, shared achromat f 30-40 (eduWOSM-like, but critical) | 4 in 2 cells | 0.5-0.8 at 4x (small plates clip the large pupil), about 0.8 at 20x | set once at assembly |
| eduWOSM optics as published (Köhler 5x) | 4 | 0.06-0.13 at 4x, 0.4 at 20x | set once |
| multi-die LED + light pipe | 4 | 0.1-0.16 | none |
| liquid-light-guide engine | 4-8 | 0.1-0.3 | none |

(model, relative irradiance on the sample per colour)

Recommended layouts:

- **Three colours, all inside the 3 × 3:** X-cube at (0, -50) with blue 470 nm at (-50, -50), red
  630 nm at (50, -50) and lime 565 nm at (0, -100); a tri-band dichroic at (0, 0).
- **Four colours:** the X-cube moves to (0, -100) with blue at (-50, -100) and red at (50, -100). A
  longpass 425 nm combiner at (0, -50) reflects UV 405 nm in from (50, -50), so the UV never crosses the
  X-cube (whose blue mirror would reflect it away). Lime comes from a cube in front at (0, -150), on the
  X-cube's straight-through axis.
- Option C when the 20x and higher are the main objectives and the 4x is secondary.

Per LED: a 1 mm² high-radiance star (SST-10 / XP-E2 class; phosphor lime for 565 nm), the ACL25416U-A at
7.5 mm on holder PRT-9405 with retainer PRT-9406, the PRT-2043 insert's grub screws for centring, a heat
sink, 0.7-1.5 A strobed. Filters: one excitation filter per LED in the combiner ports, a quad-band dichroic
and a quad-band emission filter; the multiband filter set is the main cost.

![Cube plans for three and four colours and a compact four-LED block](./img/03-led-fluorescence/diy-multi-led-layouts.png)

*Figure: DIY multi-LED layouts (8 Oct). Left: three colours inside the 3 × 3 with a projector X-cube.
Middle: four colours, the UV joining through an LP425 combiner after the X-cube and the lime LED in a cube
in front of the module. Right: option C, a compact block with three dichroics in a row and one shared
achromat, and the rules that hold for every option.*

**Not checked:** the transmission and reflection curves of a particular projector X-cube for unpolarised
LED light (measure one with a spectrometer before relying on it), and the UV transmission of the LP425
combiner's substrate.

**What came of it:** from 9 Oct we designed a single cube that joins three LED stars with two dichroics in
a row and one shared collector lens, without an X-cube. That is option C with three LEDs in one cube. It
is described on [Three-LED combiner](./04-three-led-combiner.md).

## 9. Decisions and reasons

- **Oct 2026: critical illumination, LED and condenser in one cube.** It reaches the etendue ceiling at
  every objective, needs no stops and fits one cube. The kit layout (condenser in its own cube) is
  hundreds of times below the ceiling, and a lens cube for Köhler loses 2-3x at 4x and 10x.
- **Oct 2026: no Köhler apertures.** The die is the field stop and the FRAME's 14 mm hole is the aperture
  stop. A beam dump on the dichroic cube's fourth port and the excitation filters in the LED arms are
  more useful.
- **Oct 2026: one LED per cube, joined by a dichroic combiner cube.** Two condensers do not fit one cube,
  and a multi-die star images its colours to different spots in critical illumination.
- **Oct 2026: second colour at 540-560 nm** for a dual-band FITC/TRITC set; the green kit module is only a
  stand-in in the CAD.
- **Oct 2026: the objective is not part of the module.** It sits on the FRAME's objective changer; the
  module was rebuilt without objective and adapter, and the light was simulated through the FRAME's
  openings.
- **Oct 2026: all cubes upright, insert stacks turned inside.** Turned cubes push their puzzle studs into
  their neighbours.
- **Oct 2026: reuse CAD-new modules under their own names; new parts get provisional 94xx numbers,** the
  module OPM-9005.
- **8 Oct 2026: die 7.5 mm in front of the R70 face** (plateau 7.0-8.0 mm) after the asphere-term bug was
  found; the holder is to be reprinted.
- **Oct 2026: recommend opening the FRAME holes to 22 / 22 / 24 mm.** At 4x they halve both excitation
  and detection; it is the biggest single gain at 4x.
- **Oct 2026 (study): compact recommendation A** (tube lens at the first fold, compact mono BSI camera
  inside the 3 × 3, high-radiance 470-480 nm LED, strobed), **B** (cooled ToupTek outside the 3 × 3) only
  for weak samples; no APS-C, no colour camera, no 450 nm LED for GFP.
- **8 Oct 2026: a light-guide engine is not a brightness upgrade** in this module; it is worth it only for
  many bands, fast switching or a flat field. If used: 3 mm guide, critical coupling with an achromat and
  a rectangular mask.
- **8 Oct 2026: DIY multicolour = single-die LEDs with dichroics (or an X-cube), critical illumination,
  die image about 2x the field.** No multi-die LEDs; copy eduWOSM's block, not its Köhler optics.

## 10. Open points

- Reprint holder PRT-9405 for 7.5 mm (the parameter in `fluo_opm.py` still defaults to 8.5 mm).
- The FRAME's 14 / 15.5 / 20 mm openings under the objective (a FRAME change).
- The exact LED stars: die size and package height (the CAD package is 0.6 mm high); which 540-560 nm
  star for the second colour; a real die's structure in the field (flat-field correction).
- The filter set and the slot thicknesses: 25 × 25 × 1, 25.2 × 35.6 × 1.1, D25 × 1 emission, D25.4 × 4
  mounted excitation filter.
- The real focal length of the "f180" D23 lens (the CAD radius suggests 193 mm).
- Where to mount the two LED driver boards (the lower layer's x -50 column is free).
- The two unresolved screw files of SUB-0055.
- Whether the 50.1 mm cube pitch used in another assembly (the FLIM setup) should apply here.
- The objective shoulder height: we used the top of the M25 seat, z 190; another FRAME assembly places
  the Nikon shoulder at z 193.8.
- For the studies: the X-cube spectra for unpolarised light, the UV transmission of an LP425 combiner,
  the far field of a real light guide, and which compact BSI cameras exist in a cube-sized housing.
- The SNR numbers of the design study still carry the pre-correction 93 % factor (section 6).

## 11. Later work

After 13 Oct the comparison was carried on in later sessions: on 21-22 Oct a notebook
(`fluo_illumination.ipynb`, with `fluo_compare.py` and `fluo_layout.py`) traced critical illumination
(the LED + ACL25416U-A cube, now with the die at 7.5 mm), Köhler illumination (the f160 lens cube) and the
three-LED combiner side by side through the FRAME. Its main result for the combiner matches the die rule of
section 6: with its f = 35 mm collector a 1 mm die is imaged to 5.1 mm at the camera (1 × 180 / 35),
narrower than the 7.37 mm sensor, so the field has dark ends; a die of 1.4 mm or more fills it. The
details are on [Three-LED combiner](./04-three-led-combiner.md).

![Unfolded ray traces at 4x for critical illumination, Köhler illumination and the three-LED combiner](./img/03-led-fluorescence/later-critical-koehler-combiner-4x.png)

*Figure (later work, 22 Oct): unfolded ray paths with the 4x objective, from the die (left) to the sample
(right); grey blocks are the FRAME openings, red crosses are clipped rays. Top: critical illumination, the
die imaged onto the sample. Second: Köhler with the f160 lens cube, the die imaged near the objective
pupil. Bottom two: the three-LED combiner with its f35 collector, across and along the fold plane.*

## 12. Sources

All in the `openuc2-frame-opm` repository, folder `fluorescence_opm/` (moved there on 3 Nov 2026;
committed on 7, 8 and 11 Oct 2026, the asphere-term fix with the 11 Oct commit):

- `fluorescence_opm/docs/fluo_opm.md`: the design note (etendue, FRAME openings, simulation, module,
  parts, checks).
- `fluorescence_opm/docs/fluo_design_study.md`: the best-setup study; `fluo_design_study.json`.
- `fluorescence_opm/docs/fluo_llg_study.md`: the light-guide engine; `fluo_llg_study.json`,
  `fluo_llg_snr.json`, `fluo_llg_summary.json`.
- `fluorescence_opm/docs/fluo_diy_leds.md`: DIY multi-LED options.
- `fluorescence_opm/fluo_optics.py`: etendue limits and the Optiland Monte-Carlo (results in
  `docs/fluo_optics_results.json`; the `_no_frame` file is from the uncorrected run).
- `fluorescence_opm/fluo_opm.py`: parameters (`die_to_r70`), layout and checks.
- `fluorescence_opm/build_fluo_opm.py`, `fluorescence_opm/check_fluo_opm.py`: Inventor build into
  CAD-new with interference and FRAME checks; the figures from the STEP exports.
- `fluorescence_opm/fluo_design_study.py`, `fluo_design_sketch.py`, `fluo_llg_study.py`,
  `fluo_llg_summary.py`, `fluo_llg_sketch.py`, `fluo_diy_sketch.py`: the studies and their figures.
- `fluorescence_opm/fluo_data/lens_profiles.json`: the lens shapes fitted from the CAD-new parts.
- `common/frame_data/sub0055_rows.json`: the decoded FRAME base layer.
- Later work: `fluorescence_opm/fluo_compare.py`, `fluo_layout.py`, `fluo_illumination.ipynb`,
  `docs/fluo_compare_*.png`.
