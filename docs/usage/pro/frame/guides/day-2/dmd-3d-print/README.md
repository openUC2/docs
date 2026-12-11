---
sidebar_label: DMD 3D print (experimental)
sidebar_position: 57
---

# 3D printing with the DMD (experimental)

With a UV projector on the microscope, ImSwitch prints small parts in liquid resin. The picture of
the projector comes from its DMD, a chip with 1280 × 720 tiny mirrors, one for each pixel.

The *DMD 3D Print* app cuts a 3D model (an STL file) into layers. The DMD shows one layer after the
other, the objective images it into the resin, and the UV light hardens the resin there. Between
two layers the stage moves Z by the thickness of a layer.

With a 4x objective, one DMD pixel is about 2 µm wide in the sample and the whole DMD covers about
2.7 × 1.5 mm. Larger parts are printed [in tiles](#print-a-part-larger-than-the-dmd).

![The DMD 3D Print app: the steps on the left, the part on the DMD's field in the middle, the camera image and the layer on the right](./IMAGES/app.png)

The screenshots on this page come from ImSwitch's simulated microscope.

:::caution UV light and a moving stage
- Never look into the projector, the objective or the beam.
- A print moves Z by itself. On a FRAME the glass moves **towards the objective**, by the height of
  the part. The part has to be clearly lower than the working distance of the objective. ImSwitch
  refuses to go too far only if the limits of Z are set, so stay at the microscope.
- Keep the resin away from the objective and off your skin: use a glass-bottom dish or a frame on
  the slide, and wear gloves.
:::

## How a part grows

![The focus stays in place; after every layer the glass moves down by dz, and the next layer hardens on top of the last one](./IMAGES/layers.svg)

The focus stays in place, and the glass moves. The first layer hardens on the glass. Then the glass
moves down by one layer (dz), so that the focus is at the top of the first layer, and the next one
hardens there.

The light does not end at the focus, though. For every layer it passes through the whole drop of
resin. With a 4x objective (NA 0.1) its picture stays sharp over about 60 µm, and 1 mm further up
it is only about 0.1 mm wider. So the light of all layers adds up, and a spot hardens the higher
the more light it got in all:

- Flat parts work best: text, gears or channels, up to about 0.2 mm high.
- Overhangs and hollow spaces fill up. A boat becomes a block with the outline of a boat.
- Too much light makes the walls thick and grows a skin around the part. That is why the
  [exposure time](#find-the-right-exposure) matters.

## What you need

- **The DMD**: the projector of an Anycubic Photon Ultra (1280 × 720 pixels, UV LED) on a Raspberry
  Pi Zero 2 W with [openUC2's DMD software](https://github.com/openUC2/openUC2-Photon-Ultra-DLP-Driver).
  Its picture has to be sharp in the sample at the same Z as the camera image.
- **A camera that sees the DMD's light**, and something that shows it: a fluorescent slide.
- **Resin** for UV resin printers (405 nm).
- **ImSwitch** from December 2026 or newer.

## 1. Connect the DMD (once)

1. Write the SD card image from the
   [latest release](https://github.com/openUC2/openUC2-Photon-Ultra-DLP-Driver/releases/latest) to
   a microSD card, for example with Raspberry Pi Imager (without OS customisation). Put the card
   into the Pi.
2. Connect the 12 V supply of the projector. Connect the Pi's **USB** port (not *PWR IN*) to the
   computer that runs ImSwitch. After one to two minutes the Pi appears there as a network adapter.
   On Windows, see the
   [software's README](https://github.com/openUC2/openUC2-Photon-Ultra-DLP-Driver#quick-start).
3. On that computer, open `http://192.168.9.2:8000` in a browser. The test page of the DMD appears.
4. Add the DMD to the ImSwitch [setup file](../../../reference/config-json/README.md), and `"SLM"`
   to its `availableWidgets`:

   ```json
   "slm": {
     "display": "network", "host": "192.168.9.2", "port": 8000, "settleTimeMs": 50
   }
   ```

5. Restart ImSwitch, and switch on *DMD 3D Print* in the *App Manager*.

## 2. Calibrate the camera to the DMD

The calibration tells ImSwitch where each DMD pixel lands on the camera image, and how large it is
in the sample. The size comes from the camera's pixel size, so
[calibrate that](../calibrate-pixel-size/README.md) for your objective first. Repeat this step
whenever you change the objective, or move or turn the camera or the DMD.

1. Put the fluorescent slide on the stage and focus on it.
2. Open the app *DMD 3D Print* and press *Calibrate…* in the step *Camera ↔ DMD*.
3. Choose a camera exposure at which the light of the DMD is bright but not saturated. With 100 ms
   or more, the UV light is on only while the camera takes an image.
4. Press *Run* under *Automatic*. The DMD shows five spots, one after the other, and ImSwitch finds
   each of them on the camera image. At the end it says, for example, *Calibrated: 0.35 px rms over
   5 spots.*
5. If it does not find the spots, press *Start* under *Manual*, click each spot on the camera image
   (three at least), then press *Compute*.

Close the window. The step now says how large the DMD is in the sample, for example:

> One DMD pixel is 2.080 µm.<br/>
> The camera sees 3168 × 2376 µm: 1.19 × 1.59 of the DMD.

### Print area

If the light of the outer pixels does not arrive in the sample, leave these pixels out. Three buttons
in the step *Camera ↔ DMD* set which part of the DMD prints:

| Button | Print area |
|---|---|
| *Whole DMD* | all pixels |
| *Camera view* | the part of the DMD that the camera sees |
| *Measure…* | the part whose light arrives: lights the whole DMD for one camera image and looks where it is bright. The fluorescent slide has to be in focus. |

You can also type the edges in DMD pixels (*Left*, *Top*, *Right*, *Bottom*).

## 3. Load the part

1. In the step *Part*, press *Upload STL* and choose the file.
2. **Size**: an STL file does not say its unit, so choose *mm* or *µm*. *Fit to field* makes the
   part as large as the field allows. For an exact size, type it into *Size x*, *y* or *z*; the
   other two follow.
3. **Orientation**: press *Lay flat*, then click the face the part should stand on. You can also
   press *Turn* and drag a ring, or type the angles. The app adds no supports: every layer has to
   be connected to the ones below.
4. **Position**: press *Move* and drag the arrows, or click on the camera image where the part's
   centre should be. *Centre on DMD* brings the part back to the middle.

### Or write a text

In the step *Part*, choose *Text* instead of *STL* and type it. It can have several lines.

![A text as the part](./IMAGES/text.png)

- *Letters y* is the height of a capital letter, *Height z* the thickness of the text.
- *Width x* is the width of the whole text. Leave it empty to keep the proportions of the letters.
- *Fit to field* makes the text as large as the field allows.

The text reads correctly on the camera image. If it should read correctly from the other side of the
glass, switch on *Mirror*.

### Check the part

In the 3D view, orange is the field of the DMD and the dashed line is the camera image. The slider
below shows the part layer by layer; the same layer lies in orange over the camera image. Switch
*Layer on the camera image* off to see the sample alone.

If you already have the layers as pictures, choose *Slices*: it prints a sequence of the
*SLM / DMD* app, one picture per layer.

## 4. Set the layers and the exposure

| Field | Meaning | Default |
|---|---|---|
| *Layer dz µm* | Thickness of a layer. Under a 4x objective use 20 to 50 µm: more layers only mean more light. | 1 |
| *Exposure ms* | Light per layer, in steps of about 17 ms | 50 |
| *Base layers* | Number of first layers that get the longer *Base exposure ms*, so that the part sticks to the glass | 0 |
| *Base exposure ms* | Light for each of these layers | 100 |
| *Wait after Z ms* | Pause after each Z move, until the resin is still | 500 |
| *LED PWM* | Brightness of the UV LED, 0 to 1023. Empty: as it is | empty |

Exposure times from a resin printer are far too long here: the same light falls on an area about
1500 times smaller.

### Find the right exposure

The right amount of light depends on the resin, the objective and the LED. Measure it once:

1. In the step *Part*, choose *Test*. These six squares are lit for 1, 2, 4, 8, 16 and 32 layers;
   the number stands below each square.
2. Set *Exposure ms* to 50 and print. The squares get between 50 and 1600 ms of light.
3. Wash off the liquid resin. Look for the first square that stands firm and has sharp edges. Its
   number times the exposure is the light that a spot needs **in all**: square 4 is 4 × 50 = 200 ms.
4. Divide this by the number of layers of your part. The result is your *Exposure ms*: 200 ms for a
   part of one layer, 50 ms for a part of four.

![The test squares](./IMAGES/test-squares.png)

If even square 1 is too thick, print again with 17 ms or with a lower *LED PWM*. If no square is
left, try 500 ms, and clean the glass with isopropanol: the squares may be hard but not stick.

## 5. Set the zero layer

The zero layer is the Z of the first layer: the surface the part grows on has to be in focus there.

![The step Zero layer](./IMAGES/zero-layer.png)

1. Put the slide with the resin on the stage.
2. Focus on the glass where the resin touches it, for example on a dust particle or on the edge of
   the resin. To see the DMD's own picture, press *Show layer 1 on the DMD*, then *Expose* for a
   short pulse of light. The pulse **hardens the resin it falls on**, so do this next to the place
   where you want to print.
3. Press *Use current Z*.
4. *Next layer*: choose **Z + dz** if the part stands on the glass, as in the drawing above. Choose
   **Z − dz** if it hangs from a surface above the resin. To see which way that is, move the stage
   by a layer or more with the buttons *Z +* and *Z −*; *Back* returns to where it was.
5. Switch on *Back to the zero layer after the print* if the stage should return there when the
   last layer is done.

Set the zero layer again for every new slide. If the field is empty, the print starts at the Z the
stage has at that moment.

## 6. Print

1. Read the line next to *Print*: the number of layers, the Z range, how long the light is on and
   how long the print takes.
2. Press *Print*. ImSwitch tells you once more where Z moves. Confirm to start.

![A print is running](./IMAGES/printing.png)

- *Pause* waits for the layer that is being exposed. While the print is paused you can move the
  stage; *Resume* moves X and Y back and goes on.
- *Stop* switches the light off at once. The stage stays where it is.
- While it prints, ImSwitch refuses all other moves of the stage.
- The print runs in ImSwitch itself: you can close the browser.

Afterwards wash the part in isopropanol, and only then cure it with a UV lamp. The lamp also hardens
the resin that is still on the part.

## Resin, glass and objective

- **A thin film is better than a drop.** Nothing can harden higher than the film, and it has no
  curved surface that throws the light sideways. Put two strips of adhesive tape (about 50 µm thick)
  on the slide, a small drop of resin between them, and a coverslip or a piece of transparency film
  on top. Treat the side that should come off with a release agent, such as silicone oil.
- **Spin coating** is not needed. It makes a thin film too, but the film lies open, and oxygen from
  the air keeps the surface of the resin liquid.
- **Objective**: a higher magnification prints finer detail on a smaller field. Solid areas still
  harden all the way through.

  | Objective | One DMD pixel | Field |
  |---|---|---|
  | 4x / NA 0.1 | 2.1 µm | 2.7 × 1.5 mm |
  | 10x / NA 0.3 | 0.8 µm | 1.1 × 0.6 mm |
  | 20x / NA 0.4 | 0.4 µm | 0.5 × 0.3 mm |

- **Glass**: slides of 1 mm are good up to about NA 0.3. Above that use coverslips, and check the
  working distance.
- **Daylight and the UV light harden the resin.** Keep it covered, and focus with white or red light.
- **Parts with overhangs** need the arrangement of a resin printer: the light comes through a window
  with only a thin film of resin above it, and the part hangs from the slide, which moves up by one
  layer at a time (*Z − dz*). We have not tried this yet.

## Print a part larger than the DMD

In the step *Part*, switch on *Print in tiles*. The app divides the part into fields of the DMD and
shows them in orange. *Overlap µm* is how far neighbouring tiles overlap. The resin has to cover
all tiles.

![A part printed in four tiles](./IMAGES/tiles.png)

Each tile is printed from its first to its last layer. Then Z goes back to the zero layer, and X and
Y move to the next tile. At the end X and Y return to where they were.

The tiles only meet if ImSwitch knows how the stage moves on the camera image. Measure this once,
with the same camera and objective: *FRAME Settings* → *Automatic Pixel Calibration*, pattern
*Grid*, *Start calibration*, then *Apply*. Do it again whenever the camera was turned: an error of
3° already shifts neighbouring tiles by 5 % of their length.

## If something looks wrong

| What you see | What to do |
|---|---|
| *Calibrate the camera to the DMD first …* | Do [step 2](#2-calibrate-the-camera-to-the-dmd). |
| *only … of 5 spots found* | Focus on the fluorescent slide and raise the camera exposure. Otherwise calibrate by hand (*Manual*). |
| *the model reaches past the … print area and is cut there* | Press *Fit to field* or *Centre on DMD*, or print in tiles. |
| *the model is only … DMD pixels wide: check the unit* | Change *Unit* from *µm* to *mm*. |
| *Z … leaves the travel range …*, or *… is past the focus ceiling …* | The stage must not go that far: the glass could touch the objective. Make the part lower. Do not switch the limits off. |
| *no tiles: calibrate the stage to the camera* | Run the [*Automatic Pixel Calibration*](#print-a-part-larger-than-the-dmd). |
| The DMD stays dark | It is only bright while its light is on. Check the 12 V supply, and the test page at `http://192.168.9.2:8000`. |
| The test page does not open | Unplug the Pi's USB cable and plug it in again. |
| The part comes off the glass | Clean the glass with isopropanol and set the zero layer again. Use a longer *Base exposure ms* or more *Base layers*. |
| The layers come apart | Use a longer *Exposure ms* or thinner layers. |
| Holes and gaps are filled, walls are too thick, or a skin grows around the part | That is too much light. Use a shorter *Exposure ms*, fewer and thicker layers or a lower *LED PWM*: [find the right exposure](#find-the-right-exposure). |
| There is a step between two tiles | Run the *Automatic Pixel Calibration* again, and raise *Overlap µm*. |

## For developers

| Endpoint (`/imswitch/api/DMDPrintController/…`) | Does |
|---|---|
| `uploadPrintModel` (POST), `listPrintModels`, `deletePrintModel` | the STL files |
| `getPrintField` | the DMD and the camera image in µm |
| `planPrint` (POST) | slices and checks a print; moves nothing and switches no light on |
| `getPrintLayer`, `showPrintLayer` | one layer as a picture, or on the DMD |
| `startPrint` (POST) | prints: moves Z (with tiles also X and Y) and switches the UV light on |
| `pausePrint`, `resumePrint`, `stopPrint`, `getPrintStatus` | the running print |

The calibration and *Measure…* are `runSLMAutoCalibration` and `measureSLMArea` (POST) of
`SLMController`; both switch the light on. With `"slm": {"display": "virtual"}` the app runs without
a DMD, also on the virtual microscope. More in ImSwitch's
[docs/SLM.md](https://github.com/openUC2/ImSwitch/blob/master/docs/SLM.md).

## Related

- [Calibrate the pixel size](../calibrate-pixel-size/README.md)
- [How the sample moves](../Principles-of-sample-movement/README.md)
- [A structured-illumination microscope with the same projector](../../../../../../dev/examples/os-sim/tutorial.md)
