---
sidebar_label: Encoder axes (experimental)
sidebar_position: 56
---

# Encoder axes (experimental)

A motor driver can read an encoder on its axis, e.g. the linear encoder on the X axis of a FRAME.
The driver (a CAN motor board) then knows where the axis really is, not only how many steps it
sent. Nothing changes until you choose a mode for that axis.

## Modes

| Mode | Name | The board |
|---|---|---|
| 0 | OPEN_LOOP | moves by steps, as without an encoder (default) |
| 1 | MONITOR | moves by steps, compares with the encoder and reports a deviation; never corrects |
| 2 | CORRECT | moves by steps, checks the end position and corrects within limits, then takes the encoder position |
| 3 | SERVO | drives the axis to the target in encoder counts with a control loop |

In modes 1 to 3 a watchdog stops the axis when the encoder stops moving while the motor runs
(STALL) or falls behind (LOST_STEPS). Modes 2 and 3 move the axis on their own: calibrate the
encoder first.

**Homing** runs the axis into its end stop, where the encoder stops moving by design. The board
therefore pauses the encoder feedback while it homes, in every mode, and starts the encoder again
at the new zero when homing ends; the chosen mode then applies again. No need to switch to mode 0
before homing (firmware from 2026-11-30).

## In ImSwitch

*FRAME Settings* app, tab **Encoder Axes**: one row per axis (X, Y, Z, A) with

- the **mode** (0–3). Modes 2 and 3 ask for confirmation;
- the **position error** in steps, the **health** and the latched **fault**;
- whether the encoder is **calibrated** (counts per step);
- **Reset**: clears a latched fault. *TRUST_ENCODER* takes the encoder position, *TRUST_STEPS*
  sets the encoder to the step count, *FORCE_REHOME* marks the axis as needing homing. Nothing
  moves;
- **Calibrate**: the axis moves back and forth to measure counts per step and backlash. It asks
  first; make sure the axis is free.

Below the table, **Latest faults** lists the faults since ImSwitch started: axis, fault, position
error and the number (qid) of the move it stopped. A blocking move that a fault ends returns at
once instead of waiting for its timeout.

The axes are addressed by their CAN node: A = 10, X = 11, Y = 12, Z = 13. Another wiring goes into
the setup file as `"uc2Config": {"axisNodes": {"X": 11}}`.

## For developers

| Endpoint (`/imswitch/api/UC2ConfigController/…`) | Does |
|---|---|
| `getAxisEncoderStatus?axis=X` | feedback in steps, mode, health, fault, calibration |
| `setAxisEncoderMode?axis=X&mode=1` | mode 0–3 or its name |
| `resetAxisEncoder?axis=X&policy=TRUST_ENCODER` | clear a fault |
| `calibrateAxisEncoder?axis=X` | run the calibration (moves the axis) |
| `getAxisEncoderEvents` | the latest faults; also pushed as the socket signal `sigAxisEncoderEvent` |

A fault arrives on the serial line as
`{"axisEvent":{"axis":1,"fault":"STALL","posErrSteps":-142,"qid":57,...}}`. On a CAN master the
board's CANopen emergency message is turned into the same line, with `node`, `stepperid` and the
`qid` of the last move sent to that node. UC2-REST keeps the events in `ESP32.motor.axis_events`
and the fault that ended the last blocking move in `ESP32.motor.last_move_fault`.
