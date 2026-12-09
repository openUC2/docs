---
title: FRAME design notes (draft)
sidebar_label: Overview
sidebar_position: 0
draft: true
---

# FRAME design notes, October 2026 (draft)

:::caution Not for publication yet
These pages are working notes. Every page is marked `draft: true`, so a production build of the docs leaves them out;
they only show up with the local development server (`npm start`). Part numbers are provisional, nothing here is a
build instruction, and several designs have not been printed or tested.
:::

In early October 2026 one design series worked through several add-ons for the FRAME microscope, plus one microfluidic
chip. For each one we modelled the light first, then built native, parametric parts in Inventor and checked them against
the FRAME's own CAD. These notes keep everything that came out of it, in more depth than the short status pages under
[Work in progress](../README.md): ray paths and the reasoning behind them, the CAD arrangements, measured facts, checks,
decisions with their reasons, and the open points. Where a design changed after that series, the page says so.

## The pages

| page | what it covers | state reached |
|---|---|---|
| [FRAME reference](./01-frame-reference.md) | the FRAME geometry the modules were designed against: slot, plates, axis openings and the NA they allow, OPM rail and sled, side port, cube facts | measured in the FR110 CAD |
| [Focus lock](./02-focus-lock.md) | a 30 mm flat triangulation focus lock with a Pi Zero 2 W and a Pi camera: principle, sensitivity, error budget, three CAD rounds, lock and centring, electronics and software | three CAD rounds; not printed |
| [LED fluorescence](./03-led-fluorescence.md) | LED epi-illumination for the FRAME OPM: etendue, critical against Koehler illumination, the FRAME's apertures, the layout in cubes, a design study, a liquid light guide engine, DIY multi-LED options | analysis plus a CAD layout in the library |
| [Three-LED combiner](./04-three-led-combiner.md) | three LED stars and two dichroic plates in one cube, all colours on the same path | first version 9 Oct, revision A 17 Oct |
| [Camera module](./05-camera-module.md) | ToupTek (later Andor) camera with a sensor-facing Nikon 4x on the OPM sled, quick to swap | two CAD rounds |
| [Display sidecar](./06-display-sidecar.md) | a tiltable holder for the 7-inch Pi display in the side port | built; tilt range checked |
| [Objective supports](./07-objective-supports.md) | supports generated per objective thread at heights that put all foci in one plane, and the wizard for them | generator released (uc2v4 0.8.0), wizard in optikit |
| [optikit library entries](./08-optikit-library.md) | the FRAME OPM modules and arrangements described for optikit | entries in the library |
| [Leaf chamber chip](./09-leaf-chamber.md) | a printed microfluidic slide with a closable chamber for a leaf, flushed through Luer ports | printed once, variant B chosen, clearances opened |
| [Method and tools](./10-method.md) | how all of these were designed and checked | - |

## Found while writing these notes

Collecting everything in one place showed a few places where files, notes and CAD disagree. Each is explained on its
page; settle these before printing or ordering anything:

- **Focus lock:** the body file was edited after the last build (volume 92.0 → 87.0 cm³, same outer box). The STEP, STL
  and figures still show the earlier state. The 3D path model also found that the dichroic's coated face sits 0.74 mm off
  the axis.
- **LED fluorescence:** after the asphere-coefficient fix the best LED-to-condenser distance is 7.0-8.0 mm. The printed
  holder and some older notes still use 8.5 mm, which gives about 68 % instead of about 100 % of the reachable light at 4x.
- **Leaf chamber:** the chip and plug files were changed on 12 October without a matching parameter set, and the STL
  files show a third state. Rebuild from the script before printing.
- **Objective supports:** the existing support for the SOPTOP 20x (12.4 mm tall) does not match the parfocal solve for a
  45 mm parfocal objective (16.4 mm). Either the objective's parfocal distance or the support is wrong. The library
  record of the Plan APO 20x (parfocal 45) also disagrees with its CAD (parfocal 60).
- **Camera module:** the README's suggested fix for the clash with the FRAME-0103 latch block (`plate_y1=26`) would cut
  into the ring pocket and remove two bracket bolts, and the bracket may touch the block's bottom by 1 mm (unchecked in
  Inventor). The advice to open the objective thread to 0.3 mm conflicts with the design check (maximum 0.256 mm).
- **Display sidecar:** parts were saved again after the build record; re-export before printing. At 60° the carrier
  reaches x ≈ 260 (not 250), and the geometric tilt limit is about 66°.
- **Tube lens f180 (ASS-2068):** one source reads the CAD radius as 100 mm (about f 193), the library module uses
  93.02 mm (f 180).

## Conventions on every page

- **FRAME frame:** z up, optical axis at x = y = 0, +y into the frame, mm, z = 0 on top of the base plate. A module's own
  frame is stated on its page.
- **Where a number comes from:** (CAD) measured in the Inventor model, (model) simulation or trace, (datasheet),
  (assumed). A measurement on a real unit beats all of them.
- **Names** follow the openUC2 CAD library (`ASS`, `PRT`, `BUY`, `FRAME`, `OPM`); new numbers are provisional.
- **Dates** are the dates of the design rounds; "later" sections describe changes after the October series.
