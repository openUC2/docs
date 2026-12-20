---
title: miniFRAME - STORM / SMLM
sidebar_label: STORM / SMLM
---

# miniFRAME - Single-molecule localization (STORM)

![dSTORM of microtubules in COS-7 cells, Alexa Fluor 647, recorded and reconstructed on a miniFRAME](./miniFRAME/storm_cos7_alexa647.webp)

*Microtubules in COS-7 cells labelled with Alexa Fluor 647, recorded with a miniFRAME (638 nm laser, sCMOS camera, Raspberry Pi) and localized with webSMLM. Scale bar 10 µm.*

Single-molecule localization microscopy (SMLM: dSTORM, PALM, DNA-PAINT) does not take one picture. It records many thousands of frames in which only a few dye molecules light up at a time, finds each of them, and fits its position to a few tens of nanometres. The image is then drawn from these positions.

With the **STORM app** in ImSwitch, the miniFRAME records every frame the camera delivers and localizes the blinks while it records. After the run you can check the result in webSMLM, measure drift and resolution, and correct the drift.

:::note
The STORM app is new. If your ImSwitch does not show the controls described here, update ImSwitch first (see [miniFRAME Software](./02_miniFRAME_Software.md)).
:::

## What you need

| Part | Why |
|---|---|
| [miniFRAME](./README.md) with XYZ stage and laser engine | the stage holds the sample, Z keeps the focus; the [light path](./README.md#the-light-path) lights a wide field |
| Laser at 638–640 nm (for Alexa Fluor 647, JF635 and similar), optionally 405 nm | the red laser makes the dyes blink, the 405 nm laser brings dark dyes back |
| Fast monochrome camera, e.g. an sCMOS such as the Tucsen Libra 16 | blinks are dim and short: low noise and high frame rates count; how to [mount a large camera](./README.md#the-camera) |
| **A USB 3 drive: an SSD, or a fast stick in a blue USB 3 port** | every frame is saved; the SD card is too slow (see [Where the data goes](#where-the-data-goes)) |
| Sample in a blinking buffer, e.g. dSTORM buffer for Alexa Fluor 647 | without the buffer the dyes do not blink |
| Laser safety goggles for the wavelengths you use | see below |

:::danger Laser safety
dSTORM needs high laser power in the sample. Wear goggles for the laser's wavelength while the laser is on, close the housing where you can and keep other people out of the beam path. ImSwitch switches all lights off at the end of a run, but not if the computer crashes.
:::

## Overview of a run

1. Find a cell with the live view at low laser power.
2. Choose a **camera region** that just holds the cell.
3. Set the camera's gain and offset, then **Set up with test frames**.
4. Choose how long to record and who localizes, then **Start**.
5. Watch localizations, precision and drift while it records.
6. Afterwards: **Recordings** → localize again, measure quality and drift, open in webSMLM.

## 1. Open the STORM app

Open the **STORM** app from the app menu (switch it on in the App Manager if it is not listed). On the left are the lights, the camera region, the stage with a focus slider and the analysis settings. On the right are the live picture, the numbers of the run and the load of the computer.

The live view is the same as in the main Live View: **Auto** stretches the levels to the picture, the histogram shows the counts and the detail window shows part of the frame at full resolution. Single blinks are dim; use Auto or the detail window to see them.

![](./miniFRAME/1797663021276.gif)

## 2. Camera region

The smaller the region, the more frames per second the camera delivers and the less data is written. Choose 512 × 512, 256 × 256, … or draw the region on the map of the sensor. When you leave the STORM app, the camera gets back the region it had before.

| Region | Frame rate | Data rate (16 bit) |
|---|---|---|
| 256 × 256 | 100 fps | 13 MB/s |
| 512 × 512 | 100 fps | 52 MB/s |
| 1024 × 1024 | 10 fps | 21 MB/s |
| 2048 × 2048 | 40 fps | 336 MB/s |

## 3. Test frames: setting up the analysis

Enter the camera's **gain** (electrons per count) and **offset** (counts without light) from its data sheet. Precision and photon numbers are only right with these values. Left empty, the offset is estimated from the first frame.

**Set up with test frames** → **Take test frames** switches the lights you ticked on for a few frames only, fits these frames and switches the lights back. You see the blinks that were found, their photons, precision and width, and hints such as *too dense*, *too dark*, *saturated* or *out of focus*. Threshold and PSF width are suggested from the frames. You can try other settings on the same frames without more light. **Use these settings** takes them over for the run.

## 4. Run settings

| Setting | What it does |
|---|---|
| **When to stop** | after a number of frames, after a time, or *Until stopped* |
| **Localize with** | *Nobody* (only record, least load on the Raspberry Pi), *ImSwitch*, *webSMLM* in this browser, or *Both* |
| **Save** | keeps the raw frames and the localizations; without it you get only the live result. With *Nobody* the frames are always saved |
| **Correct the drift** (analysis settings) | measures the drift from the localizations and takes it out of the live picture (on by default) |
| **Follow the focus (moves Z)** | off by default. When the blinks get wider, it moves Z a small step up and down and goes to the sharpest position. **It moves Z by itself**, at most 3 µm from where the run started |
| **Lights off when done** | switches all lights off at the end of the run, also after Stop or an error (on by default) |

If nothing is lit when you start, the page says *No light is on*.

## 5. During the run

The tiles above the picture tell you how the run goes:

- **Per frame** (localizations): falling means the dyes bleach or stay dark; add some 405 nm light. Very many means blinks overlap; raise the red laser or lower the 405 nm.
- **Precision** and **Photons**: the median of the latest blinks.
- **Width**: growing width means the focus drifts.
- **Drift**: how far the sample has moved since the start.

The chips show the load of the computer: CPU, memory, temperature and how long the disk lasts at this rate. If the live analysis is slower than the camera, it leaves frames out and says so. The recording itself never waits for it.

## 6. Afterwards

The **Recordings** tab lists the runs on the disk.

- **Localize again** plays a recording to ImSwitch, to webSMLM or to both, with every frame. Camera and lights stay off. The raw frames are not changed; new results go into a folder next to them.
- **Quality, drift** measures a run: localizations per frame and fading, photons, precision, width over time (focus), drift, and the resolution (FRC) before and after drift correction. It also saves a drift-corrected localization table and picture.

### webSMLM

[webSMLM](https://github.com/HohlbeinLab/webSMLM) by the Hohlbein lab analyses SMLM data in the browser. ImSwitch includes a copy and sends it the frames, live or from a recording, with pixel size, gain and offset already set. Two independent analyses that agree are a good check of the data.

Over Wi-Fi, use a small camera region: the frames go over the network to the browser.

### Many recordings at once

On the computer that holds the data, one command writes a report for a whole folder of recordings, with drift, quality and resolution of each run:

```bash
python -m imswitch.imcontrol.model.smlm_report /path/to/recordings --out report --corrected
```

Open `report/index.html`. The localization tables (CSV with ThunderSTORM column names) also open in ThunderSTORM, Picasso and webSMLM. For the drift correction of the COMET method, take the localizations to [smlm.tools](https://smlm.tools).

## Where the data goes

A run writes every frame. At 512 × 512 and 100 fps that is 52 MB/s, or 3 GB per minute.

- **Record to at least a USB 3 drive**: an SSD, or a fast USB stick in a blue USB 3 port. The STORM app warns when the data folder is on the SD card or on USB 2.
- The SD card and USB 2 keep up only with small regions or low frame rates. Frames that the disk cannot take wait in memory; when it is full, frames are lost and counted as *lost (disk)*.
- A run stops by itself when less than 2 GB are left on the disk.
- Choose the drive with the storage button in the top bar (*Storage Management*).

Each run is a folder `STORMController/<time>_<name>/` with the raw frames (OME-TIFF or OME-Zarr), the camera frame numbers and times, the localizations, the drift, the reconstruction and the settings. Copy whole runs to a NAS or Dropbox from the File Manager.

## Troubleshooting

| What you see | What to try |
|---|---|
| Few or no blinks | Buffer old or missing; laser power too low; focus not on the cell |
| The picture is full of overlapping spots | More red laser power, less 405 nm light, wait until enough dyes are dark |
| *lost (camera)* frames | Smaller camera region, shorter exposure, camera on its own USB 3 port |
| *lost (disk)* frames | Record to a USB 3 SSD; smaller region |
| Width grows during the run | Focus drift: refocus with the focus slider, or switch on *Follow the focus (moves Z)* |
| Precision and photons look wrong | Enter the camera's gain and offset |
| The reconstruction looks blurred in one direction | Drift: keep *Correct the drift* on and run **Quality, drift** afterwards |
