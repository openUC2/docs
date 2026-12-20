---
title: Configure a miniFRAME in OptiKit
sidebar_label: Configure in OptiKit
description: Choose technique, light and camera of a miniFRAME in the OptiKit configurator, then change the cubes layer by layer in the editor.
---

# Configure a miniFRAME in OptiKit

OptiKit is openUC2's design program for cube setups. It runs in the browser. Version 3 has a configurator for the FRAME and the miniFRAME: you choose what you want to image, and it puts the matching optical engine together in 3D. After that you can open the result in the editor and exchange single cubes.

:::note
This page describes OptiKit version 3 as of December 2026. It is still being developed, so single steps may look different. If you do not have access yet, write to [info@openuc2.com](mailto:info@openuc2.com).
:::

## Choose a ready engine

You do not need an account for this part.

1. Open the **FRAME** tab in the top bar.
2. Under **Model**, choose **miniFRAME**.

![The Model step of the configurator: FRAME or miniFRAME, with the optical engine in 3D on the left](./miniFRAME/optikit_model.webp)

3. Go through the steps with **Next**. The 3D view follows your choice and highlights the parts you are choosing.

| Step | What you decide |
|---|---|
| **Technique** | brightfield or LED fluorescence |
| **Excitation light** (fluorescence only) | the colour of the LED; the dichroic and the emission filter are picked to match. **Choose by fluorophore** starts from your dye |
| **Camera** | a small camera inside the engine, or a larger one in front of it. A label tells you whether the pixels are fine enough for the objective |
| **Additional** | the country, for the right power plug |
| **Summary & quote** | the parts list; request a quote or save the design |

![The excitation step: LED colour, dichroic and filters, with the two cubes concerned highlighted in 3D](./miniFRAME/optikit_excitation.webp)

Further down in the **Excitation light** step, a table shows for every wavelength whether light source, dichroic and camera work together.

The configurator gives you the **optical engine**: cubes, plates and camera. The stage, the objective, the illumination arm and the controller are not part of it. Add them in the editor, or write them into the notes of your request.

## Change it in the editor

**Open in editor** turns the configuration into a design of its own. For this you log in or create an account.

The engine is made of layers, shown at the bottom right:

| Layer | Contents |
|---|---|
| `z0` | lower cube layer: mirror, tube lens, camera |
| `z1` | upper cube layer: light source, dichroic and filters |
| `z2` | top plate, and everything that stands on it |

### Exchange a cube

1. Click the layer, for example `z1`, and switch to **2D**. You now see only this layer from above.
2. Click the cube, then the bin in the small toolbar next to it.
3. Open the **Parts library** on the left and search, for example for `160`.
4. Click the part, then click the empty cell. **Esc** stops placing.

![The upper layer from above in the 2D view: the filter cube at the back, the new lens cube at the front](./miniFRAME/optikit_layer.webp)

*The upper layer after the exchange: the LED at the front has been replaced by the f = 160 mm lens.*

Use the 2D view for this. In 3D it is easy to hit the cell next to the one you want.

### Add the stage

Choose layer `z2`, search the parts library for `stage` and place the **Motorized XYZ stage** on the top plate.

![The optical engine in the 3D view with the motorised XYZ stage on the top plate and the parts library open](./miniFRAME/optikit_stage.webp)

The library also has sample holders, the illumination board with the ring LEDs and the mainboard in its case.

### Save

The design is saved in your browser. **Bill of materials** in the left sidebar lists all parts. With **Save as design** in the configurator you get the design as a file (`.dsn`) that you can send to others.

## What does not work yet

| You want | Do this for now |
|---|---|
| The laser miniFRAME, as for [STORM](./03_miniFRAME_STORM.md) | **Laser fluorescence** cannot be chosen yet. Start with **LED fluorescence**, then replace the LED with the lens in the editor. Write the laser, its wavelength and the filters into your request. |
| A large cooled camera that is not in the list | Choose the larger camera in the list and name your model in the notes. |
| Plates in another size | The configurator uses 3 × 3 cubes. Ask us for other sizes, such as the plate with the tongue for a long camera tube. |

## From the design to the instrument

The configurator builds the same engine for the miniFRAME and for the FRAME. If you choose **FRAME** under **Model**, you see the engine inside the complete microscope and can also choose objectives, illumination arm and sample holder. So you can start with a miniFRAME and [move its engine into a FRAME](./04_miniFRAME_into_FRAME.md) later.
