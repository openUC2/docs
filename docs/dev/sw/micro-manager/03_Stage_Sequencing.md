---
title: Stage sequencing
sidebar_position: 4
---

# Stage sequencing (hardware-timed stage scans)

Normally Micro-Manager moves the stage, waits until the move is done, takes an image and repeats. Each step costs a
round trip over USB. With stage sequencing, Micro-Manager hands the whole list of positions to the board at once and
the board runs it on its own: at every point it moves, waits for the stage to settle, triggers the camera and
waits for the exposure before moving on. The camera, in external-trigger mode, takes one image per trigger.

This uses the firmware's stage scan (`/motor_act` with `stagescan` and a list of `coordinates`).

## What you need

- **A camera trigger output on the board.** The firmware pulses `CAMERA_TRIGGER_PIN` (set in the board's pin
  configuration) at every point. Connect it to the camera's trigger input. Boards without that pin run the scan
  too, but only send a message per point (counted in `SequenceTriggers`); no camera is triggered.
- **A camera that supports hardware triggering in Micro-Manager**, set to external (hardware) trigger mode.
- **Steppers 1, 2 and 3.** The firmware's stage scan moves only X = 1, Y = 2 and Z = 3. If you've mapped the
  stages to other steppers, they don't offer sequencing.

## How to use it

1. In the Device Property Browser, set the hub's `StageSequencing` to `On`. The XY and Z stage now tell
   Micro-Manager that they can run sequences (up to 150 points; the Z stage also accepts evenly spaced Z stacks).
2. Set the timing on the hub (see below): `SequenceSettleMs` for the stage to settle, `SequenceExposureMs` at least
   as long as the camera's exposure plus read-out.
3. Run a multi-dimensional acquisition with a position list or a Z stack. Micro-Manager decides by itself to run the
   positions as a sequence when the camera and the stage can both be sequenced.

When an acquisition uses the XY and the Z stage at the same time, both lists are sent as one scan: each point then has
an X, Y and Z position.

The scan starts `SequenceStartDelayMs` after Micro-Manager starts the sequence, so the camera has time to arm. If
the first images are missing, make it longer.

## Properties

All on `openUC2-Hub`:

| Property | Default | Meaning |
|---|---|---|
| `StageSequencing` | `Off` | Offer sequencing to Micro-Manager |
| `SequenceSettleMs` | 20 | Wait after each move, before the trigger (firmware `tPre`) |
| `SequenceTriggerMs` | 1 | Length of the trigger pulse (firmware `tTrig`) |
| `SequenceExposureMs` | 20 | Wait after the trigger, before the next move (firmware `tPost`) |
| `SequenceStartDelayMs` | 200 | Delay between Micro-Manager's start and the start of the scan |
| `SequenceSpeed` | 5000 | Stage speed during the scan, steps per second |
| `SequenceAcceleration` | 0 | Acceleration during the scan, steps/s²; 0 = firmware default |
| `SequenceStatus` | read-only | `Idle`, `Waiting`, `Running` or `stage scan finished: N frames, complete` / `aborted` |
| `SequenceTriggers` | read-only | Triggers the board reported during the last scan |

## Things to know

- **Lights are off during the scan.** The firmware switches lasers and the LED matrix off while it scans. Lasers
  and the LED matrix aren't sequenceable, so you can't change the illumination per point.
- **Soft limits** are checked for all points before the scan starts.
- **Stopping:** stopping the acquisition stops the scan on the board. After a scan the adapter reads the positions
  again, so Micro-Manager shows where the stage ended.
- **Timing per point** is move time + `SequenceSettleMs` + `SequenceTriggerMs` + `SequenceExposureMs`. If the
  camera misses triggers, make `SequenceExposureMs` longer than exposure plus read-out.

:::note Tested
Tested on an ESP32 board (firmware `v2026.0.0-beta.4`) without a trigger output: a 3-point XY scan and a 2-slice Z
scan completed and reported every point. Triggering a real camera hasn't been tested yet.
:::
