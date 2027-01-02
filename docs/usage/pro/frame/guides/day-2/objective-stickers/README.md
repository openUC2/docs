---
sidebar_label: Stickers on the objectives
sidebar_position: 12
description: Numbered stickers let the FRAME read which objective is mounted. What the list of objectives is for, how to print and place the stickers, what ImSwitch does with them, and how reliably they are read.
---

# Stickers that say which objective is mounted

*How-to. Every objective in the list of ImSwitch has a number. With that number on the lens as a sticker, the overview camera reads which lens is in which place of the turret.*

![Both objectives of a FRAME from above, with two stickers each](./lenses.jpg)

*The overview camera looks down on both objectives. Left the 4x with sticker 2, right the 20x with sticker 7, in the light path. Green: the stickers that ImSwitch read in this picture. Red cross: the optical axis at the height of the sample.*

## Why {#why}

The two lenses of a FRAME differ in how close they may come to the sample. A 4x has 16 mm of room, a 20x/0.75 has 1 mm. ImSwitch calculates from that how far Z may go up ([the Z limit](../calibrate-objective/README.md#z-limit)). It also takes the size of a pixel, the stored focus and the exposure from the lens.

All of this is wrong if another lens is mounted than ImSwitch thinks. The usual reasons are simple: someone changed a lens and did not enter it, or both lenses were put back the other way round. Then the 20x moves up as far as the 4x may go, and touches the slide.

- **The list** saves typing, and typing errors: you choose the lens, and its magnification, NA, working distance and the width of its front are filled in.
- **The sticker** answers the question that a person can get wrong: which lens is really there.

## Print the stickers {#print}

**[Download the sheet with the stickers (PDF, A4)](./lens-tags.pdf)**. It has every lens of the [list](#list), with four copies of each number: two for the lens and two spare ones.

![The upper half of the sheet with the stickers](./sheet.png)

- Print at 100 %, not "fit to page". The line at the top must be exactly 50 mm long.
- Use matt paper or matt sticker foil, black on white. Gloss reflects the lamp.
- Cut along the grey line. The white margin belongs to the sticker: without it the camera does not find the square.

## Put them on the lens {#place}

1. Take the slides out and lower Z, so that nothing is above the lenses.
2. Find the number of your lens in the [list](#list). Compare the name with the print on the lens.
3. Put two stickers with this number next to the glass, on the front or on the slope of the barrel. Do not cover the glass.
4. Leave the side free that faces the other lens. The camera sees it badly, and the lenses are close together there.

One readable sticker per lens is enough. The second one is for the case that a reflection hides the first, as on the 4x in the picture above.

## Read them {#read}

1. Take the slides out, and switch off the lamp above the sample. A pen line on a slide is enough to hide a sticker.
2. Open the app **Objective Controller**. On the card of the lens, press **Choose from the lens list…**
3. Press **Read the stickers**.

| Answer | Meaning |
|---|---|
| "The camera sees this lens. Click it to take its values." | The lens is marked in the list. Nothing is stored until you click. |
| "The sticker stands for …, but slot … is set up for …" | Another lens is there than ImSwitch thinks. Read what is engraved on the lens before you do anything else, and do not move Z up. |
| "The camera reads no sticker of this lens." | Take the slides out, switch the light off and try again. |
| "Sticker … is not in the lens list." | The number is new: [add the lens](#add). |

Reading moves nothing and switches no light. To say which lens is in the light path, ImSwitch needs the position of the optical axis in the picture of the overview camera. The calibration of the slide scanner measures it.

Afterwards compare the working distance with the "WD" on the lens. The list has typical values from catalogues.

## The list {#list}

| Number | Objective | Working distance (mm) | Width of the front (mm) |
|---|---|---|---|
| 1 | Plan 4x/0.10 | 17.3 | 16 |
| 2 | Soptop 4x/0.10 | 16 | 16 |
| 3 | Plan 10x/0.25 | 5.5 | 16 |
| 4 | Plan Fluor 10x/0.30 | 7.6 | 18 |
| 5 | Plan 20x/0.40 | 3 | 16 |
| 6 | Plan 40x/0.65 | 0.65 | 12 |
| 7 | Nikon Plan Apo λ 20x/0.75 | 1 | 22 |
| 8 | Nikon Plan Apo λ 10x/0.45 | 4 | 22 |
| 9 | Nikon Plan Apo λ 4x/0.20 | 20 | 26 |
| 10 | Nikon Plan Apo λ 40x/0.95 | 0.16 | 14 |
| 11 | Olympus UPLXAPO 10x/0.40 | 3.1 | 20 |
| 12 | Olympus UPLXAPO 20x/0.80 | 0.6 | 18 |
| 13 | Olympus LUCPLFLN 20x/0.45 | 6.6 | 22 |
| 14 | Olympus UPLXAPO 40x/0.95 | 0.18 | 14 |
| 15 | Olympus UPLXAPO 60x/1.42 Oil | 0.15 | 10 |

### Add a lens {#add}

The list is the file `imswitch/_data/objectives.json`. Add a line with the values of your lens and the next free number as `tag`, up to 49, and make a new sheet in the folder of ImSwitch:

```bash
uv run --extra dev python scripts/lens_tag_sheet.py
```

This writes `lens-tags.pdf`. Never give a number that is already on a lens to another one. If the lens is a common one, please send us the line as a pull request, so that the number means the same on every FRAME.

## How well it works {#results}

Tested on one FRAME in December 2026, with paper stickers of 7 × 9.5 mm on a Soptop 4x/0.10 and a Nikon 20x/0.75:

- ImSwitch read both lenses and put each into the right place of the turret. In the last check both were read correctly in all 15 pictures.
- In a series of 40 pictures, with either lens in the light path, it read 158 stickers, all with the right number.
- In 8 of these 40 pictures it also read a number 37 that does not exist: it took the lettering on the 4x for a sticker. It is stricter with the black frame now. In the same pictures it reads the 158 stickers and nothing else.
- With slides in the holder, pen lines and labels can hide the stickers. ImSwitch then says that it reads none. It does not guess.

The stickers are [ArUco markers](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html) with 4 × 4 cells and a black square of 5 mm. In the picture such a square is about 60 to 70 pixels wide.

## What it does not do

ImSwitch does not read the stickers by itself, for example at the start or after a change of the lens. Press the button after every change. The sticker also says nothing about the focus: after a change, [calibrate the objective](../calibrate-objective/README.md).

## Related

- [Calibrate an objective](../calibrate-objective/README.md)
- [How the lens protection works](../../../explanations/lens-protection/README.md)
