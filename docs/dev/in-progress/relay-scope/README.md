---
sidebar_position: 10
sidebar_label: Relay scope
---

import ThemedImage from '@theme/ThemedImage';

# Relay scope: pictures of very weak light

**Status (December 2026):** revisions B and C have been printed and put together. Revision D is designed: it focuses with a
motor and a belt instead of gears.

The relay scope photographs light that is too weak for a normal microscope, for example the faint glow of a leaf. It shows
11.3 × 11.3 mm of the sample at its real size (1:1). Two very fast photo lenses stand front to front, a cooled camera looks
through them, and a printed box keeps all other light out.

![The relay scope lying on its feet: the sample end in front, the Raspberry Pi on top, the camera at the back](./img/hero.webp)

Want to build one? Go to [Build the relay scope](./build.md).

## Together with the Open Science Foundation

We develop the relay scope together with the [Open Science Foundation](https://opening.science) (Open Science Stiftung). It is
the instrument for our joint measurements of the very weak light that leaves give off. The notebooks for these measurements
are public: [OpenScienceFoundation-Biophoton-Measurements-FRAME](https://github.com/beniroquai/OpenScienceFoundation-Biophoton-Measurements-FRAME).

<div style={{margin: '2rem 0'}}>
<ThemedImage
  alt="Logo of the Open Science Foundation"
  width="320"
  sources={{
    light: require('./img/Open-Science-Foundation_logo_positive.png').default,
    dark: require('./img/Open-Science-Foundation_logo_negative.png').default,
  }}
/>
</div>

The logo belongs to the Open Science Foundation and is shown here with its permission for brand assets. The scope carries it
too, engraved on the lid, on the tube under the motor housing and on the slide carrier.

## At a glance

| what | value |
| --- | --- |
| Picture | 11.3 × 11.3 mm at 1:1, the whole sensor |
| Lenses | two 7Artisans 50 mm f/0.95 for Sony E mount |
| Camera | ToupTek MTR3CMOS, cooled, with a Sony IMX533 sensor; its C-mount plate is taken off |
| Sample | on a microscope slide (76 × 26 mm), pressed flat by the lid |
| Depth that looks sharp | about 40 µm, if a blur of 25 µm is allowed |
| Slider under the sample | three positions: bright, dark, beta light |
| Focus | a small motor turns the focus ring of the first lens |
| Computer | Raspberry Pi 5, on the outside |
| Size | 80 × 80 × 255 mm, plus 26 mm for the Pi on one side and 29 mm for the motor on another |

## How it works

![Section through the scope, from the sample on the left to the camera on the right](./img/cutaway.webp)

1. **Lens 1 is mounted the wrong way round.** Its camera side looks at the sample. The sample lies where a camera has its
   sensor, so the light of each point leaves the lens as a parallel beam.
2. **Lens 2 does the opposite.** It is set to infinity and collects the parallel beam on the camera sensor.
3. Both lenses have the same focal length, so the picture is as large as the sample.

The yellow light path is simplified.

Why photo lenses? At f/0.95 (NA 0.53) a lens catches up to 28 % of the light that the sample sends towards it. A 4×/0.2
microscope objective catches 4 %. The price is the small depth that looks sharp, so the sample has to be flat.

## The sample

![The slide lies on the diagonal. The lid, shown upside down, carries a foam pad](./img/sample.webp)

The leaf lies on top of the slide, and the camera looks at it from below, through the glass. The lid holds itself with
magnets. Its foam pad presses the leaf flat.

Four M3 × 25 hold the slide carrier and the head together on the tube. The logo on the carrier is engraved, not raised, so the
lid still lies flat on it.

![Section through the lid, the sample and the slider](./img/lid-section.webp)

The lid has three more jobs:

- **Light for focusing.** An LED shines onto the sample at 50°. The lens only takes in light up to 32°, so the background
  stays dark and the sample stands out (darkfield).
- **A light valve.** It closes the LED's hole. Keep it closed while you photograph weak light, because room light can come
  in through the LED.
- **A climate sensor.** It measures temperature and humidity next to the sample. Its air hole has bends, so light cannot
  follow.

## Bright, dark or beta light

![The three positions of the slider, seen from above](./img/slider.webp)

A plate right under the slide decides what the camera sees. Magnets hold it in three positions, so you can feel them in the
dark.

| position | what the camera sees | what it is for |
| --- | --- | --- |
| Bright | the sample | the picture |
| Dark | nothing | dark frames: what the camera shows without any light. Subtract them from the picture |
| Beta light | a thin, glowing line | a weak light that stays the same: for checking the camera and comparing pictures from different days |

The beta light is a sealed tritium vial behind a slit of 0.2 × 10 mm. It needs no power and loses about 5.5 % of its light
per year.

## Focus

![The focus drive with its cover cut open](./img/focus-drive.webp)

A belt connects the motor to the focus ring of lens 1. One turn of the pulley turns the ring by 51°. Over its whole travel
the focus moves by 6.85 mm, with the sample about in the middle.

- The focus moves by motor only. The gearbox blocks when you turn the lens by hand.
- The gearbox has some play. Always approach the focus from the same side.
- Switch the motor off while you photograph weak light. Its brushes make small sparks.
- Do not drive the ring against its end. Only friction holds lens 1 in its mount, and the motor could turn it out.

## How the light stays out

| place | what closes it |
| --- | --- |
| Lid | its rim reaches down over the slide carrier |
| Slider | black felt around the plate, at both ends |
| Head on the tube | a rim of the head reaches into the tube |
| Motor housing | black felt all around; black silicone in the hole for the wires |
| LED | the light valve |

We test this in the CAD model by sending straight rays from the inside to the outside. In revision D as designed, none of
448,080 rays got out.

:::caution The newest tube lets light in
In the Inventor file of 9 December, two small slots under the motor housing are open.
[What to do before you print it](./build.md#before-you-print)
:::

## Electronics

| what | connected to |
| --- | --- |
| Camera | USB 3 of the Raspberry Pi, and its own 12 V supply for the cooling |
| Focus motor | a motor driver board on the Pi, for example with a DRV8833 (not chosen yet) |
| LED in the lid | a GPIO pin of the Pi, with a resistor |
| Climate sensor | I²C of the Pi, with a STEMMA QT cable |

## Take a picture

1. Put the leaf on a slide. Lay the slide into the carrier and close the lid.
2. Set the slider to *bright*, open the light valve and switch the LED on.
3. Move the focus until the leaf is sharp.
4. Switch the LED and the motor off and close the light valve.
5. Take the picture.
6. Push the slider to *dark* and take a dark frame, with the same exposure time and the same sensor temperature.
7. From time to time, pull the slider to *beta light* and take a reference picture.

Keep the slider out of bright light before you take dark frames: printed resin can glow for a while.

## Lying or standing

![Standing in the dock, and lying on its feet](./img/poses.webp)

The scope lies on four rubber feet with the Pi on top, or it stands upright in a printed dock. Upright, the sample lies
level.

## Why it looks like this

| choice | reason |
| --- | --- |
| 80 × 80 mm outline | it is the outline of the camera, so four long screws go straight into the camera's corners |
| Tube in one piece | revision A had two halves, and it is hard to keep light out of such a long seam |
| Slide on the diagonal | a slide is 76 mm long; straight, it would leave no room for the walls of the lid |
| Slider right under the slide | the light cone is still narrow there, so the plate can stay short |
| Belt instead of gears | the gears of revision C did not run reliably, neither by motor nor by hand |

The revisions so far:

| revision | what is new |
| --- | --- |
| A (November 2026) | two printed halves around the lenses |
| B (November 2026) | tube in one piece, magnetic lid, focus by gears |
| C (November 2026) | slider with three positions, shorter screws, climate sensor |
| D (December 2026) | focus by belt, motor in a light-tight housing; slide carrier screwed through the head with four M3 × 25, Open Science Foundation logo on the lid, the tube and the carrier |

## Next steps

- [ ] Close the two slots in the tube ([details](./build.md#before-you-print)).
- [ ] Choose the motor driver and the gear ratio of the motor. Measure how far the focus moves per turn.
- [ ] Find the right screws for the Pi: the holes in the pod and the tube fit M3, the holes in the Pi only M2.5.
- [ ] Measure how much light we gain. We expect a signal-to-noise ratio 4 to 6 times better than with two 4×/0.2 objectives.
- [ ] Measure how much darker the corners are. We estimate 16 % at the edges and 22 % in the corners.
- [ ] Check the printed slider for afterglow. If it glows, use black aluminium for the dark field.

## Files

The CAD files, print files and design notes are in the private repository `openuc2-macroscope` (assembly
`ASS - 9520 - RLYSCOPE`). The pictures on these two pages come from the same CAD model.

The printed lens mounts follow the open-source adapter [etoasi](https://github.com/dakloifarwa/etoasi) (CC BY 4.0).
