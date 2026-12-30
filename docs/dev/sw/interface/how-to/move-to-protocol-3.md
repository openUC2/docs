---
title: Move to protocol 3
sidebar_position: 5
description: What changes for programs and boards with protocol 3 of the UC2 firmware, and in which order to update.
---

# Move to protocol 3

*How-to. For everybody with own programs for UC2 boards, or with a mix of old and new boards.*

With protocol 3 a UC2 board answers every command exactly once, says how each move has ended, and gives a reason when it refuses something. The price is that old and new parts do not work together: an older program waits for answers between `++` and `--` that a new board does not send, and there is no bridge between the two. This page tells you what to update and what to change in your code.

## Do I need to do anything? {#who}

If you use ImSwitch from the pallet, one click. The new version brings its firmware along and asks after its start; **Update now** flashes all boards, as described in [Firmware updates](../explanation/firmware-update.md).

If you have a program of your own, look at how it reaches the board. With UC2-REST you update the package and change some calls. With own JSON lines you change how they are read and a few keys. If you want to stay with the old version for now, keep firmware and package as they are and pin the package with `pip install "uc2-rest<0.3"`.

## Update in this order {#order}

1. Update the program on the computer: ImSwitch, or `pip install --upgrade uc2-rest`.
2. Flash the main board or the single board over USB, with the [web flasher](../../../hw/electronics/flashing.md) or the [board test](./test-a-board.md#flash).
3. Flash the satellites over the CAN bus: in ImSwitch, or as in [Update firmware over CAN](./update-firmware-over-can.md). A new main board can update old satellites.
4. Check that all boards say `"uc2":3`:

```python
import uc2rest
esp = uc2rest.UC2Client(baudrate=921600)
print(esp.state.get_state()["uc2"], esp.outdated_nodes)      # 3 []
```

The other way round does not work well: a new board with an old program moves nothing, and the program sees only timeouts.

## Changes in Python {#python}

`UC2Client` now connects or raises an exception that says why. Every call waits for the answer of the board; you do not have to ask for it.

| Before | Now |
|---|---|
| `esp.motor.move_x(steps=1000, speed=5000, is_blocking=True)` | `esp.motor.move({"X": 1000}, speed=5000, absolute=False)` |
| `move_x(…, is_absolute=True)` | `move({"X": 1000}, speed=5000)`; absolute is the default |
| `move_xyza(steps=(0, 10, 20, 0), speed=(…))` | `move({"X": 10, "Y": 20}, speed=5000)` |
| `move_forever(speed=(0, 5000, 0, 0))` | `jog({"X": 5000})` |
| `esp.motor.get_position()` | `esp.motor.state()["X"].position`, or `esp.motor.position` without asking |
| `esp.home.home(axis=1, endstoptimeout=20000, …)` | `esp.motor.home("X", speed=15000, direction=-1, timeout=20)`; `timeout` in seconds |
| `start_stage_scanning(…)`, `startFocusScanning(…)` | `esp.motor.scan(…)`; a focus stack is a scan with `zstep` and `nz` |
| `start_strobe_sweep(…)` | `esp.motor.sweep(…)` |
| `setup_motor(axis, minPos, maxPos, stepSize, backlash)` | `setup_motor(axis, stepSize, direction)` |
| `esp.state.get_firmware_info()`, `is_master()` | `esp.state.get_state()["firmware"]`, `["role"]` |
| a list of replies, a `qid`, or the text `"No response received"` | a dictionary, a `Move`, or an exception |

A move that is stopped or runs into an end switch raises nothing. Look at how it ended:

```python
move = esp.motor.move({"X": 20000}, speed=20000)
if move.end != "reached":
    print("X stands at", move.positions["X"], "because of", move.end)
```

The compensation of backlash and the travel limits have left the package. They belong to the program that knows the microscope; ImSwitch has both.

## Changes in JSON {#json}

| Before | Now |
|---|---|
| answers between `++` and `--` | one JSON object per line |
| `"return":1`, `"success":1`, `"isDone":1`, `{"state":"done"}` | one reply with `ok`, then for motions one line with `end` |
| `{"qid":-1,"success":-1}` | `"ok":0` with `error` and `message` |
| `"isabs":0`, relative by default | `position` is always absolute; `"isabs":0` is refused |
| `/motor_get` with a selection, `isRunning` | one form for all axes, `moving` |
| `{"steppers":[{"stepperid":1,"isDone":1}]}` without a request | `{"event":"position","steppers":[{"stepperid":1,"position":1000,"moving":0}]}`, also on the way |
| `focusscan` | `stagescan` with `nZ` and `zStep` |
| `xStart:0` means "here" | 0 is the position 0; leave the key out for "here" |
| nested reply of `/state_get`, `pindef`, `identifier_name` | flat reply with `uc2`, `firmware`, `image`, `board`, `role` |
| `/qid_state`, `/qid_pause`, `/home_get`, `/b` | gone. A move is paused with a Stop, a scan with `{"stagescan":{"paused":1}}` |

The whole protocol is on two pages: [Serial protocol](../reference/serial-protocol.md) and [Serial commands](../reference/serial-commands.md).

## What does not speak protocol 3 yet {#not-yet}

The adapter for Micro-Manager and `uc2canopen` 0.2 were made for the older protocol. Keep the older firmware on boards that you use with them. The web flasher can flash the new firmware, but its tabs for testing and for the CAN settings still wait for the old answers; use the [board test](./test-a-board.md) and the [commands](../reference/serial-commands.md#config) instead. The same goes for sketches and apps that send JSON themselves, until you have changed them as above.
