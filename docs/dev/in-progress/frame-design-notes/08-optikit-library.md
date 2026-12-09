---
title: FRAME OPM modules in the optikit library
sidebar_label: optikit library entries
sidebar_position: 8
draft: true
---

# FRAME OPM modules in the optikit library

Here "OPM" is the FRAME's optics module: the exchangeable two-layer block of cubes that slides into the FRAME's base under the objective (not oblique-plane microscopy).

## Status

Work in progress, written down on 24 Nov 2026 from the design chat of 8 Oct 2026 and the library history.

- **Added on 8 Oct 2026** to optikit-library and committed the same evening (04ca4f0): 8 cube modules, 7 component records, 6 template records with their STEP and GLB meshes, and 3 OPM arrangements.
- **optikit-core fix** found while doing it (footprints and turned poses in the arrangement grouping): committed on 9 Oct (49172d2b).
- **Changed since:**
  - The 12 link files of the 8 Oct commit went in as plain text files; they were turned into symlinks on 9 Oct (b413b9c).
  - Go's design format moved every pose into an `assemblies:` tree (Go #32). The library was migrated on 22 Oct (c3fccd2, node poses checked equal to the old ones) and moved to `optikit-version: v0.1.0-alpha.1` on 23 Oct (530b216). The parts and the cells below did not change; only where the poses are written did.
  - Three more LED colours (405, 525 and 635 nm) were added beside the blue LED module on 9 Oct (b413b9c).
- **Still open:** the library-wide spelling decision for turned optics (WP-356, see [Open points](#open-points)).

## The question

On 8 Oct we were asked to derive the description of the FRAME OPM for the optikit library from the arrangement already built in CAD, to add the missing modules as parts, and to stick strictly to the Go-based design (DSN) standard. Three OPMs were wanted:

1. the **single-LED fluorescence OPM**;
2. the **folded brightfield OPM with the Hikrobot camera**;
3. an OPM with the **ToupTek camera hanging out** of the module.

The CAD starting point was `OPM - 9005 - Fluorescence 2xLED FRAME` in openUC2-CAD-new (its design is on the [LED fluorescence](./03-led-fluorescence.md) page). It has two LEDs and a combiner; the library versions use one LED.

## What optikit stores

optikit keeps four kinds of records. The OPM work touched all of them.

| Record | File | Holds |
|---|---|---|
| Component | `library/components/<id>/component.yml` | the optical facts: a lens prescription, an LED's emission, a camera's sensor |
| Template | `library/templates/<id>/template.yml` + STEP + GLB | the mechanical part from CAD: mesh, envelope, footprint on the grid, where the optic sits inside it |
| Cube module | `library/designs/<id>/module.yml` + `optikit-design.yml` | one placeable module: the template mesh plus the optic, posed in the module's own frame |
| Arrangement | `library/designs/<id>/optikit-design.yml` | a design whose parts are other designs placed on grid cells, plus plates, puzzle joints and hardware |

The grid is the openUC2 grid: 50 mm in x and y, 55 mm between cube layers. An arrangement's origin cell is the **optical-axis cell**, the one under the objective, so the module docks on the FRAME's axis. In FRAME coordinates the cells sit at x = −50, 0, 50 mm and y = −100, −50, 0 mm, and the two cube layers at z = 37 and 92 mm; in the design they are cells x = −1, 0, 1, y = −2, −1, 0 and layers z = 0 (lower) and 1 (upper). −y is the front of the FRAME.

## Go DSN: the rules that mattered

optikit has two implementations: the Go program (openUC2/optikit) and the Python service optikit-core. **Go defines the design file** (the DSN, a YAML file); optikit-core reads and writes Go's spelling with Go's meaning and may only add keys that Go ignores (optics, library facts, editor facts). Go reads design files and draws them; it never writes one back, so an extra key cannot break Go, but a key Go reads differently puts a part somewhere else. optikit-core's `DOCS/GO-SYNC.md` lists where the two agree and where they still differ. On 8 Oct it was checked against Go `e333f8d`.

"Strictly Go" meant these choices for the new files, each against a difference GO-SYNC listed at the time:

| Choice | Why (GO-SYNC on 8 Oct) |
|---|---|
| Every pose writes `rotation: kind: grid`, also the identity | a translation without `rotation.kind` was a zero matrix in Go: the part vanished (G1); a component without a pose was not drawn (G3) |
| 45° optics as `kind: euler` (extrinsic Z-X-Y degrees), as Go's own dichroic example does | our `offset-deg` fine turn on a grid seat is dropped by Go, so the mirror would lose its 45° (G2) |
| No seat variants | they were written with `offset-deg` |
| Tag `composition/cube-mounted` on every module design | Go's word for a module in a cube; `cube-module` was ours |
| Cameras carry their detector optics on the meshed primitive | a posed primitive without a `gltf` mesh made Go's `render-obj` fail for the whole design (G4) |
| GLBs in metres, stamped | glTF is metres; our older GLBs were millimetres (G6) |
| Hardware only as BOM entries (`static-models: bom: hardware/<x>.bom.yml`) | Go keeps it as a named file and lists it, without geometry |
| Subdesigns through folder links (`designs -> ..` in the arrangement, `templates -> ../../templates` in a module) | Go resolves `design:` only inside the design's folder; shared folders go through symlinks |

**Parts that leave their cell are separate primitives.** The LED's D28 cooling star sticks 6 mm out of the cube, and the kinematic dichroic insert (PRT-2033/2034 with its ZJB mount and screws) 14 mm. Left in the template mesh, they made the module's mesh larger than one cell, and the arrangement grouping (`group suggest`) then asked for a 3 × 4 top plate instead of 3 × 3. Split off as the design's own primitives, the template fits 1 × 1 and the parts are still drawn.

## The eight modules

All are `openuc2.cube.<name>`. The CAD numbers are openUC2-CAD-new assemblies; 94xx numbers are provisional.

| Module | CAD | Footprint | Contents | Component record |
|---|---|---|---|---|
| `cublend23f180` | ASS-2068 CUBLEND23F180 | 1 × 1 | plano-convex lens Ø23 mm, f = 180 mm, the tube lens (N-BK7, R 93.02 mm, 6.73 mm thick) | `openuc2.lens.cublend23f180` |
| `cubmir45_th3` | ASS-2026 CUBMIR45°TH3 | 1 × 1 | 40 × 30 × 3 mm mirror at 45°, folding in the horizontal plane | `openuc2.mirror.cubmir45_th3` |
| `cubmir45_th3ver` | ASS-9408 CUBMIR45°TH3VER | 1 × 1 | the same mirror insert turned: folds a beam coming down (−z) to −y, the cube stays upright | `openuc2.mirror.cubmir45_th3` |
| `cubfluledblu_acl25416` | ASS-9401 CUBFLULEDBLU+ACL25416 | 1 × 1 | blue LED star (SUB-0044) with an ACL25416U-A asphere 8.5 mm in front of the emitter, in a printed holder (PRT-9405/9406); beam along +y; cooling star as its own primitive | `openuc2.source.cubfluledblu_acl25416` |
| `cubkindicspl_emifil_db488_561` | ASS-9404 CUBKINDICSPL+EMIFIL_DB488-561 (kinematic base ASS-2032) | 1 × 1 | 35.6 × 25.2 mm dual-band dichroic 488/561 reflecting +y to +z, emission filter under it at the −z port; the kinematic insert as its own primitive | `openuc2.dichroic.cubkindicspl_db488_561` |
| `cubtbshold28_5` | ASS-2058 CUBTBSHOLD28.5 | 1 × 1 | holder for a Ø28.5 mm C-mount tube along y | `openuc2.mechanics.cubtbshold28_5` |
| `cubcam_mv_ce060` | ASS-2058 + 40 mm C-mount tube + Hikrobot MV-CE060-10UM + empty cube ASS-2000 | 1 × 2 | camera module: beam enters from −y, camera body inside the empty cube behind the holder (+y), sensor 31.5 mm behind the holder centre | `hikrobot.detector.mv_ce060_10um` |
| `cubcam_mtr3cmos` | ASS-2058 + 40 mm + 100 mm C-mount tubes + ToupTek MTR3CMOS | 1 × 1 | camera module: beam enters from +y, the camera sits on 140 mm of tube in front of the holder (−y), outside the grid; sensor 131.2 mm in front of the holder centre | `touptek.detector.mtr3cmos` |

Notes on the modules:

- **Meshes** were exported per component from the open OPM-9005 assembly in Inventor (PyInventor's `export_assembly_components.py`, STEP) and converted to GLB with optikit-core's `step_file_to_glb`, which writes metres and stamps the unit.
- **Two mirror modules, one component.** `cubmir45_th3` and `cubmir45_th3ver` hold the same mirror; they differ in the template mesh and in the mirror's Euler pose (0°, 90°, 135° for the horizontal fold; −45°, −180°, −180° for the vertical one).
- **The camera modules have no template of their own.** Both reuse the tube-holder template and add the tube, the camera and (for the Hikrobot) the empty cube as primitives with their own meshes. The camera primitive carries the detector's optical frame, so the sensor plane is where Go draws the camera.
- **The LED module** models the as-built emitter distance of 8.5 mm. Its review note records that a trace into the FRAME puts the best emitter distance at 7.0 to 8.0 mm (model) and that the holder should be reprinted for 7.5 mm; see [LED fluorescence](./03-led-fluorescence.md).
- **The dichroic module** reflects 470 to 495 nm and 550 to 568 nm, and its emission filter passes 500 to 545 nm and 575 to 650 nm (model). The review note says these pass bands are nominal for the DB520-620 filter, and that the face where the kinematic insert sticks out has to stay free.

## The new component records

Five records hold the optics of the cube modules (lens, mirror, LED source, dichroic, tube holder). The two cameras were new to the library:

| Record | Sensor | Pixel | Resolution | Sensor size | Notes |
|---|---|---|---|---|---|
| `hikrobot.detector.mv_ce060_10um` | Sony IMX178, rolling shutter | 2.4 µm | 3072 × 2048 | 7.37 × 4.92 mm | 6 MP mono USB3, C-mount; facts from the vendor family table (vendor table) |
| `touptek.detector.mtr3cmos` | Sony IMX533, 1 in | 3.76 µm | 3008 × 3008 | 11.3 × 11.3 mm | TEC-cooled, 80 × 80 mm body, C-mount; the sensor variant is assumed (assumed); sensor plane = C-mount flange + 17.526 mm, part z −8.87 mm |

The LED source record models the 488 nm LED as a disc of 0.56 mm radius (about 1 mm² of emitter) radiating into a 60° half-angle cone, a stand-in for a Lambertian emitter (assumed).

## The three arrangements

All three are `openuc2.opm.<name>`, written by optikit-core's `library/opm.py` (`opm_design`), the one writer for OPM arrangements. They share one skeleton:

- **3 × 3 cells in two layers** (18 cells): every cell holds a module or an empty cube (`cube_1x1`), so the block is closed.
- **Plates:** the base plate `plate_3x3` at layer 0 and the top plate `plate_3x3_port_1_2_top` at layer 2 (the cell row above the upper layer). The top plate's port is at its layout cell (1, 2), which is the axis cell.
- **27 puzzle joints** (`puzzle_1x1`): 9 in each of the three joint layers.
- **Hardware as BOM entries:** 4 × ISO 4762 M3 × 115 tie rods, 4 sleeve nuts M3 × 8 (shank 4 mm) and 1 retaining ring M37 × 0.5, from the tie-rod rule of the uc2v4 plate plan.
- The axis cell carries the tag `interface/axis`, so the configurator knows which cell docks under the objective.

### `fluo_led_hik`: single-LED fluorescence, Hikrobot camera

OPM-9005 with one LED. 55 components: 7 modules, 10 empty cubes, 2 plates, 27 joints and 9 hardware entries.

Upper layer (z = 1), excitation:

| y \ x | −1 | 0 | +1 |
|---|---|---|---|
| 0 (back) | cube | **dichroic** ASS-9404, turned 180° about z (axis cell) | cube |
| −1 | cube | cube (beam passes through) | cube |
| −2 (front) | cube | **LED** ASS-9401 | cube |

Lower layer (z = 0), detection:

| y \ x | −1 | 0 | +1 |
|---|---|---|---|
| 0 (back) | cube | **fold down** ASS-9408 | **camera body** (empty cube with the Hikrobot) |
| −1 | cube | **tube lens** ASS-2068 | **tube holder** ASS-2058 + 40 mm tube |
| −2 (front) | cube | **fold** ASS-2026 | **fold** ASS-2026 |

Light path: the LED fires +y through the empty cube into the dichroic, which reflects it up (+z) through the top plate's port into the objective. Fluorescence comes back down through the dichroic and the emission filter into the lower layer, where ASS-9408 folds it to the front (−y), through the f = 180 mm tube lens, then two 45° mirrors turn it to +x and back to +y into the camera holder. Lens centre to sensor is about 50 + 50 + 50 + 31.5 ≈ 181.5 mm (model), the f = 180 mm tube length folded into the 3 × 3.

Why these choices: the LED stands in line with the dichroic, two cells in front of it, so no combiner or extra fold is needed, and its cooling star points out of the front face (our reading: there it has air and stays reachable). The dichroic is turned 180° so that its excitation port faces the LED; its kinematic insert then sticks out of the back face, into the FRAME.

### `brightfield_hik`: folded brightfield, Hikrobot camera

The same lower layer as `fluo_led_hik`. The upper layer is all empty cubes: the axis cell is an empty cube carrying the `interface/axis` tag, and the LED cell is an empty cube too. The light comes from above the sample, so the OPM only images. 55 components: 5 detection modules, 12 empty cubes, 2 plates, 27 joints, 9 hardware entries.

### `fluo_led_touptek`: single-LED fluorescence, ToupTek camera hanging out

The same upper layer as `fluo_led_hik`. The lower layer is not folded: after the fold-down mirror and the tube lens, the beam runs straight to the front.

| y \ x | −1 | 0 | +1 |
|---|---|---|---|
| 0 (back) | cube | **fold down** ASS-9408 | cube |
| −1 | cube | **tube lens** ASS-2068 | cube |
| −2 (front) | cube | **camera module** `cubcam_mtr3cmos` (holder + 140 mm of tube, camera outside the grid) | cube |

Lens cell centre to sensor is 50 + 131.2 = 181.2 mm (model). The cooled camera's 80 × 80 mm body does not fit inside a cell, so it hangs on 140 mm of C-mount tube about 130 mm in front of the module, outside the plates. 56 components: 5 modules, 13 empty cubes, 2 plates, 27 joints, 9 hardware entries.

## Decisions

- **Derive from the CAD arrangement, not from scratch.** Modules are the CAD-new assemblies under their own names and numbers, meshes exported from OPM-9005.
- **One LED** for the fluorescence OPMs, in line with the dichroic at (0, −2, 1), not the two-LED combiner of OPM-9005.
- **Go's spelling wherever Go has one**, as in the table above: explicit grid rotations, `euler` for 45° optics, no `offset-deg`, no seat variants, `composition/cube-mounted`.
- **Split parts that leave the cell** (cooling star, kinematic insert) into their own primitives so every template fits its footprint.
- **Cameras as camera modules**: holder, tube and camera in one module, with the detector frame on the camera mesh.
- **One writer** for OPM arrangements (`opm_design`), so plates, joints and hardware follow one rule.

## Checks and traps

- **The grouping bug.** Placing these modules showed that optikit-core's `groups.cells_of` did not turn a module's footprint offsets with the module, and did not read `euler` or `quaternion` poses. Fixed in 49172d2b: the offsets turn about the origin cell with the 24 grid rotations (as the frontend already did), turned poses are normalised first, and an invalid grid rotation skips the arrangement (the OPM structure endpoint answers 422). The same fix made the test helper write its files as UTF-8; without it every on-disk arrangement test failed on Windows (cp1252).
- **Links on Windows.** The library checkout had `core.symlinks=false`, so links are plain text files there. Validation ran on a copy with the library's links materialised; flattening and tracing ran on a copy with directory junctions (no special rights needed). A junction for an arrangement's `designs -> ..` must not be made where anything walks the library recursively: it loops forever. New link files have to be staged as git mode 120000; the 8 Oct commit stored its 12 link files as text (mode 100644), which the next commit (b413b9c) corrected.
- **Do not regenerate these modules** with `library designs --apply` for now: it would write the single-optic modules back to `offset-deg` seats, which Go drops (pending WP-356).

## Open points

- **WP-356, the spelling of a turn on a grid seat.** Go's `euler` replaces the seat; optikit's `offset-deg` adds to it but Go ignores it. GO-SYNC proposes `kind: euler` with the grid seat kept beside it. Until that is decided, these modules use plain `euler` and older modules in the library still use `offset-deg`.
- **Camera facts:** the ToupTek sensor (IMX533) is assumed; the Hikrobot facts come from the vendor's family table. Both to confirm against datasheets.
- **The tube lens focal length.** The module uses R 93.02 mm in N-BK7 (f = 180 mm). In the LED fluorescence work the CAD part ASS-2068 was read with a 100 mm radius, which would be about f = 193 mm (CAD). Which one the real lens is should be checked; it changes the magnification and the camera position.
- **LED distance:** the module models the as-built 8.5 mm; if the holder is reprinted for 7.5 mm, the module and its review note need the new value.
- **Emission filter bands** are nominal.
- **The ToupTek camera hangs about 130 mm out of the front.** Whether that clears the FRAME's housing was not checked in this work.
- **No render through Go's own binary is on record** for these files; they follow Go's spelling as GO-SYNC lists it.

## Sources

- optikit-library: `library/designs/openuc2.cube.{cublend23f180, cubmir45_th3, cubmir45_th3ver, cubfluledblu_acl25416, cubkindicspl_emifil_db488_561, cubtbshold28_5, cubcam_mv_ce060, cubcam_mtr3cmos}`, `library/designs/openuc2.opm.{fluo_led_hik, brightfield_hik, fluo_led_touptek}`, the matching `library/components/` and `library/templates/` records; commits 04ca4f0, b413b9c, c3fccd2, 530b216.
- optikit-core: `DOCS/GO-SYNC.md` (the version of 4 Oct, checked against Go `e333f8d`, and today's), `src/optikit_core/library/opm.py`, `src/optikit_core/library/groups.py`, `src/optikit_core/importers/step_glb.py`; commit 49172d2b.
- PyInventor: `export_assembly_components.py`.
- openUC2-CAD-new: `OPM - 9005 - Fluorescence 2xLED FRAME` and the cube assemblies named in the module table.
- Related pages: [FRAME reference](./01-frame-reference.md), [LED fluorescence](./03-led-fluorescence.md).
