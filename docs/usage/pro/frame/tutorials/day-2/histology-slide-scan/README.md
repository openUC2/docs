---
sidebar_label: Histology slide scan
sidebar_position: 25
---

# Scan the tissue on histology slides

In this tutorial you scan every tissue section on up to four slides with the 4x objective, or parts of them with the 20x. You select the slides, and the FRAME takes a quick colour overview of them, the *prescan*. On the prescan it finds the tissue and plans one scan area per section, places focus points on the tissue and picks a spot of clear glass to correct the illumination. Then it scans the tissue and nothing else.

Everything happens in the *Wellplate* app. The steps build on the tutorial [Run a large-area (stitched) scan on a slide](../stitching-scan-on-a-slide/README.md); read that one first if the app is new to you. *Why* each step works the way it does is explained in [How scanning works](../../../explanations/how-scanning-works/README.md).

![The Wellplate app after Detect tissue](./IMAGES/wellplate-after-detect-tissue.jpg)
*The Wellplate app after Detect tissue: the prescan of two slides under the plate map, focus points (crosses) on the sections, one position per section in the list and 268 tiles in the summary.*

## What you need

- A FRAME with the 4x objective, a colour camera and the *4 Slide Heidstar* sample holder.
- Stained slides, for example H&E or IHC. With a colour camera the FRAME tells pen marks apart from stain. A greyscale camera finds pen marks as tissue.
- A homed stage: the slide outlines of the layout assume the stage was homed after it was switched on ([homing](../../../guides/day-2/homing/README.md)).
- Free disk space: about 30 MB per tile with both the OME-Zarr and the stitched OME-TIFF on. The 1.3 × 3.4 cm section shown at the end of this page was 195 tiles at 4x, about 6 GB. The size estimate in the app is lower than that.

## Step 1: Focus and set the light in Live View

- In the *Live View* app, move to a section, switch on the *LED* and bring the section into focus.
- If you cannot find the focus, for example on a new slide or in another holder, press *Find sample* in the *Wellplate* app or in the autofocus panel of *Live View*. The window shows how far Z will move before anything starts. Z moves up in coarse steps from *From Z* and never goes above *To Z*, then stops at the sharpest plane. Other sharp planes, such as dust on the coverslip, are listed with a *Go to* button. In the *Wellplate* app the light of the first channel is switched on for the search.
- Set the exposure so that the glass is bright but not white: nothing in the histogram may sit at the right end. On our FRAME 0.25 ms worked. At 0.28 ms parts of the glass were saturated, and the shading reference (step 7) is refused when more than 0.2 % of its pixels are.
- The FRAME remembers this exposure for the objective in use: when the turret comes back to it, the exposure comes back too.

## Step 2: Select the slides

- Open the *Wellplate* app and choose the layout *4 Slide Heidstar*.
- Choose *Well* in the tool row and click each slide that carries sections. Each click adds the whole slide as one position.
- Alternatively, choose *Area* and drag one rectangle over the slides.

## Step 3: Prescan

- Under *Channels* (step 5), the *LED* must be on: the prescan switches on the first channel's light by itself and switches it back afterwards. Without a channel it leaves the light as it is.
- *Prescan with* chooses the objective for the prescan, normally the 4x. If another objective is in the beam, the FRAME switches to the prescan objective, with its stored focus and exposure, and back afterwards.
- Press *Prescan*. The stage sweeps the selected slides line by line at full speed, and the overview appears under the plate map line by line. Two slides take about 4 minutes. Leave the stage alone while it runs.
- The first lines may look shifted sideways while the prescan runs. The FRAME measures the delay between the camera and the moving stage on the way, and lays the early lines out again when the prescan ends.
- *Strobed prescan*, under the three dots next to *Prescan*, gives sharper overviews on FRAMEs with the LED board Rev. F: [use the strobed prescan](../../../guides/day-2/strobed-prescan/README.md). Otherwise leave it off.
- If the *Stage Map* app is still mapping, the prescan stops it and says so.

## Step 4: Detect tissue

- Press *Detect tissue*. After a second a message says what it did, for example:

  > 5 tissue region(s) added. focus map on, 22 focus point(s) on the tissue. 15 pen mark(s) left out. shading correction on, reference on clear glass.

- What happened, on the plate map (the legend under the map names each colour):
  - Each section became one scan area in the position list, named after its slide (*Slide2_tissue1*, …). Its outline is the dashed blue line; the tissue found is green. Sections closer than 3 mm to each other share one area, and so one image. The outline of an area follows the tissue with a margin, and the area is tiled again when you change the objective.
  - The slide selections from step 2 were removed.
  - Focus points were placed on the tissue, shown as crosses on the plate map, and the focus map was switched on.
  - Pen marks were left out, a spot of clear glass (cyan ring) was chosen for the shading reference, and the shading correction was switched on.
- Check the result: zoom into the plate map. Remove an area you do not want with the bin icon in the position list.
- Correct an area with *Brush* in the tool row. *Add* paints tissue that was missed, and *Erase* removes what is not tissue, such as a smear or a pen mark next to a section. Set the size of the brush in *Brush radius (µm)*. A stroke changes the area it starts in. The scan outline keeps its margin around the green tissue, and the tiles and focus points follow when you let go. A stroke away from all areas makes a new area. Erasing a whole area removes it.
- With a greyscale camera, delete the areas that cover pen marks.

## Step 5: Check the channel

- On the *Channels* tab the *LED* must be on, with the intensity and exposure from step 1. If not, press *Read and apply current exp/gain/LED settings*.
- If no channel is on, the scan keeps the light exactly as it is at the start. The message in step 4 says so.

## Step 6: Check the focus settings

- On the *Z / Focus* tab keep *Single Z*: the focus map sets the Z of every tile.
- Under *Advanced Settings*, *Range (±μm)* and *Resolution (μm)* define each focus search. At 4x, ±150 µm in steps of 15 µm worked; one focus point takes about 8 seconds. When the best focus lies just outside the range, the FRAME searches once more, centred on that edge.
- On the *Focus Map* tab, *Enable Focus Mapping* must be on. *Planned Grid Points* lists the focus points of each area.

## Step 7: Check the shading correction

- On the *Output* tab, the card *Shading Correction (flat-field)* must be on. It shows the clear-glass spot from step 4. At the start of the scan the FRAME takes the reference there: 9 frames of the glass and one with the light off, in about 10 seconds.
- *Clear glass is here* sets the spot to the current stage position. Use it when you know a cleaner spot of glass.
- *Use the stored reference* reuses the last reference of this objective and light instead of taking a new one.
- Only the stitched image is corrected. The single tiles stay as the camera recorded them.
- Choose the files to write. The OME-Zarr and the stitched OME-TIFF each hold the whole image; keeping only one of them halves the data.

## Step 8: Start the scan

Press *Start*. The scan runs in three phases:

1. **Focus map:** the FRAME searches the focus at every focus point, about 8 seconds each.
2. **Shading reference** on the clear glass, about 10 seconds.
3. **Tiles**, one area after the other, about 0.7 seconds per tile at 4x. Tiles already taken turn solid blue on the plate map.

On our FRAME, 5 sections on two slides with 22 focus points and 268 tiles took 4 minutes for the focus map and 3 minutes for the tiles.

## Step 9: Open the result

Each run gets its own folder, `ExperimentController/<date>_<time>` in the data folder. It holds:

- one OME-Zarr per section (`…_Slide2_tissue1.ome.zarr`) and, if switched on, a stitched OME-TIFF (`…_Slide2_tissue1/stitched.ome.tif`),
- `flatfield_LED`, the shading reference the run used,
- the protocol `…_experiment_protocol.json` with all settings, and `step_timings.json`.

When the scan has finished, the bar under *Start* shows the last scan. *Open image* opens it in the *OME-Zarr Viewer* app, and *Show in File Manager* opens its folder. Open the OME-TIFF in QuPath or Fiji.

![One section of the test run, scanned at 4x](./IMAGES/slide2-result.jpg)
*One section of the test run, 195 tiles at 4x, shading-corrected and kept in focus by the focus map.*

## Scan with the 20x after a 4x prescan

The 4x finds the tissue; the 20x then scans it at 0.13 µm per pixel. Before the first time on a FRAME:

1. **Store the focus of both objectives on the same spot.** *Keep focus* moves Z by the difference between the two stored foci when the turret switches. In the *Objective* panel, focus the 4x on tissue and save its Z. Lower Z, switch to the 20x with *Keep focus* off, focus it on the same tissue from below and save its Z. On our FRAME the 20x focus lay 8.26 mm above the 4x focus; the value stored before was 10.38 mm, which would have driven the 20x into the slide.
2. **Set the 20x exposure once** in *Live View*. The FRAME keeps it for the 20x and the 4x exposure for the 4x: on our FRAME 4 ms and 0.25 ms with the LED at full power.

Then, with the 20x in the beam and focused:

- Run steps 2–4 with *Prescan with* set to 4x. The FRAME prescans with the 4x and comes back to the 20x; the scan areas get the 20x focus.
- Positions also follow when you switch the objective yourself with *Keep focus* on.
- *Z / Focus*, *Advanced Settings*: *Range (±μm)* 60, *Resolution (μm)* 6, *Two-Stage Focus* on. Each focus point then takes about 8 seconds.
- Set a tile overlap of 10–15 % and stitch with Ashlar. At 0.13 µm per pixel, a stage error of 1–2 µm is already a visible seam between tiles placed edge to edge.
- Check the size: a whole section at 20x is thousands of tiles (3532 for the 1.3 × 3.4 cm section above, about 30 MB each). Scan a part with *Area*, or make room on the disk first.

## If something looks wrong

| You see | Likely cause | What to do |
|---|---|---|
| Part of a section is not scanned | the tissue there is too pale to be found | paint the missing part with *Brush* (*Add*) before you start |
| A grid of stripes in the stitched image | the shading reference was taken on unusual glass (a smear, the edge of the mounting medium) or on saturated glass | move to clean glass, press *Clear glass is here*; lower the exposure |
| Some sections are blurred | their focus lies outside the search range, or a focus point sits on glass | increase *Range (±μm)*; remove focus points that are not on tissue |
| The prescan's lines still zig-zag at the end | the delay between camera and stage could not be measured, e.g. on nearly empty slides | run the prescan again |
| The prescan shows the slides beside their outlines on the plate map | the stage has lost its position | home the stage, then prescan again ([more](../../../guides/troubleshooting/motion-homing/README.md#slides-sit-beside-their-outlines-after-a-prescan)) |
| Pen marks were scanned | greyscale camera | delete those areas before you start |
| The prescan or the 20x images are white or black | the objective has no stored exposure yet | set the exposure once in Live View with that objective in the beam |
| After switching to the 20x the image is far out of focus | the stored foci of the two objectives do not belong together | store both foci on the same spot (section *Scan with the 20x*) |
| Parts of a 20x scan are soft | a thick section has more than one sharp layer, and the focus points picked different ones | add focus points on the same structure, or scan a few Z planes |
| Seams between 20x tiles | the tiles touch without overlap | set 10–15 % overlap and stitch with Ashlar |
| In a 20x scan the rows seem to be in the wrong order, and the tissue does not continue from one row of tiles to the next | the pixel calibration of the 20x mirrors the image; the *Pixel calibration* tab in FRAME settings warns that the objectives disagree on the image flip | calibrate the 20x again; scans already taken have every tile upside down |
| *Find sample* says it found no focus | the light was off, or the slide's focus lies outside the window | switch the light on, or widen *From Z*/*To Z* carefully |

:::danger One ImSwitch per FRAME
Never run two ImSwitch programs on one FRAME at the same time, for example a second one started while the first still runs. Both send commands to the stage, and the stage can lose its position. In a test this shifted the X axis by 22 mm, and only homing fixed it. Newer ImSwitch versions refuse to start when another one already uses their port ([port in use](../../../guides/troubleshooting/software-imswitch/README.md#imswitch-exits-at-start-port-in-use)).
:::

## Related

- [How scanning works](../../../explanations/how-scanning-works/README.md)
- [Run a large-area (stitched) scan on a slide](../stitching-scan-on-a-slide/README.md)
- [Keep a big scan in focus with a focus map](../focus-map/README.md)
- [Data output](../../../guides/day-2/data-output/README.md)
