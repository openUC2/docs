---
title: Test a board
sidebar_position: 6
description: One command that flashes a HAT+ or a UC2 v4 board if you want and checks it with a series of tests – connection, motors, lights, inputs, CAN bus.
---

# Test a board

*How-to. For the HAT+ and the UC2 v4 board, with and without CAN. You need the board on a USB cable and Python.*

UC2-REST brings a test for boards. It finds the board by itself, sends it a series of commands and compares each answer with the expected one. In less than a minute you know whether a new board, a repaired one or a new firmware does what it should. Use it on the bench before a board goes into a microscope, and send us its output when you report a fault.

## Run the test {#run}

1. Close ImSwitch and every other program that uses the port. On a microscope with ImSwitch in a container, stop the container.
2. If motors are connected, take the sample out, and every lens that is close to it. Each motor goes 32 steps there and back, which is 10 µm on a FRAME.
3. Install UC2-REST and start the test:

```bash
pip install uc2-rest
python -m unittest -v uc2rest.boardtest
```

At the start it names the port and the board that it has found. Then each test prints its name and what it checks:

```text
UC2_4 on /dev/ttyUSB0, firmware v2026.2.0, AA:BB:CC:DD:EE:FF
test_02_state (uc2rest.boardtest.V4.test_02_state)
/state_get says what it is ... ok
test_14_stop (uc2rest.boardtest.V4.test_14_stop)
Stop ends an endless jog, and says where the axis stands ... ok
…
OK (skipped=5)
```

A skipped test does not fit this board or its connections, and the reason stands behind it.

## Flash first, then test {#flash}

With an image the test flashes the board before it starts:

```bash
pip install esptool
UC2_FLASH=esp32_UC2_canopen_master_release.bin python -m unittest -v uc2rest.boardtest
```

The image carries its name inside, so the test knows for which board it is and refuses a wrong one. A merged image, as the web flasher uses it, also erases the stored settings of the board. The image of the program alone leaves them as they are.

:::warning
Do not unplug the board while it is flashed. If it happens, start the flash again.
:::

## Which boards it knows {#boards}

| Board | Name of the image | Checked beyond the common tests |
|---|---|---|
| HAT+ | `UC2_canopen_master` | bus scan, protocol of every node, motors and lights on the bus, refusals for boards that are missing |
| UC2 v4 without CAN | `UC2_4` | its four motors, its lasers, LEDs and inputs |
| UC2 v4 as hybrid | `UC2_canopen_standalone_v4` | the same as without CAN, and the bus with what hangs on it |

The common tests cover the search for the port, the identity, rubbish on the line, senseless and unknown commands, an answer to every question, moves of one and of all axes, Stop, a small stage scan with a pause, the lock of the gamepad, the time to answer, and the positions after a restart.

## Settings {#settings}

All of them are environment variables that you put before the command, for example `UC2_AXES=XYZ python -m unittest -v uc2rest.boardtest`.

| Variable | Meaning |
|---|---|
| `UC2_PORT` | name of the port; without it the first one with a UC2 board. `mock` runs the test against a simulated board |
| `UC2_FLASH` | image to flash first |
| `UC2_AXES` | axes that have to be there. Without it all four of a v4, and on a HAT+ those that answer |
| `UC2_STEPS` | how far a motor goes. 3200 is one turn of most motors, which you can see on the bench |
| `UC2_HOME` | axes to home, for example `XY`. They need end switches |
| `UC2_LASER` | brightness of every laser for half a second. Without it they are only switched off |

:::warning
Block the beam before you use `UC2_LASER`, and wear the glasses that belong to the laser.
:::

## If a test fails {#failed}

Look at the first failure, because later ones often follow from it.

**No UC2 board answers.** Another program holds the port, or the cable carries only power. If the board has firmware from before protocol 3, the message says so; then flash it with `UC2_FLASH`.

**`unreachable`.** On a HAT+ the motor board of this axis is off the bus or has firmware that does not fit. Name only the connected axes with `UC2_AXES`. If the board should be there, check its cable and the two terminating resistors, see [CAN bus and power](../../../hw/electronics/frame/README.md).

**A move ends with `limit`.** The end switch of this axis is closed, or none is connected and the input is open. Switch the end switches of this axis off with `"hardlimits"`, see [settings of `/motor_act`](../reference/serial-commands.md#motor-settings).

**The board restarts in the middle.** The power supply is too weak, or the firmware has a fault. Send us the whole output and the name of the image.
