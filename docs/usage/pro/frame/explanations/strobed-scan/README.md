---
sidebar_label: Why the light flashes
sidebar_position: 21
description: Why the FRAME can flash its LED once per picture while the stage moves, how the flash is timed, and what that did to the pictures of a tissue slide.
---

# Why the light flashes during a scan

The prescan takes the overview of a slide. To be quick, the stage does not stop for each picture. It moves through a whole line at constant speed while the camera takes one picture after the other. With the light on all the time this gives a poor overview. With one short flash per picture it gives a good one. This page explains why. How to switch it on is a page of its own: [use the strobed prescan](../../guides/day-2/strobed-prescan/README.md).

## What goes wrong with the light on {#light-on}

![Two overviews of the same part of a slide, the upper one taken with flashes, the lower one with the light on](./maps.jpg)

*The same 15 × 5 mm of a slide with the 4x objective, five lines at 25 mm/s. At the left the edge of the glass, in the middle a pen line, at the right the tissue. Above: one flash of 20 µs per picture. Below: light on.*

- **Straight edges become slanted.** The camera has a rolling shutter: it reads its rows one after the other, which takes 16.4 ms. In that time a stage at 25 mm/s moves by 0.4 mm. The last row shows a place that lies 0.4 mm further than the first one, and the picture is sheared. The next line runs the other way and is sheared the other way, so edges become a zigzag.
- **The pictures land in the wrong place.** Nobody knows exactly when a freely running camera took a picture. ImSwitch estimates it from the time at which the picture arrives. The tissue in the lower overview appears several times side by side because of that.

A shorter exposure does not help against either. It removes the blur, not the shear.

## What the flash changes {#flash}

All rows of the sensor are open at the same time for a moment. If the light is on only then, all rows see the same instant.

1. The electronics give the start signal for a picture, and the camera opens its rows one after the other.
2. After a fixed delay, when all rows are open, the LED flashes for 20 µs. The stage moves by 0.5 µm in that time, less than a pixel of the 4x objective (0.6 µm).
3. The motor board stores the position of the stage at the start signal of the same picture. ImSwitch knows how long after it the flash came, and calculates where the stage was then.

The boards do this without a clock in common. One message on the CAN bus ends at the same instant for all of them, and each one counts from there. The exposure time no longer sets the brightness. It is only the window in which the flash has to happen, and everything between the flashes should be dark: switch off other lights and close the cover.

![The same patch three times: at rest, with a flash, and with the light on](./detail.jpg)

*One place on the slide, 0.53 mm wide, brightness adjusted. Left: stage at rest. Middle: at 25 mm/s with one flash per picture. Right: at 25 mm/s with the light on, the overview shows something else at this place.*

## What we measured {#results}

On a FRAME with the 4x objective, the LED board Rev. F and a stained tissue section in focus, December 2026:

| | One flash per picture | Light on |
|---|---|---|
| Five lines of 15 mm at 25 mm/s | 11.4 s | 9.6 s |
| Pictures lost | none | none |
| Shear of a picture | none | about 0.4 mm |
| Tissue compared with a picture taken at rest (1 = the same) | 0.81 to 0.95 | no match (0.14 or less) |
| Fine detail kept, along the movement / across it | 84 to 90 % / 87 to 92 % | not measurable |

Detail along the movement is kept about as well as across it, so the movement adds no blur that we could see.

Neighbouring lines fit to within 17 µm in the typical case and 42 µm at most, measured with a second tissue section at 25 mm/s. At 7.8 mm/s it was 14 µm and 27 µm. At the ends of a line the stage speeds up and slows down. ImSwitch calculates this ramp from the stored positions and puts each picture where the stage really was. Without that, the ends were off by 100 µm and more.

## The scan itself with flashes {#scan}

The same flash can take the pictures of a scan. The stage then travels through each line of fields without a stop. Switch it on in one of two places:

- **Multi-dimensional acquisition**, step *Output*: switch on *Performance mode*, then choose *The stage keeps moving, a flash takes the picture* under *At each field*.
- **Slide Scanner**, *How to scan*: open *More settings* and tick *Strobed scan*.

Before the first scan, calibrate the flash with the objective of the scan: the button with the sliders beside the switch. Without a trigger cable, tick *The computer triggers the camera* there.

What is different from a scan that stops:

- It works with one light. The length of the flash sets the brightness, not the exposure time.
- The flash limits the speed. ImSwitch lets a picture move by one pixel at most while the light is on. With the 20x objective that is 2 mm/s with a flash of 60 µs, and 6 mm/s with 20 µs.
- The height stays the same during one way of the stage. ImSwitch splits a line where the focus map differs by more than the depth of field allows.
- Each picture is placed where the stage was at its flash. That is less exact than a stage at rest. With the 20x objective, let the fields overlap by 10 % and use the fine stitching (Ashlar) when you see seams.
- A long scan is as fast as the drive saves the pictures. On an SD card that is about one picture per second.

This is new. So far only the camera was real in our tests; the stage and the flash were simulated. Try it on a small area first, and compare it with a scan that stops.

## Limits {#limits}

- **It needs the LED board Rev. F.** Older boards dim the LED with a regulator that switches too slowly for a short flash. On those the prescan runs with the light on, as before.
- **The light of one flash is little.** It has to do in 20 µs what the lamp otherwise does in the whole exposure. At full power and without camera gain the flash filled 21 % of the camera's range. That is enough for an overview with the 4x. A longer flash is brighter, and blurs more.
- **It is made for the overview.** The scan of the tissue itself normally stops for each picture. It can be strobed too: [the scan itself with flashes](#scan).
- **A [trigger cable](../../guides/day-2/trigger-cable/README.md) makes it faster.** Without the cable between the electronics and the camera, the computer starts each picture. That comes 3 to 5 ms late and not always equally so, and the window has to be longer: 40 ms, one picture every 62 ms. The pictures are as sharp, because the flash is still timed by the boards.

## Related

- [Use the strobed prescan](../../guides/day-2/strobed-prescan/README.md)
- [How scanning works](../how-scanning-works/README.md)
- [The LED board and its strobe](../../../../../dev/hw/electronics/illumination/README.md#white-led-strobe-rev-f)
- For developers: [Strobed StageMap sweep over CANopen SYNC](../../../../../dev/sw/imswitch/Advanced/06_Experimental/STROBED_STAGEMAP_SYNC.md)
