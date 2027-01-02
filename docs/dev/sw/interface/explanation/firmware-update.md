---
title: Firmware updates
sidebar_position: 3
description: How the firmware gets onto the boards – versions and protocol number, the update at the start of ImSwitch, the update over the CAN bus, and the way from a release to the microscope.
---

# Firmware updates

*Explanation. The steps to do yourself are in [Update firmware over CAN](../how-to/update-firmware-over-can.md) and [Flashing the firmware](../../../hw/electronics/flashing.md).*

A microscope has up to nine boards with firmware, and all of them have to speak the same language as the program on the computer. This page explains how ImSwitch finds out whether they do, what it does if they do not, and why an update that is cut off leaves no dead board behind.

## Version and protocol number {#versions}

Two different things tell what is on a board. The *version*, for example `v2026.2.0`, says which release it is. The *protocol number*, 3 at present, says which language it speaks, and it changes only when an older program would misunderstand a newer board.

A different version is therefore no reason for alarm: such a board works, and ImSwitch only offers the update. A different protocol number means that the board cannot be used. UC2-REST then refuses to connect to a main board, and a main board refuses to move the motor of a satellite. Both can still update it.

ImSwitch brings no firmware of its own. It asks the *firmware server*, a small web server that runs on the microscope beside ImSwitch and holds the images that were tested together with it. The [diagram at the end](#release) shows how they get there.

## At the start of ImSwitch {#at-start}

ImSwitch looks at the main board first. If its firmware speaks another protocol, or if a satellite does, there is no stage, laser or LED, and the web app asks: **The microscope needs a new firmware**. **Update now** flashes every board that needs it. Meanwhile the window shows every board and how far it is. The window can be hidden; the update goes on.

<div className="gross">

![What ImSwitch checks at its start and what an update does](../img/update-at-start.svg)
*What ImSwitch checks at its start.*

</div>

First it switches the lights off, because a board that starts again does not know what was on before. Then come the main board over USB and the satellites over the CAN bus, one after the other. A FRAME with nine boards takes about eight minutes. If one of them fails, ImSwitch stops there and says so, and the update can be started again. At the end it restarts itself, homes the axes again if the setup says so, and works with the new firmware.

A newer version with the same protocol is never installed by itself. You find it in the web app on the page **Board & firmware** and start it there. In that case the satellites come first and the main board last.

To have boards that do not fit updated without the question, 20 seconds after the start, set `"autoUpdateFirmware": true` in the setup file; see [config JSON](../../../../usage/pro/frame/reference/config-json/README.md).

## Over the CAN bus {#over-can}

A satellite inside the microscope has no cable to the computer, so its new image comes through the main board. The computer sends it in pieces of 4 KB, and the main board acknowledges each piece before it passes it on to the bus. One board takes about 50 seconds.

<div className="gross">

![The update of a satellite: request, check of the name, transfer in pieces, checksum and restart](../img/update-over-can.svg)
*The update of a satellite over the CAN bus.*

</div>

Three checks protect the board. The first piece contains the name of the image, and the main board refuses one that was made for another kind of board or another axis, with `wrong_image`. So the image of a lamp never gets onto a motor. At the end the satellite compares a checksum of the whole image and drops it if one bit is wrong. Then it starts the new firmware on probation: only when it has been on the bus for 10 seconds does the image stay. If it does not get there within 30 seconds, or crashes over and over, the board goes back to the image it had before.

That works because the memory of a satellite has room for two images. The new one is written beside the old one, and an update that is cut off, by a pulled plug for example, simply leaves the old one in place. The main board has room for only one image. It is flashed over USB, and that must not be interrupted. If it happens all the same, flash it again; the chip itself cannot be damaged by it.

| `error` of `/ota_start` | Means |
|---|---|
| `wrong_image` | the image is for another kind of board or another axis; `node_image` says which one is on it |
| `slave_unreachable` | the node did not answer within 10 s |
| `rx_timeout` | the computer sent nothing for 30 s |
| `crc_mismatch` | the image arrived damaged; the old one is still there |
| `sdo_chunk_failed`, `sdo_end_failed` | the bus was disturbed; try again |

## From a release to your microscope {#release}

A new firmware release does not reach a running microscope by itself, and that is on purpose. ImSwitch, UC2-REST and the images on the firmware server belong together and are tested together. They reach the microscope as one package, the *pallet*. You install it on the page **Board & firmware** under **Operating System Update**, or in a terminal with [`forklift`](../../../../usage/components/os/guides/day-2/updates.md).

<div className="gross">

![From a release of the firmware and of UC2-REST over the pallet to the boards of the microscope](../img/release-path.svg)
*From a release to the boards. The last steps, from the firmware server to the boards, are automatic.*

</div>

After the installation the microscope restarts, ImSwitch finds the new images on the firmware server, and asks whether to flash the boards if they need it. Going back to an older pallet is not automatic. ImSwitch never puts a board back that is newer than itself, so flash the older firmware by hand, the main board first.
