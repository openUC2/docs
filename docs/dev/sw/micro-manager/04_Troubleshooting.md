---
title: Troubleshooting
sidebar_position: 5
---

# Troubleshooting

## The hub doesn't load: the board doesn't answer

Loading `openUC2-Hub` fails after about 5 seconds with a message that the board did not answer. Check, in this order:

1. **Port in use.** Close ImSwitch, the Arduino serial monitor, the web flasher and any other Micro-Manager
   instance. Only one program can open the port.
2. **DTR.** The serial port's `DTR` must be `Enable` (with `Disable` the ESP32 is held in reset). Set it in the
   wizard or in the configuration file: `Property,COM5,DTR,Enable`.
3. **Baud rate.** `BaudRate` must be `115200`.
4. **Wrong port.** Unplug the board and see which port disappears in Device Manager (Windows) or `ls /dev/tty*`
   (Linux, macOS).
5. **Firmware.** Check with the [web serial tools](../uc2-esp32/07_Controling_the_ESP32.md) that the board answers
   `{"task":"/state_get"}`. If not, [flash the firmware](../uc2-esp32/08_Flashing_the_firmware.md) again.

## Wrong firmware name

The hub expects the firmware to report the name `UC2_Feather`. Other names are refused with an "incorrect firmware"
error. Firmware with [protocol 3](./README.md#requirements) no longer reports a name, and the adapter does not work with it. Very old or custom firmware may not report it either.

## The openUC2 devices are missing in the wizard

Micro-Manager hides adapters that were built for a different device interface version. The Core Log
(**Help → Show log**) names the version it expected. Install a current nightly build or a matching DLL; see
[Setup](./01_Setup.md#installing-the-adapter).

## Moves or homing report a timeout

- **Homing** can take longer than Micro-Manager's device timeout (`Core-TimeoutMs`, default 5000 ms). The stage
  still finishes. Raise `Core-TimeoutMs` in the Device Property Browser (device `Core`).
- **Long moves at low speed** are given the time the move needs plus a margin; if the board stops reporting,
  the move ends after the stage has been still for a moment or after the hard timeout (10 s beyond the expected
  time).
- **Emergency stop:** if `EmergencyStop` on the hub is `Active`, moves and switching lasers on are refused until it is
  released on the hardware.

## "not supported by this firmware"

The firmware doesn't know the command, for example `/ledarr_act` on a board built without an LED matrix. Current
firmware also no longer has `/objective_act`, `/rotator_act` and `/heat_act`; the adapter doesn't use them (the
objective slider uses ordinary motor moves).

## Positions jump or show unexpected values

The board counts steps from wherever it was switched on, unless it was homed. Home the stage or use **Zero** (Set
origin) after switching on. Moves with the joystick show up in Micro-Manager within `PositionRefreshMs` (default
500 ms).

## Log

The hub writes what it sends and receives to the Micro-Manager Core Log when debug logging is on
(**Tools → Options → Debug logging**). Include the log when you report a problem in the
[adapter repository](https://github.com/openUC2/openUc2MicroManagerDeviceAdapter/issues).
