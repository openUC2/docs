---
title: Galvo Add-On
sidebar_position: 0
description: Laser scanning for the openUC2 FRAME - the FLIM scanner module, its galvo interface board, building and aligning it, troubleshooting, and how well the optics perform.
---

# Galvo Add-On

The Galvo Add-On turns a UC2 microscope into a laser scanning microscope. Two fast mirrors steer a focused laser beam across the sample, point by point and line by line, and a detector measures the light from each point. The scan is generated on our galvo interface board, which also tells external detectors when a pixel, a line or a frame begins.

Together with FLIM LABS it forms the **FLIM laser scanner** for the openUC2 FRAME (module
`OPM - 0004 - FLIM 488`). A 488 nm fibre laser is scanned by a galvo pair through an f50 /
f160 telescope into the objective. The fluorescence returns the same way to a detection
fibre that acts as a confocal pinhole.

![](./IMAGES/svg/opm0004_map.svg)

## Where do I start?

### Build or align the scanner

- [**Build and align the FLIM laser scanner**](./tutorials/align-the-flim-scanner.md):
  eleven steps from the fibre to a scanned image, each with a picture and a check.

### Fix one particular thing

- [Re-align after transport](./how-to/realign-after-transport.md): only two kinematic cubes
  and the galvo centre.
- [Fix a clipped or off-centre beam](./how-to/fix-a-clipped-beam.md): D-shaped, crescent or
  missing spot at the objective.
- [Fix a stretched image](./how-to/fix-a-stretched-image.md): one axis longer than the
  other.
- [Choose an objective](./how-to/choose-an-objective.md): 4x, 10x or 20x, and how to
  measure the PSF.
- [Stripes, dots or lines in FLIM images](./explanation/flim-image-artefacts.md#what-you-see-and-what-to-do):
  from what you see to what to do.
- [A second peak in the FLIM decay](./explanation/flim-signal-cables.md#choosing-and-checking-the-cables):
  choose and check the detector and sync cables.

### Understand how it works

- [How laser scanning works](./explanation/how-laser-scanning-works.md): confocal pinhole,
  4f pupil relay, filling the pupil, descanned detection, timing.
- [Optical quality and limits](./explanation/optical-quality-and-limits.md): what an
  Optiland simulation of the module says about clipping, field curvature, the galvo
  mirrors and alignment errors.
- [Stripes, dots and lines in FLIM images](./explanation/flim-image-artefacts.md): what the
  scan configuration, the USB link and the pixel clock timing do to a FLIM LABS image.
- [Signal cables and a second peak in the decay](./explanation/flim-signal-cables.md): an
  echo on the detector cable, how the bench tests found it, and why to calibrate again after
  any cable change.

### Look up a number

- [Optical layout of the FLIM module](./reference/optical-layout.md)
- [Scan parameters](./reference/scan-parameters.md): every field of the raster command, what
  it does to the image, and the recommended values for FLIM
- [Optical simulation (Optiland)](./reference/simulation.md)
- [Galvo interface board](../../../dev/hw/electronics/galvo-interface/README.md)
- [Trigger outputs (measured)](./reference/trigger-outputs.md)
- [Galvo driver board](./reference/galvo-driver-board.md): the red ±15 V servo drivers, their
  trimmers and how to identify them

## The galvo interface board

A Seeed XIAO ESP32-S3 calculates the scan. A 12-bit converter turns it into two differential signals of ±10 V, which also suit low-cost galvo drivers. Three 50 Ω outputs mark the beginning of each pixel, line and frame, and a U.FL output switches the laser off while the mirrors fly back. The board sits on the CAN bus, so ImSwitch controls it like every other UC2 device.

It works with the detectors from FLIM LABS, with pulsed lasers and with systems that count single photons. That makes it suitable for confocal microscopy, two-photon excitation and fluorescence lifetime imaging, and also for stimulating single cells with light or writing structures into a material.

```
ESP32-S3 ↔ SPI ↔ MCP4822 DAC → Differential Amps → Galvo Drivers
    │                    │
    │                    ├─ Pixel/Line/Frame triggers
    │                    └─ Laser blanking
    └─ CAN bus → External control
```

### Technical data

| Parameter | Value | Notes |
|-----------|-------|-------|
| Backbone input | 12V ±5% | via JST connector |
| Board consumption | ~50mA | excludes external drivers |
| Galvo supply | ±12V, 2A max | pass-through to drivers |
| DAC resolution | 12-bit | 4096 steps over ±10V |
| Output bandwidth | ~25kHz (-3dB) | limited by amplifier stage |
| Trigger level | 3.3V CMOS | 50Ω back-terminated |
| CAN bus | ISO11898-2, 1Mbit/s | 120Ω termination selectable |

Besides the board you need a pair of galvo mirrors with drivers that accept ±10 V, a laser with a blanking input, a detector with a trigger input and a 12 V power supply.
