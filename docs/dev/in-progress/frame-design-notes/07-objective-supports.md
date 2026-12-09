---
title: Objective supports at parfocal heights
sidebar_label: Objective supports
sidebar_position: 7
draft: true
---

# Objective supports at parfocal heights

## Status

Work in progress, written down on 24 Nov 2026 from the design chat of 9 Oct 2026 and the code it left behind.

- **Generator (CadQuery):** `uc2v4/frame_objective_support.py` in openuc2-cadquery, committed in 35febff and released as tag **v0.8.0** (9 Oct 2026). Its check script passes all nine rules today (re-run on 24 Nov).
- **Wizard (optikit-core):** the generator wrapper, the objectives step with the side view and the per-slot editors, committed in 056ade9b (9 Oct 2026). optikit-core pins openuc2-cadquery to the v0.8.0 tag since 6a38c07d (19 Oct).
- **Library:** the four SOPTOP objective records now say `thread: RMS` (optikit-library 053ce9a, 19 Oct).
- **Not done:** no print of a generated support is on record; the parfocal distances in the objective records are still vendor-table values marked "confirm" (see [Open points](#open-points)).

## The question

The FRAME configurator in optikit already offered a printed adapter between the objective and the FRAME's objective sled, but only one generic spacer. On 9 Oct we were asked for a better wizard for a set of objectives in the FRAME, for a sled with one or two objective positions:

- generate the support with the thread the objective actually has (RMS, M25, or whatever it is);
- take each objective's parfocal distance (thread shoulder to object plane) into account and pick a height for each support so that both objectives focus in the same plane;
- in the wizard, let the user override the parameters in a text field, reset them to the defaults, and generate the part;
- show the one or two objectives side by side in a diagram, relative to the sample;
- put the geometry into openuc2-cadquery and wrap it as an optikit generator.

Follow-ups the same day: tag v0.8.0 was added to openuc2-cadquery, the SOPTOP objectives have RMS threads (the records said M25x0.75), and wizard edits that are not saved into the configuration are the intended behaviour.

## What sits under an objective

The FRAME is inverted: the objective points up at the sample and stands on a printed support, and the support is screwed to a sled. We measured both parts in the Inventor CAD (read through Apprentice and a STEP export) before writing any code, so that the generator rebuilds the existing part rather than inventing a new one.

**The sled** (`FR110 - 0401 - Kinematic mount objectives`):

| Feature | Value |
|---|---|
| Plate | 66 × 36 mm, 5 mm thick (CAD z 7.5 to 12.5) |
| Slots | two, 29.8 mm apart (x = ±14.9 mm) (CAD) |
| Slot bores | one plain Ø21 mm, one tapped M25x0.75 (core Ø24.19 mm) (CAD) |
| Screw holes | two M2.5 per slot, on r = 16.0 mm at 55° and 235° (CAD) |
| Second slot | its screw pair is the first one mirrored, which is the same pair turned 70° (CAD) |

Because the screw pair of the second slot is the first pair turned by 70°, **one support part fits either slot**; it is simply turned 70° in the second one. The generator therefore makes one part per objective, not one per slot.

**The support** (`FRAME - 0402 - Support objective Plan 4x - A`, 16.4 mm tall, and `FRAME - 0408 - Support objective SOPTOP Plan 20x`, 12.4 mm tall; both derived from `FRAME - 4000 - Kinematic objective mount - master`):

| Feature | Value |
|---|---|
| Flange | 5.2 mm thick; outline = the tangent hull of the Ø25.4 mm boss and two lugs of r = 2.75 mm (CAD) |
| Screw holes | Ø2.9 mm in the lugs, for ISO 4762 M2.5 screws whose heads (Ø4.5 mm) sit on the flange (CAD) |
| Boss | Ø25.4 mm from the sled up to the objective's shoulder (CAD) |
| Bore | Ø20.5 mm all the way through (RMS major Ø 20.32 mm + 0.18 mm) (CAD) |
| Thread | RMS in the top 4.5 mm of the bore, modelled as a coil thread (CAD) |
| Finish | 0.2 mm chamfers; a label engraved on the side of the boss (CAD) |

The support's height is the distance from the sled's top face to the objective's shoulder. With the 16.4 mm support and a parfocal distance (PF) of 45 mm the focus lies

$$
16.4\ \text{mm} + 45\ \text{mm} = 61.4\ \text{mm}
$$

above the sled top. In the CAD frame that is the sled top at z = 12.5 mm, the shoulder at 28.9 mm and the focus at 73.9 mm. **61.4 mm is the FRAME's focal plane** as built today, and the wizard keeps it as its default so that existing PF-45 supports stay valid.

The generator uses its own frame: the sled top is z = 0, the slot axis is +z through the origin, and the objective's shoulder sits at z = height. Everything below is in that frame.

## Rebuilding the support as a parametric part

`uc2v4.frame_objective_support` rebuilds the CAD part with the thread, the height and the boss as parameters:

- **Flange:** the same tangent hull (boss circle, two lug arcs, four tangent lines), 5.2 mm thick, with the two Ø2.9 mm holes at r = 16 mm, 55° and 235°.
- **Boss:** Ø25.4 mm by default, or the bore plus two 2 mm walls when the thread is wider; chamfered at the top.
- **Bore:** the thread's major Ø plus 0.18 mm, straight through, with a small entry chamfer.
- **Thread:** printed in the bore, from a 1 mm plain lead under the top face down over the objective's own thread length (the engagement). The plain lead keeps the first printed turn away from the top edge and leaves room for the short unthreaded neck many objectives have under the shoulder (our reading of the CAD; the parameter is `lead_mm`).
- **Screw pockets:** when the boss gets so wide that it would cover the M2.5 heads (boss radius above 16 − 2.25 − 0.25 = 13.5 mm), Ø5.2 mm pockets are cut from the top down to the flange so a driver reaches the screws.
- **Label:** engraved 0.6 mm deep, 4.5 mm tall, on the side of the boss facing −y. It is left off when there is no room above the flange, and a missing font skips the label with a warning instead of failing the part.
- **One solid:** the build refuses to return anything but a single solid.

The plan step (`plan_objective_support`) runs before any geometry and either returns the dimensions and warnings or refuses with a reason. The refusals are the same ones the wizard shows:

- the boss leaves less than 1 mm around the bore;
- the height is below the minimum, which is the larger of the flange (5.2 mm) and the thread plus its lead;
- the bore reaches the sled's M2.5 screws: less than 0.6 mm of wall between the bore and a screw pocket.

Warnings (the part still builds): less than 1.2 mm of wall to a pocket; a boss wider than 29.3 mm (no room for a support in the neighbouring slot, 29.8 mm away); no room for the label; an objective thread longer than the support (it would reach into the sled).

## Threads the support knows

The table is `OBJECTIVE_THREADS` in the generator. Any other thread can be typed as `M<Ø>x<pitch>` or `W<Ø>x<pitch>` (typical length 5 mm), and `W0.8"x1/36"` is accepted as RMS. The bore, boss and wall columns are what the plan reports for each row (model).

| Thread | Major Ø (mm) | Pitch (mm) | Typical length (mm) | Bore Ø (mm) | Boss Ø (mm) | Wall bore to screw pocket (mm) | Result |
|---|---|---|---|---|---|---|---|
| RMS (0.8 in × 36 tpi) | 20.32 | 0.706 | 4.5 | 20.50 | 25.4 | no pockets needed | builds; same bore and boss as FRAME-0402 |
| M25x0.75 | 25.0 | 0.75 | 5.0 | 25.18 | 29.18 | 0.81 | builds, with pockets; thin-wall warning |
| M26x0.706 | 26.0 | 0.706 | 5.0 | 26.18 | — | 0.31 | refused |
| M27x0.75 | 27.0 | 0.75 | 5.0 | 27.18 | — | −0.19 | refused |
| M32x0.75 | 32.0 | 0.75 | 5.0 | 32.18 | — | −2.69 | refused |
| C-mount (1 in × 32 tpi) | 25.4 | 0.794 | 4.0 | 25.58 | 29.58 | 0.61 | builds, with pockets; thin-wall and no-neighbour warnings |

**Why M26, M27 and M32 are refused.** The pocket for an M2.5 head is Ø5.2 mm around a screw at r = 16 mm, so its inner edge is at r = 13.4 mm. An M26 bore has a radius of 13.09 mm, which leaves 0.31 mm of plastic between the objective's thread and the screw head; M27 and M32 bores cut into the pocket. We set the limit at 0.6 mm of wall. Below it a printed part is not a part, and the honest answer is "this thread needs another sled, with the screws further out", not a support that looks fine on screen and breaks on the bench. No such sled has been designed.

## The printed thread

The earlier generator bored the objective's thread at its major Ø and left it to be chased or tapped after printing. The new support prints the thread, so the part can be used straight off the printer.

- **Form:** 60° (flanks 30° from the radial direction) with a 0.1 mm flat at the crest. Metric and C-mount threads are 60° threads; RMS is a 55° Whitworth thread (standard), which the 60° form takes with the clearance below.
- **Depth:** by default the deepest 60° form the pitch can carry without neighbouring turns touching, keeping 10 % of the pitch free:

  $$
  d = \frac{0.9\,p - 0.1\ \text{mm}}{2\tan 30^\circ}
  $$

  This gives 0.463 mm for RMS, 0.498 mm for M25x0.75 and 0.532 mm for C-mount (model).
- **Clearance:** the bore is 0.18 mm over the major Ø (RMS: 20.32 → 20.5 mm, as in the CAD), and the printed crests end at Ø19.57 mm (RMS), Ø24.18 mm (M25x0.75) and Ø24.52 mm (C-mount) (model). For RMS that is about 0.08 mm per side clear of the nominal minor Ø of the objective's thread, about 19.42 mm (standard).
- **Construction:** the thread ridge is built from ruled surfaces between four helices and fused into the bore. A swept profile gives OCC a solid that its booleans mishandle; the ruled version fuses and cuts cleanly. The helper `internal_thread` in `opm_launch_holder.py` had 45° flanks only; it got a `flank_deg` parameter for this part (45° stays the default for its older users).

## The parfocal solve

All objectives on the sled should focus in one plane, so that switching objectives only needs a small refocus. With $h_i$ the support height of slot $i$, $\mathrm{PF}_i$ its objective's parfocal distance and $L_i$ the objective's thread length, the focus of slot $i$ sits at $h_i + \mathrm{PF}_i$ above the sled top. The solve (`parfocal_heights` in Python, `objectiveSupports` in the wizard) does three things.

**1. Each support has a minimum height**, set by the flange or by the thread plus its 1 mm lead:

$$
h_{\min,i} = \max\left(5.2\ \text{mm},\ L_i + 1\ \text{mm}\right)
$$

**2. The common plane** is the FRAME's 61.4 mm, or higher if an objective cannot reach it even on its lowest support. A plane typed by hand replaces this rule.

$$
P = \max\left(61.4\ \text{mm},\ \max_i \left(h_{\min,i} + \mathrm{PF}_i\right)\right)
$$

**3. Each height rounds down** to a 0.1 mm step:

$$
h_i = 0.1\ \text{mm} \cdot \left\lfloor \frac{P - \mathrm{PF}_i}{0.1\ \text{mm}} \right\rfloor
$$

Rounding down puts a focus at most 0.1 mm *below* the plane, never above it. A taller support moves the objective closer to the sample, so rounding up could let an objective that is switched in touch a sample sitting closer than its working distance (WD). Rounding down cannot. The old spacer used 0.5 mm steps.

The wizard also reports where each objective's front ends, $h_i + \mathrm{PF}_i - \mathrm{WD}_i$, which is what the side view draws.

### Worked example: a 4x and a 20x

| | Plan 4x | SOPTOP Plan 20x | | Plan 4x | Plan APO 20x |
|---|---|---|---|---|---|
| Thread | RMS | RMS | | RMS | M25x0.75 |
| PF (mm) | 45 (vendor table) | 45 (vendor table) | | 45 (vendor table) | 60 (CAD) |
| WD (mm) | 17.3 (vendor table) | 3.0 (vendor table) | | 17.3 (vendor table) | 1.0 (vendor table) |
| Thread length (mm) | 4.5 | 4.5 | | 4.5 | 4.9 (generator example) |
| $h_{\min}$ (mm) | 5.5 | 5.5 | | 5.5 | 5.9 |
| $h_{\min} + \mathrm{PF}$ (mm) | 50.5 | 50.5 | | 50.5 | 65.9 |
| Plane $P$ (mm) | 61.4 | 61.4 | | 65.9 | 65.9 |
| Support height (mm) | **16.4** | **16.4** | | **20.9** | **5.9** |
| Objective front (mm) | 44.1 | 58.4 | | 48.6 | 64.9 |

**Case A, two PF-45 objectives:** both need far less than 61.4 mm, so the plane stays at the FRAME's 61.4 mm and both supports come out at 16.4 mm, exactly the existing FRAME-0402. This is the pair the FRAME ships with today, and the check script tests that it reproduces the CAD height.

**Case B, a PF-60 objective next to a PF-45 one:** the Plan APO 20x in the CAD measures 59.1 mm from shoulder to front lens, which with WD 1 mm is a PF-60 objective (CAD). Its lowest possible support is 5.9 mm (4.9 mm of M25 thread plus the 1 mm lead), so its focus cannot come lower than 65.9 mm. The plane rises to 65.9 mm, the 4x gets a 20.9 mm support to match, and the sample (the stage) has to sit 4.5 mm higher than on today's FRAME. The APO's support has screw pockets, a 0.8 mm wall warning and no room for its label. If the plane is forced to 61.4 mm by hand, the wizard raises the APO support to its 5.9 mm minimum and warns that this objective then focuses 4.5 mm above the plane.

![Side view of two objectives on the FRAME sled with their supports and the common focal plane, for two PF-45 objectives (left) and a PF-45 4x next to a PF-60 20x (right)](./img/07-objective-supports/parfocal-side-view.png)

*Side view along the slot row, to scale, computed with `parfocal_heights` and `plan_objective_support` from v0.8.0. Blue: support in section (white dots: the printed thread). Hatched: the objective's thread. Grey: the objective, with schematic barrels (Ø24 mm and Ø32.5 mm, the generator's example values) from the shoulder to the front lens at PF − WD. Orange: each focus and the common focal plane. Both sled holes are drawn Ø21 mm. Left: both supports 16.4 mm, plane 61.4 mm. Right: supports 20.9 mm and 5.9 mm, plane 65.9 mm, 4.5 mm above the FRAME default.*

## The wizard in optikit

The supports live in step 2 of the FRAME configurator, **Objectives**. Step 1 picks the objective changer, which sets the number of slots (one or two); step 2 picks one objective record per slot and then shows the supports panel (`ObjectiveSupports.tsx`):

1. **Focal plane field.** "Focal plane above the sled (mm)". Empty means automatic, and the helper text shows the automatic value and the FRAME default of 61.4 mm. Typing a number sets the plane by hand; the **Automatic** button clears it again.
2. **Side view** (`ParfocalDiagram.tsx`). Drawn to scale along the slot row: the sled (top = 0), each support with its height, the objective's thread zone, the objective barrel from the shoulder to its front, the WD as a dashed line to the focus, and the sample / focal plane. A focus within ±0.15 mm of the plane is drawn in the accent colour, one further off in the warning colour, and a slot without a PF in the record is marked "PF unknown". When the plane is not 61.4 mm, the FRAME default is drawn as a second line with the stage shift ("stage +4.5"). With two slots the axes are ±14.9 mm; if two barrels or two bosses overlap at that pitch, both are drawn red and an alert says the slots are 29.8 mm apart.
3. **One card per filled slot** with the generator parameters as JSON in a text field. The defaults come from the objective record: the thread, the solved height, a label from the magnification, and the objective facts the solve used. For the SOPTOP 4x the default is:

   ```json
   {
     "thread": "RMS",
     "height_mm": 16.4,
     "label": "4x",
     "objective": {
       "parfocal_mm": 45,
       "working_distance_mm": 17.3,
       "thread_length_mm": 4.5,
       "barrel_diameter_mm": 24.3
     }
   }
   ```

   The thread length comes from the thread table and the barrel Ø is the thread's major Ø plus 4 mm, because the records do not carry either.
4. **Live dry run.** While you type, the text is parsed (a JSON error shows under the field), and 400 ms after the last change the parameters go to the service's dry run, `POST /v1/generate/plan`, which runs the generator's plan step without building anything. The card shows **builds** or **refused**, the focus height, and each refusal reason or warning. The side view redraws from the edited parameters.
5. **Reset to defaults** throws the edits away. **Generate STEP** and **STL** build the part on the server and download it as `frame-objective-support-slot1-4x-16.4mm.step` (slot, label, height). Both buttons are disabled while the plan refuses.

Edits live only in the page. They are not written into the saved FRAME configuration, so reopening the configurator gives the solved defaults again. This was confirmed as wanted in the chat. Our reading: the supports follow from the objectives, so a hand edit is a one-off for one print, not a property of the configuration.

The wizard runs the solve in TypeScript (`model.ts`: `objectiveSupports`, `supportMinHeight`, `supportGeometry`, `threadFacts`, `parseSupportParams`, `slotX`) with the same rule and constants as the Python `parfocal_heights`; the generator's dry run is what decides whether a slot builds.

## The generator in optikit-core

`generators/frame_objective_support.py` is a thin wrapper around the openuc2-cadquery module:

- `plan(params)` returns the plan report (thread, bore, boss, minimum height, pockets, thread z range, focal plane, objective front, warnings) or raises the refusal as a `ValueError`; `build(params)` returns the CadQuery solid.
- Unknown parameters are rejected, and `objective` accepts only `parfocal_mm`, `working_distance_mm`, `thread_length_mm` and `barrel_diameter_mm`.
- `frame_objective_support.params.json` is the parameter schema with ranges (for example `height_mm` 1 to 80 mm, `fit_clearance_mm` 0 to 1 mm) and a 40 × 40 × 70 mm envelope.
- It is a FRAME part, not a cube holder, so it has no `holds` block.
- It needs openuc2-cadquery 0.8 or newer. The service pins the v0.8.0 tag archive in `pyproject.toml` and in the `Dockerfile`.

It replaced `objective_spacer.py`: a plain ring with a spigot that screwed into an M25 thread in the sled, threads bored plain at their major Ø, heights in 0.5 mm steps. The sled's plain Ø21 mm slot has no thread for such a spigot, which is one reason the spacer had to go; the other is that the new part is the FRAME's own support, so a generated 16.4 mm RMS support is the part already in use.

## Checks

**openuc2-cadquery, `check_frame_objective_support.py`** (nine rules, all pass with v0.8.0):

- RMS: Ø20.5 mm bore and Ø25.4 mm boss as in FRAME-0402; the screw heads sit beside the boss; the lugs reach y = 15.86 mm and the top is at 16.4 mm.
- M25 at 8 mm: the wider boss gets screw pockets and stays one solid.
- M32 is refused; a support below flange plus thread is refused.
- The label is engraved (checked by face count and solid validity, not by volume; see the traps below).
- Two PF-45 objectives give the CAD's 16.4 mm; PF 45 + PF 60 give one plane at 65.9 mm with heights 20.9 / 5.9 mm.
- With `--cad <STEP> <height>` the script also compares a CAD support with the model at that height: same bounding box within 0.05 mm, and a symmetric difference below 6 % of the CAD volume (thread form and label account for the rest). The difference is measured by classifying points on a grid inside both solids, because OCC's boolean between the CAD's coil thread and ours fails.

**optikit-core, `tests/test_frame_objective_support.py`:** the 4x plan equals the CAD part (bore 20.5 mm, boss 25.4 mm, minimum 5.5 mm, no pockets, focal plane 61.4 mm, front 44.1 mm); low heights, unknown keys, bad objective keys and M32 raise `ValueError`; an M25 support at 9 mm is one solid from z = 0 to 9 mm; the service's dry run says `fits: true` for the 4x and `fits: false` for a 3 mm support.

**Frontend (vitest):** `model.test.ts` covers the solve (plane, rounding, the minimum-height raise with its warning), `threadFacts` and `parseSupportParams`; `parfocalDiagram.test.tsx` checks that both slots, both supports and both foci are drawn, and that a focus off the plane and colliding objectives are flagged.

## Traps worth knowing

- **OCC `Volume()` is wrong** once the ruled-helix thread meets the label engraving; the mesh volume is right. Check such parts by faces, validity or the STL, not by `Volume()`.
- **OCC booleans fail** between a CAD coil thread (from Inventor STEP) and the generated thread, so comparisons against CAD go through point sampling.
- **Swept thread profiles** give solids that OCC booleans mishandle; build threads from ruled surfaces between helices.
- **Apprentice cannot read part parameters** (`E_NOTIMPL`) and gives a range box only through the surface bodies, so CAD dimensions were measured on geometry and STEP exports, not read from the parameter table.
- **Console scripts bypass editable overlays.** In a `uv run --with-editable ...` environment the `pytest` and `optikit-core` entry points can load the installed package instead of the overlay; `python -m pytest` and `python serve.py` load the right one.
- **vitest on Windows** hits `EMFILE` (too many open files) when a test imports a component that pulls in `@mui/icons-material`. Keep the tested helpers in `model.ts`, away from the components.

## Decisions

- **Rebuild the FRAME's own support, not a new adapter.** The generated part is FRAME-0402 with parameters, so a default RMS support is the part already in use, and the CAD can be compared against the model.
- **One part per objective, valid in either slot.** The second slot's screw pair is the first turned 70°.
- **Print the thread** (60° form, deepest the pitch allows, 0.18 mm over the major Ø) instead of boring it plain for tapping.
- **Refuse threads that collide with the sled's screws** (M26 and wider) instead of generating a part with less than 0.6 mm of wall.
- **Keep 61.4 mm as the default plane** and raise it only when an objective needs it; round heights down to 0.1 mm so no objective ends up closer to the sample than its WD.
- **Wizard edits are not saved.** Confirmed in the chat.
- **SOPTOP objectives are RMS.** The records were corrected from M25x0.75 to RMS.
- **openuc2-cadquery v0.8.0** carries the generator; optikit-core pins that tag.

## Open points

- **Parfocal distances are unconfirmed.** Every objective record states PF 45 mm with the review note "facts from the vendor table — confirm against current vendor data". Until they are confirmed against vendor datasheets or measured, the solved heights are only as good as these numbers.
- **The Plan APO 20x record contradicts the CAD.** The record (`openuc2.objective.special_20x`, M25x0.75, NA 0.75, WD 1 mm) says PF 45 mm and a 180 mm tube lens; the CAD model of the Plan APO 20X measures 59.1 mm from shoulder to front lens, which is a PF-60 objective (the 60 mm class usually comes with a 200 mm tube lens). With PF 60 the whole plane moves up 4.5 mm (case B above).
- **FRAME-0408 is 12.4 mm tall, not 16.4 mm.** If the SOPTOP Plan 20x were PF 45 like the 4x, a parfocal pair would need 16.4 mm under both. Either the SOPTOP 20x is not PF 45, or the CAD pair is not parfocal. The SOPTOP 20x's shoulder-to-front length has not been measured; it should be, before the wizard's 16.4 mm is printed for it.
- **Can the FRAME's stage take a higher plane?** A PF-60 objective raises the plane by 4.5 mm. Whether the stage and sample holders have that range has not been checked.
- **Nothing printed yet.** The 60° printed thread on a 55° RMS objective, and the 0.6 to 0.8 mm walls next to the screw pockets of M25 and C-mount supports, need a test print.
- **Wider threads need another sled.** M26, M27 and M32 objectives need the M2.5 screws further out than r = 16 mm. Not designed.
- **The tapped M25 slot.** One slot of the sled is tapped M25x0.75. Whether an M25 objective could screw straight into it, without a support, was not examined.

## Sources

- openuc2-cadquery: `uc2v4/frame_objective_support.py`, `check_frame_objective_support.py`, `uc2v4/opm_launch_holder.py` (`internal_thread`), README section "FRAME objective supports"; commit 35febff, tag v0.8.0.
- optikit-core: `generators/frame_objective_support.py` and `.params.json`, `tests/test_frame_objective_support.py`, `frontend/src/frameConfigurator/ObjectiveSupports.tsx`, `ParfocalDiagram.tsx`, `model.ts`, `steps.tsx`, `CHANGELOG.md` ("FRAME objective supports: the CAD's part, parfocal per slot, editable in the wizard"); commits 056ade9b and 6a38c07d.
- optikit-library: `library/components/openuc2.objective.*/component.yml` (thread, PF, WD); commit 053ce9a.
- FRAME CAD: `FR110 - 0401 - Kinematic mount objectives`, `FRAME - 0402 - Support objective Plan 4x - A`, `FRAME - 0408 - Support objective SOPTOP Plan 20x`, `FRAME - 4000 - Kinematic objective mount - master`, `FRAME - 4002 / 4008` (objective with mount), and the objective models `BUY - Objective - Plan 4x`, `BUY - Objective - SOPTOP - Plan 20x`, `BUY - Objective - Plan APO 20X`.
- Related pages: [FRAME reference](./01-frame-reference.md) for the stand itself.
