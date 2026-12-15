---
title: Open and reconfigure a cube
sidebar_position: 2
description: Take a UC2 cube apart, rotate or swap the optical insert, and put it back together correctly.
---

# How to open and reconfigure a cube

*Task-oriented. You need an empty cube or a rotated mirror, eyepiece or stage.*

Every UC2 cube consists of **two halves** holding a **sliding insert** that carries
the optics (lens, mirror, sample holder…). Because the halves come apart, one cube
can play any role.

You'll typically do this when:

- a build needs an **empty cube** as a spacer (the CoreBox has no spare empty cube, so you
  take the insert out of one you don't need),
- a **mirror or lens must be rotated 90°** (e.g. the eyepiece looking upward),
- you want to see how the system works inside — which is the whole point of UC2.

## Steps

1. **Hold the lower half** of the cube and pull the **upper half straight up.** No
   tools needed for the standard cubes.

   ![The two halves of a cube are pulled apart](../kurs/img/k_auf.webp)

2. **Slide the insert out** sideways along its rails. Don't force it; if it sticks,
   wiggle gently.
3. Do what you came for: rotate the insert 90°, swap it for another one, or
   leave the cube empty.
4. **Slide the insert back in** until it seats fully, and press the upper half back
   on until the corners click flush.

   ![The insert slides into the teeth of the cube half](../kurs/img/k_einsatz.webp)

### Example: turn the Z-stage

For the hanging stage (arm down, knob to the side), take the insert out, turn it by 90° and
close the cube again.

![Open the cube with the Z-stage](../kurs/img/k_drehen_1.webp)

![Turn the insert by a quarter turn](../kurs/img/k_drehen_2.webp)

![Close the cube again](../kurs/img/k_drehen_3.webp)

*Comic on this page: Jessica Flessa. More of it: [How the cubes work](../course/0-cubes.md).*

## Getting it right

- **Check the optical axis:** after reassembly the lens/mirror centre must line up
  with the cube's face openings. A tilted insert shows up immediately as a shifted or
  smeared image — which is a great error-hunting exercise, but not what you want
  mid-experiment.
- **Which way round does a lens go?** It doesn't matter: the lenses of the current CoreBox
  have the same shape on both sides (biconvex or biconcave). Only if your box is an older
  one with plano-convex lenses, let the **curved side face the parallel light**, towards the
  distant side.
- **Don't over-squeeze.** The halves are designed to hold by friction; forcing them
  can tilt the insert.

## Why the tolerance matters (a 30-second detour)

The insert seats reproducibly to within ~0.1 mm. That's not perfectionism: a lens
tilted by a degree or displaced by half a millimetre visibly degrades the image.
Professional modular systems (cage systems, Thorlabs-style mounts) fight exactly the
same battle with steel rods — UC2 does it with printed rails and magnet/screw
kinematics. Letting students *feel* this tolerance is a feature, not a bug.

## Related

- [Build a telescope](../tutorials/build-a-telescope.md) — first build that needs empty cubes
- [Parts and parameters](../reference/parts-and-parameters.md) — what's inside each module
