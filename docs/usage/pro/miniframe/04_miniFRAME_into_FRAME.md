---
title: Move the optical engine into the FRAME
sidebar_label: Into the FRAME
description: What you take off the miniFRAME, how the optical engine slides into the FRAME, and what to calibrate afterwards.
---

# Move the optical engine into the FRAME

The optical engine of the miniFRAME, two plates with the cubes between them, fits into the FRAME. There it takes the place of the FRAME's own optics drawer. You keep the light path you have built and get a motorised stage for whole well plates, two objectives and an automatic focus.

<video controls muted loop playsInline width="100%" poster={require('./miniFRAME/into_frame_poster.webp').default}>
  <source src={require('./miniFRAME/into_frame.mp4').default} type="video/mp4" />
</video>

*The stage and the illumination arm come off, the engine slides into the FRAME.*

The same step on real instruments:

<iframe width="560" height="315" src="https://www.youtube.com/embed/41OIpK6xs8s?si=BA6UXgL7kI0CMD54" title="From the miniFRAME to the FRAME" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

## What moves and what stays

| Part of the miniFRAME | Goes into the FRAME? | In the FRAME instead |
|---|---|---|
| Bottom plate, both cube layers, top plate | **yes**, in one piece | - |
| Camera | **yes**, stays on the engine | - |
| Laser | **yes**, see [step 5](#5-connect-the-cables) | - |
| XYZ stage and sample holder | no | motorised XY stage and focus drive |
| Objective and its holder | no, but you can screw the objective into the FRAME | slider with two objectives |
| Illumination arm | no | the FRAME's lamp arm |
| Controller with Raspberry Pi | no | the FRAME's electronics box |

## Check first whether it fits

- **Plates:** the engine needs the base plate with 3 × 3 cubes, with or without the tongue at the front. With the tongue it sticks out of the FRAME by about 8 cm.
- **Height:** the engine is 125 mm high. Above it, only about 4 mm are free at the narrowest point. **Nothing may stand on the top plate:** no puzzle pieces, no screw heads, no holders.
- **Laser lens:** does a lens in the upper layer focus a laser into the back of the objective? Then it has to move by one cube, see [step 3](#3-laser-only-move-the-lens-one-cube). With brightfield or LED fluorescence you leave the cubes as they are.

## 1. Switch off

1. Save your recordings and shut down the Raspberry Pi.
2. Switch the laser off at its driver and pull its plug.
3. Disconnect the 12 V supply of the miniFRAME and of the FRAME.
4. Unplug the cables of the camera, the motors and the LED ring.

## 2. Clear the top plate

<img src={require('./miniFRAME/into_frame_1.webp').default} alt="The stage with the objective and the illumination arm lifted off the top plate" width="520" />

1. Take off the sample holder and the illumination arm.
2. Unscrew the objective and put it into its case.
3. Remove the XYZ stage, the holder of the objective and the puzzle pieces on the top plate. Keep the screws together.
4. Cover the hole in the top plate with tape that leaves no residue, so that no dust falls into the cubes. Remove the tape before you slide the engine in.

**Leave the four corner screws closed.** They hold the two plates together, and with them the alignment of the cubes.

## 3. Laser only: move the lens one cube

In the FRAME the objective sits about 49 mm higher above the engine than in the miniFRAME. For the camera this makes no difference, because the light between the objective and the tube lens is parallel. The laser, however, is focused into the back of the objective, and this focus now lies 49 mm too low. The lit field in the sample becomes uneven or too small.

Cubes are 50 mm long, so one step corrects it: move the **f = 160 mm lens cube in the upper layer one cell towards the dichroic**. This cell is free.

1. Open the four corner screws and lift the top plate off.
2. Move the lens cube one cell back, in the same orientation.
3. Put the top plate on and tighten the corner screws crosswise, each a little at a time.

When the engine goes back into the miniFRAME, move the lens back as well.

## 4. Slide the engine in

<img src={require('./miniFRAME/into_frame_2.webp').default} alt="The optical engine in front of the FRAME" width="640" />

1. Take the FRAME's own drawer out. Unplug its camera first, release the clamp **completely**, then pull the drawer towards you.
2. Carry the engine by its plates, not by the camera or the cubes.
3. Slide it in straight, with the camera to the front, until it touches the end stop.
4. Lock it. How depends on your FRAME:

| Your FRAME has | Lock the engine like this |
|---|---|
| A clamp with rubber buffers above the drawer, turned from the front with a hex key | Push the engine against the end stop first, then tighten the clamp. The buffers press it onto three ball points. |
| A rail below the intermediate plate and two star knobs | The engine needs the top plate with the rail bearings. Hook them into the rail, slide the engine in and tighten both star knobs. |

<img src={require('./miniFRAME/into_frame_3.webp').default} alt="The optical engine inside the FRAME" width="520" />

Do not push the engine while it is clamped: it can shift off the axis. More about the mechanics: [Optics drawer](../frame/reference/hardware-id10-id20/mechanics.md#optics-drawer).

:::tip Why the alignment survives
The engine separates from the stand where the light is parallel. If it sits a little to the side, the image does not move. Only a tilt would move it, and the three ball points prevent that.
:::

## 5. Connect the cables

| Cable | To |
|---|---|
| Camera, USB 3 | a blue USB port of the FRAME's Raspberry Pi |
| Camera, trigger | SMA socket "camera trigger" of the electronics box; needed for fast scans |
| Laser | a laser board on the FRAME's CAN bus |
| Power, 12 V | last, after all other cables |

In the miniFRAME the mainboard can switch the laser directly. In the FRAME every lamp and laser has its own board on the CAN bus. If your laser was plugged into the miniFRAME's mainboard, it needs such a board: [Boards, roles & node IDs](../../../dev/sw/interface/reference/boards-and-node-ids.md).

:::danger Laser safety
The beam leaves the engine upwards and now comes out through the FRAME's objective. Wear goggles for the laser's wavelength, start with the lowest power, and put something opaque on the sample plate before you switch the laser on for the first time.
:::

## 6. Choose the setup file

The FRAME runs the same ImSwitch, but with its own [setup file](../frame/reference/config-json/README.md). It has to contain the camera and the laser of your engine. Choose a FRAME setup with your camera, or copy the camera and laser blocks from the miniFRAME's setup file into the one of the FRAME.

Do not use the miniFRAME's setup file on the FRAME: the motors have other addresses, step sizes and directions.

## 7. Calibrate

The optics are the same, the stage and the objectives are new. Do these steps in this order:

1. [Home all axes](../frame/guides/day-2/homing/README.md) with *home all*. Keep the stage high when you move far in X and Y.
2. [Calibrate the stage](../frame/guides/day-2/calibrate-stage/README.md) with the pinhole slide.
3. [Calibrate the objectives](../frame/guides/day-2/calibrate-objective/README.md): position and focus of both.
4. [Calibrate the pixel size](../frame/guides/day-2/calibrate-pixel-size/README.md). Do it even if you brought the objective along: scans are stitched with this value.

## 8. Check the result

| Check | Good when |
|---|---|
| Live view with the lamp | the picture is evenly bright and not cut off at one side |
| Move Z through the focus | the picture gets blurred, but does not wander sideways |
| Even layer of dye, laser at low power | the bright area lies in the middle of the picture |
| 3 × 3 scan | the tiles fit together |

If the bright area is off centre, turn the screws of the kinematic dichroic cube a little. If the whole picture wanders while you focus, check that the engine lies on all three ball points.

## Back into the miniFRAME

Do the same in reverse: shut down, unplug, release the clamp completely, pull the engine out. Move the laser lens back, fasten the stage and the holder of the objective to the top plate, and load the miniFRAME's setup file again.
