---
title: Architecture
sidebar_position: 1
description: How the serial port, the CANopen main board and its satellites fit together, who may use the bus, and the limits of the design.
---

# Architecture

*Explanation. For lists of keys and objects see the [reference](../reference/serial-protocol.md).*

This page gives you the overall picture of a UC2 system with several boards: which roles there are, who talks to whom, and what you must not do at the same time. How a single command travels is on the page [Native, CANopen and hybrid operation](./operating-modes.md).

![UC2 control topologies](../img/topology.svg)

## One firmware with three roles {#roles}

All boards run the same firmware, built once for each kind of board. The build decides on the devices that are compiled in, on their pins, and on the role: standalone, main board of a CAN bus (node 1), or satellite.

Every board takes the same commands on its own USB port, also a satellite. You can therefore test a motor board alone on the desk before it goes into the microscope, and find out with the same command whether a fault lies in the board or in the bus.

The computer does not see whether an axis is on the main board or behind the bus: the commands and the answers are the same. The version of the firmware matters, though. The main board and its satellites must have the same protocol number, and a main board refuses to move the motor of a satellite with another one. That sounds strict, but it is what makes an answer reliable, because both sides mean the same by each byte. The [update](./firmware-update.md) still works, so that you can bring them together again.

## Why commands and reports go different ways {#feedback}

The main board writes each value of a command with an SDO, a message that the satellite confirms. So it knows that every value has arrived, and it can say at once which board has not answered. The satellite reports back with PDOs, single frames without a confirmation, because position and status change often and the next report makes up for a lost one.

The main board assigns a report to a motor by the node and the axis on it. This sets three limits:

- A board with one motor must have a node id from 10 to 13. The main board listens to the reports of these four only, and refuses a motor on another node with `unreachable`.
- A board with several motors, for example a UC2 v4 as satellite, sends one report per axis on `0x480 + node` and may have any id. Up to four such boards fit on one bus.
- The motors 0 to 3 have a route by default. More of them, up to number 9 on the HAT+, are added with [`/route_set`](../reference/serial-commands.md#route).

A UC2 v4 as main board drives its four motors itself and does not pass on others. Its CAN port serves the light board and the galvo.

## Two ways onto the bus of the HAT+ {#two-paths}

The HAT+ has two CAN controllers on the same bus. One belongs to the ESP32, the main board with node 1. The other one, an MCP2515, gives the Raspberry Pi an interface `can0` of its own.

| | Over the main board (serial port) | Straight from the Raspberry Pi (`can0`) |
|---|---|---|
| Library | `uc2rest`, in ImSwitch `ESP32Manager` | `uc2canopen`, in ImSwitch `UC2CANOpenManager` |
| Addresses | numbers of motors and lasers | node id and object |
| End of a move | the board sends it, with the reason | the program watches the reports of the node |
| Can do | all [commands](../reference/serial-commands.md), with scans, sweeps and updates | motors, homing, laser, LED colour, galvo, inputs |

Each satellite can deal with only one SDO at a time, and nothing keeps two programs apart. If both ways write to the same board at the same moment, they spoil each other's transfer. So choose one way for each board. When the Raspberry Pi drives the bus, send no moves through the main board: no scan, no sweep, and no gamepad.

:::note
`uc2canopen` 0.2 was made for the protocol before number 3 and takes a move for finished too early, or homing for failed. Use the way over the main board until a version for protocol 3 is out.
:::

## Who has which id {#node-identity}

The id of a board comes from its image, for example 11 for the motor board of X. A stored id wins over it; you set one with `/can_act` and `setRemoteNodeId` over the bus, or with `nodeId` at the USB port of the board itself. A stored id survives an update over the bus. The web flasher writes the whole memory of the board and so erases it. After that the board has the id of its image again, and a board that had been moved to another place is missing in the next bus scan.
