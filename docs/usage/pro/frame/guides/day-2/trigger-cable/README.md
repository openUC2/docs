---
sidebar_label: Trigger cable
sidebar_position: 46
description: Connect the trigger output of the electronics box to Line 0 of a HIKROBOT camera with a 6-pin Hirose connector - pins, wire colours, and how to test it.
---

# Connect the trigger cable

*How-to. With this cable the electronics start each picture of the camera themselves. [Performance mode](../../../explanations/how-scanning-works/README.md#who) can use it, and the [strobed prescan](../strobed-prescan/README.md) gets faster with it.*

:::note Not confirmed yet
The wiring below follows the data sheet of the cable and the schematic of our panel board. The cable in the photo has not triggered a camera yet: test yours as described [below](#test).
:::

## What you need

- A FRAME whose electronics box has the round trigger socket (SMA) on its back.
- A HIKROBOT camera with the round 6-pin I/O connector (Hirose HR10A-7P-6S), such as the MV-CS060-10UC-PRO.
- An I/O cable with open ends for it, for example of the [MV-ACC-01-2101 series](https://www.maxxvision.com/downloads/Cameras/Accessories/MV-ACC-01-2101-x_en.pdf).
- An adapter from SMA to BNC, and a BNC plug with two terminals.

## Pins of the camera {#pins}

| Pin | Signal | Wire, data sheet | Used here |
|---|---|---|---|
| 1 | 12 V supply | orange | no, the camera gets its power over USB |
| **2** | **input, opto-isolated (Line 0)** | **yellow** | **yes, to `+`** |
| 3 | GPIO (Line 2), input or output | purple | no |
| 4 | output, opto-isolated (Line 1) | blue | no |
| **5** | **ground of the opto-isolated lines** | **green** | **yes, to `−`** |
| 6 | ground of the supply and the GPIO | gray | no |

**The colours differ between cables.** In ours, pin 5 is white and not green. Go by the pin, not by the colour: measure with a multimeter which wire leads to pin 2 and which one to pin 5.

## Connect it

![The back of the electronics box with the trigger cable plugged in](./plug.jpg)

*An SMA-to-BNC adapter sits on the trigger socket, and on it the BNC plug with two terminals. The yellow wire (pin 2) is in the terminal marked `+`.*

1. Close ImSwitch and switch the FRAME off.
2. Put the wire of pin 2 into the terminal `+` of the BNC plug. This is the centre contact.
3. Put the wire of pin 5 into the terminal `−`. This is the shield.
4. Insulate the other wires one by one. Pin 1 must not touch anything.
5. Plug the BNC plug into the adapter, the adapter onto the trigger socket, and the round connector into the camera.

The electronics switch 12 V onto the socket for each picture. Line 0 is made for that. **Don't connect the socket to pin 3:** the GPIO is not isolated and not made for 12 V.

## Test it {#test}

1. Start ImSwitch and open the strobe timing of the [strobed prescan](../strobed-prescan/README.md#calibrate-the-flash). Untick **The computer triggers the camera**.
2. Press **Calibrate**. The stage does not move.

"Every trigger gave one frame lit by one flash" means that the cable works. "Trigger cable missing" means that no signal reaches the camera. Then check, in this order:

| Check | Expected | If not |
|---|---|---|
| Voltage between `+` and `−` of the BNC plug while triggers are sent | rises towards 12 V | The fault is in the box: the 7-pin cable between the HAT+ and the [panel board](../../../../../../dev/hw/electronics/hat-panelboard/README.md#camera-trigger), or the board. The yellow LED *TRIG-OUT* on the panel board lights up when it switches. |
| Connection from the `+` terminal to pin 2, and from `−` to pin 5 | both connected | The wires are swapped, or the colours of the cable are others. |
| The round connector at the camera | clicked in | Push it in until it locks. |

Until the cable works, tick **The computer triggers the camera**. Everything runs that way too, a little slower.

## Related

- [Panel board: camera trigger](../../../../../../dev/hw/electronics/hat-panelboard/README.md#camera-trigger)
- [Use the strobed prescan](../strobed-prescan/README.md)
- [How scanning works](../../../explanations/how-scanning-works/README.md)
