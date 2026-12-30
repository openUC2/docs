---
sidebar_label: Homing
sidebar_position: 50
---

# Homing

Homing reestablishes the stage's reference position, when needed.

## When to do this

Home the stage after switching the microscope on, and after it hit an endstop or anything else. The motors count on from their last positions, and they do not notice when an axis was moved by hand while the power was off. ImSwitch homes the axes that the setup file names by itself when it starts.

## How to home

Use one of the following options to home:

- In the *live view* app use the button *home all* to home all axes at once (X/Y/Z/A). This will be done in a predefined flow to mitigate the risk of objective/stage collision.

![Live-view-home-all](./Live-view-home-all.png)

- In the *live view* app use the button *home* for each axes to home only this axis. Before X or Y is homed, ImSwitch moves Z away from the sample as far as the [Z limit](../calibrate-objective/README.md#z-limit) asks for. Until Z itself was homed it does not know where that is: home Z first.

![Live-view-home-individual](./Live-view-home-individual.png)

- Go to the *Frame settings* App and the tab *FRAME Homing & Transport*. Press *Start homing*.

![Imswitch-homing](./Imswitch-homing.png)
