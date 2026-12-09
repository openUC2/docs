---
sidebar_label: Well plates
sidebar_position: 35
---

# Work with a well plate

This guide sets up a multi-well plate, for example a 384-well plate, on the plate map of the *Wellplate* app: choose the plate, measure once where it lies on the stage (*Place plate*), then pick wells by clicking or by typing their names. Why the plate has to be measured, and why measuring it never shifts the stage coordinates, is explained in [Stage coordinates, plates and the home corner](../../../explanations/stage-coordinates/README.md).

## When to do this

- The first time a plate type is used on a FRAME.
- After the plate holder was changed or moved, after the stage offset was measured again (FRAME Calibration app), and after the corner the stage homes to was changed.
- When *Go to* a well does not centre it in the camera image.

## Before you start

- The stage has been homed since the FRAME was switched on ([homing](../homing/README.md)).
- The plate sits in the holder with A1 in the corner with the spring-loaded button ([inserting a well plate](../../../tutorials/day-1/first-sample/README.md#inserting-a-well-plate)).
- A low-magnification objective (4x) is in the beam and the bottom of the wells is in focus, so that you see the edges of the wells.
- The *Wellplate* app is open (*Multi-dimensional acquisition* in the app list), with the *Plate Map* tab on the left.

:::caution The stage moves
*Go to* and a click on the map with the *Move* tool drive the stage straight to an absolute X/Y position; Z does not move. The move buttons in the position list do the same, one of them including Z. Watch the first moves on a real instrument. A target outside the stage's travel limits is refused with a message: the limit is the answer, do not switch it off.
:::

## 1. Choose the plate

In the *Layout* list at the top right of the plate map, the plates are listed under *Plates and slides*, below the *Holders* (*Blank*, *4 Slide Heidstar*, *Ropod*, *DEP Chip (8x6)*). Choose your plate:

| Plate | Wells | Well | Last well |
|---|---|---|---|
| Corning 6 Well Plate 16.8 mL Flat | 2 × 3 | ⌀ 34.8 mm | B3 |
| Corning 12 Well Plate 6.9 mL Flat | 3 × 4 | ⌀ 22.1 mm | C4 |
| Corning 24 Well Plate 3.4 mL Flat | 4 × 6 | ⌀ 16.3 mm | D6 |
| Corning 48 Well Plate 1.6 mL Flat | 6 × 8 | ⌀ 11.6 mm | F8 |
| Corning 96 Well Plate 360 µL Flat | 8 × 12 | ⌀ 6.9 mm | H12 |
| Greiner 96 Well µClear 650 µL Flat | 8 × 12 | ⌀ 7.0 mm | H12 |
| Corning 384 Well Plate 112 µL Flat | 16 × 24 | ⌀ 3.3 mm | P24 |

The same list also holds two ibidi 8-well slides, the *HeidStar 4x Histology Slide*, the *Ropod 2-Slide Holder* and the *UC2 DEP Chip 8x6*. A plate that is not listed needs a labware definition in ImSwitch (Opentrons format, in `imswitch/imcontrol/model/labware/definitions`).

The map draws the plate with its wells. A line under the tool row says where the plate lies, for example:

> **Corning 384 Well Plate 112 µL Flat**: A1 at X 12130, Y 8990 µm: not measured, where the map draws it

Until a plate type is measured, it lies in its nominal place: in the rectangle that starts at stage 0, 0, which is where a plate in the holder lies on a calibrated stage, turned like the map. Measure the plate before you image single wells.

## 2. Place the plate (once per plate type)

1. Press *Place plate* at the end of that line. The steps open below it.
2. Press *Go to* next to *First well* (A1): the stage drives to where the map puts A1. Centre the well in the camera image, in the *Camera feed* tab on the left or in the camera window that the button at the top right of the app opens. Move in small steps ([moving the sample](../Principles-of-sample-movement/README.md)).
3. Press *Set: centred now* next to *First well*. The message says *Placed at A1. Now centre a far well for the rotation, or keep the angle.*
4. *Far well* holds the plate's last well, P24 on a 384-well plate. Press *Go to* next to it. The stage drives across the plate: on a 384-well plate 103.5 mm in X and 67.5 mm in Y.
5. Centre that well and press *Set: centred now* next to *Far well*. The message says *Placed from A1 and P24: position and rotation. Spacing 100.0 % of the plate's.*

The line now says where the plate lies and how well the wells fit, for example:

> **Corning 384 Well Plate 112 µL Flat**: A1 at X 12220, Y 7993 µm, turned 0.1°: measured 2026-12-01 14:17 (A1 + P24, wells within 21 µm)

- *Spacing* compares the distance between the two wells with the plate's. It should be within a few tenths of a percent of 100 %.
- *wells within … µm* is how far the measured wells lie from where the fitted plate puts them. A few tens of µm is normal. Several hundred µm means that a well was not centred, or that it is not the well named.
- Two wells more than 5 % too far apart or too close are refused, for example *The measured wells are 0.50x as far apart as on a Corning 384 Well Plate 112 µL Flat: check the well names (A1, P24)*. A well next to the named one changes the distance by less and is not refused; the two numbers above show it.

**Wells larger than the camera field** (6- to 24-well plates): set A1 and the far well as above, centred as well as you can tell. Then put three points of A1's rim in the image centre, one after the other, and press *Rim point 1 of 3*, *2 of 3*, *3 of 3*. The circle through the three points gives A1's centre, and the far well keeps the angle. The message shows the circle's diameter, for example *Rim: ⌀ 34.80 mm*, to compare with the well's. Spread the points around the rim: three points on a line are refused.

*Forget measurement* returns the plate type to its nominal place.

The placement is saved in the FRAME's setup file, one per plate type. All browsers, typed well lists, scans and the SiLA server use the same one. Measuring it moves nothing and changes no stage coordinates.

:::note Place the plate before you add wells
Positions already in the position list keep their coordinates when the plate is placed again. Remove them and add the wells again.
:::

## 3. Check the placement

- Type a well into *Far well* and press *Go to*: the well should be centred in the image. Check wells near all four corners of the plate.
- *Go to* moves at the speed in *XY speed*, the field the *Move* tool shows under the map.
- Wells near A1 centred, wells far from it not: the angle is off. Set the far well again.

## 4. Place it again from one well: right-click

When a plate of the same type sits a little differently, for example a new plate or a holder that was bumped, one well is enough:

1. Centre any well in the camera image.
2. Right-click that well on the map (on a touch screen: long-press) and choose *B3 is centred now: place the plate*, with the name of your well.

That well gives the plate's position; the angle stays as measured before (a plate type never measured gets the map's angle). Nothing moves.

On a holder layout (*Blank*, *4 Slide Heidstar*, …) the right-click offers *We are here (shift stage coordinates)* instead. It changes the stage offset after a confirmation, and with it every position stored in stage coordinates. Use it only on purpose: on a FRAME the FRAME Calibration app measures the stage offset.

## 5. Choose wells with the Well tool

1. Choose *Well* in the tool row. Under the map, choose what each well becomes:

   | Per well | Imaged |
   |---|---|
   | *Centre* | one field at the well's centre |
   | *Grid* | n × n fields around the centre, n = *Fields per side* (1 to 50). The fields lie one field of view apart, less the tile overlap (*Tiling* tab), with the objective that is in the beam when you press *Start*. The text under the field shows the area covered with the objective in place now. |
   | *Whole well* (default) | the whole well, tiled: its circle, or the rectangle of a rectangular well. *Coverage* below 100 % scans only that share of the well's area, centred in the well: the radius (or each half side) times √(coverage / 100), so 25 % is half the diameter. The text under the field shows the size and how many fields the objective in place now takes for it. |

2. Optional: type a *Condition* for the wells you are about to add, for example a treatment. It is stored with the images of these wells.
3. Click a well, or drag a rectangle over several. Or type the wells into *Wells* and press *Add wells* (or Enter):

   | You type | Wells |
   |---|---|
   | `B3` | one well |
   | `A1:C3` or `A1-C3` | the block from A1 to C3: rows A to C, columns 1 to 3 |
   | `C` | row C |
   | `12` | column 12 |
   | `all` | every well |

   Separate entries with commas, semicolons or spaces, for example `A1:P24, C, 12`. Each well is added once, row by row. A well, row or column that the plate does not have is refused with a message. *Wells* is only shown for plates from *Plates and slides*.

Each well becomes one position in the position list (*Positions* tab), named after the well, at the Z the stage has when you add it: focus on the plate first. At *Start* each well is one scan region and gets its own image files (OME-Zarr, stitched OME-TIFF, as chosen on the *Output* tab). Channels, focus and output are set as for any scan: [Run a large-area scan on a slide](../../../tutorials/day-2/stitching-scan-on-a-slide/README.md).

- In a 384-well plate on a FRAME the light does not fill the whole well: *Centre*, a small *Grid* or a *Coverage* below 100 % keeps dark fields at the edge of the well out of the scan.
- At 20x and above, use glass-bottom plates: through the 1 mm plastic bottom of a standard plate a 20x/0.40 objective loses about half of its peak intensity ([optics](../../../reference/hardware-id10-id20/optics.md)).

## 6. If every plate looks turned round

The plate map draws stage X to the right and stage Y down. On a FRAME whose stage homes at the front right (`homeDirectionX/Y: 1`, `stepsizeX/Y: -0.3125` in its setup file), every plate then looks turned by 180°: A1 at the bottom right. Turn the map:

- *Layers* → *Turned round: stage origin at the bottom right*. The drawing turns by 180°, labels stay upright, and a click still goes where you click.
- The setting is saved for the FRAME, so every browser shows the map turned, and the *Stage Map* app turns with it. Stage coordinates do not change.
- Turn the map before you place plates. A plate that is not measured yet lies turned like the map, and a plate placed at one well, with no angle measured before, gets the map's angle. A plate measured at two wells has its own angle and is right either way.

The other way is to move the home corner to the back left: [what has to be done again then](../../../explanations/stage-coordinates/README.md#change-home-corner).

## In jobs of the Aufgaben app

A job that loops over wells has a *well_plate* resource. Open it in the job's *Resources*: choose the plate, type the wells (`A1:P24, C, 12`, as under the map) and choose *Where the wells are*:

- *Plate placement* (default): when the job runs, the wells are taken from the placement measured here, so a job keeps working after the plate was placed again.
- *A1 and angle below*: from the A1 position and angle stored in the job, with the columns along +X and the rows along +Y as on the plate map. *Take from the plate placement* copies the current ones.

## From a lab-automation workcell

The SiLA 2 server of ImSwitch uses the same placement. `SetPlateOrigin` and `SetPlateOrientation` measure it with the stage centred over a well, like the two *Set* buttons; `MoveToWell`, `ImageWells` and `ScanWells` use it. A plate placed here is taught for the workcell, and the other way round: [Connect a FRAME to a workcell](../../../../../../dev/sw/lab-automation/unitelabs-sila2/how-to/connect-frame-to-workcell.md#4-teach-each-plate-type-motion).

## If something looks wrong

| You see | Likely cause | What to do |
|---|---|---|
| *Go to* misses every well by about the same amount | the plate sits differently than when it was measured, or the stage offset was measured again since | place the plate again; one well is enough (right-click) |
| Wells near A1 are centred, wells far from it are not | only one well was measured, or the far well was a neighbour of the one named | set the far well again; check *Spacing* and *wells within … µm* |
| *The measured wells are … as far apart as on a …* | the centred well is not the one named | type the right name, or centre the named well |
| *The three rim points lie on a line* | the rim points are too close together | spread them around the rim |
| Every plate looks turned by 180°, A1 at the bottom right | the stage homes at the front right | turn the map (section 6) |
| Wells added earlier lie beside the wells on the map | positions keep their coordinates when the plate is placed again | remove them and add the wells again |
| *Go to* is refused with a message about the travel limits | the target lies outside the stage's travel range | check the placement; do not switch the limits off |

## Related

- [Stage coordinates, plates and the home corner](../../../explanations/stage-coordinates/README.md)
- [Homing](../homing/README.md)
- [Run a large-area scan on a slide](../../../tutorials/day-2/stitching-scan-on-a-slide/README.md)
- [Data output](../data-output/README.md)
- [Connect a FRAME to a workcell (SiLA 2)](../../../../../../dev/sw/lab-automation/unitelabs-sila2/how-to/connect-frame-to-workcell.md)
