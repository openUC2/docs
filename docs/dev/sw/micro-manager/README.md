---
title: Micro-Manager
sidebar_position: 1
---

# openUC2 in Micro-Manager

[Micro-Manager](https://micro-manager.org/) is open-source microscope control software. The openUC2 device
adapter lets Micro-Manager drive an openUC2 microscope's motors, lasers and LED matrix through the UC2 ESP32
firmware (JSON over USB serial). Cameras use their own Micro-Manager adapters; add them next to the openUC2
devices.

Use Micro-Manager when you want its acquisition tools (multi-dimensional acquisition, position lists,
scripting, plugins) or need a camera that only has a Micro-Manager driver. For the openUC2 web interface,
use [ImSwitch](../imswitch/README.md) instead. Only one program can use the board's serial port at a time, so
close ImSwitch or any serial monitor first.

## Devices

| Device | Type | What it does |
|---|---|---|
| `openUC2-Hub` | Hub | Owns the serial port, checks the firmware, shows firmware name and version and the emergency stop |
| `openUC2-XYStage` | XY stage | Steppers X (id 1) and Y (id 2), moved together |
| `openUC2-ZStage` | Stage (focus) | Stepper Z (id 3) |
| `openUC2-Stage` | Stage | One more axis on any stepper (default A, id 0): extra focus drive, rotator |
| `openUC2-ObjectiveSlider` | State device | Objective slider, turret or filter slider on one stepper (default A) |
| `openUC2-Laser1` … `Laser4` | Shutter | Firmware lasers 0–3: open/close switches the laser, power in the properties |
| `openUC2-LEDMatrix` | Shutter | LED matrix: open shows the selected pattern and colour |

With **stage sequencing** switched on, XY and Z position lists run as hardware-timed stage scans on the board,
which triggers the camera at every point. See [Stage sequencing](./03_Stage_Sequencing.md).

## Requirements

- **Micro-Manager 2.0** nightly build. The adapter must be built for the same device interface version as
  Micro-Manager (nightly builds from 2026 use version 75).
- **UC2 ESP32 board** with firmware from before protocol 3 ([youseetoo/uc2-esp32](https://github.com/youseetoo/uc2-esp32)).
  The adapter was tested with firmware `UC2_Feather v2026.0.0-beta.4` (environment
  `esp32_UC2_canopen_standalone_v4`). Older firmware without query ids (`qid`) also works, with less precise
  error reporting.
- **Windows, macOS or Linux.** It's tested on Windows 11.

:::note Protocol 3
The adapter speaks the serial protocol of firmware from before December 2026. It does not work with firmware that has protocol 3 (`"uc2":3` in the reply to `/state_get`): keep the board on an older release, or use [Python](../interface/tutorials/python-first-steps.md) or ImSwitch. What changed: [Move to protocol 3](../interface/how-to/move-to-protocol-3.md).
:::

## Which version you get

Micro-Manager ships the adapter from [micro-manager/mmCoreAndDevices](https://github.com/micro-manager/mmCoreAndDevices)
(`DeviceAdapters/OpenUC2`). The adapter is developed and tested in
[openUC2/openUc2MicroManagerDeviceAdapter](https://github.com/openUC2/openUc2MicroManagerDeviceAdapter)
and then brought into Micro-Manager with a pull request; the next nightly build after the merge contains it.

:::info December 2026
Micro-Manager nightly builds still contain the first version of the adapter (May 2025): hub, XY and Z stage
and one laser shutter (`openUC2-LED-Laser`), without the features described here. Until the update is merged
into Micro-Manager, use the DLL from the adapter repository: see [Setup](./01_Setup.md#installing-the-adapter).
:::

## In this section

1. [Setup](./01_Setup.md): install the adapter, create a hardware configuration
2. [Devices and properties](./02_Devices.md): everything you can set per device
3. [Stage sequencing](./03_Stage_Sequencing.md): hardware-timed stage scans with camera triggers
4. [Troubleshooting](./04_Troubleshooting.md): the board doesn't answer, moves time out, unsupported commands
5. [Development](./05_Development.md): building, simulator tests, protocol, bringing a new version into Micro-Manager

## Credits

The first version of the adapter was written by Christian Karras (openUC2, 2025). The current version adds the
query-id protocol, stage sequencing, the objective slider, the extra axis, lasers with firmware state and the LED matrix.
