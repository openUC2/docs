---
sidebar_position: 11
sidebar_label: Slit scriber
---

# Slit scriber: optical slits from a mirror

**Status (December 2026): prototype.** The knife holder and the web app exist. The steps below were checked in the app's
simulator. We have not yet measured the width of a finished slit.

A spectrometer needs a narrow slit. We make one by scratching a straight line into the coating of a mirror: where the
coating is gone, light passes. A circuit printer (Voltera V-One) moves the knife, and a web page controls the printer.

- **Web app:** [youseetoo.github.io/openuc2-voltera-hacks](https://youseetoo.github.io/openuc2-voltera-hacks/) (Chrome or Edge)
- **Files:** [github.com/youseetoo/openuc2-voltera-hacks](https://github.com/youseetoo/openuc2-voltera-hacks) (CAD, web app, notes)

## How it works

![The four phases: lifted, touch, push, drag](./img/process.svg)

1. **Lifted.** The knife travels above the mirror to the start of the slit.
2. **Touch.** You lower the knife until the blade just touches the coating. This height is called the *surface*.
3. **Push.** For the cut, the machine goes a little lower than the surface. The knife cannot follow, so two thin plastic
   leaves in the holder bend. They press the blade onto the mirror.
4. **Drag.** The machine pulls the knife in a straight line along +X.

The leaves are the important part. With a rigid holder, the force would depend on every micrometre of height, and on
whether the mirror lies perfectly flat. With the leaves, the force only grows by about 10 gram-force for each 0.1 mm you
go below the surface (estimated). After 1.5 mm a fixed stop takes over.

![The knife holder: carriage plate (blue), holder with two leaves (grey), knife (yellow)](./img/tool.webp)

## What you need

| part | note |
| --- | --- |
| Voltera V-One | with its USB cable; close the Voltera software, it blocks the port |
| Carriage plate (PRT-9655) and knife holder (PRT-9656) | printed, PETG for the holder; held on the printer's carriage by four magnets, 8 × 3 mm |
| Drag knife | pushed in from below until its collar touches the holder, then clamped with the M3 grub screw from the side |
| Front-surface mirror | the coating must lie open on top; with an ordinary mirror the knife only scratches the glass |
| Spare mirror | or a corner you do not need, for the first tries |
| Computer | with Chrome or Edge; other browsers cannot talk to the printer |

Want to look around first? Press **Simulator** in the app. Everything works the same, without a printer.

## Make a slit

### 1. Put the mirror and the knife in

1. Fix the mirror to the bed with the coated side up, so that it cannot slide. The slit will run along X.
2. Let the blade stick out only a little.
3. Put the holder on the carriage.

### 2. Connect and home

1. Press **Connect** and choose the printer.
2. Press **Home all**. The knife first goes all the way up (Z 22), then to the corner X 0, Y 0.

:::warning Keep a hand near STOP
The app does not know where the mirror, the tape or the clamps are. **STOP** in the top right corner halts the machine at
once and lifts the knife. Pressing Esc twice does the same.
:::

### 3. Find the surface

![Position, homing and jog buttons](./img/machine.webp)

1. Move the knife over the spare corner with the X and Y buttons.
2. Press **Z−** to go down: first in steps of 1 mm, then 0.1 mm, and for the last bit 0.01 mm.
3. Stop when the blade just touches. Press **Set here** next to *surface*.

The surface moves when you change the knife, the blade or the mirror. Find it again each time, and also after homing.

### 4. Set the heights

Open the settings (gear wheel):

| setting | what it does | suggestion |
| --- | --- | --- |
| cut depth | how far below the surface the knife goes; more depth means more force | start at 0.05–0.1 mm (the app suggests 0.4) |
| safe lift | travel height above the surface | higher than anything that sticks up from the bed, for example 15 mm |
| cut | speed while scratching | 60 mm/min |
| holder stiffness | only for the displayed force | 1 N/mm |

:::warning The safe lift is also the height at the start
When a run starts, the app first moves the knife to *surface + safe lift*, even if the knife is higher at that moment. With
the preset 2 mm it then crosses the bed just above the mirror and can hit a clamp.
:::

### 5. Plan the slit

Press **Slit pattern…** The app turns your input into a list of points.

![Slit pattern with three lines of 30 mm, 10 µm apart](./img/slit-pattern.webp)

- **Start X, Y:** the left end of the slit.
- **Length:** make it longer than needed. At the start the blade still turns into its direction, so the first bit is not
  straight.
- **Lines and spacing:** one line gives the narrowest slit. Several lines next to each other give a wider one. The
  printer's smallest step is 10 µm.
- **Cut depth:** as in step 4.
- **Lift between lines:** 1 mm is enough.

You can also build your own path: type points with **+ Add**, save the current place with **+ Knife position**, or click
into the view. The knife visits the points in the order of the list.

### 6. Run

1. Look at the path. Red lines are cuts, dashed lines are travel.
2. Press **Run path**. Check the summary, above all the *deepest point*.
3. Press **Run**.

![A running job: the knife has cut a third of the first line](./img/app.webp)

**Pause** and **Stop at point** lift the knife after at most three more moves. **STOP** acts at once.

### 7. Check the slit

Hold the mirror against a lamp, or look at it under a microscope. The line should be bright, straight and without gaps.

| what you see | what to change |
| --- | --- |
| no line, or gaps | go 0.02–0.05 mm deeper, or run the same path again (*passes* in the settings) |
| one end is fine, the other is missing | the mirror lies at an angle; lay it flat, then go a little deeper |
| frayed edges, scratched glass | go less deep, cut slower, or change the blade |
| the start is crooked | start the line further outside and use only the middle |
| lines of a wide slit do not join | reduce the spacing |

When the result is good, save the path: **⋯ → Export path**. The file keeps the points; the surface is not read back in, so
find it again before the next run.

## Example

A path we saved on 10 December: surface at Z 0.74, cut at Z 0.67 (0.07 mm deep, roughly 7 gram-force), a line of 30 mm from
X 50 to X 80 at Y 103.

## Good to know

- **A point counts as a cut only if it lies below the surface.** Points exactly on the surface run at travel speed
  (1500 mm/min).
- **The limits** are X 0–128, Y 0–157 and Z −6 to 21.5 mm. The app refuses points outside.
- **After a collision with a limit switch** the printer loses its position. Home again.
- **Without a surface** the app cannot tell cuts from travel, and runs everything at the cut speed.

## Still open

- How wide is one line, and how does it depend on the depth and the blade?
- How stiff is the printed holder really? Press the tip onto a kitchen scale and read the grams for each 0.1 mm of Z.
- The slit for the [openRAMAN](../openraman/README.md#a-better-slit) is one candidate for this method.
