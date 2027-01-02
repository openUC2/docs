---
sidebar_label: Firmware
sidebar_position: 50
---

# Firmware

Every FRAME board runs the openUC2 ESP32 firmware ([youseetoo/uc2-esp32](https://github.com/youseetoo/uc2-esp32)), built per board. ImSwitch on the Raspberry Pi 5 sends serial JSON to the HAT+ v2 ESP32 (CANopen master, node 1, **921600 Bd**) through `ESP32Manager` / `uc2rest`; the master forwards each command over CAN to the satellite that owns the device ([Connect ImSwitch](../../../../../../dev/sw/imswitch/Advanced/02_Usage/UC2-REST.md), [Serial & CANopen interface](../../../../../../dev/sw/interface/index.md)).

| Board | Image (`env`) | CAN node | Update via |
|---|---|---|---|
| HAT+ v2 ESP32 (master) | `UC2_canopen_master` | 1 | the serial port that ImSwitch uses, or USB |
| Motor satellites A/X/Y/Z | `UC2_canopen_slave_motor` | 10/11/12/13 | CAN, or USB |
| Laser board | `UC2_canopen_slave_laser` | 20 | CAN, or USB |
| LED / illumination board | `UC2_canopen_slave_led` | 30 | CAN, or USB |
| Galvo | `UC2_canopen_slave_galvo` | 40 | CAN, or USB |
| GPIO / E-stop | `UC2_canopen_slave_gpio` | 60 | CAN, or USB |

## Where the files come from

A release of [uc2-esp32](https://github.com/youseetoo/uc2-esp32) builds one binary per board. The binaries are packed into a small file-server container, and the pallet of the operating system pins that container next to the ImSwitch container. A machine therefore holds the firmware that its ImSwitch was tested with. ImSwitch reads the files from that local server, so writing firmware needs no internet once the pallet is installed.

Over CAN, the master streams the binary into the free one of the two firmware slots of a satellite, and the satellite switches to it at the next restart. The bootloader must already be on the board, so a blank board is flashed over USB first.

## Update and verify

ImSwitch and all boards have to speak the same protocol (the number `uc2` in the reply to `/state_get`). When a board speaks an older one, ImSwitch asks after its start, and **Update now** brings all of them up to date. Otherwise the update is started on the page **Board & firmware**: [steps for operators](../../../guides/day-1/sw-install/README.md#update-the-firmware). The setup file can have it start without the question, or point it to another source of images: [`uc2Config`](../../../reference/config-json/README.md#uc2config). The order of the steps and what happens when one fails are described in [Firmware updates](../../../../../../dev/sw/interface/explanation/firmware-update.md).

Without ImSwitch, stop it first, because it holds the serial port. Then `tools/flash_frame.py` of the firmware repository updates the master and all satellites in one go, and [Update firmware over CAN](../../../../../../dev/sw/interface/how-to/update-firmware-over-can.md) describes a single board. A replacement board needs its node ID first: [Add a CAN satellite](../../../../../../dev/sw/interface/how-to/add-can-satellite.md).

To check the result, ask ImSwitch for `UC2ConfigController/getFirmwareInfo`, which names the version of the master, or send `{"task":"/can_act","qid":1,"scan":true}`, which lists every node with its `fwVersion` and its protocol. [Test a board](../../../../../../dev/sw/interface/how-to/test-a-board.md) goes further and tries the motors and lights as well.

Node IDs and routing: [Boards, roles & node IDs](../../../../../../dev/sw/interface/reference/boards-and-node-ids.md). Hardware: [Electronics and controllers](../../hardware/electronics-controllers/README.md). Operator-level steps: [Day-1 software install](../../../guides/day-1/sw-install/README.md).
