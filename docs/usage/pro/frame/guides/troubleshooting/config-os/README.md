---
sidebar_label: Configuration & OS
sidebar_position: 40
---

# Troubleshooting: configuration and OS

:::note Draft outline
Scaffold. One entry per issue: symptom, cause, fix. Delete this banner when done.
:::

:::note TODO — source reports (decide publish / drop / known-limitation)
- `TASK-FR020` After OS update, install Ethan and Arkitekt (breakage)
- `TASK-FR022` Software configuration JSON usability
Each Notion folder has screenshots to reuse.
:::

## Something broke after an OS update

- Symptom / cause / fix.

## The firmware does not fit, or the microscope is not connected {#firmware}

The electronics and ImSwitch have to speak the same version of their protocol. ImSwitch checks this every time it starts, and tells you in a window when there is no stage, laser or LED.

### "The microscope gets a new firmware"

The software is newer than the firmware on the boards, for example after an update of the operating system. You do not have to do anything: the update starts by itself and takes about a minute for each board. Keep the power and the USB cable connected. ImSwitch restarts at the end. As after switching the microscope on, it may home the focus and the lens changer then, so keep the stage clear.

### "The microscope is not connected"

ImSwitch found no board.

![The window with the title The microscope is not connected and the button Search all ports](./firmware-search.png)

Check these points in this order:

1. The power supply of the electronics is switched on.
2. The USB cable between the electronics and the computer is plugged in at both ends.
3. No other program uses the board, for example a serial monitor or a second ImSwitch.

Then press **Search all ports** in the window. ImSwitch looks for the board at every USB port, whatever port the setup file names, and offers a restart when it has found it.

### The update failed

The window names the board and the reason. A board that was not updated keeps its old firmware and starts with it again. Try again on the page **System & connection**, tab **Board & firmware**, with **Update firmware…**; the steps are in [Software install](../../day-1/sw-install/README.md#update-the-firmware). A board that does not answer over the CAN bus can be updated there with its own USB cable.

## Configuration file problems

- Cross-link: [config JSON reference](../../../reference/config-json/README.md).
