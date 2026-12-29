---
sidebar_position: 10
---

# Software and firmware updates

The FRAME is delivered with its software installed. This page says how the parts are updated and how to check that they match.

## What is installed

| Part | Where it runs | How it is delivered |
|---|---|---|
| Operating system and apps | Raspberry Pi | a *pallet*: one versioned description of all containers, managed by `forklift` |
| ImSwitch | Raspberry Pi, in a container | part of the pallet |
| Firmware files | Raspberry Pi, in a small file-server container | part of the pallet, so they match the ImSwitch next to them |
| Firmware | HAT+ and every motor, lamp and laser board | written from the Raspberry Pi |

A pallet fixes ImSwitch and the firmware together. Update both together, never one alone.

## Update the Raspberry Pi

The Raspberry Pi needs internet access: see [remote assistance](../../../tutorials/day-1/remote-assistance/README.md).

1. Open a terminal on the machine: [access](../../../../../components/os/guides/day-1/access.md#the-machines-terminal).
2. Upgrade and restart as described in [updates](../../../../../components/os/guides/day-2/updates.md).

No update is installed without this step. A unit keeps the versions it was tested with until you upgrade it.

## Update the firmware

After a pallet upgrade the boards may still have a firmware that the new ImSwitch cannot talk to. ImSwitch then updates them by itself: 20 seconds after its start a window says **The microscope gets a new firmware** and shows how far it is. This takes about a minute per board. Until it is done there is no stage, laser or lamp.

![The window that ImSwitch shows during an automatic update: two boards are done, motor 11 is being updated, five are waiting](./firmware-update.png)
*The numbers are those of the boards on the CAN bus: motor 10 moves the objective slider, 11 is X, 12 is Y and 13 is Z.*

:::warning
Keep the power and the USB cable connected during an update, and keep the stage clear. ImSwitch restarts at the end and may home the focus and the objective slider by itself, as after switching the microscope on.
:::

In every other case you decide when to update, for example after replacing a board. No acquisition may run meanwhile.

1. Click the gear icon at the top right, choose **System & connection**, and open the tab **Board & firmware**.
2. Press **Update firmware…**, then choose **Over the CAN bus**. ImSwitch lists the boards it finds with their versions, and has already ticked those that are older than the files on the Raspberry Pi. The HAT+ is called *USB master* there.
3. Press the button at the bottom right, for example **Update 2 boards**. The HAT+ comes last, because the other boards get their files through it. Boards on the bus keep two versions: the new one is written beside the old one, and a board that does not come back with it returns to the old one.

![The list of boards in the update window: motor 12 and led 30 have an older version and are ticked, the button says Update 2 boards](./firmware-list.png)
*Two boards are older than the files on the Raspberry Pi.*

A new board, or one that no longer answers on the bus, is updated through its own USB port: choose **Over a USB cable** in the same window, or use the [web flasher](https://youseetoo.github.io/flasher.html) in Chrome or Edge on another computer.

Board names, node numbers and commands: [firmware for developers](../../../developers/software/firmware/README.md). What happens during an update: [Firmware updates](../../../../../../dev/sw/interface/explanation/firmware-update.md).

## Check the versions

- The *About* page of ImSwitch shows the versions of the user interface and the server.
- **Check firmware versions**, on the tab **Board & firmware** of **System & connection**, shows the version of each board on the bus.
- If a board reports another version than the files on the Raspberry Pi, update it.

![The tab Board & firmware: a table with the installed and the available version of every board](./firmware-versions.png)
