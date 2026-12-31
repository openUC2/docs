---
sidebar_label: Strobed prescan
sidebar_position: 45
description: Switch on the prescan with one LED flash per picture, with or without a trigger cable, calibrate the flash, and what to do when no picture comes.
---

# Use the strobed prescan

*How-to. The prescan with one flash of the LED per picture gives a sharp overview in which every picture lies in its place. [Why the light flashes](../../../explanations/strobed-scan/README.md) explains the reason.*

## What you need

- The LED board Rev. F, with a firmware that can flash. ImSwitch says so in its log when yours cannot, and runs the normal prescan.
- A slide in focus with the prescan objective, normally the 4x.
- Little other light: close the cover, switch off the room light near the stage.
- The [trigger cable](../trigger-cable/README.md) between the electronics and the camera, if you have one. It also works without.

## Switch it on

1. Open the *Wellplate* app and select the slides, as for a [normal prescan](../../../tutorials/day-2/histology-slide-scan/README.md).
2. Open **Prescan options**, the three dots next to *Prescan*, and tick **Strobed prescan**. The setting is kept.
3. A button for the strobe timing appears next to it. Open it.
4. No trigger cable: tick **The computer triggers the camera**. This also sets the exposure window to 40 ms.

## Calibrate the flash

Do this once, and again after you changed the camera, its cable or the LED board.

1. Move to a clear place on the glass, or to the empty holder. The stage does not move during the calibration.
2. Press **Calibrate** in the strobe timing. ImSwitch looks for the delay at which one flash lights all rows of the sensor, sets the length of the flash, and checks how fast the camera follows.
3. Read the answer. It should say: "Every trigger gave one frame lit by one flash", with the time per picture. Without a cable that was 62 ms on our FRAME.

The values can also be typed in. Point at a field for its explanation. An empty *Flash delay* means: at the end of the window.

## Run it

Press *Prescan*. The light flashes while the stage moves. Afterwards the LED is off.

## If something is wrong

| What you see | What to do |
|---|---|
| "Trigger cable missing: the board's trigger does not reach the camera" | [Check the cable](../trigger-cable/README.md#test), or press **Trigger by the computer** in the message and start the prescan again. |
| Pictures with a dark part at the top or bottom | The flash comes while not all rows are open. Calibrate again. Without a cable the window must be 40 ms: at 30 ms, 12 of 100 pictures were dark or only partly lit. |
| Everything is dark | Raise the *Flash width* or the gain of the camera. At 25 mm/s each 20 µs of flash add 0.5 µm of blur. |
| Bright stripes, or slanted edges | Other light reaches the camera. Close the cover. |
| Gaps between the pictures | The stage is too fast for the time per picture. With the 4x and 62 ms per picture, 29 mm/s is the limit. |
| It runs as before, with the light on | The LED board or its firmware cannot flash. The log of ImSwitch names the reason. |

## Related

- [Why the light flashes during a scan](../../../explanations/strobed-scan/README.md)
- [Scan a histology slide](../../../tutorials/day-2/histology-slide-scan/README.md)
