---
title: Build the finite microscope
sidebar_position: 4
description: The classical microscope — real 4× objective, Z-stage focusing, 45° mirror and eyepiece.
---

# How to build the finite microscope

*Task-oriented. You want the classical ("160 mm tube") microscope with the real 4×
objective and proper fine focusing.*

The 4× objective is a **finite-corrected** objective: it forms a real intermediate
image at a fixed distance (160 mm mechanical tube length, printed on the barrel)
which the eyepiece then magnifies.

**Magnification:** $M = M_\text{objective} \cdot M_\text{eyepiece} = 4 \cdot \frac{250\,\text{mm}}{f_\text{eyepiece}}$

The eyepiece in the CoreBox is marked `WF10X/23`: it magnifies 10× (f ≈ 25 mm). So the total is
4 × 10 = **40×**. The exact value depends on the length of your tube:
[measure it](./calibrate-magnification.md).

![](../IMAGES/MINIBOXTUTORIAL/image48.gif)
*The finite microscope in action.*

## What you need

- **Z-stage cube** with the **4× objective** screwed in
- **Sample holder cube** + sample
- **50 mm lens cube, insert rotated 90°**, or the **eyepiece cube** (viewing from above)
- 1× **45° mirror cube**
- 2–3× empty cubes (there are no spare ones in the box:
  [take the insert out](./open-and-reconfigure-a-cube.md) of lens cubes you don't need here)
- 10–11× puzzle base plates
- Torch with holder

![](../IMAGES/MINIBOXTUTORIAL/image139.jpg)
*Parts and base-plate layout.*

### The plan (side view)

![](../IMAGES/MINIBOXTUTORIAL/image2.png)
*Sample → 4× objective (on Z-stage) → empty cubes create the 160 mm tube → mirror →
eyepiece.*

## Steps

1. Click **5 base plates** in a row; put the **sample holder** at the front.

   ![](../IMAGES/MINIBOXTUTORIAL/image105.jpg)

2. Assemble the **objective cube**: thread the 4× objective into the Z-stage insert
   and close the cube around it.

   ![](../IMAGES/MINIBOXTUTORIAL/image58.jpg)
   ![](../IMAGES/MINIBOXTUTORIAL/image63.jpg)
   ![](../IMAGES/MINIBOXTUTORIAL/image86.jpg)

   :::tip Which of the two RMS threads?
   The Z-stage has two threaded positions offset by 5 mm. Stage upright, as delivered: use
   `0`. Stage turned so that its arm hangs down **through a puzzle plate** into the cube
   below: use `+5`, it makes up for the 5 mm of the plate.
   :::

3. Place the objective cube next to the sample, then **2–3 empty cubes** (they form
   the tube), and at the end the **45° mirror cube**, mirror face up.

   ![](../IMAGES/MINIBOXTUTORIAL/image128.jpg)

4. Lock the row with base plates on top.

   ![](../IMAGES/MINIBOXTUTORIAL/image62.jpg)

5. Put the **eyepiece** on top of the mirror cube — **mind its orientation**: the wide
   end marked `WF10X/23` faces your eye, the narrow barrel points down to the mirror.

   ![](../IMAGES/MINIBOXTUTORIAL/image69.jpg)

6. Illuminate the sample with the torch from some distance, look into the eyepiece,
   and focus by **turning the knob of the Z-stage** (a small gear on older boxes). For coarse adjustment, slide the
   objective in its holder or move the sample slide.

![](../IMAGES/MINIBOXTUTORIAL/Finite_Optics_result.png)
*Focused result through the eyepiece.*

## What you should notice

- **Higher magnification, smaller field of view** than the
  [infinity build](./build-the-infinity-microscope.md) — 4× objective instead of 2×.
- **Distance is not optional here:** unlike the infinity design, the tube length is
  fixed at 160 mm. Shorten or stretch it and the image degrades — that's the
  fundamental difference between the two architectures, explained in
  [How a microscope works](../explanation/how-a-microscope-works.md).
- The numbers on the objective barrel (`4x / 0.1`, `160/0.17`) all mean something:
  see [Parts and parameters](../reference/parts-and-parameters.md).

## Related

- [Your first microscope](../tutorials/your-first-microscope.md) — same optics, smartphone camera
- [Calibrate the magnification](./calibrate-magnification.md)
