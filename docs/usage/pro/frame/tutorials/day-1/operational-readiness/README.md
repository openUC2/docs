---
sidebar_position: 30
sidebar_label: Operational Readiness
---

# Check Your FRAME's Operational Readiness

In this tutorial, we will perform some checks to ensure that your FRAME is ready to be operated as a microscope.
Along the way, we will use the FRAME's ImSwitch app and see some basic troubleshooting procedures we can run in ImSwitch if your FRAME behaves in way that you don't expect.

## Ensure correct ImSwitch hardware configuration

Because ImSwitch is designed to be used with a variety of hardware configurations (which may involve different detectors, light sources, stages, etc.), ImSwitch needs to be given information about the hardware configuration of your machine.
This is done by selecting one of the preinstalled hardware configuration files in ImSwitch.

If you purchased and received a machine directly from openUC2, then the correct hardware configuration file was already been set for you as part of openUC2's procedures for testing that your machine works.
Here, we will find the name of the correct hardware configuration file for your machine.

First, [open ImSwitch](../first-connection/README.md#open-imswitch).
Click on the settings icon in the upper-right corner of the page in order to open the settings menu, and click on **System & connection**:

![ImSwitch app: settings menu with the item System & connection](./settings-menu.png)

This will open a page with several tabs. The tab **Setup file** shows the name of the currently-selected hardware configuration file:

![ImSwitch app: the tab Setup file with the name of the current configuration](./setup-file.png)

In the screenshot above, you can see that the current configuration is called `FRAME0007-long-comfort-3229`. The syntax of the machine specific hardware configuration file consists the serial number `FRAME0007` and the the RPI machine name `long-comfort-3229`.

The name of the current hardware configuration file should match what openUC2 customer support communicated to you when the FRAME machine was delivered to you, so you shouldn't need to change anything here.

:::info

If you need to change the hardware configuration file, please refer to our [day-2 tutorial](../../day-2/imswitch-settings/README.md#change-hardware-configuration).

:::

## Homing

To home, please, refer to the following instructions on [Homing](../../../guides/day-2/homing/README.md).

## View Pixel Calibration

The specific hardware configuration of your machine consists of cameras (e.g. a WideField camera in the Brightfield optical module) and 1-2 objectives. For each given optical configuration (e.g. WideField Camera + Objective in Position 1) a Pixel Size calibration was performed as part of openUC2 factory tests.

You can see the current calibration in two places.

In the app *Live View*, the section **Objective** on the right side names the objective that is in the beam, with its magnification, its NA and its pixel size:

![The section Objective of the Live View](./live-view-objective.png)

The app **Objective Controller** has a card for each objective, which shows the pixel size next to everything else that ImSwitch has stored about it. You find the same page as a tab of the app **FRAME Settings**. If neither of the two apps is in the list on the left, switch it on in the *App Manager*.

![The card of an objective, with its pixel size](../../../guides/day-2/calibrate-objective/objectives-card.png)

For information on how to perform and verify pixel size calibration on your machine, please, go to [Pixel Calibration](../../../guides/day-2/calibrate-pixel-size/README.md)!

## View stored Objective Information and Calibration

The same card shows two stored positions for each objective. **In focus at Z** is the height at which a sample is sharp. **In the beam at A** is the position of the objective holder, the A axis, that brings this objective into the beam. ImSwitch uses both when you switch between the objectives.

Above the cards, the **Z limit** shows how close the objectives may come to the sample. If this part of the page says that something is missing, for example a working distance, please fill it in before you use an objective with a high magnification: ImSwitch cannot protect an objective that it knows too little about.

For information on how to perform objective calibration on your machine, please, refer to [Objective Calibration](../../../guides/day-2/calibrate-objective/README.md)!

## Axis Backlash - good to know

When you move e.g. 100µm in the positive direction of the axis and then move 100µm back in the negative direction there will be a small offset (a few µm), which is called backlash. It is a result of the tolerances of all the mechanical parts of this axis.

The Backlash should be well below 10µm for each axis.

For information on how to (re)check axis backlash on your machine, please, go to [Axis Backlash](../../../guides/day-2/axis-backlash/README.md).


## View Stage Calibration

To view and verify stage calibration, please, refer to [Calibrate stage](../../../guides/day-2/calibrate-stage/README.md).

## What's next

Now that we've determined that your FRAME is ready for imaging operations, we'll save images of your [first sample](../first-sample/README.md)!
