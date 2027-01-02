---
sidebar_label: Lens protection
sidebar_position: 22
description: How ImSwitch keeps the objectives of the FRAME away from the sample and its holder. What the Z limit is calculated from, which moves are allowed, what ImSwitch does by itself, and what it cannot protect against.
---

# How the lens protection works

ImSwitch checks every move of the stage before it starts, and refuses a move that would bring an objective too close to the sample or its holder. This page explains the rules. The steps to set it up are in [Calibrate an objective](../../guides/day-2/calibrate-objective/README.md#z-limit).

## One limit for both lenses {#one-limit}

A 20x/0.75 has about 1 mm of room to the sample, a 4x about 17 mm. Z moves both lenses at the same time: the one in the light path and the one beside it. So there is one **Z limit** for the microscope. ImSwitch calculates it from every lens on the turret, and the lens that would touch first sets it. The app **Objective Controller** shows the limit at the present place and says which lens sets it, and why.

It needs two things: a stored focus, and the direction of Z that leads to the sample. The FRAME calibration finds both. While one of them is missing there is **no limit**, and the page says what is missing.

Enter the working distance of both lenses. A lens without one may go only 0.3 mm past its focus, and that can also keep the other lens from reaching its own focus.

## What is allowed {#rules}

| | |
|---|---|
| Past the focus | Half of the working distance, or 0.3 mm for a lens without a working distance. Less if the sample is seen through glass |
| Under the sample holder | Up to 0.3 mm below the holder, where the front of the lens reaches under it |
| Turning the turret | With Z at the retract height: 2 mm below the height at which the first lens would touch, or lower if the holder hangs lower |
| Away from the sample | Always |

ImSwitch checks the whole way and not only the target. X, Y and Z of one command run at the same time, so every place in between has to be free. If a move is only safe in a certain order, ImSwitch lowers Z first and then moves sideways.

A refused move shows a message with a button that leads to the page with the limit.

## What ImSwitch does by itself {#automatic}

- **Change of the objective:** Z goes down to the retract height, the turret turns, and Z goes up to the focus of the new lens. If that is too close, Z stays down and the page says why.
- **Homing X or Y:** Z goes down first. When all axes are homed, Z is the first.
- **After switching on:** Z must be homed before it may go towards the sample and before the turret may turn. Nobody knows whether an axis was moved by hand while the power was off.
- **Transport position:** it lies past the focus, so ImSwitch refuses it unless the sample is out.
- **Stop:** ends everything that was still to come, also the way back up.
- **Focus lock:** it ends when one of its steps is refused.

## A new sample {#sample}

The stored focus belongs to the sample that it was measured on. Press **Another sample is in** when you exchange it. ImSwitch then learns the height of the new one from every autofocus that finds it, and from the focus map of a scan.

- One or two of these measurements can only lower the limit.
- Three that do not lie on one line also give the tilt of the sample.
- **The sample is in focus here** can raise the limit, when the sample lies higher than the one before. Use the lower magnification for it: that lens is in focus far away from the glass.

The limit never rises above the highest place that was measured. On a tilted slide, measure the far end too.

## The sample holder {#holder}

The holder usually hangs lower than the sample, and a lens can touch it from the side. Switch on **Keep clear of the holder** in the section **The sample holder** of the same page, and tell ImSwitch where the opening is, in one of three ways:

1. Move to each edge of the opening and press the button of that side.
2. Enter the size of the opening as **Window X** and **Window Y**, move to its middle and press **Middle is here**.
3. Load a 3D model of the holder (STL in mm, lens side down). Move to the middle of the holder first, because that is where the model is placed.

Also enter **Rim below sample**, before you load a model: how far the lowest part of the holder reaches below the sample. The map then shows how high the lens in the light path may go at each place.

## What it cannot do {#limits}

:::warning
The protection calculates. It has no sensor that feels the sample.
:::

- It knows the sample only from the stored focus and the places measured on it. A thicker slide that it was not told about can be touched.
- An autofocus on the wrong side of the glass counts as well. It makes the limit too low until the next autofocus corrects it, or until you press **Another sample is in**.
- It trusts the scale of Z. If the step size in the settings is too small, the real way is longer than ImSwitch thinks, and the limit is not safe. Check it once: move Z by 1 mm and measure.
- The game controller talks to the motors directly and is **not limited**. The same is true for other programs that talk to the boards.
- It does not notice that another lens is mounted. [Stickers on the lenses](../../guides/day-2/objective-stickers/README.md) help with that.

## For developers {#developers}

The formulas with worked examples, the API and the entries in the setup file are in the ImSwitch repository: [OBJECTIVE_GUARD.md](https://github.com/openUC2/ImSwitch/blob/master/docs/OBJECTIVE_GUARD.md) and [LIMITS_AND_OBJECTIVE_MODEL.md](https://github.com/openUC2/ImSwitch/blob/master/docs/LIMITS_AND_OBJECTIVE_MODEL.md).

## Related

- [Calibrate an objective](../../guides/day-2/calibrate-objective/README.md)
- [Stickers that say which objective is mounted](../../guides/day-2/objective-stickers/README.md)
- [Crash sensor (experimental)](../../guides/day-2/collision-sensor/README.md)
