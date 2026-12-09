---
title: How these modules were designed and checked
sidebar_label: Method and tools
sidebar_position: 10
draft: true
---

# How these modules were designed and checked

:::note Status (draft)
This page describes the workflow behind the other pages in these notes. All the modules were made the same way. The tools live in our project repositories (Python, Inventor through its COM interface, CadQuery, Optiland). For turning a whole optical design into cubes, see also the worked
[OpenRAMAN tutorial](../../hw/cubification/TUTORIAL_design_to_cubes.md).
:::

## 1. Optics first, CAD second

Every module started with a model of the light, before any part was drawn:
- **Optiland** (an open-source Python ray tracer) for real lenses, folded paths and spot sizes:
  - the focus lock's sensitivity, spots, capture range, pointing and tilt;
  - the LED illumination by Monte-Carlo;
  - the three-LED combiner.
- **Short numpy traces** (thin lenses, ABCD matrices, a few real rays) for layout questions: where a focus lands, how far a
  plate shifts it, whether a channel clips the cone.
- **Formulas checked against the trace.** Each design note states the closed formula (for example $S = 2hf_{tl}/f_{obj}^2$
  for the focus lock, or the etendue ceiling $A_{fov}\,NA^2/A_{die}$ for the LED), and the trace confirms it or shows where
  it stops being valid.

Optiland facts that saved time:
- ray hits are reported in global coordinates;
- the paraxial surface only traces forward, so a reflection at the sample is unfolded geometrically;
- a tilted reflective grating or DMD is modelled as a mirror plus a transmissive grating;
- best focus at full aperture is not the paraxial focus.

## 2. One parameter table for Python and Inventor

Each module has a parameter module (`<name>_module.py`, plain Python, no CAD) with:
- a table of **base and derived parameters**, for example `P("h_off", 4.25)` and `D("y_s", "-h_off")`. The expressions are
  written so that Python and Inventor evaluate the same string, and Inventor gets them as user parameters;
- the outlines as expression polygons;
- the **layout rows**: which part goes where (file, origin, axes);
- the **design checks**: plain-Python clearance checks between features that can actually meet. These are positional, not
  global worst cases that fail on features which never overlap. They run before Inventor is even started.

The build script (`build_<name>.py`) turns the table into **native, parametric Inventor parts**:
- every sketch dimension and extrusion is bound to a user parameter, so the part can be edited later in Inventor by
  changing a number;
- features have plain names;
- after the build, a dozen parameters are changed in the part to check that it still rebuilds cleanly.

User parameter names must not be unit names. Inventor refuses `h` (hour) and `W` (watt).

## 3. Names, numbers and the library

- Existing openUC2 parts are placed from the **openUC2 CAD library** in place, under their own names: a cube is the
  `ASS - 2000 - CUB - V04` module, never two loose halves and never a renamed copy. What an occurrence is *for* is stored
  in an attribute, not in its name, so a rebuild finds it again.
- New parts get library-style names with **provisional numbers**: `PRT - 1067 - FOCLCKBAS`, `ASS - 9409 - …`,
  `FRAME - 6212 - …`. The real numbers are assigned later. A small script lists the numbers already in use.
- Bought parts that are not yet in the library get simple placeholders with the real outline
  (`BUY - <maker> - <kind> - <part>`). Beams are exported as reference solids (`REF - …`), outside the parts list.
- **Cubes first, then adapters.** Wherever an optic can sit in a cube, it does: a library module as it is, the same
  module turned inside its cube, or a dedicated adapter that fits the cube. A one-piece holder is only for what the cube
  grid cannot carry. A FRAME slide-in is one piece by nature, but inside it every optic gets a closed, precise seat,
  dropped in from the top or slid in from a side face onto an end stop. Nothing hangs in a bore.

## 4. Checks before a design is shown

In this order:
1. **Design checks** in the parameter module. Errors stop the build.
2. **Inventor interference** over a list of part pairs. Every overlap is either fixed or explained by where it sits:
   - insert springs that press on the cube by design;
   - heat-set inserts in their holes;
   - mating threads;
   - O-ring squeeze;
   - vendor models that draw a cable straight through the floor.
3. **Context checks**:
   - the module in its cubes (bench variant);
   - the module in the FRAME, seated and at several positions while sliding in or out, against the frame parts;
   - for tilting parts, a sweep through the tilt range.
4. **Independent checks on the exported STEP** with CadQuery:
   - point sampling of beam tubes and traced bundles: no sample may land in material;
   - optics must sit in their pockets, and apertures must pass the beam (bisected per side for the real NA).
   STEP files exported from Inventor break OCC boolean operations, so these checks sample points instead of intersecting solids.
5. **Section figures** with the beams drawn in, looked at before anyone else sees them. Figures catch what the checks
   did not ask about: open holes, thin walls, an optic that cannot be inserted.

Each build writes a report (`<assembly> - build.json`) with the parameters, the resolved library files, the per-part
volumes and health, the interference per pair, and the frame check.

## 5. Review loop

Each design went through rounds, and a round always ends with the same steps:
- annotated screenshots from Inventor come back as review;
- each point gets an answer;
- when a request cannot be met as asked, the conflict is drawn (the focus lock's hollow-screw sketch is an example) and an
  alternative is built;
- decisions are recorded with their reasons in the design note next to the code, so the next round starts from them
  rather than from memory.

## 6. Tools and where they are

| tool | what for |
|---|---|
| `openuc2-frame-opm/common/` | shared code for FRAME modules: native-part builder (parameters, sketches, features), library lookup and placement helpers, FRAME part poses |
| `openuc2-cadquery` (`uc2v4`) | CadQuery generators for cube inserts and holders (lens cartridges, fold inserts, plates, objective supports) with a dry-run `plan` before every `build` |
| `optikit-core` | the optics-to-cubes service: importers (Optiland/Zemax), free/locked gaps, grid fit, generator runs |
| Inventor part probe / assembly walk | read vendor parts and the FRAME assembly without loading them in the open session |

## Sources

- design notes in `openuc2-frame-opm/<module>/docs/`;
- `openuc2-microfluidics/chips/leaf_chamber/README.md`;
- `openuc2-cadquery/README.md`;
- `optikit-core/DOCS/editor/optical-design-to-cubes.md`.
