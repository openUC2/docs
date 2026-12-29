---
title: Native, CANopen and hybrid operation
sidebar_position: 2
description: The three ways in which a UC2 main board runs motors and lights – on its own pins, on boards behind a CAN bus, or both – and how the firmware decides.
---

# Native, CANopen and hybrid operation

*Explanation. The lines on the cable are in the [serial protocol](../reference/serial-protocol.md), the boards and their numbers in [Boards, roles & node IDs](../reference/boards-and-node-ids.md).*

This page shows where a command goes after the main board has read it. A motor, a laser or a lamp can sit on the pins of the board that is connected to your computer, or on another board behind a CAN bus. Your program does not have to know which: it sends the same line and gets the same answer. The difference lies in the firmware image and in one table that the board makes when it starts.

<div className="gross">

![Native operation with one board, CANopen operation with a main board and satellites, and hybrid operation with own motors and the light on the bus](../img/operating-modes.svg)
*The three operating modes. The main board is the one with the USB cable.*

</div>

## Native: one board does everything {#native}

A UC2 v3 or v4 board with the image `UC2_3` or `UC2_4` has the role `standalone`. Motors, end switches, lasers and the LED array are connected to its own pins, and there is no CAN bus. This is the usual choice for a bench setup, a CoreBox extension or a small stage.

When a move comes in, the module `Motion` first checks whether it may start: the emergency stop is not pressed, no scan is running, and the end switch on that side is free. `FocusMotor` then starts the motor. The step pulses come from the FastAccelStepper library, which has the hardware of the ESP32 make them, so they stay even while the board answers other requests. If the axis has a linear encoder, every move also passes through `AxisController`, which compares the measured with the wanted position and corrects it. Without an encoder it hands the move on unchanged.

<div className="gross">

![One move in native operation, from the request to the end](../img/move-native.svg)
*One move in native operation.*

</div>

The board writes its positions to its flash memory whenever all motors have come to rest. After a restart it therefore still knows where the axes stand, but not that they were homed.

## CANopen: a main board and its satellites {#canopen}

In a FRAME the ESP32 on the HAT+ is the main board. It has the image `UC2_canopen_master`, the role `master` and node 1, and drives no motor itself. Every motor has a small board of its own, and so have the lasers, the light, the galvo and the inputs. All of them hang on one CAN bus with 500 kbit/s, which also brings them their 12 V.

The checks are the same as in native operation, with one more: the motor board has to answer, and its firmware must have the same protocol number. The main board then writes the values of the move into the object dictionary of the motor board, one after the other, and each write is confirmed. After the values comes an id for this command, and last the start. The motor board runs the same `FocusMotor` code as a native board, with its own end switch and encoder, so it stops at a switch without waiting for the bus.

<div className="gross">

![One move in CANopen operation: values, id and start go to the motor board, its reports come back](../img/move-canopen.svg)
*One move in CANopen operation.*

</div>

While the motor turns, its board reports position, status and the id of the command every 10 ms, and every 500 ms when it stands. The id is what makes the end reliable: a report that still belongs to the command before cannot end the new one. Id 0 means that somebody else has moved the axis, for example a gamepad on a bridge board, and 255 that the motor board has started again and has forgotten its command. If no report comes for 3 s, the move ends with `error`.

## Hybrid: own motors, the light on the bus {#hybrid}

A UC2 v4 board with the image `UC2_canopen_standalone_v4` drives its four motors and the lasers 1 to 3 itself, as in native operation. It is also the master of a CAN bus, and sends the LED array, laser 4 and the galvo to boards on that bus. Its role is `master`, although its motors are local.

The decision is made anew for each device in a request. In the drawing the motor still turns while the light changes, because the two have nothing to do with each other.

<div className="gross">

![Hybrid operation: a move goes to the own motor driver, a light command to node 30](../img/hybrid.svg)
*Hybrid operation: the move stays on the board, the light goes to node 30.*

</div>

A missing board on the bus only affects the devices that sit there. Without a light board the lamp is refused with `unreachable`, and the motors go on working. Two things are different from a HAT+: the hybrid talks at 115200 baud, and it cannot update the boards behind it over the CAN bus, because its image comes without that part. Update them over USB, or at a HAT+.

The same board can also be the satellite of a HAT+ and bring four more axes to a FRAME. See [Standalone v4 as CAN satellite](../how-to/standalone-v4-as-satellite.md).

## How the board decides: the routing table {#routing}

The board makes one table when it starts, with a row for every motor, laser, LED array and galvo. A row says that the device is here, on which node it is, or that it is off. Every command is looked up in it, by `Motion` for the motors and by `DeviceRouter` for the rest.

<div className="gross">

![How the routing table comes about at the start of a board](../img/routing-table.svg)
*How the routing table comes about.*

</div>

Three things decide on a row. The board's `PinConfig.h` can name the place directly with a `ROUTE_…` entry. Without such an entry, a device with a pin is local. A device without a pin is on its usual node if the board is a CAN master, and off if it is not. Routes that you have saved with `/route_set` come last and replace the others, for example to use a v4 satellite. That is why the three modes need no code of their own: they are three different tables.

## Which mode does my board run in? {#which}

Ask it. `/state_get` names the image and the role, and `/route_get` lists the table:

```json
{"task":"/state_get","qid":1}
{"qid":1,"ok":1,"uc2":3,"firmware":"v2026.2.0","image":"esp32_UC2_canopen_standalone_v4_release.bin","board":"UC2_canopen_standalone_v4","role":"master","node":1}
{"task":"/route_get","qid":2}
{"qid":2,"ok":1,"routes":[{"type":"motor","id":1,"where":"local"},{"type":"led","id":0,"where":"remote","nodeId":30}]}
```

Both replies are shortened. With `role` `standalone` the board runs natively. With `role` `master` it depends on the motors: all of them `remote` is CANopen operation, `local` ones make it a hybrid. The [board test](../how-to/test-a-board.md) does the same and picks the tests that fit.

## What happens to a request inside the firmware {#request}

The drawing shows the way of every request, in all three modes. It is meant for people who work on the firmware or look for a delay.

<div className="gross">

![The way of a request through the firmware](../img/request-path.svg)
*The way of a request through the firmware. A move has a reply at once and an end later.*

</div>

Requests are answered one after the other, in the order in which they arrive. Reading the port, running the requests and writing the answers are three separate tasks, so a slow reader never blocks a motor. Only the bus scan, which takes about a second, lets later requests pass, so that a Stop does not have to wait for it.
