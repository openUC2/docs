---
title: miniFRAME
description: The miniFRAME is a motorised microscope built from openUC2 cubes. Its optical engine also fits into the FRAME.
---

# miniFRAME

The miniFRAME is a complete motorised microscope built from openUC2 cubes. It needs 15 × 25 cm on the table, plus the controller next to it. Two layers of cubes, closed by an aluminium plate at the bottom and one at the top, form the **optical engine**. A small XYZ stage, the objective and an illumination arm sit on the top plate. A Raspberry Pi runs ImSwitch, and you operate the microscope in the browser. (**The renderings below are exported from Autodesk Inventor and rendered using Blender; They don't show all the cubes to better indicate the optically relevant parts like lenses, filters, etc.**)

![The miniFRAME with its parts named: illumination arm, sample holder, XYZ stage, top plate, optical engine, camera and controller](./miniFRAME/miniframe_overview.webp)

*A miniFRAME for brightfield and laser fluorescence (638 nm). All renderings on this page are made from the CAD files.*

![](https://shop.openuc2.com/web/image/product.product/2893/image_1024/Professional%20%7C%20miniFRAME?unique=dafb838)

*A real miniFRAME equipped with the same configuration*


## Between the boxes and the FRAME

![Three instruments at the same scale: an interferometer from the Discovery boxes, the miniFRAME and the FRAME. The cubes are blue in all three](./miniFRAME/family.webp)

*The same cubes (blue) in all three, drawn at the same scale.*




openUC2 has three kinds of instruments, and all of them use the same 50 mm cubes:

| | [Discovery boxes](../../disc/README.mdx) | miniFRAME | [FRAME](../frame/README.md) |
|---|---|---|---|
| Made for | learning optics, first experiments | building and testing your own methods | automated imaging, day after day |
| Cubes | open on a plate, put together by hand | two layers, locked between two plates | the same two layers, in a drawer below the stage |
| Sample | moved by hand or with a small stage | small motorised XYZ stage | motorised stage, 127 × 86 mm: a whole well plate |
| Objective | one, in a cube | one, on the top plate, changed by hand | two, on a motorised slider |
| Control | none, or the electronics box | controller with Raspberry Pi and ImSwitch | electronics box with Raspberry Pi and ImSwitch |

You can try an idea with the cubes of a box, build it into a miniFRAME once it works, and slide the same cubes into a FRAME when you want to scan whole plates. **You build the light path only once.** What changes around it is the stage, the objective holder and the illumination.

This works because the optical engine is one part. Once the bottom and the top plate are locked in place, the cubes between them can no longer shift. You take the small stage and the objective off the top plate, slide the engine into the FRAME, and have a fully automated microscope:

![The miniFRAME and the FRAME side by side in light grey, with the same blue optical engine in both](./miniFRAME/same_engine.webp)

*The same optical engine (blue) in the miniFRAME and in the FRAME.*

:::info
 Step by step: [Move the optical engine into the FRAME](./04_miniFRAME_into_FRAME.md). With a laser, one lens moves by one cube; with brightfield and LED fluorescence, the cubes stay as they are.
:::

## How it differs from an ordinary microscope

In an ordinary research microscope, the stand comes first. It is a closed body made for certain methods, and an extra method means an extra module that fits this one stand. In the miniFRAME the light path comes first, and the rest is built around it.

| | Ordinary microscope | miniFRAME |
|---|---|---|
| Body | closed stand with fixed places for the optics | cubes on a 50 mm grid between two plates; you see every lens |
| New method | buy the module made for this stand | exchange or add a cube |
| Looking | eyepieces, camera as an extra | camera only, the picture is in the browser |
| Focus | a focus drive in the stand, by hand or motorised | the stage moves the sample in X, Y and Z; the optics stay still |
| Operation | software on a PC next to it | ImSwitch on a Raspberry Pi: browser, tablet, Python or REST API |
| Files | closed | [CAD](https://github.com/openUC2), firmware and software are open |

An ordinary microscope is better when you want to look through eyepieces, change quickly between many objectives, or need an instrument that nobody has to adjust. The miniFRAME has one objective at a time and a small stage, and you align the optics yourself. In return you can reach every part of the light path.

## What is inside

<img src={require('./miniFRAME/miniframe_layers.webp').default} alt="Exploded view: base plate, lower cube layer, upper cube layer, top plate, stage with objective, and illumination arm" width="680" />

From bottom to top:

1. **Base plate:** 5 mm aluminium with puzzle pieces. It has the size of 3 × 3 cubes plus a tongue of two cubes at the front for a long camera tube. The FRAME uses the same plate.
2. **Lower layer, detection:** a mirror turns the light coming down from the objective to the front, through the tube lens (f = 180 mm) to the camera.
3. **Upper layer, excitation:** a lens (f = 160 mm) focuses the laser into the back of the objective. The dichroic and the filters sit in the cube below the objective.
4. **Top plate:** closes the engine. Long M3 screws with sleeve nuts at the corners pull both plates together. A hole in the plate lets the light through to the objective.
5. **On the top plate:** the XYZ stage with three stepper motors, the holder for the objective (RMS thread), the sample holder, held by magnets, and the illumination arm.

The controller is a case of its own. It holds the UC2 mainboard with the motor drivers and the Raspberry Pi.

The engine is 125 mm high and 150 mm wide. A simpler miniFRAME needs only one optical layer and has the electronics in the second one, such as the [DPC version](./01_miniFRAME_DPC.md).

### The light path

![Light path: the laser enters from the front, goes over the lens and the dichroic up to the objective and the sample; the fluorescence comes back down over the mirror and the tube lens to the camera](./miniFRAME/miniframe_lightpath.webp)

- **Excitation (red):** the laser enters the upper layer from the front. The lens focuses it into the back focal plane of the objective, so that an even, parallel beam leaves the objective and lights a wide field of the sample. The dichroic reflects it upwards.
- **Emission (dark red):** the fluorescence comes back through the objective, passes the dichroic and the emission filter, and the mirror below sends it through the tube lens to the camera.
- **Transmitted light (yellow):** the LED ring in the illumination arm lights the sample from above, for brightfield, darkfield and [DPC](./01_miniFRAME_DPC.md).

The laser itself is not shown.

### The camera

![The optical engine with two cameras in front of its C-mount tube: a small industrial camera and a larger cooled camera](./miniFRAME/cameras.webp)

The light path ends in a C-mount tube, so that any camera with a C-mount can be screwed on:

| Camera | Good for |
|---|---|
| Industrial camera (Hikrobot, Daheng) | brightfield, DPC, bright fluorescence; small enough to sit between the plates |
| Cooled camera, for example the Tucsen Libra 16 | weak signals and long recordings, such as [STORM](./03_miniFRAME_STORM.md) |

The Libra 16 is 85 mm wide, too large to sit between the plates. Two things change with a camera of this size:

- Use plates without the tongue (3 × 3 cubes), so that the camera stands free in front of the engine.
- The light path is only 35 mm above the table, and half of the camera is 42.5 mm. Put the engine on feet or spacers at least 10 mm high, and support the camera so that its weight does not pull on the tube.

In the FRAME the engine stands 14 mm higher, so the camera clears the table without spacers.

## The same software and firmware

A miniFRAME and a FRAME run the same programs:

- **[ImSwitch](../../components/imswitch/README.md)** on a Raspberry Pi with the openUC2 operating system. Live view, stage control, scans, time-lapse and the STORM app look and work the same.
- **UC2-ESP32 firmware** on the boards. In the miniFRAME one mainboard drives the motors directly. In the FRAME each motor has its own board on the CAN bus. The commands are the same.

Only the **setup file** differs. It tells ImSwitch which camera, stage and lamps are connected. Scripts written for one instrument also run on the other, as long as they ask ImSwitch for the names of camera and stage and stay inside the travel range.

## Pages in this section

| Page | What you find there |
|---|---|
| [DPC module](./01_miniFRAME_DPC.md) | parts, electronics, wiring and first start, using the DPC miniFRAME as the example |
| [Software](./02_miniFRAME_Software.md) | operating system, first connection, ImSwitch, updates |
| [STORM / SMLM](./03_miniFRAME_STORM.md) | single-molecule localization with a 638 nm laser |
| [Move the engine into the FRAME](./04_miniFRAME_into_FRAME.md) | what comes off, what stays, what to calibrate |
| [Configure it in OptiKit](./05_miniFRAME_OptiKit.md) | choose technique, light and camera in 3D and change the cubes |
