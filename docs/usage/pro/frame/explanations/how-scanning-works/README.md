---
sidebar_label: How scanning works
sidebar_position: 20
---

# How scanning works

One camera frame shows a small part of the sample. With the 10x objective the frame is less than a millimetre wide; a slide is 75 mm long. A scan moves the sample under the fixed objective, takes one frame per position and puts the frames together. This page explains what happens during a scan and where its limits are.

## Tiles

- The scan area is divided into tiles of one field of view each, with an overlap of typically 10 to 20 %.
- The stage visits the tiles row by row, or back and forth in a snake pattern to save travel.
- The size of a tile comes from the pixel size of the objective. A wrong pixel size leaves gaps or doubles structures: [calibrate pixel size](../../guides/day-2/calibrate-pixel-size/README.md).

## Who runs the scan {#who}

| | Normal | Performance mode | Fast scan |
|---|---|---|---|
| Motion | move, wait, take a frame, move on | the same, field by field | the axis moves through a whole row without stopping |
| Who is in charge | ImSwitch, one command after the other | the electronics: they move, switch the light and ask for each frame | the electronics: a trigger pulse goes to the camera every fixed number of motor steps |
| Light | on while a frame is taken | on while a frame is taken | flashes for each frame, so the moving sample is not blurred |
| Needs | nothing extra | nothing extra; the trigger cable is better | the trigger cable between the electronics box and the camera |

In **performance mode**, a switch in the output settings of an experiment, ImSwitch hands the whole area to the electronics and only files the frames as they arrive. That saves the time between a frame and the next move. Autofocus, focus map and shading correction are left out, because the electronics cannot look at the pictures. It can also run [with flashes and without a stop](../strobed-scan/README.md#scan); then the focus map and the shading correction are used. ImSwitch runs an area in the normal way, and says why, when the electronics cannot do it: fields that do not lie on a grid, for example, or lights with different exposures.

In a fast scan ImSwitch sends the whole row to the stage and collects the frames afterwards. It knows the position of each frame because the triggers are tied to the step count. The CAN bus carries commands, not timing, so the trigger pulse is made in the firmware and travels on its own cable.

The lamp board of the ID10–ID20 range keeps the light free of flicker with a current regulator that switches slowly. Its shortest flash is about 40 ms, which limits the speed of a fast scan. The later board Rev. F flashes for 20 µs: [why the light flashes](../strobed-scan/README.md).

## Putting tiles together

- Every tile is stored with its stage position. A viewer can place the tiles from the positions alone.
- Stitching software then shifts neighbours by a few pixels until the overlap matches. This corrects what the stage cannot repeat: [stage repeatability and drift](../../reference/hardware-id10-id20/stage-repeatability-and-drift.md).
- The camera must be square to the stage axes. A rotated camera gives steps along every seam.

## Focus over a large area

- A slide is never perfectly flat or level. Over several millimetres the focus moves by more than the depth of field.
- Options: one fixed focus for small areas, autofocus at every tile or every few tiles, or a focus map measured before the scan: [focus map](../../tutorials/day-2/focus-map/README.md).
- The autofocus is image-based. It moves the sample through a Z range and keeps the sharpest position: [autofocus](../../guides/day-2/autofocus/README.md).

## Pause and stop {#pause}

An acquisition can be paused and resumed, in performance mode as well. It then waits before the next field with the light off. Only a burst at one place cannot be paused. **Stop** ends the scan: the stage brakes where it is, and the frames taken so far are kept.

## Limits to know

- **The stage belongs to the scan.** While a scan runs, ImSwitch refuses moves from the web page, also from other browser windows and from scripts, and says what is running. The game controller is locked as well. During a pause you may move the stage by hand, and the scan finds its next field by itself. In performance mode the electronics keep the stage until the scan is over.
- **The lenses are protected, the rest is not.** ImSwitch refuses a move that would bring a lens too close to the sample ([Z limit](../../guides/day-2/calibrate-objective/README.md#z-limit)). It does not know about cables, or about anything that you put on the stage.
- **Storage is the bottleneck.** The Raspberry Pi writes every frame as it arrives, and the micro SD card is slow: [data output](../../guides/day-2/data-output/README.md).

## Related

- [Run a large-area scan on a slide](../../tutorials/day-2/stitching-scan-on-a-slide/README.md)
- [Calibrate the stage](../../guides/day-2/calibrate-stage/README.md)
